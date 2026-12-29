---
name: check-files
description: "Check that every file here can be found, says something true, is in the right place, and shows nobody what they should not see. Use at the end of set-up, before anything is shared or an outside tool is connected, when something could not be found, or when someone says check my files or tidy this up."
---

# Check the files

At the end of a session, do part 1 on what changed, and part 2 if anything others may see changed: a page, or any file in a folder of repeated work that is `partner`. At the end of set-up, and before anything is shared, do all three parts on everything.

## 1. Everything is in order

List every file first, sub-folders included, then read. A **page** is a `.md` file in an area, other than `CONTEXT.md`.

1. **Nothing is lost.** Every area, project and folder of repeated work has a `CONTEXT.md` and a row in `AGENTS.md`. Every project and folder of repeated work has a row in the top-level `CONTEXT.md`; every area and folder of repeated work has one in § Who may see what; an area has the same level in `cns.json`. Pages sit directly in their area, not in a folder inside it. Every file in an area, project or folder of repeated work has a row in the nearest `CONTEXT.md`; many of one kind can share a row. A folder of repeated work is never in `cns.json`.
2. **Nothing is missing.** Every path in `AGENTS.md` and in each `CONTEXT.md` exists, and so does every link in a page (`[text](path)` or `[[area/page]]`).
3. **Nothing is blank.** After set-up, no title is still in angle brackets, and no page holds text in `<angle brackets>` waiting to be filled in. The examples inside `skills/`, `tasks.md`, `gotchas.md` and comments do not count.
4. **Every page says where it came from.** Its very first line is `---`, then `title:`, `updated:` and `sources:`, then `---` again. Look at the first line of every page: these lines without the `---` around them are a fault. Each entry in `sources:` is a file that exists, written `sources/<folder>/<file>`, or the list is `[]`. Every file in `sources/`, of any type, is named by a page or listed in `sources/CONTEXT.md` § Not yet filed.
5. **Work can be followed.** In each folder of repeated work, every stage says what comes in, what happens, what goes out and who approves. Each piece of work is at a stage that exists, and that is written in one place only.
6. **Levels are right.** A `tier:` on a page is `public`, `partner` or `exec`, and never easier to see than its area.
7. **Everything is in the right file.** Read the top-level files against `file-guide.md`. Look for finished tasks in `tasks.md`, history in `memory.md`, and rules or facts in `AGENTS.md`.
8. **Nothing is said twice.** When two files state the same fact, keep it in its home and link from the other. An original is not a second copy.
9. **Nothing is old.** List pages not updated for four months. Tell them; it is not a failure.

Fix 1 to 6 yourself. For 7 and 8, show the person what you would move and ask once; never lose a line in the move.

## 2. Nothing private is exposed

1. **Make the list.** From their answers in `sources/interviews/`, `decisions.md` and `NON-NEGOTIABLES.md`, list everything they said is private or not to be shared, in their words. Add: pay, home addresses, personal phone numbers, health, and the names of children, trainees, students and customers. Describe a code or password; never write its value.
2. **Never kept anywhere.** Search every file, `sources/` included, for a password, key, PIN, door or alarm code, bank login, personal records about customers, clients, students or patients, or anything they told you to keep out of this folder altogether. Take out what you find and tell the person straight away; advise them to change a code or password.
3. **Open every page that is `public` or `partner`, and every file in a folder of repeated work that is `partner`,** one at a time, and look for each item on the list. Do not go from memory: you wrote these pages, and this is where mistakes were found before. Look also for figures about money and details about a named person that they have not said yes to.
4. **Fix each one:** move it to a page only they see, leaving nothing behind that hints at it, or make the whole page `tier: exec`. A file that cannot hold that line (a quote, a spreadsheet, a PDF) is moved out. When you are not sure, choose the stricter. Then open that page again.
5. **Write the result** in today's entry in `DEVLOG.md`: `Privacy check: opened <number> of <number> pages others may see; moved <what, or nothing>.`

If nothing here can be seen by others, do steps 2 and 5 only: opened 0 of 0.

**To share:** copy only the pages for that level into a new folder outside this one, with every link to a page left behind taken out, and each page's `sources:` lines and any other `sources/` path taken out too: a file name can give away what it holds. For colleagues, add the folders of repeated work that are `partner`, with their `CONTEXT.md`. Leave out every file marked `tier: exec`, and its row. Never share this folder itself, `sources/`, any other `CONTEXT.md` or a file from the top level. Show the person the list of pages, and wait for a yes.

## 3. It can be found

1. Write five questions they, or someone new, would really ask, one of them about what someone new would get wrong and, if there is repeated work, one about what happens next at a stage.
2. Answer each by following `AGENTS.md`, then the folder's `CONTEXT.md`, then the page. If you can start an agent that has not seen this conversation, give it the questions instead.
3. For each one that misses, fix the row that should have led there, not the question. Then try it again.

Report in one or two lines: what you checked, what you fixed, what is left.
