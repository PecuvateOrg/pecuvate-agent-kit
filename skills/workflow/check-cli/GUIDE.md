# check-cli — Check for native CLI subcommands before constructing manual ones

Before building a manual command to accomplish a task with a CLI tool, always check whether the tool has a native subcommand that does it. Native commands are shorter, safer, better maintained, and more readable than manually constructed equivalents.

---

## When to invoke

- You are about to construct a multi-step or complex CLI command manually
- Another skill's guide says "invoke check-cli before constructing manual commands"
- The user invokes `/check-cli` with a tool and task description
- You catch yourself building JSON payloads or chaining flags for something a CLI tool might handle natively

---

## How to check

Run the tool's help at the relevant category level:

| Tool | Check command |
|---|---|
| `netlify-cli` | `npx netlify-cli [category] --help` |
| `gh` | `gh [category] --help` |
| `aws` | `aws [service] help` |
| `supabase` | `supabase [category] --help` |
| Any other tool | `<tool> --help` then drill into the relevant subcommand group |

---

## Known native commands (common tasks)

| Tool | Task | Native command |
|---|---|---|
| `netlify-cli` | Import env vars from file | `npx netlify-cli env:import <file> --site <siteId>` |
| `netlify-cli` | Trigger a production deploy | `npx netlify-cli deploy --prod --site <siteId>` |
| `netlify-cli` | Check site status | `npx netlify-cli status --site <siteId>` |
| `gh` | Create a repo | `gh repo create` |
| `gh` | Create a pull request | `gh pr create` |
| `supabase` | Push local migrations | `supabase db push` |
| `aws` | Upload file to S3 | `aws s3 cp` |

---

## How other skills reference this

Add to the relevant section of your skill's GUIDE.md:

> Before constructing any manual CLI command for `<tool>`, invoke `check-cli` to verify no native subcommand exists.

---

## Why this matters

A hand-built JSON payload for setting environment variables is easy to get wrong when one import command does the same job. Native commands exist more often than assumed — always check first.
