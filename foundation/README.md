# <Name>

A CNS (Central Nervous System): one folder that tells any AI agent what is here, what the rules are and where things stand. New here? Open `START-HERE.txt`.

## What each file is for

| File | Holds |
|---|---|
| `AGENTS.md` | Where to go for each task. The agent reads this first |
| `NON-NEGOTIABLES.md` | The rules it must always follow |
| `CONTEXT.md` | What is in this folder, which systems hold what, and who may see what |
| `memory.md` | Where things stand, for the next session |
| `tasks.md` | What is left to do |
| `decisions.md` | Choices already made, and how you like to work |
| `gotchas.md` | Mistakes not to repeat |
| `DEVLOG.md` | What happened, by date |
| `file-guide.md` | How the agent decides which file something goes in |
| `skills/` | The agent's routines, written as steps |
| `sources/` | The original documents the pages were written from |
| `cns.json` | Who may see what, again, in a form programs can read |

What you know lives in areas: one folder for each part of it, worked out with you during set-up. Work you do again and again gets a folder that says how it runs, stage by stage. A one-off piece of work gets a project folder. Each has its own `CONTEXT.md`. Everything works from these files alone.

The parts marked "Foundation" in `AGENTS.md` and `NON-NEGOTIABLES.md`, the skills that came with this folder and `file-guide.md` are the base, which can be improved later. Everything else is yours: add, rename and change it as you like. To change how your folders are laid out, ask: "The way we work has changed."

Works with any AI agent that can open a folder and change the files in it.

## Credit

The method underneath is the Model Workspace Protocol (MWP), also called the Interpretable Context Methodology (ICM), created by Jake Van Clief and David McDermott: the [paper](https://arxiv.org/abs/2603.16021) and [their project](https://github.com/RinDig/Interpretable-Context-Methodology). Pecuvate built this folder and its routines on top of it. This is Pecuvate's own version, so any mistakes in it are ours, not theirs.

Free to use, change and share (MIT licence).
