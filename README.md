# Pecuvate CNS

## About

### What it is
A folder that gives your AI a memory and a way of working. CNS stands for Central Nervous System: one place that tells an AI agent what you are doing, how you like things done, and what is left to do.

### What it's for
Anyone who uses an AI agent and is tired of explaining everything again each time. You don't need a business, a technical background or any coding.

### How it works
It is a set of ordinary text files. The first time, your AI reads what you already have, asks what is missing, looks up how your kind of work usually runs, and suggests folders to suit you. It builds nothing until you say yes. After that, it reads the files at the start of each session, follows the routines in them, and writes down where you got to at the end. There is nothing to install.

## Get it

1. **[Download My-CNS.zip](https://github.com/PecuvateOrg/pecuvate-agent-kit/raw/main/My-CNS.zip)** and unzip it somewhere you will keep it, such as Documents.
2. Open your AI app and give it the folder to work in: the one with `START-HERE` directly inside it. Look for "Open folder" or "Add folder". (Unzipping on Windows can put a folder inside a folder; choose the inner one.)
3. Type: **Read AGENTS.md in this folder, then set me up.**

The same steps, and what to do after the first day, are in `START-HERE.txt` inside the folder.

## Which AI does it work with?

Any AI app that can open a folder on your computer and change the files in it, whoever makes it. For example: the ChatGPT desktop app, the Claude desktop app, or VS Code with GitHub Copilot. Some need a paid plan. An ordinary chat window can't do it.

The folder is plain text and belongs to you, so you can open it in a different app later and carry on.

## What you can say to it

Start each time with "Read AGENTS.md in this folder", then:

| When you want to | Say |
|---|---|
| Have it remember something | "Remember that…" |
| Start something new | "Add a project for…" |
| See what is left to do | "What's outstanding?" |
| Keep a document | "File this." |
| Know the next step in work you repeat | "What happens next with…" |
| Make something a routine | "Make this a routine." |
| Finish for the day | "Close out" |

You can look through every file in [`foundation/`](./foundation/) before you download it.

## Is it private?

The files stay on your computer. What your AI reads from them goes to the AI company you use, as in any chat. The routines tell your AI never to store passwords, PINs or bank logins. If you set it up for work, it searches the web for how that kind of work runs. It is told to leave out your name, your business and your clients.

## How far it has been tested

This is new. We tested set-up with Anthropic's Claude, using invented people and businesses. An earlier version was also tested with OpenAI's Codex, for set-up, everyday use and closing out. No real person has set one up yet. We have not yet tested it inside the desktop apps, on Mac or Windows, or with other AI. If something doesn't work, please [tell us](https://github.com/PecuvateOrg/pecuvate-agent-kit/issues).

---

## Optional extras

The folder above is complete by itself. These are extra skills for two kinds of work. A skill is a written routine your AI follows when you ask for it.

| Set | For | Needs |
|---|---|---|
| **Developer** | people building software across several projects | Python 3.9+, git, a coding agent |
| **Content** | people publishing articles and social posts | Python 3.9+ to install, Node 20+ to post |

To add a set, clone this repo and ask your AI coding agent to follow [`INSTALL.md`](./INSTALL.md). It works with any agent that can read files and run commands, including Claude Code, Codex, Gemini CLI, Cursor and GitHub Copilot.

<details>
<summary><b>What is in the developer set</b> (19 skills)</summary>

**Project structure**

| Skill | What it does |
|---|---|
| `/setup-workspace` | Puts ready-written routing, non-negotiables, gotchas, decisions, tasks, memory and DEVLOG files in your main folder and each project, without changing anything that exists |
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

**Working sessions**

| Skill | What it does |
|---|---|
| `/closeout` | Writes each touched project's DEVLOG, compresses old entries, updates memory and tasks, checks git, cleans up, and says whether the session is safe to close |
| `/outstanding` | Lists open work across every project from one `tasks.md` per project, plus open pull requests and follow-ups nobody recorded |
| `/git-sweep` | Git status, previewed push, or a one-file commit across every repo in your workspace |

**Everyday work**

| Skill | What it does |
|---|---|
| `/review-pr` | Reviews a pull request or branch for bugs and missed cases |
| `/review-security` | Checks a change for exposed secrets, missing access checks and injection |
| `/simplify` | Finds duplication and over-engineering in changed code, and fixes what you agree to |
| `/check-cli` | Looks for a tool's built-in command before building one by hand |
| `/new-skill` | Turns a process worth repeating into a skill |

They ask before pushing or deleting unless your own workspace rules say otherwise.

</details>

<details>
<summary><b>What is in the content set</b> (2 skills)</summary>

One long-form piece becomes every platform post. You write and approve; the agent prepares, adapts and publishes straight to your own accounts, with no scheduling service in between.

| Skill | What it does |
|---|---|
| `/content-pipeline` | Sets up and runs a blog-first pipeline: stage folders, brand files, who does what, the weekly cycle |
| `/social-connect` | Connects your own LinkedIn (profile + company Page), X, YouTube, TikTok and Instagram for direct posting — no scheduler service. One playbook per platform (app setup, reviews, form answers, known errors), a setup tracker, and a dry-run-first post command |

</details>

## Credit: the method behind it

This is built on the **Model Workspace Protocol (MWP)**, also called the **Interpretable Context Methodology (ICM)**, created by **Jake Van Clief and David McDermott**. Their idea is that ordinary folders and text files can tell an AI what to do and when, with no complicated software in between.

- Read their paper: [Interpretable Context Methodology](https://arxiv.org/abs/2603.16021)
- See their project: [RinDig/Interpretable-Context-Methodology](https://github.com/RinDig/Interpretable-Context-Methodology)

Pecuvate added the ready-made folder, its routines and the extra skills. [`mwp-spec/`](./mwp-spec/CONTEXT.md) is our own edition of the method, so any mistakes in it are ours, not theirs. Licences: [third-party notices](./THIRD-PARTY-NOTICES.md).

## Contributing

Contributions are welcome: fork the repo, create a branch, and open a pull request against `main`. `foundation/` and `My-CNS.zip` are generated from our own copy, so for those please open an issue describing the change. If you propose a change to the MWP spec (`mwp-spec/spec/`), explain the problem the current wording causes in practice.

## License

MIT. See [LICENSE](./LICENSE).
