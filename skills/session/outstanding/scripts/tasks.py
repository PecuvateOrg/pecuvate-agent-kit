#!/usr/bin/env python3
"""Workspace task list: one tasks.md per project (plain files, no database).

Line format inside a project's tasks.md (under "## Open"):
    - [ ] owner · due 2026-12-05 · Move the 12 Dec party to 5 Dec · https://link (added 2026-11-18)
Fields: who (owner|agent) · optional "due YYYY-MM-DD" · text · optional https link · (added date).
A finished task is DELETED from the file (the story goes to DEVLOG; git has the line if it was committed).

    tasks.py list [--who owner|agent] [--project SUBSTR] [--due-within DAYS] [--json]
    tasks.py add  <project-dir> --who owner|agent --text T [--due YYYY-MM-DD] [--link URL]
    tasks.py done <project-dir> <text-substring>
    tasks.py lint            # report lines that don't match the format

The workspace folder comes from workspace.py; `tasks.py --root <folder> <command>` overrides it.
"""
import argparse, datetime as dt, json, os, re, sys

import workspace

ROOT = None  # set in main()
LINE = re.compile(r"^- \[ \] (owner|agent) · (?:due (\d{4}-\d{2}-\d{2}) · )?(.+?)(?: · (https://\S+))? \(added (\d{4}-\d{2}-\d{2})\)\s*$")


CHECKBOX = re.compile(r"^\s*[-*+] \[ \]")


def valid_date(value):
    try:
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value)) and bool(dt.date.fromisoformat(value))
    except ValueError:
        return False


def files():
    return sorted(str(folder / "tasks.md") for folder, names, _ in workspace.walk(ROOT) if "tasks.md" in names)


def parse(path):
    out, bad, in_open = [], [], False
    for n, l in enumerate(open(path, encoding="utf-8"), 1):
        if l.startswith("## "):
            in_open = l.strip().lower() == "## open"
            continue
        if (in_open and l.startswith("- ")) or CHECKBOX.match(l):
            m = LINE.match(l.rstrip("\n")) if in_open else None
            if not m or (m[2] and not valid_date(m[2])):
                bad.append((n, l.rstrip()))
                continue
            who, due, text, link, added = m.groups()
            out.append({"project": os.path.relpath(os.path.dirname(path), ROOT) or ".", "who": who, "due": due,
                        "text": text, "link": link, "added": added, "file": path, "line": n})
    return out, bad


def tfile(project_dir):
    given = os.path.expanduser(project_dir)  # a path, or the project name as `list` prints it
    d = next((os.path.realpath(p) for p in (given, os.path.join(ROOT, given)) if os.path.isdir(p)), None)
    if d is None:
        sys.exit(f"no such project dir: {project_dir} (looked here and in {ROOT})")
    if os.path.relpath(d, ROOT).split(os.sep)[0] == "..":
        sys.exit(f"{d} is outside the workspace {ROOT}: the task would never be listed")
    if not any(folder.name.lower() == os.path.basename(d).lower() and os.path.samefile(folder, d)
               for folder, _, _ in workspace.walk(ROOT)):
        sys.exit(f"{d} is in a folder the task list skips: the task would never be listed")
    return os.path.join(d, "tasks.md")


def add(a):
    if a.due and not valid_date(a.due):
        sys.exit("due must be a real date, YYYY-MM-DD")
    if a.link and not a.link.startswith("https://"):
        sys.exit("link must be https")
    text = " ".join(a.text.split()).replace(" · ", " - ")
    p = tfile(a.project_dir)
    if not os.path.exists(p):
        name = os.path.relpath(os.path.dirname(p), ROOT)
        open(p, "w", encoding="utf-8").write(
            f"# Tasks — {name}\n\nOpen work for this project. Format and tool: `~/.claude/skills/outstanding/scripts/tasks.py`.\n"
            "Finished tasks are deleted; the story goes to DEVLOG.\n\n## Open\n\n")
    existing, _ = parse(p)
    if any(t["text"].lower() == text.lower() for t in existing):
        print(f"already open: {text}")
        return
    line = f"- [ ] {a.who} · " + (f"due {a.due} · " if a.due else "") + text + (f" · {a.link}" if a.link else "") \
        + f" (added {dt.date.today().isoformat()})\n"
    lines = open(p, encoding="utf-8").read().splitlines(keepends=True)
    i = next((k for k, l in enumerate(lines) if l.strip().lower() == "## open"), None)
    if i is None:
        lines += ["\n## Open\n\n", line]
    else:
        j = i + 1
        while j < len(lines) and not lines[j].startswith("## "):
            j += 1
        while j > i + 1 and not lines[j - 1].strip():
            j -= 1
        lines.insert(j, line)
    open(p, "w", encoding="utf-8").writelines(lines)
    print(f"added to {os.path.relpath(p, ROOT)}: {line.strip()}")


def done(a):
    p = tfile(a.project_dir)
    tasks, _ = parse(p)
    hit = [t for t in tasks if a.substring.lower() in t["text"].lower()]
    if len(hit) != 1:
        sys.exit(f"{len(hit)} open tasks match '{a.substring}' in {p}; be more specific")
    lines = open(p, encoding="utf-8").readlines()
    del lines[hit[0]["line"] - 1]
    open(p, "w", encoding="utf-8").writelines(lines)
    print(f"done: {hit[0]['text']}")


def listing(a):
    today = dt.date.today()
    rows, bad = [], 0
    for f in files():
        good, malformed = parse(f)
        rows += good
        bad += len(malformed)
    if bad:
        print(f"{bad} task lines could not be read and are NOT listed: run tasks.py lint", file=sys.stderr)
    if a.who:
        rows = [r for r in rows if r["who"] == a.who]
    if a.project:
        rows = [r for r in rows if a.project.lower() in r["project"].lower()]
    if a.due_within is not None:
        lim = today + dt.timedelta(days=a.due_within)
        rows = [r for r in rows if r["due"] and dt.date.fromisoformat(r["due"]) <= lim]
    rows.sort(key=lambda r: (r["due"] or "9999", r["project"], r["added"]))
    if a.json:
        print(json.dumps(rows, indent=1))
        return
    for r in rows:
        flag = ""
        if r["due"]:
            d = (dt.date.fromisoformat(r["due"]) - today).days
            flag = "OVERDUE " if d < 0 else ("TODAY " if d == 0 else "")
        print(f"{flag}{r['who']:5} {r['due'] or '-':10} {r['project']}: {r['text']}" + (f"  <{r['link']}>" if r["link"] else ""))
    print(f"-- {len(rows)} open")


def lint(_):
    n = 0
    for f in files():
        for ln, l in parse(f)[1]:
            n += 1
            print(f"{os.path.relpath(f, ROOT)}:{ln}: {l}")
    print(f"-- {n} malformed")
    sys.exit(1 if n else 0)


def main():
    global ROOT
    workspace.utf8_output()
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", help="workspace folder (default: the saved one)")
    sp = ap.add_subparsers(dest="cmd", required=True)
    l = sp.add_parser("list"); l.add_argument("--who", choices=["owner", "agent"]); l.add_argument("--project")
    l.add_argument("--due-within", type=int); l.add_argument("--json", action="store_true"); l.set_defaults(f=listing)
    d = sp.add_parser("add"); d.add_argument("project_dir"); d.add_argument("--who", required=True, choices=["owner", "agent"])
    d.add_argument("--text", required=True); d.add_argument("--due"); d.add_argument("--link"); d.set_defaults(f=add)
    x = sp.add_parser("done"); x.add_argument("project_dir"); x.add_argument("substring"); x.set_defaults(f=done)
    sp.add_parser("lint").set_defaults(f=lint)
    a = ap.parse_args()
    ROOT = str(workspace.root(a.root))
    a.f(a)


if __name__ == "__main__":
    main()
