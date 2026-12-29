---
name: closeout
description: "End-of-session routine: record what happened, update the tasks and the hand-over, and check what changed. Use when the person says close out, wrap up, we're done for today or end of session, or before a long break in the work."
---

# Closeout

## Steps

1. **DEVLOG.** Add a dated heading for today at the top of the entries in `DEVLOG.md` (or extend today's). A few short lines: what changed, what was decided, what is next.
2. **Tasks.** In `tasks.md`, delete what was finished and add each new piece of open work, in the form `skills/outstanding/SKILL.md` gives.
3. **Lessons.** For each correction, trap or settled choice from this session not yet written down, follow `skills/record-a-lesson/SKILL.md`.
4. **Memory.** Rewrite `memory.md` § Current state and § Next so a fresh agent can pick up from here. Keep it under 1,000 words. If set-up is part done, keep its "Set-up: next is step N" line. Move anything that is only history into `DEVLOG.md`.
5. **Check.** Follow `skills/check-files/SKILL.md` on what changed this session, and any other check `AGENTS.md` lists for the end of a session. Fix each failure, or add it to `tasks.md` and say so.
6. **Backup.** If the folder is a git repository, commit the changed files with a message naming the session's work. If it is a synced folder (iCloud, OneDrive, Google Drive, Dropbox), check it has synced if you can, and say which; if you cannot tell, say that. If it is neither and `tasks.md` has no line about it, tell them it has no backup and add the task `owner · set up a backup for this folder`.
7. **Report.** Two lines to the person: what changed, and what is next.
