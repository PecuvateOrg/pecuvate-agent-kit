#!/usr/bin/env python3
"""Install the session skills into an empty home folder and use them there.

    python3 tests/test_session.py
"""
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]


class Session(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        base = Path(self.tmp.name).resolve()
        self.home, self.ws = base / "home", base / "My Work"
        self.skills = self.home / ".claude" / "skills"
        self.home.mkdir()
        self.ws.mkdir()
        self.env = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home),
                    "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                    "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
                    "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}
        self.env.pop("MWP_WORKSPACE_ROOT", None)
        self.install("~/.claude")

    def install(self, to, *args):
        r = subprocess.run([sys.executable, str(KIT / "install.py"), "--to", to, *map(str, args)],
                           capture_output=True, text=True, encoding="utf-8", env=self.env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r.stdout

    def py(self, script, *args, rc=0, env=None):
        r = subprocess.run([sys.executable, str(self.skills / script), *map(str, args)],
                           capture_output=True, text=True, encoding="utf-8", env=env or self.env)
        self.assertEqual(r.returncode, rc, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def git(self, folder, *args):
        subprocess.run(["git", "-C", str(folder), *args], check=True, capture_output=True, env=self.env)

    def use_workspace(self):
        self.py("outstanding/scripts/workspace.py", "set", self.ws)

    def repo(self, name, remote=True):
        folder = self.ws / name
        folder.mkdir(parents=True)
        self.git(folder, "init", "-q", "-b", "main")
        (folder / "a.txt").write_text("a")
        self.git(folder, "add", "a.txt")
        self.git(folder, "commit", "-qm", "first")
        if remote:
            bare = Path(self.tmp.name) / "remotes" / f"{name.replace('/', '-')}.git"
            bare.mkdir(parents=True)
            self.git(bare, "init", "-q", "--bare")
            self.git(folder, "remote", "add", "origin", str(bare))
            self.git(folder, "push", "-qu", "origin", "main")
        return folder

    def test_every_installed_path_in_the_skills_exists(self):
        missing = []
        for doc in self.skills.rglob("*.md"):
            for ref in re.findall(r"~/(\.claude/[\w./-]+\.\w+)", doc.read_text(encoding="utf-8")):
                if not (self.home / ref).exists():
                    missing.append(f"{doc.relative_to(self.skills)}: {ref}")
        self.assertEqual(missing, [])

    def test_setup_gives_a_complete_workspace_and_keeps_existing_files(self):
        self.use_workspace()
        scaffold = "setup-workspace/scripts/scaffold.py"
        site = self.repo("Group/Site One", remote=False)
        (site / "README.md").write_text("mine")
        self.assertIn("would create", self.py(scaffold, "project", site, "--dry-run"))
        self.assertFalse((site / "AGENTS.md").exists())
        self.py(scaffold, "workspace", self.ws)
        self.assertIn("kept", self.py(scaffold, "project", site))
        self.py(scaffold, "hub", self.ws / "Group")
        shared = {"AGENTS.md", "NON-NEGOTIABLES.md", "CONTEXT.md", "gotchas.md", "decisions.md", "tasks.md",
                  "memory.md", "DEVLOG.md"}
        leaf = shared | {"README.md", "agent-roles.md", "skills.md"}
        for folder, expected in ((self.ws, shared | {"file-guide.md"}), (self.ws / "Group", shared), (site, leaf)):
            self.assertEqual({f.name for f in folder.glob("*.md")}, expected)
            for f in folder.glob("*.md"):
                self.assertNotIn("{{", f.read_text(encoding="utf-8"), f)
        self.assertEqual((site / "README.md").read_text(), "mine")
        self.assertIn("`../../NON-NEGOTIABLES.md`", (site / "NON-NEGOTIABLES.md").read_text(encoding="utf-8"))
        self.py("outstanding/scripts/tasks.py", "add", "Group/Site One", "--who", "agent", "--text", "x")
        self.assertIn("-- 1 open", self.py("outstanding/scripts/tasks.py", "list"))
        self.py("closeout/scripts/devlog-compress.py", site / "DEVLOG.md")
        # A public repo: nothing internal lands in it.
        public = self.repo("public", remote=False)
        self.py(scaffold, "project", public, "--private-docs", self.ws / "docs" / "public")
        self.assertFalse((public / "DEVLOG.md").exists())
        self.assertTrue((self.ws / "docs" / "public" / "tasks.md").exists())
        # Skills named in the workspace's routing are really installed.
        named = set(re.findall(r"`/([a-z-]+)`", (self.ws / "AGENTS.md").read_text(encoding="utf-8")))
        self.assertGreater(len(named), 5)
        self.assertEqual({n for n in named if not (self.skills / n / "SKILL.md").exists()}, set())

    def test_sorting_check_finds_a_lost_rule_and_accepts_a_moved_one(self):
        moved = "audit-mwp/scripts/moved.py"
        site = self.ws / "Site One"
        site.mkdir()
        (site / "AGENTS.md").write_text("# Site\n\n- Never deploy on Friday.\n1. Prices are in pounds.\n")
        copy = self.py(moved, "save", site).strip()
        self.assertIn("-- 0 lines", self.py(moved, "check", copy, site))
        (site / "AGENTS.md").write_text("# Site\n")
        (site / "NON-NEGOTIABLES.md").write_text("## Rules\n\n- Never deploy on **Friday**.\n")
        out = self.py(moved, "check", copy, site, rc=1)
        self.assertIn("AGENTS.md:4: 1. Prices are in pounds.", out)
        self.assertIn("-- 1 lines", out)
        (self.ws / "NON-NEGOTIABLES.md").write_text("- Prices are in pounds.\n")
        self.assertIn("-- 0 lines", self.py(moved, "check", copy, site, self.ws))

    def test_install_for_another_agent(self):
        shutil.rmtree(self.home / ".claude")
        self.install("~/.agents", "--workspace", self.ws)
        base = self.home / ".agents"
        self.assertFalse((self.home / ".claude").exists())
        left = [str(f) for f in base.rglob("*") if f.is_file() and b"~/.claude/" in f.read_bytes()]
        self.assertEqual(left, [])
        refs = {ref for doc in base.rglob("*.md")
                for ref in re.findall(r"~/(\.agents/[\w./-]+\.\w+)", doc.read_text(encoding="utf-8"))}
        self.assertGreater(len(refs), 10)
        self.assertEqual([r for r in refs if not (self.home / r).exists()], [])
        self.skills = base / "skills"
        self.assertIn("0 open", self.py("outstanding/scripts/tasks.py", "list"))
        self.assertIn("SKIPPED", self.py("outstanding/scripts/collect.py"))

    def test_each_set_installs_only_its_own_skills(self):
        names = lambda *fs: {p.name for f in fs for p in (KIT / "skills" / f).iterdir() if p.is_dir()}
        for only, expected in (("content", names("content")), ("developer", names("mwp", "session", "workflow"))):
            self.install(f"~/{only}", "--only", only)
            self.assertEqual({p.name for p in (self.home / only / "skills").iterdir()}, expected)
            self.assertEqual((self.home / only / "mwp-spec").exists(), only == "developer")

    def test_reinstall_keeps_the_users_changes(self):
        mine = self.skills / "closeout" / "SKILL.md"
        mine.write_text("mine")
        exceptions = self.home / ".claude" / "mwp-spec" / "conformance" / "known-exceptions.md"
        exceptions.write_text("ours")
        self.assertIn("SKIPPED", self.install("~/.claude"))
        self.assertEqual(mine.read_text(), "mine")
        self.install("~/.claude", "--replace")
        self.assertIn("name: closeout", mine.read_text(encoding="utf-8"))
        self.assertEqual(exceptions.read_text(), "ours")
        backup = next((self.home / ".claude" / "mwp-kit-backup").iterdir())
        self.assertEqual((backup / "closeout" / "SKILL.md").read_text(), "mine")

    def test_unset_or_missing_workspace_is_an_error(self):
        for script, args in (("outstanding/scripts/tasks.py", ["list"]), ("outstanding/scripts/collect.py", []),
                             ("outstanding/scripts/checks.py", ["all"]), ("git-sweep/scripts/sweep.py", [])):
            self.assertIn("not set", self.py(script, *args, rc=1))
        env = {**self.env, "MWP_WORKSPACE_ROOT": str(self.ws / "gone")}
        self.assertIn("does not exist", self.py("outstanding/scripts/tasks.py", "list", rc=1, env=env))

    def test_tasks(self):
        self.use_workspace()
        project = self.ws / "Site One"
        project.mkdir()
        tasks = "outstanding/scripts/tasks.py"
        self.py(tasks, "add", project, "--who", "agent", "--text", "Add the sitemap", "--due", "2020-01-01")
        self.py(tasks, "add", project, "--who", "owner", "--text", "Pick a name", "--link", "https://example.com/x")
        out = self.py(tasks, "list")
        self.assertIn("OVERDUE agent 2020-01-01 Site One: Add the sitemap", out)
        self.assertIn("-- 2 open", out)
        self.py(tasks, "lint")
        self.py(tasks, "done", project, "sitemap")
        self.assertIn("-- 1 open", self.py(tasks, "list"))
        self.assertIn("outside the workspace", self.py(tasks, "add", self.home, "--who", "agent", "--text", "x", rc=1))

    def test_collect_reads_the_summary_closeout_prints(self):
        self.use_workspace()
        skill = (self.skills / "closeout" / "SKILL.md").read_text(encoding="utf-8")
        summary = re.search(r"```\n(Done:.*?)```", skill, re.S).group(1)
        now = dt.datetime.now(dt.timezone.utc).isoformat()
        logs = self.home / ".claude" / "projects" / "x"
        logs.mkdir(parents=True)
        for n, cwd in enumerate((self.ws, self.home)):  # the second is outside the workspace
            line = {"type": "assistant", "timestamp": now, "cwd": str(cwd),
                    "message": {"content": [{"type": "text", "text": summary}]}}
            (logs / f"{n}.jsonl").write_text(json.dumps(line) + "\n", encoding="utf-8")
        found = json.loads(self.py("outstanding/scripts/collect.py", "--json"))
        self.assertEqual([x["next"] for x in found],
                         ["[the most important thing to pick up, already in a tasks.md]"])

    def test_sweep(self):
        self.use_workspace()
        self.repo("clean")
        hub = self.repo("Hub")
        (hub / "new.txt").write_text("n")
        ahead = self.repo("Hub/nested app")
        (ahead / "a.txt").write_text("b")
        self.git(ahead, "commit", "-qam", "second")
        self.repo("local", remote=False)
        sweep = "git-sweep/scripts/sweep.py"
        out = self.py(sweep)
        self.assertIn("Hub  [main]  changed=", out)
        self.assertIn("Hub/nested app  [main]  changed=0 ahead=1 behind=0", out)
        self.assertRegex(out, r"local .*NO REMOTE")
        self.assertIn("-- 4 repos", out)
        preview = self.py(sweep, "push")
        self.assertIn("Hub/nested app  [main] -> origin main, 1 to push", preview)
        self.assertRegex(preview, r"local .*NO REMOTE")
        go = re.search(r'--go "(Hub/nested app@\w+)"', preview).group(1)
        self.assertIn("ahead=1", self.py(sweep))  # the preview pushed nothing
        self.assertIn("previewed commit", self.py(sweep, "push", "--go", "Hub/nested app@000000", rc=1))
        self.assertIn("PUSHED", self.py(sweep, "push", "--go", go))
        self.assertNotIn("ahead=1", self.py(sweep))

    def test_push_sends_only_what_was_previewed(self):
        self.use_workspace()
        app = self.repo("app")
        bare = Path(self.tmp.name) / "remotes" / "app.git"
        self.git(app, "branch", "other")
        self.git(app, "push", "-q", "origin", "other")
        self.git(app, "checkout", "-q", "other")
        self.git(app, "commit", "-q", "--allow-empty", "-m", "unpreviewed")
        self.git(app, "checkout", "-q", "main")
        self.git(app, "commit", "-q", "--allow-empty", "-m", "previewed")
        self.git(app, "tag", "-a", "v1", "-m", "v1")
        for key, value in (("push.default", "matching"), ("push.followTags", "true"),
                           ("remote.origin.push", "+refs/heads/*:refs/heads/*")):
            self.git(app, "config", key, value)
        sweep = "git-sweep/scripts/sweep.py"
        go = re.search(r'--go "([^"]+)"', self.py(sweep, "push")).group(1)
        self.assertIn("PUSHED", self.py(sweep, "push", "--go", go))
        log = subprocess.run(["git", "-C", str(bare), "log", "--all", "--format=%s"], capture_output=True, text=True).stdout
        tags = subprocess.run(["git", "-C", str(bare), "tag"], capture_output=True, text=True).stdout
        self.assertIn("previewed\n", log)
        self.assertNotIn("unpreviewed", log)
        self.assertEqual(tags, "")
        # Someone else pushes; ours must be refused, not forced over theirs.
        other = Path(self.tmp.name) / "clone"
        self.git(self.ws, "clone", "-q", "-b", "main", str(bare), str(other))
        self.git(other, "commit", "-q", "--allow-empty", "-m", "theirs")
        self.git(other, "push", "-q", "origin", "main")
        self.git(app, "commit", "-q", "--allow-empty", "-m", "ours")
        go = re.search(r'--go "([^"]+)"', self.py(sweep, "push")).group(1)
        self.assertIn("FAILED", self.py(sweep, "push", "--go", go, rc=1))

    def test_gaps_are_reported(self):
        self.use_workspace()
        tasks, sweep = "outstanding/scripts/tasks.py", "git-sweep/scripts/sweep.py"
        site = self.repo("build")  # a skipped name, but a real project
        self.git(site, "worktree", "add", "-q", str(self.ws / "tree"))
        self.assertIn("-- 2 repos", self.py(sweep))
        self.py(tasks, "add", "build", "--who", "agent", "--text", "two\nlines")  # by name, from elsewhere
        self.assertIn("build: two lines", self.py(tasks, "list"))
        self.assertIn("real date", self.py(tasks, "add", site, "--who", "agent", "--text", "x", "--due", "2026-02-30", rc=1))
        (self.ws / "dist").mkdir()
        self.assertIn("never be listed", self.py(tasks, "add", "dist", "--who", "agent", "--text", "x", rc=1))
        with open(site / "tasks.md", "a", encoding="utf-8") as fh:
            fh.write("- [ ] agent · due 2026-02-30 · Bad date (added 2026-01-01)\n  * [ ] indented\n")
        self.assertIn("2 task lines could not be read", self.py(tasks, "list"))
        self.assertIn("-- 2 malformed", self.py(tasks, "lint", rc=1))
        if os.name != "nt" and os.geteuid() != 0:
            locked = self.ws / "locked"
            locked.mkdir()
            locked.chmod(0)
            self.addCleanup(locked.chmod, 0o755)
            self.assertIn("SKIPPED", self.py(tasks, "list"))

    @unittest.skipIf(os.name == "nt", "uses a shell stub for gh")
    def test_github_checks_never_report_a_failure_as_none(self):
        self.use_workspace()
        folder = self.repo("app", remote=False)
        self.git(folder, "remote", "add", "origin", "git@github.com-work:acme/app.git")
        self.repo("elsewhere")
        bin_dir = Path(self.tmp.name) / "bin"
        bin_dir.mkdir()
        (bin_dir / "git").symlink_to(shutil.which("git"))
        env = {**self.env, "PATH": str(bin_dir)}
        checks = "outstanding/scripts/checks.py"
        self.assertIn("SKIPPED: GitHub CLI (gh) is not installed", self.py(checks, "all", env=env))
        gh = bin_dir / "gh"
        gh.write_text("#!/bin/sh\nexit 1\n")
        gh.chmod(0o755)
        self.assertIn("SKIPPED: gh is not signed in", self.py(checks, "all", env=env))
        gh.write_text('#!/bin/sh\n[ "$1" = auth ] && exit 0\necho "HTTP 404" >&2\nexit 1\n')
        self.assertIn("SKIPPED app (acme/app): HTTP 404", self.py(checks, "prs", env=env))
        self.assertIn("not recognised as GitHub: elsewhere", self.py(checks, "prs", env=env))

    def test_compressor(self):
        self.py("closeout/scripts/devlog-compress.tests.py")


if __name__ == "__main__":
    unittest.main()
