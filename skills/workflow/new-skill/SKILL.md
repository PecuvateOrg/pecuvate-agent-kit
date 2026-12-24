---
name: new-skill
description: Create a reusable skill from a process worth repeating. Use when the user says /new-skill, "create a new skill", "make a skill that does X", or "turn this into a skill", or offer it when the same process has been worked out twice.
---

A skill is a folder with a `SKILL.md`: written steps any agent can follow. Skills live in `~/.claude/skills/`.

---

## Steps

### 1. Agree what it does

Settle these from the conversation, and ask only for what is missing:

- **Name:** lowercase words joined by hyphens.
- **Trigger:** what the user says or does when they want it.
- **Result:** what is true when it finishes, and how to check.

If `~/.claude/skills/<name>/` exists, ask whether to update it or pick another name.

### 2. Write `SKILL.md`

```markdown
---
name: <name>
description: <What it does, in one sentence.> Use when the user says /<name>, "<phrase>", or "<phrase>".
---

<One line: what it needs before starting.>

## Steps

### 1. <Action>
<The exact command or decision.>

## Rules

- <What must never happen, and when to stop and ask.>
```

- The `description` decides when the skill is picked, so include the words the user would really say.
- Write instructions, not explanation. Keep it under about 150 lines; put detail in a `GUIDE.md` beside it and
  say when to read it.
- When a step does the same thing every time, put it in `scripts/`.
- Never put a password, key or personal detail in a skill.

### 3. Try it

Use the skill on a real case, following only what is written. Fix whatever was unclear.

### 4. Register it

Add a row to the workspace's `AGENTS.md`, or to `skills.md` of the one project that uses it. Tell the user to
restart their agent if the skill does not appear.
