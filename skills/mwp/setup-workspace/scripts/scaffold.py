#!/usr/bin/env python3
"""Put the ready-written MWP files into a folder.

    scaffold.py workspace <folder>   # the folder that holds your projects
    scaffold.py project <folder>     # one project
    scaffold.py hub <folder>         # a folder grouping several projects inside the workspace
    --dry-run                        # show what would be created, change nothing
    --private-docs <folder>          # public repo: put its DEVLOG, memory and tasks there instead

Creates only what is missing; never changes a file that exists.
"""
import argparse
import datetime
import os
import subprocess
import sys
from pathlib import Path

STARTER = Path(__file__).resolve().parents[1] / "starter"
WORKSPACE = Path(__file__).absolute().parents[2] / "outstanding" / "scripts" / "workspace.py"
NOT_IN_HUB = {"README.md", "agent-roles.md", "skills.md"}
PRIVATE = {"DEVLOG.md", "memory.md", "tasks.md"}


def rules_line(folder):
    if WORKSPACE.is_file():
        r = subprocess.run([sys.executable, str(WORKSPACE), "path"], capture_output=True, text=True, encoding="utf-8")
        top = Path(r.stdout.strip())
        if r.returncode == 0 and top in folder.parents:
            up = Path(os.path.relpath(top, folder)).as_posix()
            return (f"Also follow `{up}/NON-NEGOTIABLES.md`, the rules for every project in this workspace, "
                    "when it exists.")
    return "These are the only rules for this project."


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=["workspace", "project", "hub"])
    ap.add_argument("folder")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--private-docs")
    a = ap.parse_args()
    folder = Path(a.folder).expanduser().resolve()
    if not folder.is_dir():
        sys.exit(f"no such folder: {folder}")
    private = Path(a.private_docs).expanduser().resolve() if a.private_docs else folder
    values = {"{{NAME}}": folder.name, "{{DATE}}": datetime.date.today().isoformat(),
              "{{WORKSPACE_RULES}}": rules_line(folder)}
    # Compare names in lower case: some disks treat agents.md and AGENTS.md as one file.
    present = {d: {p.name.lower() for p in d.iterdir()} if d.is_dir() else set() for d in (folder, private)}
    for template in sorted((STARTER / ("workspace" if a.kind == "workspace" else "project")).iterdir()):
        name = template.name.removesuffix(".template")
        if a.kind == "hub" and name in NOT_IN_HUB:
            continue
        dest = (private if name in PRIVATE else folder) / name
        if name.lower() in present[dest.parent]:
            print(f"kept          {dest}")
            continue
        if not a.dry_run:
            text = template.read_text(encoding="utf-8")
            for key, value in values.items():
                text = text.replace(key, value)
            dest.parent.mkdir(parents=True, exist_ok=True)
            with open(dest, "x", encoding="utf-8") as fh:
                fh.write(text)
        print(f"{'would create ' if a.dry_run else 'created      '} {dest}")
    if "claude.md" in present[folder]:
        print("NOTE: CLAUDE.md is here. Claude Code reads it instead of AGENTS.md; merge it into AGENTS.md with the owner.")


if __name__ == "__main__":
    main()
