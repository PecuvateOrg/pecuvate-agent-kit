#!/usr/bin/env python3
"""The last `Next:` line of each recent Claude Code session in the workspace.

Other agents keep their history elsewhere, so for them this reports SKIPPED. A backup for /outstanding: it catches follow-ups a closeout mentioned but never wrote to a
tasks.md. Under each one are the commits made in that folder since, to help judge if it is done.

    collect.py [--days 7] [--json] [--root <folder>]
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

import workspace

TRANSCRIPTS = Path.home() / ".claude" / "projects"
# The item runs to a blank line, a code fence, or the summary's next label.
NEXT = re.compile(r"^Next:[ \t]*(\S.*(?:\n(?!Done:|Archive:|```)[^\n]*\S[^\n]*)*)", re.M)


def next_line(path):
    last = None
    with open(path, encoding="utf-8", errors="ignore") as fh:
        for raw in fh:
            if "Next:" not in raw:
                continue
            try:
                d = json.loads(raw)
            except ValueError:
                continue
            if d.get("type") != "assistant":
                continue
            content = d.get("message", {}).get("content") or []
            for c in content if isinstance(content, list) else []:
                m = NEXT.search(c.get("text", "")) if isinstance(c, dict) else None
                if m:
                    last = {"ts": d.get("timestamp", ""), "cwd": d.get("cwd", ""),
                            "next": m.group(1).strip(), "session": path.stem[:8]}
    return last


def inside(cwd, top):
    return bool(cwd) and (Path(cwd) == top or top in Path(cwd).parents)


def commits_since(cwd, ts):
    if not Path(cwd).is_dir():
        return []
    r = subprocess.run(["git", "-C", cwd, "log", f"--since={ts}", "--format=%cs %s", "-n", "15"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stdout.splitlines()


def main():
    workspace.utf8_output()
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--root")
    a = ap.parse_args()
    top = workspace.root(a.root)
    if not TRANSCRIPTS.is_dir():
        print("SKIPPED: no Claude Code session history here, and this check reads no other agent's",
              file=sys.stderr)
        print("[]" if a.json else "== 0 sessions checked")
        return
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=a.days)
    recent = [f for f in TRANSCRIPTS.glob("*/*.jsonl") if f.stat().st_mtime >= cutoff.timestamp()]
    found = [x for x in map(next_line, recent)
             if x and x["ts"] >= cutoff.strftime("%Y-%m-%dT%H:%M:%S") and inside(x["cwd"], top)]
    found.sort(key=lambda x: x["ts"], reverse=True)
    for x in found:
        x["commits_since"] = commits_since(x["cwd"], x["ts"])
    if a.json:
        print(json.dumps(found, indent=1))
        return
    print(f"== {len(found)} Claude Code sessions with a Next: line in the last {a.days} days")
    for x in found:
        print(f"\n[{x['ts'][:10]}] {x['cwd']}  (session {x['session']})\n  NEXT: {x['next']}")
        for c in x["commits_since"]:
            print(f"    since: {c}")


if __name__ == "__main__":
    main()
