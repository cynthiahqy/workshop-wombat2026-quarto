# Review practice: what the AI gave me

A small website an AI wrote about Eurovision votes. It renders. It still has **five problems**.

Use this if your own AI output looked clean, or if you fell behind in "Build the website".

1. Render it: `quarto preview`
2. Read `_quarto.yml`, `index.qmd`, `votes.qmd` (Python: `votes-py.qmd`) and `references.bib`
3. Find the five problems. For each one, ask: is this checkable? Is there a built-in way?
4. Fix two of them, then render again

Python users: in `_quarto.yml`, swap `votes.qmd` for `votes-py.qmd` (in `render` and in the navbar).

Hints: one each in `_quarto.yml`, `index.qmd` and `references.bib`, and two in the votes page.
