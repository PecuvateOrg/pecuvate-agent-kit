#!/usr/bin/env python3
"""devlog-compress.py - /closeout Step 2: compress old DEVLOG entries without losing any.

    devlog-compress.py <DEVLOG.md> [--keep 4] [--budget 2500] [--dry-run]

What it does
  1. Backs the file (and DEVLOG-archive.md, if present) up to
     ~/.local/state/devlog-backups/ before anything else.
  2. Splits on EVERY `## ` heading outside code fences - not only dated ones. Odd headings
     (`## 2026-08-21 (later) — …`, `## 2026-05-26 to 2026-05-27 — …`, `## Session — 7 May`)
     are their own entries, so they can never be absorbed into the entry above.
  3. Keeps the `--keep` newest DATED entries in full, ranked by parsed date, never by position.
  4. Compresses older dated entries to heading + one line: the heading is kept VERBATIM, the
     body becomes its first bullet or paragraph (whole) plus a pointer to the full text -
     `(full entry: git show <hash>:<path>)` - added only when the file's HEAD copy in git
     really contains the entry verbatim. Undated entries are never touched.
     Already one-line entries are left as they are, so a second run changes nothing.
  5. Over `--budget` words: moves the oldest compressed dated entries to DEVLOG-archive.md
     beside it (appended; existing archive text is never rewritten).
  6. Verifies before writing, and writes NOTHING if any check fails:
     - every original heading line, verbatim and with multiplicity, is in the new DEVLOG or
       in what was appended to the archive (a placeholder rewrite fails this; a count check
       alone would not)
     - headings left in the DEVLOG keep their original relative order
     - kept entries are byte-identical; the preamble is unchanged; the old archive is a prefix
       of the new one

Exit 0 = written (or nothing to do), 1 = verification failed (nothing written), 2 = usage.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

DATE = re.compile(r"^## (\d{4}-\d{2}-\d{2})\b")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)")
BULLET = re.compile(r"^\s*[-*+] ")


def fenced(lines):
    """Yield (line, inside a code fence). A fence closes only on the same mark, at least as long,
    with nothing after it, so a forgotten close cannot pair up with the next block's opening."""
    mark = ""
    for line in lines:
        m = FENCE.match(line)
        yield line, bool(mark or m)
        if m and not mark:
            mark = m[1]
        elif m and m[1].startswith(mark) and not m[2].strip():
            mark = ""


def fence_left_open(text):
    return list(fenced(text.splitlines() + ["end"]))[-1][1]


def split_entries(text):
    """Return (preamble, [entry, ...]); each entry is its full text starting at its `## ` line."""
    preamble, entries, cur = [], [], None
    for line, in_fence in fenced(text.splitlines(keepends=True)):
        if not in_fence and line.startswith("## "):
            cur = [line]
            entries.append(cur)
        elif cur is None:
            preamble.append(line)
        else:
            cur.append(line)
    return "".join(preamble), ["".join(e) for e in entries]


def heading(entry):
    return entry.splitlines()[0]


def body_lines(entry):
    return [l for l in entry.splitlines()[1:] if l.strip()]


def git_head_copy(path):
    """(short hash, repo-relative path, HEAD text) of `path`, or None when not committed."""
    d = str(path.resolve().parent)
    try:
        rel = subprocess.run(["git", "-C", d, "ls-files", "--full-name", "--error-unmatch", path.name],
                             capture_output=True, text=True, check=True,
                             encoding="utf-8", errors="replace").stdout.strip()
        h = subprocess.run(["git", "-C", d, "rev-parse", "--short", "HEAD"],
                           capture_output=True, text=True, check=True,
                             encoding="utf-8", errors="replace").stdout.strip()
        text = subprocess.run(["git", "-C", d, "show", f"HEAD:{rel}"],
                              capture_output=True, text=True, check=True,
                             encoding="utf-8", errors="replace").stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return h, rel, text


def first_point(entry):
    """The first bullet, or failing that the first paragraph, with its wrapped lines joined."""
    lines = entry.splitlines()[1:]
    text = [i for i, l in enumerate(lines) if l.strip() and not re.match(r"\s*(#|---+\s*$|\*\*\*+\s*$)", l)]
    start = next((i for i, l in enumerate(lines) if BULLET.match(l)), text[0] if text else 0)
    point = [lines[start].strip()]
    for l in lines[start + 1:]:
        if not l.strip() or BULLET.match(l) or FENCE.match(l) or l.startswith("#"):
            break
        point.append(l.strip())
    joined = " ".join(point)
    return joined if BULLET.match(joined) else "- " + joined


def compress(entry, ref=None):
    lines = body_lines(entry)
    if len(lines) <= 1:
        return entry  # already one line (or empty): idempotent
    # A heading inside a code block may be a real entry behind a badly closed fence: keep it all.
    if any(l.startswith("## ") for l in lines):
        return entry
    first = first_point(entry)
    # Point at a commit only if that commit really holds this entry verbatim.
    if ref and entry.rstrip() in ref[2]:
        first += f" (full entry: `git show {ref[0]}:{ref[1]}`)"
    return f"{heading(entry)}\n\n{first}\n\n"


def words(s):
    return len(s.split())


def plan(text, keep, budget, ref=None):
    preamble, entries = split_entries(text)
    dated = [(DATE.match(heading(e)).group(1), i) for i, e in enumerate(entries) if DATE.match(heading(e))]
    # newest first; ties keep file order
    ranked = sorted(dated, key=lambda d: (d[0], -d[1]), reverse=True)
    keep_idx = {i for _, i in ranked[:keep]}
    old_idx = [i for _, i in ranked[keep:]]

    new = list(entries)
    compressed = 0
    for i in old_idx:
        c = compress(entries[i], ref)
        if c != entries[i]:
            compressed += 1
        new[i] = c

    archived = []
    oldest_first = sorted(old_idx, key=lambda i: (dated_date(entries[i]), i))
    while words(preamble + "".join(e for e in new if e is not None)) > budget and oldest_first:
        i = oldest_first.pop(0)
        archived.append(new[i])
        new[i] = None
    remaining = [e for e in new if e is not None]
    return preamble, entries, keep_idx, remaining, archived, compressed


def dated_date(entry):
    return DATE.match(heading(entry)).group(1)


def verify(orig_text, new_text, old_archive, new_archive, keep_entries):
    o_pre, o_entries = split_entries(orig_text)
    n_pre, n_entries = split_entries(new_text)
    problems = []
    if n_pre != o_pre:
        problems.append("preamble changed")
    if not new_archive.startswith(old_archive):
        problems.append("existing archive text was rewritten")
    _, appended = split_entries(new_archive[len(old_archive):])
    before = Counter(heading(e) for e in o_entries)
    after = Counter(heading(e) for e in n_entries) + Counter(heading(e) for e in appended)
    lost, added = before - after, after - before
    if lost:
        problems.append("heading(s) lost or altered: " + "; ".join(sorted(lost)))
    if added:
        problems.append("heading(s) not in the original: " + "; ".join(sorted(added)))
    o_order = [heading(e) for e in o_entries]
    it = iter(o_order)
    if not all(h in it for h in (heading(e) for e in n_entries)):
        problems.append("heading order changed")
    for e in keep_entries:
        if e not in n_entries:
            problems.append(f"kept entry altered: {heading(e)}")
    return problems


def backup(paths):
    root = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state")) / "devlog-backups"
    stamp = time.strftime("%Y%m%dT%H%M%S")
    out = []
    for p in paths:
        if p.exists():
            dest = root / (re.sub(r"[\\/:]+", "__", str(p.resolve())).strip("_") + f".{stamp}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dest)
            out.append(dest)
    return out


def write_atomic(path, text):
    tmp = path.with_name(path.name + ".tmp-compress")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("devlog", type=Path)
    ap.add_argument("--keep", type=int, default=4)
    ap.add_argument("--budget", type=int, default=2500)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if not a.devlog.is_file():
        print(f"not a file: {a.devlog}", file=sys.stderr)
        return 2
    archive = a.devlog.with_name("DEVLOG-archive.md")
    orig = a.devlog.read_text(encoding="utf-8")
    if fence_left_open(orig):
        print(f"ABORTED, nothing written - {a.devlog}: a code block is never closed, so later entries "
              "cannot be told apart from code. Close it and run again.")
        return 1
    old_arch = archive.read_text(encoding="utf-8") if archive.exists() else ""

    preamble, entries, keep_idx, remaining, archived, compressed = plan(orig, a.keep, a.budget, git_head_copy(a.devlog))
    new_text = preamble + "".join(remaining)
    new_arch = old_arch
    if archived:
        if not new_arch:
            title = a.devlog.resolve().parent.name
            new_arch = f"# DEVLOG archive — {title}\n\n"
        if not new_arch.endswith("\n\n"):
            new_arch += "\n" if new_arch.endswith("\n") else "\n\n"
        # appended oldest first, so the archive reads chronologically
        new_arch += "".join(e.rstrip("\n") + "\n\n" for e in archived)

    problems = verify(orig, new_text, old_arch, new_arch, [entries[i] for i in keep_idx])
    summary = (f"{a.devlog}: {len(entries)} entries, {compressed} compressed, {len(archived)} archived, "
               f"{words(orig)} -> {words(new_text)} words")
    if problems:
        print(f"ABORTED, nothing written - {summary}")
        for p in problems:
            print(f"  - {p}")
        return 1
    if new_text == orig and new_arch == old_arch:
        print(f"no change - {summary}")
        return 0
    if a.dry_run:
        print(f"dry run, verified - {summary}")
        return 0
    saved = backup([a.devlog, archive])
    if archived:
        write_atomic(archive, new_arch)
    write_atomic(a.devlog, new_text)
    print(f"written, verified - {summary}; backup: {saved[0].parent}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
