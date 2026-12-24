---
name: init-mwp-cms
description: Scaffold an MWP project structure for a CMS or content backend project. Invoked by init-mwp when the project type is matched, or directly via /init-mwp-cms. Sets up the full 8-file MWP root (AGENTS.md, NON-NEGOTIABLES.md, CONTEXT.md, DEVLOG.md, agent-roles.md, skills.md, memory.md, README.md) plus workspace CONTEXT.md files for a Sanity CMS project.
---

**Before doing anything else:** confirm `~/.claude/mwp-spec/spec/CONTEXT.md` is readable. If it is not, stop and tell the user to finish the spec-install step in this repo's INSTALL.md — do not improvise MWP structure from memory.

Reference guide: `GUIDE.md` (same folder as this file)

Scaffold an MWP project structure for a CMS or content backend project.

## Canonical Scaffold

```
root/
├── AGENTS.md
├── AGENTS.md
├── CONTEXT.md
├── DEVLOG.md
├── agent-roles.md
├── skills.md
├── memory.md
├── README.md
├── schema/
│   └── CONTEXT.md
├── studio/
│   └── CONTEXT.md
└── queries/
    └── CONTEXT.md
```

Root contains MWP files only. Content models in schema/, Sanity studio config in studio/, GROQ queries in queries/.

## Steps

1. **Load the MWP spec.** Read `~/.claude/mwp-spec/spec/CONTEXT.md`. This governs all structural decisions.

2. **Load references.** If your workspace already has its own conventions docs for these concerns, follow them; otherwise use the sensible defaults below:
   - CMS — only applies if a CMS is actually in use for this project; skip otherwise. Sanity is the default CMS assumed below
   - Stack (if paired with a frontend) — match the existing stack already in the repo, or ask the user which to use for a new project
   - `~/.claude/mwp-spec/spec/file-set.md` — the required root file set (normative)
   - `~/.claude/mwp-spec/templates/` — the starting body for every file in that set
   - Documentation — at minimum a README plus an AGENTS.md per this spec's file-set rules; workspace practice only, for when to update each file once it exists

3. **Ask the user** (ask all at once):
   - What content types does this CMS manage? (list them)
   - Is this paired with a frontend project? If so, which one?
   - Are there any editorial workflows or role-based access requirements?
   - Any additional workspaces needed?

4. **Present the scaffold.** Show the canonical structure above. Ask: "Does this structure fit, or do you need any workspaces adjusted?"

5. **Generate files.** First create the full root set, ready-written, including `NON-NEGOTIABLES.md`, `gotchas.md`, `decisions.md` and `tasks.md`. It never changes a file that exists:

   ```bash
   python3 ~/.claude/skills/setup-workspace/scripts/scaffold.py project "<project folder>"
   ```

   Then replace every `[bracketed]` line and add what this project type needs, as below. Keep the starter's rules in `NON-NEGOTIABLES.md` and add to them:
   - **AGENTS.md** — three-part body from `~/.claude/mwp-spec/templates/AGENTS.md.template`: identity + first-read line, task table, facts. Naming conventions and file-placement rules go in NON-NEGOTIABLES.md
   - **CONTEXT.md** — what the CMS manages, workspace map, paired frontend (if any), known quirks
   - **DEVLOG.md** — single entry dated today: "Project scaffolded via /init-mwp-cms"
   - **agent-roles.md** — Agent roles, capabilities, boundaries, inputs/outputs, and handoffs
   - **skills.md** — from `~/.claude/mwp-spec/templates/skills.md.template`, empty of project-specific content until skills are added
   - **README.md** — using `README.md.template`: what the CMS manages, setup steps, env vars, deployment notes
   - **schema/CONTEXT.md** — content model definitions, field naming conventions, schema type relationships
   - **studio/CONTEXT.md** — Sanity studio configuration, desk structure, custom input components
   - **queries/CONTEXT.md** — GROQ queries, expected return shapes, query naming conventions
   - **memory.md** — current phase: "Initial setup complete"

6. **Report** every file created and its path.

## Stack Defaults
- CMS: Sanity
- Schema files: TypeScript
- Schema type names: PascalCase
- Field names: camelCase
- GROQ queries: documented with expected return shape

## Rules
- If invoked from an orchestration skill in your own setup with pre-gathered context (content types, frontend pairing, access requirements, workspaces confirmed), skip Step 3 and use that context directly for Steps 4–5.
- MWP structural principles always take priority.
- Root contains only AGENTS.md, NON-NEGOTIABLES.md, CONTEXT.md, DEVLOG.md, agent-roles.md, skills.md, memory.md, README.md, gotchas.md, decisions.md, and tasks.md.
- Generated AGENTS.md has the three parts (identity + first-read line, task table, facts). No CLAUDE.md or GEMINI.md is created.
- Generated agent-roles.md must use the role-registry template.
- If paired with a frontend, note the relationship in Cross-Workspace Flows in AGENTS.md.
