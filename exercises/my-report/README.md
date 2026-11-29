# Your TidyTuesday report

You'll build a report on a [TidyTuesday](https://github.com/rfordatascience/tidytuesday) dataset of your choice. In session 1 you render it, edit it and fix it yourself. In session 2, AI helps you turn it into a small website.

## 1. Pick a dataset

Any week works. Pick something **small and tidy**: this workshop is about publishing, not data cleaning. Some suggestions:

| Week | Dataset | Why |
|---|---|---|
| 2025-09-02 | Australian Frogs | Very Australian 🐸 |
| 2025-05-20 | Water Quality at Sydney Beaches | Also very Australian |
| 2025-07-29 | What have we been watching on Netflix? | Films and TV |
| 2025-02-04 | The Simpsons | Episodes, characters, ratings |
| 2025-08-26 | Billboard Hot 100 Number Ones | Music, like Eurovision |
| 2026-02-10 | 2026 Winter Olympics | Recent, medals by country |
| 2026-09-08 | The Cappuccino Index | Prices across cities |
| 2026-06-02 | European Parenting Leave Policies | Policy data |
| 2026-10-20 | Which College Majors Are Safest From AI? | On theme |

Browse all weeks: [2025](https://github.com/rfordatascience/tidytuesday/tree/main/data/2025) · [2026](https://github.com/rfordatascience/tidytuesday/tree/main/data/2026)

Can't decide? Use the Eurovision demo (`../demo-eurovision/`).

## 2. Download it (before the workshop, Wi-Fi can be slow)

Each week's page has a **README** with download code and a data dictionary. Copy the CSV link(s) and save them into `data/`:

**R**

```r
download.file("PASTE-CSV-URL", "data/my-data.csv")
```

**Python**

```python
import pandas as pd
pd.read_csv("PASTE-CSV-URL").to_csv("data/my-data.csv", index=False)
```

Also save the week's README as `data/README.md`. It's the perfect context to give the AI in session 2.

## 3. Set up the template

- Delete the report file for the language you're **not** using (`report.qmd` = R, `report-py.qmd` = Python).
- Change `data/YOUR-FILE.csv` in the setup cell to your file name.

## Files

- `report.qmd` / `report-py.qmd`: your report (exercises 1.1 and 1.2)
- `references.bib`: add your dataset's entry (stretch, exercise 1.2)
- `add-later/_quarto.yml`: copy in to make a website project (exercise 1.4, or session 2)
- `add-later/plan.md`: plan for your website (exercise 2.2)
- `add-later/_brand.yml`: optional, if you want to brand your site
