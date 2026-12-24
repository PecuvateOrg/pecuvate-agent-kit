#!/usr/bin/env python3
"""Prove that sorting a folder's files lost nothing.

    moved.py save <folder>    # copy its MWP files to ~/.local/state/mwp-backups/, print the copy's path
    moved.py check <copy> <folder> [<folder>…]
                              # list every line of the copy that is now in none of the folders' files

Pass the main folder too when rules moved up to it. A listed line was reworded or dropped: put it
back, or show it to the user as a change. Unfilled `[Placeholder]` lines are ignored.
"""
import re
import shutil
import sys
import time
from pathlib import Path


PLACEHOLDER = re.compile(r"\[[A-Z][^\]]*\](?!\()|\[platform;")


def documents(folder):
    """Root .md files, plus the CONTEXT.md of folders directly inside."""
    return sorted(folder.glob("*.md")) + sorted(folder.glob("*/CONTEXT.md"))


def meaning(line):
    """A line without its bullet, numbering, heading or table marks, so a moved line still matches."""
    line = re.sub(r"^\s*(?:[-*+]|\d+[.)]|#+|>)\s+(?:\[[ x]\]\s+)?", "", line.strip())
    return re.sub(r"[\W_]+", " ", line).strip().lower()


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    args = sys.argv[1:]
    folders = [Path(p).expanduser().resolve() for p in args[1:]]
    if (args[:1], len(folders)) != (["save"], 1) and not (args[:1] == ["check"] and len(folders) >= 2):
        sys.exit("usage: moved.py save <folder> | check <copy> <folder> [<folder>…]")
    for folder in folders:
        if not folder.is_dir():
            sys.exit(f"no such folder: {folder}")
    if args[0] == "save":
        name = re.sub(r"[\\/:]+", "__", str(folders[0])).strip("_")
        copy = Path.home() / ".local" / "state" / "mwp-backups" / f"{name}.{time.strftime('%Y%m%dT%H%M%S')}"
        for doc in documents(folders[0]):
            dest = copy / doc.relative_to(folders[0])
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(doc, dest)
        if not copy.is_dir():
            sys.exit(f"nothing to save: no MWP files in {folders[0]}")
        print(copy)
        return
    copy, *now = folders
    after = " | ".join(meaning(line) for folder in now for doc in documents(folder)
                       for line in doc.read_text(encoding="utf-8", errors="replace").splitlines())
    missing = [f"{doc.relative_to(copy)}:{n}: {line.strip()}" for doc in documents(copy)
               for n, line in enumerate(doc.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
               if not line.lstrip().startswith("#") and not PLACEHOLDER.search(line) and meaning(line)
               and meaning(line) not in after]
    print("\n".join(missing + [f"-- {len(missing)} lines not found"]))
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
