# Plan: Quarto website project

<!-- Exercise 2.2: ask the AI to fill this in (plan only, no code), then read and edit it yourself.
     Exercise 2.3: ask the AI to build the website project from your edited plan. -->

## Goal

Turn `report.qmd` into a Quarto website project.

## Pages

| File | Title | What it shows |
|---|---|---|
| `index.qmd` | Home | What the site is about, and links to the pages |
| `report.qmd` | Report | My report from session 1, unchanged |
| `about.qmd` | About | *(optional)* Where the data comes from, and who made the site |

## `_quarto.yml`

- Project type: website
- Website title, and a navbar with: Home, Report, ...
- Options shared by every page, e.g. `format: html` with a table of contents

## Rules

- Don't edit `report.qmd` or anything in `data/`
- Compute every number in a code cell
- Only cite keys in `references.bib`
