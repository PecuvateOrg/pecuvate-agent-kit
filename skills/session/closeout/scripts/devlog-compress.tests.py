#!/usr/bin/env python3
"""Tests for devlog-compress.py: odd headings, out-of-order dates, archiving, commit pointers, and a
verifier that is fed corrupted output on purpose and must refuse it."""

import importlib.util
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "devlog-compress.py")
spec = importlib.util.spec_from_file_location("dc", TOOL)
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)

FIXTURE = """# Project — DEVLOG

Intro line that must survive.

## 2026-10-10 — Newest

- a
- b

## 2026-07-17 — Out of order, older than the next two

- old 1
- old 2

## 2026-10-09 (later) — Suffix heading

- s1
- s2

## 2026-10-08 to 2026-10-09 — Date range heading

- r1
- r2

## 2026-10-01 — Duplicate heading

- d1
- d2

## 2026-10-01 — Duplicate heading

- e1
- e2

## Session — 7 May 2026 — Undated old-format entry

- u1
- u2

## 2026-06-01 — Has a code block

- first bullet

```markdown
## 2026-01-01 — not a heading, inside a fence
```

- after fence

## 2026-05-01 — Already one line

- only line
"""

failures = 0


def check(name, cond, detail=""):
    global failures
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if not cond and detail else ""))
    failures += 0 if cond else 1


def run(path, *args, env=None):
    p = subprocess.run([sys.executable, TOOL, str(path), *args], capture_output=True, text=True, env=env)
    return p.returncode, p.stdout + p.stderr


def headings(text):
    return [dc.heading(e) for e in dc.split_entries(text)[1]]


with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, XDG_STATE_HOME=os.path.join(tmp, "state"))
    d = Path(tmp) / "proj"
    d.mkdir()
    f = d / "DEVLOG.md"
    f.write_text(FIXTURE)
    orig_heads = headings(FIXTURE)

    check("fixture parses: 9 entries, fenced ## is not a boundary", len(orig_heads) == 9, orig_heads)

    rc, out = run(f, "--dry-run", env=env)
    check("dry run exits 0 and writes nothing", rc == 0 and f.read_text() == FIXTURE, out)

    rc, out = run(f, env=env)
    new = f.read_text()
    check("run exits 0", rc == 0, out)
    check("every heading kept verbatim, same order", headings(new) == orig_heads)
    check("preamble kept", new.startswith("# Project — DEVLOG\n\nIntro line that must survive.\n"))
    for kept in ("- b", "- s2", "- r2"):  # 4 newest by DATE: 10-10, 10-09(later), 10-08 range, one 10-01
        check(f"newest-by-date kept in full ({kept})", kept in new)
    check("out-of-order old entry compressed despite its position", "- old 2" not in new and "- old 1" in new)
    check("undated entry untouched", "- u2" in new)
    check("one duplicate kept, the other compressed", new.count("## 2026-10-01 — Duplicate heading") == 2
          and ("- d2" in new) != ("- e2" in new), new)
    check("entry with a heading inside a code block is kept whole", "- first bullet" in new and "- after fence" in new)
    check("backup written", any((Path(tmp) / "state" / "devlog-backups").iterdir()))

    rc, out = run(f, env=env)
    check("second run is a no-op (idempotent)", rc == 0 and "no change" in out and f.read_text() == new, out)

    # Budget: force archiving; old archive content must be preserved as a prefix.
    a = d / "DEVLOG-archive.md"
    a.write_text("# DEVLOG archive — proj\n\n## 2025-01-01 — Ancient\n\n- kept\n")
    old_arch = a.read_text()
    rc, out = run(f, "--budget", "40", env=env)
    after, arch = f.read_text(), a.read_text()
    check("archive run exits 0", rc == 0, out)
    check("archive keeps its old text as prefix", arch.startswith(old_arch))
    check("no heading lost across DEVLOG + archive",
          sorted(headings(after) + headings(arch[len(old_arch):])) == sorted(orig_heads))
    check("kept 4 never archived", all(h in headings(after) for h in orig_heads[:1]))
    check("undated entry never archived", "## Session — 7 May 2026 — Undated old-format entry" in headings(after))
    check("oldest archived first", headings(arch[len(old_arch):])[0].startswith("## 2026-05-01"))

    # The verifier must refuse corrupted output - the defects it exists to catch.
    keep = [e for e in dc.split_entries(FIXTURE)[1] if "Newest" in e]
    placeholder = FIXTURE.replace("## 2026-10-09 (later) — Suffix heading", "## 2026-10-09 — entry")
    check("verifier: placeholder rewrite (same COUNT) is refused",
          any("lost or altered" in p for p in dc.verify(FIXTURE, placeholder, "", "", keep)))
    absorbed = FIXTURE.replace("## Session — 7 May 2026 — Undated old-format entry\n\n- u1\n- u2\n\n", "")
    check("verifier: absorbed/dropped entry is refused",
          any("lost" in p for p in dc.verify(FIXTURE, absorbed, "", "", keep)))
    swapped = FIXTURE.replace("## 2026-10-10 — Newest\n\n- a\n- b\n\n", "") + "## 2026-10-10 — Newest\n\n- a\n- b\n"
    check("verifier: reordered headings are refused",
          any("order" in p for p in dc.verify(FIXTURE, swapped, "", "", [])))
    check("verifier: altered kept entry is refused",
          any("kept entry" in p for p in dc.verify(FIXTURE, FIXTURE.replace("- b\n", "- B\n", 1), "", "", keep)))
    check("verifier: rewritten archive is refused",
          any("archive" in p for p in dc.verify(FIXTURE, FIXTURE, "old\n", "new\n", [])))

    rc, _ = run(Path(tmp) / "missing.md", env=env)
    check("missing file -> exit 2", rc == 2)

# Commit pointer: added only when HEAD really holds the entry, and the command it prints works.
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, XDG_STATE_HOME=os.path.join(tmp, "state"),
               GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
    repo = Path(tmp) / "repo"
    (repo / "sub").mkdir(parents=True)
    f = repo / "sub" / "DEVLOG.md"
    edited = FIXTURE.replace("- old 2\n", "- old 2\n- added after the commit\n")
    f.write_text(edited)
    g = lambda *a: subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, env=env)
    g("init", "-q")
    f.write_text(FIXTURE)  # commit the ORIGINAL, then edit one old entry in the working tree
    g("add", "."); g("commit", "-qm", "devlog")
    f.write_text(edited)
    rc, out = run(f, env=env)
    new = f.read_text()
    ptr = [l for l in new.splitlines() if "(full entry: `git show " in l]
    check("git: committed entries get a pointer (1 of the 2 compressed)", len(ptr) == 1 and rc == 0, out)
    check("git: entry edited since HEAD gets NO pointer",
          not any("old 1" in l for l in ptr) and "- old 1" in new)
    cmd = ptr[0].split("`")[1].split()  # e.g. git show abc1234:sub/DEVLOG.md
    shown = subprocess.run(["git", "-C", str(repo), *cmd[1:]], capture_output=True, text=True).stdout
    check("git: the printed command returns the full entry", "- r2" in shown or "- s2" in shown or "- d2" in shown
          or "- after fence" in shown, cmd)
    rc, out = run(f, env=env)
    check("git: second run is still a no-op", "no change" in out, out)

# Text that used to be lost or cut.
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, XDG_STATE_HOME=os.path.join(tmp, "state"))
    f = Path(tmp) / "DEVLOG.md"
    recent = "".join(f"## 2026-11-0{n} — Recent\n\n- a\n- b\n\n" for n in range(5, 1, -1))
    broken = recent + "## 2026-03-03 — Unclosed\n\n- x\n\n```bash\nls\n\n## 2026-02-02 — Later\n\n- y\n- z\n"
    f.write_text(broken)
    rc, out = run(f, env=env)
    check("unclosed code block aborts and writes nothing", rc == 1 and "ABORTED" in out and f.read_text() == broken, out)
    paired = broken + "\n```\n"
    f.write_text(paired)
    run(f, env=env)
    check("entry swallowed by a badly closed block survives", "## 2026-02-02 — Later\n\n- y\n- z" in f.read_text())
    f.write_text(recent + "## 2026-03-03 — Wrapped\n\n- one long\n  bullet\n- two\n\n"
                 "## 2026-02-02 — Prose\n\nPlain words\nhere.\n\n---\n")
    run(f, env=env)
    new = f.read_text()
    check("wrapped bullet kept whole", "- one long bullet\n" in new and "- two" not in new, new)
    check("prose entry keeps its words", "- Plain words here.\n" in new, new)
    f.write_text(recent + "## 2026-02-02 — B\n\n- b\n\n## 2026-01-01 — A\n\n- no final newline")
    rc, out = run(f, "--budget", "1", env=env)
    check("archives a file with no final newline", rc == 0 and "2 archived" in out, out)

with tempfile.TemporaryDirectory() as tmp:
    f = Path(tmp) / "DEVLOG.md"
    f.write_text(FIXTURE)
    run(f, env=dict(os.environ, XDG_STATE_HOME=os.path.join(tmp, "state")))
    check("no git: no pointer added", "full entry:" not in f.read_text())

print(f"\n{'ALL PASS' if not failures else f'{failures} FAILED'}")
sys.exit(1 if failures else 0)
