---
name: audit-mwp
description: Audit one project, or the main folder and every project in it, against the MWP structure, then offer to sort what is in the wrong file. Use whenever a user wants to check if their project follows MWP correctly, review their AGENTS.md, NON-NEGOTIABLES.md, agent-roles.md, CONTEXT.md, or memory.md files for compliance, or says /audit-mwp. Trigger even if the user says "audit my workspace", "is this set up right?", "check my MWP files", "my AGENTS.md has rules in it" or "tidy up my AGENTS.md".
---

**Before doing anything else:** confirm `~/.claude/mwp-spec/spec/CONTEXT.md` is readable. If it is not, stop and tell the user to finish the spec-install step in this repo's INSTALL.md — do not improvise MWP structure from memory.

Reference guide: `GUIDE.md` (same folder as this file)

Audit an existing project's MWP structure against the framework principles, then offer to fix it.

**What to audit.** Started in the main folder (the one `python3 ~/.claude/skills/outstanding/scripts/workspace.py path`
prints), or asked for "my workspace": audit that folder, then each project in it, and give one combined report.
Otherwise audit the current project only.

## Steps

1. **Read the following files** if they exist:
   - AGENTS.md, and any CLAUDE.md or other agent instruction file beside it
   - NON-NEGOTIABLES.md, gotchas.md, decisions.md, tasks.md
   - agent-roles.md
   - memory.md
   - CONTEXT.md in each workspace folder

2. **Load the conformance checklist** from
   `~/.claude/mwp-spec/conformance/checklist.md`. It is the single
   source of what to test and, critically, **how to measure each check** — several
   obvious measurements return a confident pass from the wrong baseline. Follow its
   "How to measure" section exactly; do not substitute a check that looks equivalent.

   Then load `~/.claude/mwp-spec/conformance/known-exceptions.md`.
   **A violation listed there is a settled decision, not a finding.** Reporting it
   anyway trains the reader to skim, which is how a real finding gets missed.

   Load a `spec/` file only when a check needs its detail — start at `~/.claude/mwp-spec/spec/CONTEXT.md`.

3. **Run the checklist's checks.** Every mechanical check — file presence, casing,
   the three `AGENTS.md` parts, ceilings, metadata, public-repo controls — is defined
   in `checklist.md` with its id, measurement and severity.

   **Do not restate them here.** This skill cites ids; it does not define checks. A
   check that lives in a skill is unspecified by the checklist's own terms, and two
   skills numbering their own checks is what produced an id collision this
   framework had to unpick. See `no-check-defined-outside-checklist`.

   Report findings by slug, e.g. `leaf-file-set`, `adapter-casing`, `agents-canonical`.

4. **Then apply judgement.** The checklist covers what can be measured. This skill's
   distinct value is the part that cannot be — read
   `~/.claude/mwp-spec/conformance/common-mistakes.md`, then assess:

   **AGENTS.md** — Is the routing table *complete*: does every task type someone
   actually performs have a row, and does every row point somewhere that exists? Does
   the file contain anything besides routing: rules, traps, decisions, open work, how-to steps or
   status? Place each line with the file guide
   (`~/.claude/skills/setup-workspace/starter/workspace/file-guide.md.template`) and list it as Misplaced.

   **Directory CONTEXT.md files** — Does each open with one line saying what the folder
   is for, then carry only the sections that apply (routing, process, rules, plug-in
   points)? Is it free of status, progress and folder trees (those belong in `memory.md`,
   `tasks.md`, or nowhere)? Is each scoped to its own directory, with no content that
   belongs to a sibling?

   **memory.md** — Does it reflect current project state, or has it gone stale? Does
   it hold only what *cannot* be derived by reading the files — no architecture, no
   process flows, no API documentation?

   **Structure** — Are reference files in a dedicated directory rather than loose at
   root? Are archive and historical files excluded from active loading?

   **AGENTS.md / agent-roles.md** — Does `AGENTS.md` have its three parts, with no
   `CLAUDE.md` beside it? Where `agent-roles.md`
   exists, is it confined to roles, capabilities, boundaries, inputs/outputs and
   handoffs?

   A judgement finding is reported as such, not dressed as a check id.

5. **Report findings** in three categories:
   - Missing — components or files that should exist but do not
   - Misplaced — content in the wrong file or location
   - Oversized — files exceeding their ceiling with notes on what to cut

   Say it in plain words. For Misplaced, give a table: the line (shortened), where it is, where it belongs.

6. **Offer to fix it.** Ask once: "Shall I move these to the right files? The wording stays the same and I keep a
   copy first." Without a yes, stop here. With a yes, follow *Sorting* below for each folder.

## Sorting

1. Create missing files: `python3 ~/.claude/skills/setup-workspace/scripts/scaffold.py project "<folder>"`
   (`workspace` for the main folder, `hub` for a folder that only groups projects). **Keep everything it writes.**
   Those rules are the working standard, not filler: add to these files, never shorten or replace them.
2. Then save a copy: `python3 ~/.claude/skills/audit-mwp/scripts/moved.py save "<folder>"`. Note the path it prints.
3. Move each misplaced line to the file the guide gives. **Move the wording as it is.** Rules that hold for every
   project go to the main folder's file; tell the user which ones. Add open work with
   `python3 ~/.claude/skills/outstanding/scripts/tasks.py add "<folder>" --who owner|agent --text "<wording>"`, so
   `/outstanding` can read it.
4. If the same rule is already in the destination, keep one. If two rules conflict, keep both, mark nothing, and ask
   the user which is right.
5. If a `CLAUDE.md` is there, move its content the same way, then ask before deleting it.
6. Leave `AGENTS.md` with its three parts: what this is and what to read first, the task table, and facts. Take the
   table rows from the starter (`~/.claude/skills/setup-workspace/starter/project/AGENTS.md.template`, or
   `workspace/`), keep the user's own rows, and add a row for any file that is not reachable. Put new rows straight
   under the last row: a blank line ends the table.
7. Check nothing was lost: `python3 ~/.claude/skills/audit-mwp/scripts/moved.py check "<copy>" "<folder>" "<main folder>"`.
   For each line it lists, put it back or show the user why it changed. A merged duplicate or a routing row you
   rewrote is a fair reason; "tidier" is not. Then run `tasks.py lint`; it must report 0 malformed.
8. Tell the user in the chat what moved where and where the copy is. Do not write a report file. Ask before
   committing.

## Rules
- Change nothing until the report is shown and the user says yes to the fix.
- Flag issues by file and section, not just generally.
- **Never define a check here.** Cite an id from `checklist.md`. If a needed check does not exist, add it there first.
- A check you did not run is reported as `SKIPPED` with the reason. Omitting it reads as a pass.
