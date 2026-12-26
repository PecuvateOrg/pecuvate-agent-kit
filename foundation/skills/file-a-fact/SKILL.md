---
name: file-a-fact
description: "Keep a fact, document or change in the one place it belongs, so it can be found again. Use when someone gives the agent a document, a detail or an update, or says file this, keep this, or this has changed."
---

# File a fact

## Steps

1. **Find its home.** Read `AGENTS.md`. If it sends this kind of fact to another skill, follow that one. Otherwise pick the project, then read the table in its `CONTEXT.md`. If no project fits, ask whether to add one (`skills/add-a-project/SKILL.md`).
2. **If a page already holds it,** change it there. Other pages link to that page; never copy the fact into them.
3. **If no page holds it,** create `<project>/<topic>.md`, named in lowercase words joined by hyphens, and add a row for it to the project's `CONTEXT.md`. Start with a title and `Updated: YYYY-MM-DD`.
4. **Say where it came from,** in a few words beside the fact: "(from the letting agent's email, 2027-01-15)". Keep a document they gave you in the project's folder under its own name, with its own row. The page holds the facts; the document is only the original they came from.
5. **If it disagrees with what is there,** do not choose. Show both with their dates, and keep the one they confirm. When they are telling you it has changed, that is the confirmation.
6. **Set `Updated:`** to today on any page you changed (a `CONTEXT.md` has none).
7. Tell them in one line what you kept, and which project it is with.

## Rules

- When a document does not say something, never fill the gap with a guess. Ask, or add a task to `tasks.md`.
- When a fact is a password, PIN, door or alarm code, or bank login, do not write it down. If it is inside a document, leave that line out of the copy you keep. Say why.
