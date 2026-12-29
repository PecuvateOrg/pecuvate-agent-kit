# Find the right structure

Steps 5 and 6 of `SKILL.md`. Do them in this order: research, compare, then use a template or design. Looking at templates first makes everybody look like the nearest one.

## Research

Find out how this kind of work usually runs. The person knows their own way; research shows what they may have left out.

1. Write one line: the kind of work, for whom, and what it must achieve. Leave out names, towns and anything private; keep the country, because the law differs.
2. **Search the web** from that line only. Never put the person's name, their business, a client or a detail from their documents in a search. Open and read at least three pages: the list of results is not enough. A page that will not open does not count: open another in its place. Stop at about five good sources; prefer official and trade bodies. If you cannot search, use what you know and mark every line "not checked".
3. Write the **needs list** in `sources/research/<YYYY-MM-DD>-how-this-work-runs.md`, headed "How this work usually runs. Not facts about you." List the file in `sources/CONTEXT.md` § Not yet filed. Under each heading, short lines with the link and date they came from:
   - **Stages**, first contact to finished
   - **In and out**: what each stage needs and produces
   - **Records** kept, and any the law requires
   - **Deadlines** that come round
   - **Approvals**: who must say yes before what
   - **What goes wrong**

   A heading with nothing under it gets one more search, then what you know, marked "not checked". This file stays in `sources/`: never make a page from it.
4. Set it beside what the person told you. Where they differ, theirs is how it works here. Something the research has and they did not mention is a question for step 7, never a fact.

## Compare

Read `templates-for-step-6/README.md`, then open only a template that could suit. Go down the needs list, as they do it. Write one line in `decisions.md` § Settled choices: which template, the result, and which stages had no place.

| Result | When | Then |
|---|---|---|
| Fits | every stage and record has a place | use it; drop what they do not need |
| Nearly | the main stages are there, a few gaps | adapt it: their words, the missing parts added |
| Does not | a main stage is missing, or most would be renamed | design |

Someone asked for a template by name: use it, and tell them what the needs list has that it does not.

## Design

**Work they repeat** gets a workflow folder, one for each kind of work.
- A stage is where the work changes kind or changes hands. Three to seven is usual. Anything smaller is a step inside a stage.
- For each stage: what comes in, what happens, what goes out, who approves. A stage where getting it wrong could hurt someone, break the law or cost a lot always has a named person who approves.
- Give a stage its own folder only when it has its own materials.
- Pieces of work that need several files get a folder each. When the real list lives in a system they already use, do not copy it: hold the stages here and say where the list is.

**Lasting knowledge** goes in areas: one folder for each part of what they know. Three to seven is usual.
- Someone looking for a fact should guess the right area from its name, so use their words. If two areas could both claim a fact, the areas are wrong. Things with different audiences belong in different areas.
- A workflow links to a fact in an area and never copies it.

**A piece of work with an end that does not repeat** is a project (`skills/add-a-project/SKILL.md`).

Make a folder only when there is something to put in it now. Someone may need only one of the three.

## Workflow folder

Its `CONTEXT.md`:

```markdown
# <Kind of work>

<What it is, and what a good result looks like.>

## Stages

| Stage | Comes in | What happens | Goes out | Who approves |
|---|---|---|---|---|

## Start a new one

<What to make or ask for first.>

## Rules

<What goes wrong, and what to do instead. Links to the pages that hold the facts.>

## What is here

| File or folder | Holds |
|---|---|
```

Where each piece of work has got to is kept in one place: `in-progress.md` in the workflow folder (`| Piece of work | Stage | Next | Waiting for |`), the stage folder it sits in when every stage has its own, or the system that already tracks it. A finished one loses its row.

A client's folder holds the work: who they are, the brief, the plan, the documents. Personal records about people (health notes, bookings, marks, payroll) stay in the system that properly holds them; say where that is.
