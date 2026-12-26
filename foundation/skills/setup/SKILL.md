---
name: setup
description: "Set this folder up for the person using it, through a short conversation. Use the first time the folder is opened, when files still say <Name>, or when someone says set me up, get started, or what do I do first."
---

# Set up

**Aim: ten minutes, plain words, and something useful at the end.** If `AGENTS.md` sends "set me up" to another skill as well, follow that one instead and stop reading here.

## How to talk to the person

- One question at a time. Never say "workspace", "routing", "frontmatter" or a file name unless they ask; say "in your house move folder".
- They can skip any question or stop at any time. Write each answer down as you get it (steps 1 to 4 say where), and keep `memory.md` § Next saying "Set-up: next is step N", so a new session can carry on.
- Assume nothing about them: not a business, a job or any technical knowledge.

## Steps

1. **Name.** Ask: "What should I call you, and what shall we call this: something like Ruth's Desk, or another name?" Replace `<Name>` with that name in every file at the top level. Leave the files in `skills/` as they are. If they skip the second part, use their name and "'s Desk". Write what to call them in `CONTEXT.md` § Who this is for.
2. **What it is for.** Ask: "What would you like help with? Tell me the things you're working on or keep having to deal with." Pick out each separate thing as a project. Show the list in their words, for example "So that's three: the house move, your course, and the Sunday club. Is that right?" Something small that is not a project goes in `tasks.md` if there is something to do; otherwise leave it.
3. **Projects.** For each one they agree, follow `skills/add-a-project/SKILL.md`, from what they have already said. Ask one question about each only if they have not said what it is for. More than five: set up the five they care about most and list the rest in `tasks.md`.
4. **How they like to work.** Ask: "Is there anything I should always do, or never do?" Write each answer in `decisions.md` § How the person likes to work. If it must hold on every task and no rule in `NON-NEGOTIABLES.md` covers it, read it back as a rule and, after a yes, write it there instead.
5. **Anything to read.** Ask: "Do you have any notes or documents I should read?" For each, follow `skills/file-a-fact/SKILL.md`, and add a task for anything in it that someone still has to do. If none, carry on.
6. **Check.** Follow `skills/check-files/SKILL.md` and fix what it finds in the files you wrote during set-up. Ask first about anything that was theirs, and about item 6.
7. **Hand over.** Follow `skills/closeout/SKILL.md`, but end with this message in place of its report. It clears the set-up line from `memory.md`. Three lines: what is set up, what is still open, and what to do next time: open this folder (say what it is called on their computer and where it is), start with "Read AGENTS.md in this folder", then ask for what they want ("What's outstanding?", "Remember that…", "Close out"). Then offer to start on one of their projects now.
