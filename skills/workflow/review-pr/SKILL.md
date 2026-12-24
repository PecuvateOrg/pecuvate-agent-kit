---
name: review-pr
description: Review a pull request or current branch diff. Use when the user says "review this PR", "review my changes", "check this branch", or /review-pr. Named review-pr (not review) to avoid colliding with Claude Code's built-in /review skill.
---

Review the current branch diff (or a specified GitHub PR) for bugs, logic errors, missing edge cases, and convention violations. Produces a structured findings report.

Reference guide: `GUIDE.md` (same folder as this file)

---

## State Detection

Determine the review target:

- **GitHub PR number provided** (e.g. `/review-pr 42`) → `gh pr diff <number>` for the diff, `gh pr view <number>` for context
- **No argument** → review current branch against main: `git diff main...HEAD`
- **Specific files mentioned** → `git diff main...HEAD -- <files>`

If the current branch has no commits ahead of main, tell the user and stop.

---

## Steps

### 1. Get the diff

Run the command State Detection chose. Note:
- Total files changed
- Whether any migrations, schema files, or config files are included — flag these for extra scrutiny

### 2. Load the review rubric

Read GUIDE.md → Review Rubric before analysing any file. This sets severity levels and per-file-type checks.

### 3. Analyse each changed file

Apply the rubric to each file in the diff. Group findings by file. For large diffs (10+ files), prioritise: migrations and schema first, then API routes, then lib/utility code, then UI components.

### 4. Check cross-file consistency

After per-file analysis:
- New types or interfaces defined but not used (or used inconsistently)
- New env vars referenced in code but not added to `.env.local.example`
- New API routes not protected by auth middleware when other routes are

### 5. Output findings

Use the format from GUIDE.md → Output Format. Group by severity: `BLOCKING` first, then `ADVISORY`, then files that passed.

### 6. Summary line

End with one line:

- No blocking issues: `Ready to merge (review advisory notes before closing).`
- Blocking issues present: `Not ready to merge — resolve blocking issues first.`

---

## Rules

- Only review what changed — do not audit the whole codebase
- `BLOCKING` issues must be resolved before merge; `ADVISORY` are optional improvements
- Do not flag style or formatting issues handled by a linter (ESLint, Prettier)
- If the diff is very large (50+ files) ask the user if they want to scope it before proceeding
- Do not re-run automatically after fixes — the user triggers a new /review-pr when ready
