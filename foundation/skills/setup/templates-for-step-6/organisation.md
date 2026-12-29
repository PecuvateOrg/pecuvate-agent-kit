# Organisation

What a company, charity, club or CIC knows about itself. It has no stages of work: take those from another template or design them (`../structure.md` § Design).

## Areas of knowledge

When you use this template, use all five with these names and levels, even one that has nothing in it yet: they work as a set, and other tools know them. Pages inside them are yours to work out. If the five do not suit the organisation, design areas instead of bending these.

| Folder | Say to them | Holds | Level |
|---|---|---|---|
| `identity/` | Who you are | story, founders, purpose, values, brand and voice | `public` |
| `offer/` | What you offer | services, products, prices, places, how to buy or book, what people ask most | `public` |
| `growth/` | How you grow | funding, goals, results, partners, supporters and main customers | `partner` |
| `operations/` | How you run | how the work is done, who does what, equipment, suppliers, payments, who to contact for what | `partner` |
| `governance/` | How you're controlled | legal form, who decides, board and officers, policies, filings, finance, pay | `exec` |

`cns.json` is then:

```json
{ "kind": "organisation", "workspaces": { "identity": "public", "offer": "public", "growth": "partner", "operations": "partner", "governance": "exec" } }
```

A detail that is public by law (a director's name on the company register) needs no yes.

## Check nothing is missing

Before proposing, look for each of these in what you have read and been told. Ask, in one message, only for those that nothing answers and that matter to them.

| Heading | Look for |
|---|---|
| 1. What you do, and what you offer | what it does and for whom, in a sentence · why it exists and who founded it · each service or product · where it happens · anything planned but not launched |
| 2. Who does what, and who decides | the key people and what each looks after · legal form · what needs the owner's or the board's approval · who to contact for what |
| 3. Where the money comes from, and what things cost | sales, grants, donors, investors · each price, and how people buy or book |
| 4. What you are working towards | goals for the next year · results so far, with figures · what gets in the way |
| 5. Which system or folder holds the real version of things | bookings, jobs, payments, accounts, email, files |
| 6. What people ask you most, and the answer | the usual questions · words that are theirs and outsiders would not know |
| 7. What someone new would get wrong | the things done every week or month that must go right · what only one person knows · who may stop, start or sign off work |
| 8. What must stay private | policies they have (privacy, safeguarding, safety, terms) · regular filings and deadlines · past decisions someone will wonder about |
