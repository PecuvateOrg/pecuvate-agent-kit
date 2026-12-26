---
name: closeout
description: End-of-session routine. Records what happened in each touched project's DEVLOG, compresses old entries, updates memory and tasks, checks git, stops leftover dev servers, cleans up temporary files, and prints a short summary saying whether the session is safe to close. Use when the user says /closeout, "let's close out", "wrap up", "end of session" or "session done".
---

If this folder, or any folder above it, has a `START-HERE.txt` and its own `skills/closeout/SKILL.md`, follow that one instead,
working from that folder, and stop reading here. It works without these scripts.

Needs the `outstanding` and `git-sweep` skills installed beside it. Where `python3` is missing (usual on
Windows), use `python`. File roles and size budgets: `~/.claude/mwp-spec/spec/session-memory.md`.

Run the steps in order. A missing file, tool or remote never stops the routine: do the rest and report it.

---

## Steps

### 1. Write the DEVLOG entries

List every project whose files this session changed. For each one:

1. Find its DEVLOG. If the project's `AGENTS.md` names a location, use that; otherwise use `DEVLOG.md` in
   the project root and create it if absent. If the repo is public and names no private location, ask
   before writing there, because the entry will be published.
2. Add an entry at the top, below the introduction:

   ```markdown
   ## YYYY-MM-DD

   - What was built or changed, by name
   - What was decided, and why
   - What is unfinished
   ```

Use 3 to 6 one-line bullets. Record the work, not the act of closing. If this session reversed an older
entry, say so in the new one and leave the old one alone. If the work spanned projects and the workspace
root has its own `DEVLOG.md`, add an entry there too.

### 2. Compress old entries

For each DEVLOG from step 1:

```bash
python3 ~/.claude/skills/closeout/scripts/devlog-compress.py "<path>/DEVLOG.md"
```

It keeps the 4 newest entries in full, shortens older ones to one line, archives past 2,500 words, and
backs the file up first. Never compress by hand. On `ABORTED`, report the problems and move on.

### 3. Update memory

For each touched project that has a `memory.md`:

- Rewrite its current-state and next sections in place. Do not append dated blocks.
- Fix any claim this session made untrue, and any date that has passed.
- Put settled decisions in `decisions.md` and traps in `gotchas.md`, if the project uses them.
- Keep it under 1,000 words by moving detail to the DEVLOG or its proper file.

If a tool failed 3 or more times before it worked, record the working route in `gotchas.md` (or
`memory.md`), including the exact error text.

### 4. Update tasks

```bash
python3 ~/.claude/skills/outstanding/scripts/tasks.py done "<project folder>" "<words from the task>"
python3 ~/.claude/skills/outstanding/scripts/tasks.py add  "<project folder>" --who owner --text "<task>"
```

Close what this session finished and add everything it left open. Use `owner` only for what the agent
cannot do itself. For a public repo, use its private location as in step 1.

### 5. Check git

```bash
python3 ~/.claude/skills/git-sweep/scripts/sweep.py status
```

Commit and push by the workspace's own rule, if its `AGENTS.md`, `NON-NEGOTIABLES.md` or `CLAUDE.md`
states one. If there is no rule, show the user this session's changes per repo and ask once before
committing or pushing.

- Commit by naming files. Never `git add -A`.
- Leave changes this session did not make, and report them.
- Before a push, list the unpushed commits. If any came from another session, ask.
- If the branch is not the default one, say which branch before committing.
- Never force-push. If a push is rejected or a check fails, stop and report it.

### 6. Stop leftover dev servers

Find servers this session started (`next dev`, `vite` and similar) by the process or task id from when
they were started. Stop those by id, then confirm the port is free. Report any other dev server without
stopping it. Never stop processes by name pattern.

### 7. Clean up temporary files

List what this session created outside its proper home: scratch files, tool caches, backup copies,
temporary worktrees. Say what each one is, then **ask before deleting anything**. Leave files other
sessions made, and step 2's DEVLOG backups (`~/.local/state/devlog-backups/`). If a file held a credential, tell the user so they can revoke it; deleting the file does
not cancel the credential.

### 8. Register anything new

If this session created a project, check the workspace's project list (usually the root `AGENTS.md` or
`CONTEXT.md`) includes it. If it created a skill, check the skill list includes it. Add what is missing.

If it built something likely to be built again, offer to write a short how-to.

### 9. Print the summary

```
Done:  [1 or 2 sentences on what changed or was decided]
Next:  [the most important thing to pick up, already in a tasks.md]
Archive:  ✅ Safe to close. Everything is recorded.
```

Use the ✅ line only when steps 1 to 5 finished and this session's changes are committed, and pushed where
there is a remote. Otherwise print `Archive:  ⚠️ Not yet. <what is left>`. Name any other session's
uncommitted work, but it does not block the ✅.

Keep the exact `Next:` label: `/outstanding` searches for it. End there.
