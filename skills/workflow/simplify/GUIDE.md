# simplify — Simplification Rubric

Patterns to identify when simplifying changed code, and gate criteria for applying fixes safely.

---

## Simplify Rubric

### 1. Duplication

Identical or near-identical logic in two or more places within the changed files.

**Threshold:** Extract only if 4+ lines repeated in 2+ places. Do not extract single-line duplicates.

**Fix:** Extract to a shared function or constant. Keep it in the same file if both uses are local; move to `lib/` only if multiple files need it.

### 2. Dead Code

Code that can never execute or is never referenced.

| Pattern | Fix |
|---|---|
| Unreachable branch (`if (false)`, condition always true/false) | Delete |
| Unused import | Delete |
| Variable assigned but never read | Delete |
| Large block of commented-out code | Delete |

### 3. Premature Abstraction

A helper function, hook, or component created for a single use case with no current second caller.

**Signal:** Function defined and called exactly once, and its body would be clearer inline.

**Threshold:** Only collapse if inlining makes the call site easier to read, not harder.

**Fix:** Inline the body at the call site, delete the helper.

### 4. Unnecessary State

State (`useState`, a module-level variable, a `useRef`) that holds a value derivable from other state or props on every render.

**Fix:** Replace with a derived `const` computed inline, or `useMemo` if the computation is expensive.

### 5. Over-Engineering

A complex pattern (factory, strategy, dynamic dispatch, registry) used where a simple conditional or direct call would do.

**Signal:** The pattern adds indirection without enabling extension — nothing is actually being varied across callers.

**Fix:** Replace with the direct, simple implementation.

### 6. Inefficient Data Operations

| Pattern | Fix |
|---|---|
| `Array.find()` or `Array.filter()` inside a loop (O(n²)) | Build a `Map` before the loop |
| `JSON.parse(JSON.stringify(x))` for deep clone | Use `structuredClone(x)` |
| Multiple `.filter().map()` passes over the same array | Combine into one `.reduce()` or single-pass loop |
| Repeated identical computations inside a render or loop body | Hoist above the loop or memoize |

Only flag if the inefficiency is in a hot path or on a meaningfully large dataset. Do not flag theoretical perf issues in cold paths.

---

## Gate Criteria

Verify all of the following before accepting each edit:

| Check | Pass condition |
|---|---|
| Same behaviour | Simplified version produces the same outputs for all inputs |
| No new dependencies | No new import or package introduced |
| No scope creep | Edit touches only the identified issue, not surrounding code |
| More readable | Simplified version is easier to follow, not just shorter |
| No type errors | No obvious TS errors at affected call sites |

If any check fails, revert and log the issue as deferred.
