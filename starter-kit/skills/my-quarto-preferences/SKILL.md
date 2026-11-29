---
name: my-quarto-preferences
description: Personal rules for writing and editing Quarto (.qmd) documents and projects. Use alongside the quarto-authoring skill whenever creating or changing Quarto files.
---

# My Quarto preferences

## Always

- Write Quarto source (`.qmd`). Never write the final HTML, LaTeX or Word file directly.
- Put chunk options in `#|` comments inside the cell.
- Give every figure and table a `label` (`fig-` / `tbl-`), a caption, and alt text (`fig-alt`).
- Compute numbers in code or inline code. Never type results into the text.
- Only cite keys that exist in the project's `.bib` file. If a reference is missing, say so. Don't invent one.
- Don't change `_quarto.yml`, `_brand.yml` or templates unless asked.
- After editing, render (`quarto render <file>`) and fix errors, if you can run commands.

## My style

<!-- Workshop exercise: replace these with your own rules -->

- Australian English spelling.
- Sentence case for headings.
- Short paragraphs; one idea each.
- Prefer Typst for PDF output.
