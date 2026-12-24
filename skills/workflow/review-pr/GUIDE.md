# review-pr — PR Review Guide

Review rubric, severity definitions, and output format for /review-pr.

---

## Review Rubric

### TypeScript / JavaScript (`.ts`, `.tsx`, `.js`)

| Check | Severity |
|---|---|
| Logic errors — conditions always true/false, off-by-ones | BLOCKING |
| Unhandled promise rejections or missing `await` | BLOCKING |
| Missing input validation at API boundaries | BLOCKING |
| Type assertion (`as X`) hiding a real type mismatch | ADVISORY |
| `console.log` left in production code | ADVISORY |
| Unused imports or unreachable code paths | ADVISORY |
| Missing null/undefined check on a value that can be absent | ADVISORY |

### SQL / Migrations

| Check | Severity |
|---|---|
| Destructive operation without a rollback path (DROP TABLE, DROP COLUMN on a live table) | BLOCKING |
| New table without RLS enabled (Supabase projects) | BLOCKING |
| Missing index on a foreign key or frequently-queried column | ADVISORY |
| ALTER TABLE on a large table without CONCURRENTLY | ADVISORY |

### Next.js API Routes (`app/api/**`)

| Check | Severity |
|---|---|
| Route accepts user input with no validation | BLOCKING |
| Route is unprotected when other routes in the same project are protected | BLOCKING |
| Response leaks stack traces or internal error details to the client | ADVISORY |
| Missing error handling for external API calls | ADVISORY |

### Config and Environment

| Check | Severity |
|---|---|
| Real credentials or secrets committed to any file | BLOCKING |
| New required env var referenced in code but not added to `.env.local.example` | BLOCKING |
| Breaking change to build configuration without a comment | ADVISORY |

### Tests

| Check | Severity |
|---|---|
| New feature added with no corresponding test | ADVISORY |
| Test that passes without asserting real behaviour (mock-heavy, no meaningful assertion) | ADVISORY |

---

## What NOT to Flag

- Whitespace, formatting, or naming style if ESLint/Prettier is configured
- Personal preferences about variable naming
- Refactoring opportunities in code that was not changed
- Theoretical performance concerns with no measured evidence

---

## Severity Definitions

| Level | Meaning | Action required |
|---|---|---|
| BLOCKING | Correctness, security, or data integrity issue — will cause bugs or data loss | Must fix before merge |
| ADVISORY | Quality or convention gap — won't break things but should be addressed | Fix before closing, or document why not |
| PASS | No issues found | None |

---

## Output Format

```
## Review — <branch-name or PR#>

### <filename>
- **[BLOCKING]** <description and why it matters>
- **[ADVISORY]** <description>

### <filename>
- **[PASS]** No issues found.

### Cross-file
- **[BLOCKING / ADVISORY]** <description of cross-file issue>

---
<X> blocking · <Y> advisory · <Z> files passed
<verdict line>
```
