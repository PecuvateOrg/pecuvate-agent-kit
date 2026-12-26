#!/usr/bin/env python3
"""Install the kit for an AI coding agent.

    python3 install.py --to ~/.claude --workspace "<folder holding your projects>"   # Claude Code, Cursor
    python3 install.py --to ~/.agents --workspace "<folder holding your projects>"   # Codex, Gemini CLI, Copilot

Skills go in <to>/skills and the spec in <to>/mwp-spec. The kit is written with ~/.claude paths; the
installed copy is rewritten to the folder you chose. Anything already there is skipped and reported.

    --replace          update: move existing copies to <to>/mwp-kit-backup/<time>/ first. Your
                       known-exceptions.md is carried over.
    --only developer   just the skills for building software (mwp, session, workflow, and the spec)
    --only content     just the skills for publishing content; no --workspace needed
    --skip content     leave out a family (content, session, workflow)
"""
import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

KIT = Path(__file__).resolve().parent
SETS = {"developer": ("mwp", "session", "workflow"), "content": ("content",)}
TEXT = {".md", ".py", ".mjs", ".template"}
EXCEPTIONS = Path("conformance") / "known-exceptions.md"


def copy(source, dest, shown):
    shutil.copytree(source, dest, ignore=shutil.ignore_patterns("__pycache__"))
    for f in dest.rglob("*"):
        if f.is_file() and f.suffix in TEXT:
            old = f.read_bytes()
            new = old.replace(b"~/.claude/", shown.encode() + b"/")
            if new != old:
                f.write_bytes(new)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--to", required=True)
    ap.add_argument("--workspace")
    ap.add_argument("--replace", action="store_true")
    ap.add_argument("--skip", action="append", default=[], choices=["content", "session", "workflow"])
    ap.add_argument("--only", choices=sorted(SETS))
    a = ap.parse_args()
    families = [f for f in SETS.get(a.only, ("mwp", "session", "workflow", "content")) if f not in a.skip]
    if not families:
        sys.exit("nothing left to install")
    if a.workspace and "session" not in families and not (Path(a.to).expanduser() / "skills" / "outstanding").is_dir():
        sys.exit("--workspace needs the session skills")
    if a.workspace and not Path(a.workspace).expanduser().is_dir():
        sys.exit(f"no such folder: {a.workspace}")
    to = Path(a.to).expanduser().absolute()
    home = Path.home()
    shown = f"~/{to.relative_to(home).as_posix()}" if home in to.parents else to.as_posix()
    if " " in shown:
        sys.exit(f"choose a folder without spaces: {shown}")

    items = [(s, to / "skills" / s.name) for family in families
             for s in sorted((KIT / "skills" / family).iterdir()) if s.is_dir()]
    if "mwp" in families:
        items.append((KIT / "mwp-spec", to / "mwp-spec"))
    backup = to / "mwp-kit-backup" / time.strftime("%Y%m%dT%H%M%S")
    skipped = []
    for source, dest in items:
        saved = None
        if dest.exists() or dest.is_symlink():
            if not a.replace:
                skipped.append(dest.name)
                continue
            saved = backup / dest.name
            saved.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(dest), str(saved))
        copy(source, dest, shown)
        if saved and (saved / EXCEPTIONS).is_file():
            shutil.copy2(saved / EXCEPTIONS, dest / EXCEPTIONS)
        print(f"installed {dest}")
    if backup.exists():
        print(f"previous copies are in {backup}")
    if skipped:
        print(f"SKIPPED, already there: {', '.join(skipped)}. Use --replace to update them.")
    if a.workspace:
        setter = to / "skills" / "outstanding" / "scripts" / "workspace.py"
        if not setter.is_file():
            sys.exit("--workspace needs the session skills")
        sys.exit(subprocess.run([sys.executable, str(setter), "set", a.workspace]).returncode)


if __name__ == "__main__":
    main()
