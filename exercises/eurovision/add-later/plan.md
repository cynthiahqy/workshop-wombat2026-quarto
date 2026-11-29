# Plan: my website

<!-- Exercise 2.2. Fill this in before you ask the AI for anything.
     Then give it to the AI (an agent reads it from the folder; in a web chat, paste it). -->

## Audience

Who is this site for? What do they want to know?

## Data

- Files: `data/eurovision.csv` (results), `data/eurovision-votes.csv` (votes)
- Data dictionary: `data/README.md`

## Pages

| File | Title | What it shows |
|---|---|---|
| `index.qmd` | Home | What the site is about, and links to the pages |
| `report.qmd` | Report | My report from session 1 |
| `TODO.qmd` | TODO | One question about the data, answered with a figure |

Question ideas: Which countries give Australia the most points? Do juries and televoters agree? How have points totals changed over time? Do host countries do better?

## Navigation

Navbar with: Home, Report, ...

## Rules

- Don't edit `report.qmd` or anything in `data/`
- Compute every number in a code cell
- Only cite keys in `references.bib`
