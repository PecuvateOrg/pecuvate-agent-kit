---
name: review-security
description: Security review of pending branch changes before merging. Use when the user says "security review", "check this for security issues", "is this safe to merge", or /review-security. Named review-security (not security-review) to avoid colliding with Claude Code's built-in /security-review skill.
---

Security-focused pass over the current branch diff. Checks for auth gaps, injection vectors, exposed secrets, RLS issues, and new API surface. Produces a PASS/WARN/FAIL verdict per category.

Reference guide: `GUIDE.md` (same folder as this file)

---

## State Detection

Determine the diff target:

- **GitHub PR number provided** → `gh pr diff <number>`
- **No argument** → `git diff main...HEAD`

If the current branch has no commits ahead of main, tell the user and stop.

---

## Steps

### 1. Get the diff

Run the command State Detection chose. Specifically note any changes to: API routes, middleware, auth files, database migrations, env files, `package.json`.

### 2. Load the security checklist

Read GUIDE.md → Security Checklist before analysing anything.

### 3. Run each check category

Work through every category in the checklist against the diff. Produce a FAIL / WARN / PASS verdict per category.

### 4. Output findings

Use the format from GUIDE.md → Output Format. FAILs listed first within each category, then WARNs.

### 5. Verdict

- Any FAIL → **DO NOT MERGE** — state which issues must be resolved
- WARNs only → **Merge with caution** — list advisory items
- All PASS → **Clear to merge** from a security perspective

---

## Rules

- A FAIL verdict blocks the merge — do not soften it to WARN to be diplomatic
- Only review what changed — do not audit the full codebase
- If a secret is found committed, tell the user to rotate it immediately — the git history retains it even after the file is fixed
- Do not auto-apply fixes — report findings and let the user action them
- This covers the diff only; it is not a scan of the whole codebase
