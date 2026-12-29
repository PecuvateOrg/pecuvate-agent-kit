---
name: record-a-lesson
description: "Write a trap or lesson to gotchas.md, or a settled choice to decisions.md, so the next session does not repeat it. Use when the agent got something wrong and was corrected, found a trap, or a person settled a choice; or when someone says 'remember this', 'note that for next time', 'we've decided', 'from now on'."
---

# Record a lesson

## Which file

| What it is | File | Line |
|---|---|---|
| A trap: something an agent got wrong here, or would | `gotchas.md` | `- YYYY-MM-DD — <what goes wrong>; <what to do instead>.` |
| A settled choice: how something is done from now on | `decisions.md` § Settled choices | `- YYYY-MM-DD — <decision>. Who: <person>. Why: <one clause>.` (newest first) |
| A trap in one kind of repeated work | "Rules" in that folder's `CONTEXT.md` | one line: what goes wrong, what to do instead |
| A trap that matters in one project only | "How we do this" in that project's `CONTEXT.md` | one line: what goes wrong, what to do instead |
| How the person likes to work | `decisions.md` § How the person likes to work | `- YYYY-MM-DD — <what they want>.` |
| A fact | not here | follow `skills/file-a-fact/SKILL.md` |
| Work still to do | `tasks.md` | the form in `skills/outstanding/SKILL.md` |

## Steps

1. Pick the file from the table. A fact always goes to its page, never to these files.
2. Read the file first. If a line already covers it, update that line instead of adding a second.
3. Write one line: the moment it applies, what to do, and why in one clause. Write the action, not the story. When the trap is about a fact that has a page, name that page instead of repeating the fact: "The club's website shows last year's times; use `sunday-club/times.md`."
4. A decision that changes an earlier one gets a new line that says which it replaces. Never delete the old line.
5. If the lesson changes how every agent must act here, also add a rule to `NON-NEGOTIABLES.md` § Rules of your own in the form `When <moment>, <do X>`, after the person agrees.
6. Tell the person in one line what you will do differently.
