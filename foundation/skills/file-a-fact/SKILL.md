---
name: file-a-fact
description: "Keep a fact, document or change in the one place it belongs, so it can be found again. Use when someone gives the agent a document, a detail or an update, or says file this, keep this, or this has changed."
---

# File a fact

## Steps

1. **Find its home.** Read `AGENTS.md`. Something lasting about the person or organisation goes in an area; something that matters to one project goes in that project; something about one client, job or piece of repeated work goes in its folder in `AGENTS.md` § How the work runs. Then read the table in that folder's `CONTEXT.md`. If nothing fits, ask whether to add a project (`skills/add-a-project/SKILL.md`) or change the areas (`skills/setup/SKILL.md` § Reshape).
2. **Keep the original.** For an area: save the document as `sources/<topic>/<its own name>`. If the fact came in chat, write what was said, by whom and the date in a dated file there. For a project or a piece of repeated work: keep the document in its folder, with its own row in the nearest `CONTEXT.md`. Leave out what § Rules below says never to keep.
3. **If a page already holds it,** change it there. Other pages link to that page; never copy the fact into them.
4. **If no page holds it,** create one page for the topic, named in lowercase words joined by hyphens, and add a row for it to the folder's `CONTEXT.md`. Start every page with:

   ```markdown
   ---
   title: <Topic>
   updated: YYYY-MM-DD
   sources: [sources/<folder>/<file>]
   ---
   ```

   `sources:` lists the originals the page was written from, or is `[]`. For a project's page, say beside the fact where it came from: "(from the letting agent's email, 2027-01-15)".
5. **If it disagrees with what is there,** do not choose. Show both with their dates, and keep the one they confirm. When they are telling you it has changed, that is the confirmation. With no answer, file neither and add a task.
6. **Who may see it.** A page in an area, or any file in a folder of repeated work, can be seen by whoever may see that folder (`CONTEXT.md` § Who may see what). For a figure about money or a detail about a named person that they do not already publish, get a yes first. If others may not see it, put it on a page in an area only they see, or add `tier: exec` to its own page.
7. **Set `updated:`** to today on any page you changed (a `CONTEXT.md` has none).
8. Tell them in one line what you kept, and where in their words.

## Rules

- When a document does not say something, never fill the gap with a guess. Ask, or add a task to `tasks.md`.
- When a document is a draft, a brainstorm or a chat, file only what it states as settled, or confirm it with them.
- When a document is about someone else (another organisation, a competitor), ask why they have it, and never file it as a fact about them.
- When a fact is a password, PIN, door or alarm code, or bank login, do not write it down. If it is inside a document, leave that line out of the copy you keep. Say why. If one is found later in `sources/`, taking it out is the one edit allowed there.
- When a document holds personal records about customers, clients, students or patients, do not keep it. Say so, and write down only which system or place holds them. A client's brief, plan or agreed documents are the work, and may be kept in that client's folder.
- When getting it wrong could hurt someone or break the law, copy the exact words, name the document and its date, and do not shorten it.
- When a warning is live and missing it could do harm, put it at the top of the page people read before that work, with its date and what ends it. A task only chases the repair: people who get a copy of the pages never see `tasks.md`.
- When one document replaces another, file from the newer one, and say on the page which one it replaced.
- When there are many records of one kind, or the facts in them change every day, leave them where they are. Add one row to `CONTEXT.md` § Systems in use: where they are, what they hold, and which one is the real version.
