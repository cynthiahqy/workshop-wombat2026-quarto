# Debugging: fix the broken files

Each file here is broken in one way. Make it render.

Work through them in order. For each one:

1. Render it: `quarto render broken-yaml.qmd` (or the Preview button in Positron)
2. Read the error. Which stage failed: reading the YAML, running the code, or making the output?
3. Change **one** thing
4. Render again

| File | What's broken |
|---|---|
| `broken-yaml.qmd` | won't render |
| `missing-package.qmd` | won't render |
| `bad-path.qmd` | won't render |
| *Stretch:* `crossref.qmd` | renders, but something is wrong |

Stuck? Run `quarto check` to see whether Quarto can find R at all.
