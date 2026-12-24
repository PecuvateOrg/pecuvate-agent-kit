---
name: check-cli
description: Check for native CLI subcommands before constructing manual commands. Use whenever you are about to build a manual CLI command (JSON payloads, chained flags, scripted workarounds), or when another skill instructs you to check native options, or when the user says /check-cli.
---

Before constructing any manual CLI command, verify no native subcommand exists for the task.

Reference guide: `GUIDE.md` (same folder as this file)

---

## Steps

### 1. Identify tool and task

Extract:
- **Tool** — the CLI being used (e.g. `netlify-cli`, `gh`, `aws`, `supabase`)
- **Task** — what needs to happen in plain English (e.g. "import env vars from file")

### 2. Check for a native subcommand

Run the tool's help at the category level:

```
npx <tool> [category] --help
```

Scan for a subcommand matching the task. See the GUIDE for a table of known commands per tool.

### 3. Act on the result

- **Native found** → use it. Do not construct a manual alternative.
- **No native found** → confirm absence explicitly, then construct the manual command and note why.

---

## Rules

- Never skip this check and go straight to a manual command
- If a native subcommand exists, always use it — even if the manual version is already written
- Note the result either way so the user understands the choice
