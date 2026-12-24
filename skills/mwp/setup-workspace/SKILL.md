---
name: setup-workspace
description: "Set up the whole working environment in the folder that holds someone's projects: routing, non-negotiables, gotchas, decisions, tasks, memory and DEVLOG, ready-written, for the main folder and for each project. Use right after installing this kit, or when the user says /setup-workspace, \"set up my workspace\", \"set up my environment\", \"add the project structure\", \"where are my non-negotiables?\", or when a project has no AGENTS.md or NON-NEGOTIABLES.md."
---

Works on new and existing projects. It adds files and never moves code. It changes an existing file only if the
user agrees to have it sorted.
Where `python3` is missing (usual on Windows), use `python`.

---

## Steps

### 1. Look

```bash
python3 ~/.claude/skills/outstanding/scripts/workspace.py show
```

If it is not set, ask which folder holds the user's projects and run `workspace.py set "<folder>"`.

List the folders inside it. For each one that is a project (it has a `.git`, code, or documents being worked
on), read its README and any `AGENTS.md`, `CLAUDE.md` or `CONTEXT.md`. Never open files that may hold
credentials.

### 2. Show the plan, and ask once

Preview the files:

```bash
python3 ~/.claude/skills/setup-workspace/scripts/scaffold.py workspace "<main folder>" --dry-run
python3 ~/.claude/skills/setup-workspace/scripts/scaffold.py project "<project folder>" --dry-run
```

Show the user, in plain words: the main folder's new files; each project found, what it seems to be, and its
new files; anything already there that will be kept. If an existing `AGENTS.md` or `CLAUDE.md` holds more than
routing (rules, lessons, how-to steps), say so and offer to sort it: show a few lines and where each belongs, using
the table in `~/.claude/skills/setup-workspace/starter/workspace/file-guide.md.template`. Ask which projects to include. If a project's repo is
public, ask for a private folder for its DEVLOG, memory and tasks, and pass it as `--private-docs`.

### 3. Create the main folder's files

Run the workspace command without `--dry-run`. Then fill in from what you read in step 1:

- `AGENTS.md`: one row per project under **Projects**.
- `CONTEXT.md`: one row per project, saying what it is.
- `decisions.md`: only preferences the user has stated.

If a file was `kept`, read it, tell the user what the starter version has that theirs lacks, and add only what
they agree to. If they agreed to sorting, follow *Sorting* in `~/.claude/skills/audit-mwp/SKILL.md`, here and for
each project in step 4.

### 4. Create each project's files

Run the project command for each agreed project. Use `hub` instead of `project` for a folder that only groups
other projects. Then:

- Replace every `[bracketed]` line in the new files with what is true for that project. Delete a line you cannot
  fill in; never guess.
- Fill in the folder table in `CONTEXT.md` and the routing rows in `AGENTS.md`.
- Add rules the project already follows to `NON-NEGOTIABLES.md`, for example its test command.
- With `--private-docs`, say in `AGENTS.md` where the DEVLOG, memory and tasks are.

Leave existing folders where they are. For a brand-new project, run `/init-mwp` instead, which also creates
the folders for its type.

### 5. Check and report

- No `[bracketed]` or `{{` text is left in the files you created.
- Every path in each `AGENTS.md` exists.
- `python3 ~/.claude/skills/outstanding/scripts/tasks.py lint` passes.

Tell the user what was created and kept, then ask before committing. End with how to use it: open a project,
work, ask "what's outstanding?", and say "close out" at the end.
