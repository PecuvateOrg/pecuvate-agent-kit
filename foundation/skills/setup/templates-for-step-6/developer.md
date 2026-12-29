# Developer

For building and running software. Use one workflow folder for each product.

## Workflow folder: `<product>/`

| Stage | Folder | Comes in | What happens | Goes out | Who approves |
|---|---|---|---|---|---|
| Plan | `planning/` | a need or a fault | write what it must do and how; record choices | a short spec | the product's owner |
| Build | `src/` | the spec | write the code | a change ready to check | nobody |
| Check | `src/` | the change | tests, review, try it as a user would | a change that passed | the reviewer |
| Release | `ops/` | the passed change | put it live, be ready to undo it | a dated release note | the product's owner |
| Run | `ops/` | what is live | watch it, fix faults, back it up | faults, back to Plan | nobody |

`docs/` holds guides for people who use it. When the code already lives in its own folder or repository, leave it there: the workflow says where, and `src/` is not made.

Its `CONTEXT.md` also says what it is built with, how to run it, and how to name things.

## Areas of knowledge

Often none. Someone who sells the product: add `offer/` (`public`) and `business/` (`exec`).
