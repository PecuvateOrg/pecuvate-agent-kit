# Instruction Style — how a line in an agent-loaded file is written

Applies to every file an agent loads as instructions: `AGENTS.md`, `NON-NEGOTIABLES.md`,
`CONTEXT.md`, `SKILL.md`, and text a hook injects. Where a rule *belongs* is
[agent-behaviour.md §1](./agent-behaviour.md); this file governs how the line *reads* once it is there.

Checked by `tools/lint-instructions.py`. Measured by the routing probe (§7).

---

## 1. Why

An agent acts on a line when the line matches what it is about to do. It reads a description
as background and moves on. Measured 2026-11-29: files that only *describe* reading order were
read in 3–9% of real sessions; routing rows that name a task and a path were followed.

Measured 2026-11-30 after the rewrite (3 fresh-session probes on the moments real sessions miss
most): every probe read `NON-NEGOTIABLES.md` first, read `capabilities.md` before planning an owner
step (real-session baseline: 45% never did), and reached the secrets guide and tool-access card through
their routing rows. Every file choice traced to a quoted trigger line. The one instruction all three
skipped was a prose "Session Start: read X, read Y" list: a list with no trigger is treated as optional.

Write every instruction so the agent can match it to a moment and act on it without
interpretation. Never write a "read these at start" list: make each item a routing row or a
`Before <action>` rule, or have a hook deliver it.

## 2. The pattern

```
<TRIGGER>, <VERB> <EXACT OBJECT>[ — <one-clause reason>].
```

- `Before git push, read docs/git.md — other sessions share these repos.`
- `When a task names a credential, run inject-secrets.sh <KEY>. Never open a file to find one.`
- `If the repo is public, write its DEVLOG in workspace-docs/<repo>/, not in the repo.`

A table row is the same pattern in columns: **Task** = trigger, **Go to / Read first** = object,
and the verb is implied by the heading. Keep headings as verbs where possible (`Read first`, `Run`).

## 3. The wordlist

### Triggers — open the line with one

| Word | Use for |
|---|---|
| `Before <action>` | A check that must precede a tool call or step (strongest: it names the moment) |
| `When <event>` / `When a task <does X>` | A situation the agent will recognise in the request |
| `If <condition>` | A branch on something the agent can test (a file exists, a repo is public) |
| `After <action>` | Follow-up duties (commit, closeout, verify) |
| `On <event>` | Hook/session moments (`On session start`) |

Name the trigger in the agent's terms: the command it will type (`git push`, `aws`, `netlify`),
the file it will touch, or the words the user will say. `Before deploying` matches less often
than `Before netlify deploy or git push to main`.

### Verbs — the action, directly after the trigger

`read` · `run` · `use` · `go to` · `open` · `ask` · `stop` · `refuse` · `write` · `commit` ·
`check` (only with an exact target: `check X with <command>`) · `route to` · `report`.

Prefer the verb that names a tool action. `read X` beats `refer to X`; `run X` beats `use X` for scripts.

### Polarity — use sparingly, so each one keeps its weight

| Word | Meaning | Ceiling |
|---|---|---|
| `Never` | Hard prohibition | Rules that cause damage when broken |
| `Always` | Unconditional duty | Same; prefer a trigger instead (`Before X, always…` → `Before X, …`) |
| `Only` | Restricts scope (`Use X only for…`) | Free |
| `not` / `instead` | Redirect (`use X, not Y`) | Free — pair every prohibition with the alternative |

**Bold** marks the one rule per section that must not be missed. ALL CAPS, `CRITICAL`,
`IMPORTANT`, ⚠️ and 🔴: at most one per file. Every extra one lowers the weight of the rest.

### Words that turn an instruction into background — remove or rewrite

| Form | Why it fails | Rewrite |
|---|---|---|
| `consider`, `you may want to`, `where possible`, `try to`, `ideally` | Reads as optional | State the trigger and the verb, or delete |
| `see X`, `refer to X`, `for more, X` | No moment, no duty | `When <task>, read X` |
| `X is …` / `X contains …` (description) | Information, not action | Keep only if the next clause is an action; else move to README |
| `relevant`, `appropriate`, `as needed` | Agent decides it already knows | Name the exact file/command |
| Dates and history (`moved 2026-…`, `was Sanity`, `retired`, `replaced`) | Background; costs tokens every load | Move to `DEVLOG.md` or `decisions.md` |
| `Note that`, `Please`, `It is important to` | Filler | Delete |

## 4. What a loaded file carries, and what moves out

| Keep in AGENTS.md / NON-NEGOTIABLES.md | Move out |
|---|---|
| Triggered instructions (§2) | Why a rule exists beyond one clause → `decisions.md` |
| Routing rows: task → path → read first | History, dates, renames → `DEVLOG.md` |
| Facts the agent needs to *act* (a repo is public, a path is the only source) | Descriptions of what a project is → `README.md` or the CNS |
| | Lookup data an agent needs rarely (repo maps, inventories) → a registry file, routed by one row |
| | Rules already stated elsewhere → one pointer row |

## 5. Which file carries what

| File | Carries | Nothing else |
|---|---|---|
| `AGENTS.md` | Routing only: task → go to → read first. First row: `Before any work here` → `NON-NEGOTIABLES.md` | No rules, no fact tables |
| `NON-NEGOTIABLES.md` | Every rule (§2 pattern), most damaging first, grouped by moment (Before acting, Secrets, Git…) | No routing |
| The owner's `CONTEXT.md` (e.g. a knowledge base's own `CONTEXT.md`) | Reference tables: question → page | Routed to by one `AGENTS.md` row |

Keep the `NON-NEGOTIABLES.md` row even where a hook delivers the file: workspaces without our hooks rely on it.
Inside each file, the agent attends most to the top lines. Put the costly misses there.

## 6. Ceiling

Text outside tables should fit in about 3 KB. Routing tables may be as long as routing needs, because
each row is a trigger. Lookup tables (repo maps, inventories) are not routing: move them to a
registry and route to them with one rule. Ceilings per layer: [principles.md](./principles.md).

## 7. Testing a rewrite

1. **Before** editing, run the routing probe: 2–4 cold questions per file, each answerable only
   by following that file, asked to a fresh agent that reports every file it opened and the line
   that sent it there.
2. Rewrite to this spec. Run `lint-instructions.py <file>` until clean.
3. Ask the same questions again. Score: correct answer, files opened, wrong turns, and the
   share of choices attributed to an instruction line rather than own judgement.
4. Record the scores in your workspace's reports folder.
