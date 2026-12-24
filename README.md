# PecuvateAgentKit

## About

### What it is
A public collection of AI coding agent skills that Pecuvate built and uses itself, made generic so anyone can use them. The first family is MWP — the Model Workspace Protocol.

### What it's for
To share working tools, not theory: skills proven on real projects, without the internal names and paths they were first written against.

### How it works
Each family of skills installs into your own agent's setup (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others) and works standalone. See *Installing* below.

A growing public collection of Pecuvate's AI agent skills. **MWP is the
first family shipped.**

PecuvateAgentKit exists so skills built and used internally at Pecuvate can be
shared with anyone using an AI coding agent, without dragging along the internal
paths, company names, and workspace-specific assumptions those skills were
originally written against. Each family in this repo has been genericized so
it works standalone in your own environment.

---

## What's in this repo

```
skills/mwp/     11 skills implementing the Model Workspace Protocol (MWP) —
                a structure for organising a project's files so an AI coding
                agent loads only the context a given task actually needs.

skills/session/ 3 skills for running a working session across projects: close out,
                see what is outstanding, and check every repo's git state.

skills/workflow/ 5 skills for everyday work: review a change, check its security,
                simplify it, find a tool's built-in command, and write a new skill.

skills/content/ 2 skills for a blog-first content pipeline: one article becomes
                every platform post, the agent prepares and publishes, the
                person only approves (and records, if they use video).

mwp-spec/       The standard those skills implement: the normative spec,
                the conformance checklist an audit runs against, and the
                file templates the scaffolding skills generate from.
```

The MWP skills:

| Skill | What it does |
|---|---|
| `/setup-workspace` | **Start here.** Puts ready-written routing, non-negotiables, gotchas, decisions, tasks, memory and DEVLOG files in your main folder and each project, without changing anything that exists |
| `/init-mwp` | Routes a new project to the right type-specific init skill |
| `/init-mwp-developer` | Scaffolds a web app / developer project (Next.js, TypeScript, Netlify) |
| `/init-mwp-automation` | Scaffolds an automation / workflow / integration project |
| `/init-mwp-cms` | Scaffolds a CMS / content backend project (Sanity) |
| `/init-mwp-content` | Scaffolds a content creator project (video, written, social) |
| `/init-mwp-hub` | Scaffolds a parent hub workspace that owns other project repos |
| `/init-mwp-tool` | Scaffolds a Claude Code skill or developer tool project |
| `/audit-mwp` | Checks that every file holds what it should, in one project or all of them, then offers to move what is misplaced |
| `/update-mwp` | Updates MWP files when a project's structure changes |
| `/mwp-health` | Workspace-wide MWP compliance scanner — PASS/WARN/FAIL plus a migration plan |

### The session family

MWP gives each project its files. These skills keep them current at the end of every
working session. Install all three together; they share scripts (Python 3.9+, git, and
optionally the GitHub CLI).

| Skill | What it does |
|---|---|
| `/closeout` | Writes each touched project's DEVLOG, compresses old entries, updates memory and tasks, checks git, cleans up, and says whether the session is safe to close |
| `/outstanding` | Lists open work across every project from one `tasks.md` per project, plus open pull requests and follow-ups nobody recorded |
| `/git-sweep` | Git status, previewed push, or a one-file commit across every repo in your workspace |

They ask before pushing or deleting unless your own workspace rules say otherwise.

### The workflow family

| Skill | What it does |
|---|---|
| `/review-pr` | Reviews a pull request or branch for bugs and missed cases |
| `/review-security` | Checks a change for exposed secrets, missing access checks and injection |
| `/simplify` | Finds duplication and over-engineering in changed code, and fixes what you agree to |
| `/check-cli` | Looks for a tool's built-in command before building one by hand |
| `/new-skill` | Turns a process worth repeating into a skill |

### The content family: Content Creator Kit

A tool for content creators to manage their content **locally, with an AI
agent, using the ICM / MWP folder model**. One long-form piece becomes every
platform post: the creator writes and approves, and the agent prepares,
adapts and publishes. Publishing goes straight to the creator's own LinkedIn,
X, YouTube, TikTok and Instagram accounts, with no scheduling service in between. Built and proven on
Pecuvate's own publishing before being shared here.


| Skill | What it does |
|---|---|
| `/content-pipeline` | Sets up and runs a blog-first pipeline: stage folders, brand files, who does what, the weekly cycle |
| `/social-connect` | Connects your own LinkedIn (profile + company Page), X, YouTube, TikTok and Instagram for direct posting — no scheduler service. One playbook per platform (app setup, reviews, form answers, known errors), a setup tracker, and a dry-run-first post command |

For what MWP actually is and why it's structured this way, read
[`mwp-spec/CONTEXT.md`](./mwp-spec/CONTEXT.md) — that's the entry point into
the standard itself.

---

## Installing

1. Clone this repo.
2. Ask your AI coding agent to follow [`INSTALL.md`](./INSTALL.md).

It works with any agent that can read files and run commands, including Claude Code,
Codex, Gemini CLI, Cursor and GitHub Copilot. `INSTALL.md` tells the agent where its
own skills folder is; there is nothing to copy by hand.

---

## License

MIT. See [LICENSE](./LICENSE).

---

## Contributing

Contributions are welcome. Fork the repo, create a branch, and open a pull
request against `main`. If you're proposing a change to the MWP spec itself
(anything under `mwp-spec/spec/`), explain the problem the current wording
causes in practice — the spec favours one clearly-stated rule per concept over
convenience, so a change needs to earn its place the same way the existing
rules did.
