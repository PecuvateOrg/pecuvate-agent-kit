---
name: simplify
description: Review changed code for reuse, quality, and efficiency then fix any issues found. Use when a feature has just been built and the code should be cleaned up, or when the user says /simplify.
---

Reads recently changed files, identifies over-engineering, duplication, and inefficiency using the simplify rubric, then applies bounded fixes with user confirmation.

Reference guide: `GUIDE.md` (same folder as this file)

---

## Steps

### 1. Identify changed files

```bash
git diff main...HEAD --name-only
```

If no files are returned, tell the user and stop.

### 2. Read each changed file

Read the full content of each changed file. Skip: test files (unless explicitly asked), auto-generated files (`*.generated.ts`), lock files.

### 3. Load the simplify rubric

Read GUIDE.md → Simplify Rubric before identifying any issues.

### 4. Identify issues

Apply the rubric to each file. Produce a findings list: one line per issue, classified by pattern type (duplication, dead code, premature abstraction, etc.).

Cap: flag no more than 3 issues per file. If more than 3 exist, prioritise by impact.

### 5. Propose and confirm

Present all findings before making any changes:

> "Here are the simplifications I'd make. Confirm to apply all, or tell me which to skip."

Do not apply any changes before confirmation.

### 6. Apply and gate

For each confirmed fix, apply the minimum change that resolves the issue. After each edit, run the gate checks from GUIDE.md → Gate Criteria. If any check fails, revert and log as deferred.

### 7. Report

List every change made and every deferred issue with the reason.

---

## Rules

- Never simplify in a way that changes observable behaviour
- Apply no more than 3 fixes per file
- Do not simplify test files unless explicitly asked
- Do not introduce abstractions without two current call sites — one-time helpers are usually worse than inline code
- Always confirm before applying — never apply silently
- If a file has no simplification candidates, say so and move on
