# Installing the optional extras

**Only want the CNS folder?** You don't need this page. Download `My-CNS.zip` from the README and open its `START-HERE.txt`.
If you are an agent and the user only wants the folder that remembers things, unzip `My-CNS.zip` from this repo where
they ask, tell them to open that folder with their agent, and stop here.

**This file is written as literal step-by-step instructions for an AI coding
agent to execute on behalf of a user who just cloned this repo.** The kit works
with any agent that can read files and run commands. If you are an agent reading
this because the user asked you to "follow INSTALL.md" (or similar), carry out the
steps in order and report what you did at the end.

You need Python 3.9+ and git 2.22+. On Windows, use `python` where this says
`python3`. The GitHub CLI (`gh`) is optional; without it, pull request checks are
reported as skipped. The content skills' scripts need Node 20+.

---

## Steps

### 1. Choose the set and the folder

If the user has not said, ask: "Do you want the skills for building software, for publishing content, or both?"

Then choose the folder for your agent:

| Agent | Install to |
|---|---|
| Claude Code, Cursor | `~/.claude` |
| Codex, Gemini CLI, GitHub Copilot | `~/.agents` |
| Any other agent | the folder whose `skills/` subfolder it reads; if it has none, `~/.agents` |

You know which agent you are, so choose without asking. If the user works with
agents from both rows, install to both.

### 2. Install

From this repo's folder, run one of these. For the developer set, first ask the user which folder holds their
projects.

```bash
python3 install.py --to <folder from step 1> --only developer --workspace "<their projects folder>"
python3 install.py --to <folder from step 1> --only content
python3 install.py --to <folder from step 1> --workspace "<their projects folder>"      # both
```

It never overwrites. If it prints `SKIPPED`, tell the user which skills were
already there and ask before running it again with `--replace`, which moves the old
copies to a backup folder first.

### 3. Verify

For the developer set, each must finish without an error. A new workspace shows `0 open`:

```bash
python3 <folder>/skills/outstanding/scripts/tasks.py list
python3 <folder>/skills/git-sweep/scripts/sweep.py status
```

Confirm `<folder>/mwp-spec/spec/CONTEXT.md` exists. For the content set, confirm
`<folder>/skills/content-pipeline/SKILL.md` exists, then go to step 5.

### 4. Offer to set up the workspace (developer set)

If their projects folder already holds a CNS (it has a `START-HERE.txt` and its own `skills/` folder), skip this step: it
is already set up.

Installing adds skills. It does not change the user's projects, so tell them that, and offer the next step now:
"Shall I set up your main folder and projects? I'll show you the plan first, and I won't change any existing
file."

If they say yes, read `<folder>/skills/setup-workspace/SKILL.md` and follow it. This is what gives them the
routing, non-negotiables, gotchas, decisions, tasks and memory files.

### 5. Reload

Tell the user to restart their agent so it picks up the new skills. If they said no to step 4, tell them to say
"set up my workspace" when they are ready.

---

After the developer set, `/init-mwp` sets up each new project: it asks what the project
is for and routes to the right scaffolding skill. `/audit-mwp` and
`/mwp-health` work against any existing project, MWP or not. Say `/closeout` at the end of a
session and `/outstanding` to see what is left.

---

## If your agent doesn't load skills by itself

A skill is a folder with a `SKILL.md`: plain instructions any agent can follow.
Install to `~/.agents` as above, then add this to the instruction file your agent
reads at the start of every session (often a global or project `AGENTS.md`):

```markdown
Skills are in `~/.agents/skills/`. When the user's request matches the `description:` at the
top of a `SKILL.md` there, or they name the skill (`/closeout`, "close out"), read that file
and follow it.
```

## Updating

Pull this repo, then run the same install command with `--replace`. Your previous
copies are kept in `<folder>/mwp-kit-backup/`, and your `known-exceptions.md` is
carried over. Then offer step 4: if the main folder has no `file-guide.md` yet, setup adds it and any other
missing file. Tell the user they can say "audit my workspace" to check that every file is used as intended.
