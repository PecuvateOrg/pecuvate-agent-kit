# review-security — Security Checklist

Security checklist and output format for /review-security.

---

## Security Checklist

### 1. Secrets and Credentials

| Check | Severity |
|---|---|
| API keys, tokens, passwords, or private keys hardcoded in any file | FAIL |
| Real credentials in `.env.example` or a committed `.env` file | FAIL |
| Secrets visible in the diff (even if deleted in a later commit — the history retains them) | FAIL |
| Base64-encoded strings that decode to credentials | WARN |

### 2. Authentication and Authorisation

| Check | Severity |
|---|---|
| New API route with no auth check when other routes require auth | FAIL |
| Auth middleware removed or bypassed on an existing protected route | FAIL |
| Role or permission check weakened (e.g. `isAdmin` condition removed) | FAIL |
| New route accessible by unauthenticated users that was not before | WARN |
| JWT or session token handling changed | WARN |

### 3. Injection

| Check | Severity |
|---|---|
| Raw SQL string concatenation with user input | FAIL |
| `eval()`, `new Function()`, or dynamic `require()` with user input | FAIL |
| `dangerouslySetInnerHTML` with unsanitised user content | FAIL |
| Shell command constructed from user input | FAIL |
| User input used in a file path without sanitisation | WARN |

### 4. Supabase / Postgres

Tables and functions have **opposite default polarity** — a new table is closed until granted, a new function is `EXECUTE`-able by `PUBLIC` (and therefore by `anon` over PostgREST) the moment it exists. Never infer one from the other.

| Check | Severity |
|---|---|
| New table created without RLS enabled | FAIL |
| RLS policy removed from an existing table | FAIL |
| Service role key used in client-side code | FAIL |
| `CREATE FUNCTION` with no matching `REVOKE EXECUTE ... FROM PUBLIC` (and `anon`) in the same migration | FAIL |
| `SECURITY DEFINER` function whose EXECUTE grant is not restricted to a named role | FAIL |
| RLS policy whose condition subqueries the table it guards | FAIL |
| Mass `DELETE` on a parent table without checking dependent FKs' `ON DELETE` rules | FAIL |
| New table created with no explicit `GRANT` | WARN |
| New RLS policy that grants broader access than intended | WARN |

### 5. API Surface

| Check | Severity |
|---|---|
| New endpoint accepts user input with no validation | FAIL |
| New endpoint exposes PII or sensitive data without auth | FAIL |
| Webhook handler added with no signature verification | FAIL |
| Webhook handler on a **shared** provider account with no positive ownership check above the routing | FAIL |
| Ownership check written as a negative guard ("not theirs") rather than a positive one | FAIL |
| Ownership or auth decision reading a field behind an `as any` cast | WARN |
| HTTP method changed from POST to GET on a mutation endpoint | WARN |
| CORS policy widened (e.g. `*` added) | WARN |

### 6. Dependencies

| Check | Severity |
|---|---|
| New package added with a known CVE — run `npm audit` from `src/` to check | FAIL |
| Package version pinned to a version with a known vulnerability | WARN |
| Dev dependency moved to production dependencies | WARN |

---

## Output Format

```
## Security Review — <branch-name or PR#>

### Secrets and Credentials — PASS / WARN / FAIL
- **[FAIL]** <description>

### Authentication and Authorisation — PASS / WARN / FAIL
- **[WARN]** <description>

### Injection — PASS

### Supabase RLS — PASS / WARN / FAIL

### API Surface — PASS / WARN / FAIL

### Dependencies — PASS

---
Verdict: DO NOT MERGE / Merge with caution / Clear to merge
<one sentence rationale>
```

---

## Notes

- **Rotate immediately** if a secret appears in the diff — the git history retains it even after the file is updated or the commit is removed. Tell the user this explicitly.
- For Supabase projects, always check whether a new migration that creates a table is accompanied by a corresponding RLS policy in the same diff.
- Run `npm audit` from `src/` when new packages were added — it checks the full dependency tree against known CVEs, not just the directly added package.

### Why a signature is not an ownership check

A webhook signature proves **the provider sent this event**. It does not prove the event is *yours*. A shared provider account fans every event of a subscribed type out to every endpoint on it — the API key scopes what an app may *call*, never what it is *told about*, and per-endpoint type filters filter by type, not by originating app. So a perfectly signature-valid event can belong to a sibling application.

When reviewing a webhook diff, check that ownership is resolved **once, at dispatch, above the routing** — not per-branch. A guard added to one branch leaves the branches above and below it open. And check the guard is **positive** (assert it *is* ours, default-deny): a negative guard fails open for every app added later.

### Why an `as any` cast is a security finding

SDK types trail the API version an account is pinned to. When a provider moves a field, the old access path still compiles, returns `undefined` at runtime, and never errors — so a cast silencing that type error permanently disables any guard reading the field. Flag any cast on a field feeding an ownership, auth, or amount decision.
