#!/usr/bin/env python3
"""Which folder holds your projects. Shared by the session skills.

    workspace.py set <folder>    # save it (once, at install)
    workspace.py show            # print it, and where the setting came from
    workspace.py path            # print only the folder

Order: --root on the calling script, then $MWP_WORKSPACE_ROOT, then the saved file
`mwp-workspace-root` in the agent folder the skills are installed in (~/.claude or ~/.agents).
With none of these the scripts stop with an error: a guess would report "nothing outstanding"
about the wrong folder.
"""
import os
import sys
from pathlib import Path

CONFIG = Path(__file__).absolute().parents[3] / "mwp-workspace-root"
SKIP_DIRS = {"node_modules", ".git", ".next", ".venv", "venv", "dist", "build", "vendor", "archive"}


def utf8_output():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def find(override=None):
    """(folder, source of the setting). Exits with a message when unset or missing."""
    saved = CONFIG.read_text(encoding="utf-8").strip() if CONFIG.is_file() else ""
    for value, source in ((override, "--root"),
                          (os.environ.get("MWP_WORKSPACE_ROOT"), "$MWP_WORKSPACE_ROOT"),
                          (saved, str(CONFIG))):
        if value:
            path = Path(value).expanduser().resolve()
            if not path.is_dir():
                sys.exit(f"workspace folder does not exist: {path} (from {source})")
            return path, source
    sys.exit(f"workspace folder not set. Run: {Path(sys.executable).name} \"{Path(__file__).resolve()}\" set <folder>")


def root(override=None):
    return find(override)[0]


def walk(top):
    """os.walk without dependency, build and archive folders, unless one is itself a project.
    A folder that cannot be read is reported on stderr, so a gap never looks like "nothing there"."""
    def unreadable(error):
        print(f"SKIPPED {error.filename}: {error.strerror}", file=sys.stderr)

    def wanted(folder, name):
        if name in (".git", "node_modules"):
            return False
        return name not in SKIP_DIRS or any((Path(folder) / name / f).exists() for f in (".git", "tasks.md"))

    for folder, dirs, names in os.walk(top, onerror=unreadable):
        has_git = ".git" in dirs or ".git" in names  # a file in worktrees and submodules
        dirs[:] = sorted(d for d in dirs if wanted(folder, d))
        yield Path(folder), names, has_git


def repos(top):
    return [folder for folder, _, has_git in walk(top) if has_git]


def main():
    utf8_output()
    if len(sys.argv) == 3 and sys.argv[1] == "set":
        path = Path(sys.argv[2]).expanduser().resolve()
        if not path.is_dir():
            sys.exit(f"no such folder: {path}")
        CONFIG.parent.mkdir(parents=True, exist_ok=True)
        CONFIG.write_text(str(path) + "\n", encoding="utf-8")
        print(f"workspace folder saved: {path}")
    elif sys.argv[1:] == ["show"]:
        path, source = find()
        print(f"{path}  (from {source})")
    elif sys.argv[1:] == ["path"]:
        print(root())
    else:
        sys.exit("usage: workspace.py set <folder> | show | path")


if __name__ == "__main__":
    main()
