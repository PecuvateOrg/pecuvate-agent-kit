---
name: setup
description: "Set this folder up for the person or organisation using it: read what they have, ask only what it does not say, find out how their kind of work runs, agree the shape once, build it and prove it. Use the first time the folder is opened, when files still say <Name>, or when someone says set me up, get started or build our CNS. Also use § Reshape when the folders no longer fit."
---

# Set up

**Result: a fresh agent can answer any question about them, and knows what happens next in their work, by following `AGENTS.md`. They spent as little time as possible.** You do the reading, the sorting and the checking. They only correct you, fill gaps and say yes.

What must hold is in `NON-NEGOTIABLES.md`: read it first. Do not open `templates-for-step-6/` before step 6, even to look ahead: read it early and everybody comes out looking like it.

## How to talk to them

- Plain words. Never say "area", "workflow folder", "needs list", "frontmatter", "level" or a file name unless they ask; say "in your house move folder", "what partners could see".
- They can skip anything or stop at any time. A skipped question is a task in `tasks.md`, never a guess.
- Write each answer down as you get it, and keep `memory.md` § Next saying "Set-up: next is step N", so a new session can carry on.

## Steps

1. **Who and what.** Unless they have said, ask in one message: what to call them, what to call this folder (offer "<their name>'s Desk", or the organisation's name), what they would like help with, and where to find anything you can read: a folder, a website, documents, notes. Put the folder's name in place of `<Name>` in every file at the top level, and who they are in `CONTEXT.md` § Who this is for.
2. **Read before asking more.**
   - List every file first, sub-folders included. With 20 or fewer, read them all.
   - With more, read every title and opening, then read in full those that set out how things are done, what is offered, what was agreed or what must not go wrong. Read the rest in batches, and note after each batch where you are. Of many records of the same kind, read a few to see what they hold, then search the whole set for the ones that are not routine (a warning, a dispute, something unfinished), and read those. Do not copy the set.
   - Keep a list as you go: facts, documents that disagree, documents that replace others, things that look private, and what you did not read. With more than one batch, write it to `sources/interviews/<YYYY-MM-DD>-found.md` after each, headed "Notes, not confirmed", so a new session has what you found. Describe codes, passwords and personal records in it; never copy them. List it in `sources/CONTEXT.md` § Not yet filed.
   - A website: save each page you use as a dated file.
3. **Show what you found, all at once.** One message, short lines, under these eight headings. Under each, what you found with its date, or "nothing found".
   1. What you do, and what you offer
   2. Who does what, and who decides
   3. Where the money comes from, and what things cost
   4. What you are working towards
   5. Which system or folder holds the real version of things
   6. What people ask you most, and the answer
   7. What someone new would get wrong, and what that would cost
   8. What must stay private, and what I should always or never do

   Then a ninth, never left out: **Documents that disagree**. Every measurement, price, date or rule that two of them give differently, with both versions, or "none, I compared them". Leave out one of the eight only when it cannot apply to them. End with: "What here is wrong or out of date?"

   **An organisation, or someone's work, with no documents:** leave this message out and go to step 4.

   **Someone organising their own life:** do this instead, with or without documents. List the separate things they said they want help with, and ask about each in one numbered message: "What does a good result look like, what dates matter, what is still to do, and what must I get right?" If you have documents, say first what you found about each. Then ask only questions 1, 2 and 5 of step 4, and leave the eight headings out.
4. **Ask what is left.** Documents hold what could be written down; what matters most is often only in someone's head. So always ask these six, numbered, in one message, in these words, whatever the documents say. An answer you found, or a similar question, does not replace one; show what you found beside it.
   1. "What has changed since these were written: prices, dates, people, amounts?" (No documents: leave this one out.)
   2. "What would someone new get wrong here, even after reading all this, and what would it cost? Is there anything only certain people may do?" (Their own life: "What do you keep forgetting, or getting caught out by?")
   3. "Who decides what? What needs someone's yes first, and above what amount?"
   4. "What do people ask you most, and what is the right answer?"
   5. "What must stay private, and is there anything I should always or never do?"
   6. "Take one typical piece of work, from first contact to finished. What happens, in order, and who does each part?" (Their own life: leave this one out.)

   Then ask about each heading that still says "nothing found", up to four short questions in one message. Ask on its own, one message each, about: two documents that disagree (show both, with dates), and anything where a wrong answer could hurt someone, break the law or cost a lot. Do not ask again what they have already settled.
   Write their answers, in their words, in `sources/interviews/<YYYY-MM-DD>.md`. Before step 5, write the kind of work in one line in `CONTEXT.md` § Who this is for, with what it must achieve. Then go down what you asked, and each heading if you used them: every one has an answer or a task.
5. **Research how this kind of work runs.** Follow `structure.md` § Research. Someone organising their own life: leave this step out.
6. **Work out the shape.** Follow `structure.md` § Compare, then use the template or follow § Design. Their own life: go straight to § Design. More than five projects: make the five they care about most and list the rest in `tasks.md`.
7. **Agree it once.** One message, in their words, in this order:
   - First, one line, always in these words: "This starts from our ready-made pattern for <its name in plain words>. I changed: <what>." If you designed it: "The closest ready-made pattern was the one for <its name>. I did not use it because <why>." Their own life: leave this line out, since you compared no patterns.
   - Each kind of work with its stages, and who approves what.
   - Each folder, with why they need it, in a few words.
   - Who could see which, the folders of repeated work included (colleagues who do the work usually need them).
   - Every figure about money and every detail about a named person that anyone else could see. Something they already publish (on their website, in a leaflet) is public: show it as public, and do not ask.
   - Up to three things the research found that they did not mention: "Others usually also … Do you?" If you could not search, say which stages are your guess and ask them to correct those.

   Get one yes. Without a yes to any other item, keep it to them only.
8. **Build it.** Nothing is built before that yes.
   - Make each project with `skills/add-a-project/SKILL.md`, and each kind of repeated work by `structure.md` § Workflow folder. Papers about one client or job go in its own folder, not in `sources/`. For each area, make the folder with a `CONTEXT.md`: one line on what belongs there, and a table of its pages (`| Page | Holds |`).
   - Write the pages by `skills/file-a-fact/SKILL.md`.
   - Fill in `AGENTS.md` § Areas and § How the work runs; `CONTEXT.md` § Systems in use and § Who may see what; and `cns.json`, one entry for each area: `{ "workspaces": { "<area folder>": "public" } }`, with `public`, `partner` or `exec`.
   - Go down their answers one by one: each is on a page, in a stage, in `decisions.md`, a rule or a task. What they said someone would get wrong goes on the page or stage it is about, as they said it. Private means only they see it, never that it is left out; leave out only what `NON-NEGOTIABLES.md` says never to keep, and what they told you to keep out of this folder altogether.
   - Write how they like to work in `decisions.md`. If it must hold on every task and no rule covers it, read it back and, after a yes, add it to `NON-NEGOTIABLES.md` § Rules of your own. Put open work, skipped questions and what you did not read in `tasks.md`.
9. **Prove it.** Follow `skills/check-files/SKILL.md`, all three parts. Do not skip part 2: open every page others could see, one at a time (a word search is not enough), and write its "Privacy check" line in `DEVLOG.md`. Set-up is not finished without that line. Fix what fails and check that part again. Then take one real piece of work, or the typical one they described, and walk it through the stages from the files alone: at each stage you can say what happens next, what is needed and who approves. Fix where you could not.
10. **Hand over.** Follow `skills/closeout/SKILL.md`, but end with this message in place of its report. It clears the set-up line from `memory.md`. Three lines: what is there; what is still open; and what to do next time: open this folder (say what it is called and where it is), start with "Read AGENTS.md in this folder", then ask for what they want, give you a document or tell you a fact. Then offer to start on something now.

## Reshape

Use this when something new has no home, one area holds two subjects, or the work no longer goes through the stages as written. Show what does not fit and the smallest change that fixes it. After a yes, move the pages, then update every row and link that named the old place (`AGENTS.md`, each `CONTEXT.md`), `CONTEXT.md` § Who may see what and `cns.json`. A page never becomes easier for others to see by moving.
