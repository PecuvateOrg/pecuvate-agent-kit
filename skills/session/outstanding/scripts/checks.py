#!/usr/bin/env python3
"""GitHub checks for /outstanding and /git-sweep. Reads only.

    checks.py stale    # open tasks whose linked pull request or issue is merged or closed
    checks.py prs      # open pull requests across the workspace's GitHub repos
    checks.py all      [--project <substring>] [--idle-days 7] [--root <folder>]

A lookup that fails is reported as SKIPPED, never as "none".
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import workspace

GH_URL = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)/(pull|issues)/(\d+)")
REMOTE = re.compile(r"github\.com[\w-]*[:/]([\w.-]+/[\w.-]+?)(?:\.git)?/?$")


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def reason(result):
    return (result.stderr.strip().splitlines() or ["no error message"])[0]


def gh_problem():
    if not shutil.which("gh"):
        return "GitHub CLI (gh) is not installed"
    if run(["gh", "auth", "status"]).returncode:
        return "gh is not signed in (run: gh auth login)"
    return None


def stale(top, project):
    cmd = [sys.executable, str(Path(__file__).with_name("tasks.py")), "--root", str(top), "list", "--json"]
    r = run(cmd + (["--project", project] if project else []))
    if r.returncode:
        sys.exit(r.stderr.strip())
    if r.stderr:
        print(r.stderr.strip())
    found = 0
    for task in json.loads(r.stdout):
        for repo, kind, num in set(GH_URL.findall(f"{task['text']} {task['link'] or ''}")):
            out = run(["gh", "pr" if kind == "pull" else "issue", "view", num, "-R", repo, "--json", "state"])
            state = json.loads(out.stdout)["state"].lower() if out.returncode == 0 else None
            if state is None:
                print(f"- SKIPPED {repo}#{num}: {reason(out)}")
            elif state != "open":
                print(f"- {repo}#{num} is {state}: {task['project']}: {task['text']}")
                found += 1
    print(f"-- {found} possibly done")


def prs(top, project, idle_days):
    seen, elsewhere = {}, []
    for folder in workspace.repos(top):
        rel = folder.relative_to(top).as_posix()
        if project and project.lower() not in rel.lower():
            continue
        names = run(["git", "-C", str(folder), "remote"]).stdout.split()
        names.sort(key=lambda n: n != "origin")
        urls = [run(["git", "-C", str(folder), "remote", "get-url", n]).stdout.strip() for n in names]
        m = next(filter(None, map(REMOTE.search, urls)), None)
        if m:
            seen.setdefault(m.group(1), rel)
        elif urls:
            elsewhere.append(rel)
    if elsewhere:
        print(f"- SKIPPED, remote is not recognised as GitHub: {', '.join(elsewhere)}")
    total = skipped = 0
    for repo, rel in sorted(seen.items(), key=lambda x: x[1]):
        out = run(["gh", "pr", "list", "-R", repo, "--state", "open", "--limit", "100",
                   "--json", "number,title,isDraft,updatedAt,url"])
        if out.returncode:
            skipped += 1
            print(f"- SKIPPED {rel} ({repo}): {reason(out)}")
            continue
        for pr in json.loads(out.stdout):
            total += 1
            idle = (datetime.now(timezone.utc) - datetime.fromisoformat(pr["updatedAt"].replace("Z", "+00:00"))).days
            flags = (["draft"] if pr["isDraft"] else []) + ([f"idle {idle}d"] if idle > idle_days else [])
            tag = f" [{', '.join(flags)}]" if flags else ""
            print(f"- {rel} #{pr['number']} {pr['title']}{tag} <{pr['url']}>")
    print(f"-- {total} open PRs in {len(seen) - skipped} repos" + (f", {skipped} repos SKIPPED" if skipped else ""))


def main():
    workspace.utf8_output()
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["stale", "prs", "all"])
    ap.add_argument("--project")
    ap.add_argument("--idle-days", type=int, default=7)
    ap.add_argument("--root")
    a = ap.parse_args()
    top = workspace.root(a.root)
    problem = gh_problem()
    if problem:
        print(f"GitHub checks SKIPPED: {problem}")
        return
    if a.mode in ("stale", "all"):
        print("== possibly done")
        stale(top, a.project)
    if a.mode in ("prs", "all"):
        print("== open PRs")
        prs(top, a.project, a.idle_days)


if __name__ == "__main__":
    main()
