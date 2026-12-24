#!/usr/bin/env python3
"""Git status or push across every repo in the workspace.

    sweep.py status                       # reads only; ahead/behind is as of the last fetch
    sweep.py push                         # preview: the commits each repo would push, and where
    sweep.py push --go <repo>@<commit> …  # push exactly what the preview showed

A push names one commit and one destination branch, so git settings such as push.default,
remote push rules or followTags cannot widen it. Never forces, sets an upstream or commits.
"""
import argparse
import subprocess
import sys
from pathlib import Path

SHARED = Path(__file__).resolve().parents[2] / "outstanding" / "scripts"
if not (SHARED / "workspace.py").is_file():
    sys.exit(f"the outstanding skill must be installed beside git-sweep (missing {SHARED})")
sys.path.insert(0, str(SHARED))
import workspace  # noqa: E402


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def inspect(repo, top):
    status = git(repo, "status", "--porcelain")
    info = {"path": repo.relative_to(top).as_posix(), "repo": repo, "ahead": 0, "behind": 0, "note": "",
            "head": git(repo, "rev-parse", "--short=12", "HEAD").stdout.strip(),
            "branch": git(repo, "branch", "--show-current").stdout.strip() or "(detached)",
            "dirty": len(status.stdout.splitlines())}
    if status.returncode:
        info["note"] = "ERROR " + (status.stderr.strip().splitlines() or ["git status failed"])[0]
    elif not git(repo, "remote").stdout.strip():
        info["note"] = "NO REMOTE"
    else:
        counts = git(repo, "rev-list", "--left-right", "--count", "@{u}...HEAD")
        if counts.returncode:
            info["note"] = "NO UPSTREAM"
        else:
            info["behind"], info["ahead"] = map(int, counts.stdout.split())
            info["remote"], info["ref"] = git(
                repo, "for-each-ref", "--format=%(upstream:remotename)%09%(upstream:remoteref)",
                f"refs/heads/{info['branch']}").stdout.strip("\n").split("\t")
            if info["remote"] in ("", "."):
                info["note"] = "NO REMOTE UPSTREAM"
    return info


def rank(i):
    return (not i["note"].startswith("ERROR"), not i["dirty"], not i["ahead"], not i["note"], i["path"])


def status(infos):
    for i in sorted(infos, key=rank):
        print(f"{i['path']}  [{i['branch']}]  changed={i['dirty']} ahead={i['ahead']} behind={i['behind']}"
              + (f"  {i['note']}" if i["note"] else ""))
    print(f"-- {len(infos)} repos: {sum(i['dirty'] > 0 for i in infos)} with changes, "
          f"{sum(i['ahead'] > 0 for i in infos)} to push, {sum(bool(i['note']) for i in infos)} needing git setup")


def preview(infos):
    for i in infos:
        if i["note"]:
            print(f"{i['path']}  [{i['branch']}]  cannot push: {i['note']}")
        elif i["ahead"]:
            print(f"{i['path']}  [{i['branch']}] -> {i['remote']} {i['ref'].removeprefix('refs/heads/')}, "
                  f"{i['ahead']} to push:")
            print("  " + git(i["repo"], "log", "--oneline", "@{u}..HEAD").stdout.strip().replace("\n", "\n  "))
            print(f"  to push it: sweep.py push --go \"{i['path']}@{i['head']}\"")
    print("-- preview only, nothing pushed")


def push_one(info, commit):
    if info["note"]:
        return "cannot push: " + info["note"]
    if not commit or commit != info["head"]:
        return "NOT PUSHED: this is not the previewed commit. Run the preview again"
    if not info["ahead"]:
        return "UP-TO-DATE"
    r = git(info["repo"], "push", "--no-follow-tags", "--recurse-submodules=no", info["remote"],
            f"{commit}:{info['ref']}")
    return "PUSHED" if r.returncode == 0 else "FAILED " + r.stderr.strip().replace("\n", " | ")


def push(infos, go):
    by_path = {i["path"]: i for i in infos}
    wanted = [item.rpartition("@")[::2] for item in go]
    unknown = [path or commit for path, commit in wanted if path not in by_path]
    if unknown:
        sys.exit(f"not <repo>@<commit> from the preview: {', '.join(unknown)}")
    results = [(path, push_one(by_path[path], commit)) for path, commit in wanted]
    for path, result in results:
        print(f"{path}: {result}")
    return 0 if all(r in ("PUSHED", "UP-TO-DATE") for _, r in results) else 1


def main():
    workspace.utf8_output()
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["status", "push"], nargs="?", default="status")
    ap.add_argument("--go", nargs="+", metavar="REPO@COMMIT")
    ap.add_argument("--root")
    a = ap.parse_args()
    if a.go and a.mode != "push":
        ap.error("--go only applies to push")
    top = workspace.root(a.root)
    infos = [inspect(r, top) for r in workspace.repos(top)]
    if a.go:
        sys.exit(push(infos, a.go))
    preview(infos) if a.mode == "push" else status(infos)


if __name__ == "__main__":
    main()
