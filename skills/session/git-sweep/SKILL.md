---
name: git-sweep
description: "Git status, push or a targeted commit across every repo in the workspace at once, with a result per repo. Use when the user says /git-sweep, \"status across all repos\", \"is everything committed?\", \"anything not pushed?\", \"push everything\", or \"commit X everywhere\"."
---

Needs the `outstanding` skill installed beside it. Where `python3` is missing (usual on Windows), use `python`.

---

## Steps

### Status (default, changes nothing)

```bash
python3 ~/.claude/skills/git-sweep/scripts/sweep.py status
python3 ~/.claude/skills/outstanding/scripts/checks.py prs
```

Report repos with changes first, then repos to push, then repos needing git setup (`NO REMOTE`,
`NO UPSTREAM`), then open pull requests. Ahead and behind are as of the last fetch.

### Push

1. Run `sweep.py push`. It previews the commits each repo would send and pushes nothing.
2. Show the user the list. A push sends every unpushed commit on the branch, including ones from other sessions.
3. After they agree, run `sweep.py push --go` with the `"<repo>@<commit>"` values the preview printed, only
   for the repos they agreed to. It refuses if the repo has new commits since the preview.

### Commit one file across repos

Only for the exact file and message the user gave. In each repo where that file changed:

```bash
git -C "<repo>" add -- "<file>"
git -C "<repo>" commit -m "<message>" -- "<file>"
```

Report `OK`, `NOTHING` or the error for each repo.

---

## Rules

- Status is the default. Push or commit only when the user asked for it.
- Never force-push. Never use `git add -A` or `git add .` in a sweep.
- Never create a remote or set an upstream; report that it is missing.
- Commit on the branch the repo is on. If that is a feature branch, say so first.
