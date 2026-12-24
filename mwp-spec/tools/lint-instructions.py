#!/usr/bin/env python3
"""lint-instructions.py -- check an agent-loaded file against MWP spec/instruction-style.md.

Run: python3 -I tools/lint-instructions.py <file> [<file> ...]
Exit 1 if any FAIL. WARNs are advisory. Table rows and code blocks are checked for history only.
Tool-generated blocks between <!-- BEGIN:x --> and <!-- END:x --> (e.g. next dev) are skipped.
"""
import re
import sys

HEDGES = r"\b(consider|you may want to|where possible|try to|ideally|as needed|if appropriate|relevant|appropriate)\b"
SOFT_POINTERS = r"(^|[\s(—-])(see|refer to|for more)\b"
FILLER = r"\b(note that|please|it is important to)\b"
HISTORY = r"\b(20\d\d-\d\d-\d\d|was \w+|retired|replaced|moved (out of|from|to)|deleted|formerly|previously|no longer)\b"
SHOUT = r"(⚠️|🔴|\bCRITICAL\b|\bIMPORTANT\b|\b[A-Z]{5,}\b(?<!AGENTS)(?<!CONTEXT))"
TRIGGER = r"^\W*(\*\*)?(before|when|if|after|on|never|always|only|for|to)\b"
VERB = r"\b(read|run|use|go to|open|ask|stop|refuse|write|commit|check|route|report|follow|load|put|keep|move|send|add|call|never|do not|don't)\b"
OK_CAPS = {"AGENTS", "CONTEXT", "MEMORY", "README", "DEVLOG", "NON", "NEGOTIABLES", "SKILL", "GUIDE", "MWP", "ICM", "CNS", "PALS",
           "CLAUDE", "JSONL", "POSIX"}
# SQL keywords in prose (e.g. "an UPDATE ... WHERE" step) name syntax, not emphasis.
SQL_CAPS = {"SELECT", "INSERT", "UPDATE", "DELETE", "WHERE", "VALUES", "GROUP", "ORDER", "LIMIT", "HAVING",
            "DISTINCT", "INTERVAL", "REVOKE", "GRANT", "UNION", "INNER", "OUTER", "RETURNING"}


def check(path):
    fails, warns = [], []
    text = open(path, encoding="utf-8").read()
    in_code = False
    in_gen = False
    shouts = 0
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if re.match(r"<!-- (BEGIN|END):", line):
            in_gen = line.startswith("<!-- BEGIN:")
            continue
        if in_gen:
            continue
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not line or line.startswith("#") or set(line) <= set("|-: "):
            continue
        bare = re.sub(r"`[^`]*`", "", line)  # ignore code spans
        low = bare.lower()
        if re.search(HISTORY, low):
            warns.append((n, "history/date: move to DEVLOG.md or decisions.md", line))
        for m in re.finditer(SHOUT, bare):
            word = m.group(0)
            is_filename = re.match(r"\.[a-z]", bare[m.end():])  # CLAUDE.md, not "NOTHING."
            if word not in OK_CAPS and word not in SQL_CAPS and not is_filename:
                shouts += 1
        if line.startswith("|"):
            continue
        if re.search(HEDGES, low):
            fails.append((n, "hedge word: state trigger + verb, or delete", line))
        if re.search(FILLER, low):
            warns.append((n, "filler", line))
        if re.search(SOFT_POINTERS, low) and not re.search(TRIGGER, low):
            warns.append((n, "soft pointer: write 'When <task>, read X'", line))
        if not re.search(VERB, low) and not re.search(TRIGGER, low) and len(bare) > 60:
            warns.append((n, "no trigger or verb: description, not instruction", line))
    if shouts > 1:
        fails.append((0, f"{shouts} emphasis markers (caps/⚠️/🔴/CRITICAL): max 1 per file", ""))
    prose = sum(len(l.encode()) + 1 for l in text.splitlines() if not l.strip().startswith("|"))
    if prose > 3072:
        warns.append((0, f"{prose} bytes outside tables: over ~3 KB, move detail out (spec §6)", ""))
    return fails, warns


def main(paths):
    bad = False
    for p in paths:
        fails, warns = check(p)
        print(f"== {p}: {len(fails)} FAIL, {len(warns)} WARN")
        for kind, items in (("FAIL", fails), ("WARN", warns)):
            for n, msg, line in items:
                print(f"  {kind} L{n}: {msg}" + (f"\n      {line[:110]}" if line else ""))
        bad |= bool(fails)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
