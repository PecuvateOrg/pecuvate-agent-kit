---
name: make-a-skill
description: "Turn something done more than once into a written routine the agent follows the same way each time. Use when someone says do it like last time, make this a routine, or when the same steps have come up twice."
---

# Make a skill

1. Read `AGENTS.md`. If a skill already does this job, improve that one instead of adding a second.
2. Write the steps from what was actually done and corrected, not from how it might be done. Ask only what you cannot tell: when should it start, and what does a good result look like?
3. Create `skills/<name>/SKILL.md`, named with a verb where you can (`plan-the-week`):

   ```markdown
   ---
   name: <name>
   description: "<What it does. Use when someone says … or when …>"
   ---

   # <Title>

   ## Steps
   1. <One action each. Say what to look at and what to produce.>

   ## Rules
   - <Only what went wrong before, or must never happen.>
   ```

4. Add a row to `AGENTS.md` § Your routines, using the words the person would say.
5. Try it on a real example, show the result, and correct the steps from what they say.

If it is meant to happen at a set time, say that you can only do it when they open this folder and ask.

Keep it under a page. The person does the deciding; the skill says where to stop and ask them.
