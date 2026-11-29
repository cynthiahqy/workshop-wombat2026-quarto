# Track B: bring your own document

Convert a document you actually write into Quarto.

## 1. Convert with a tool first

Quarto includes Pandoc, which converts most formats for free:

```bash
quarto pandoc mydoc.docx -t markdown -o mydoc.qmd   # Word
quarto pandoc mydoc.tex  -t markdown -o mydoc.qmd   # LaTeX
quarto convert mynotebook.ipynb                     # Jupyter
```

R Markdown: rename `.Rmd` to `.qmd` and ask the AI to update the syntax (Posit's skill has a migration guide).
PDF: there's no reliable converter, so the AI does more and you need to check more.

## 2. Let the AI tidy up

Attach the skills and use the [prompt template](../../starter-kit/prompt-template.md). Ask it to:

- add a YAML header for your target format;
- fix headings and lists;
- turn pasted numbers and tables into code where you have the data;
- turn references into `@keys` (add them to a `.bib` yourself, from DOIs or Zotero).

## 3. Render, read, repeat

```bash
quarto render mydoc.qmd --to html
quarto render mydoc.qmd --to typst
```

**Keep it non-confidential.** Only paste things you're allowed to share with the AI tool you're using.
