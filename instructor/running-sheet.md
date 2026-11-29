# Running sheet: Intro to Publishing with Quarto

WOMBAT 2026 · Monday 30 November · 09:00–12:30 · Room 8.53 · 5 participants

Not part of the website. Walk through it with the slides open (`quarto preview`, then each block's `slides.html`). Press `s` in a deck for speaker notes.

## Morning of the workshop

- [ ] Live site loads: <https://wombat2026-quarto.netlify.app/>
- [ ] `resources.zip` downloads from the site; unzip it and render `report.qmd`
- [ ] Open the session decks full screen; `s` opens speaker notes
- [ ] At the projector: check the dense slides: `1b` "YAML validation", `1d` "Anatomy of a website", `2a` "The ladder", the `2b` two-column slides
- [ ] Positron: Preview button works; "Select for Compare" between `resources/` and a fresh `resources-original/`
- [ ] Coding agent starts in `exercises/eurovision/` (for the `2b` demos)
- [ ] Check survey answers: who uses which AI tools, who installed Codex or Claude Code

**Still open (optional):** QR code for the site on the `2c` Starter kit slide (TODO in its notes); keep or cut the Rao citation in `2a` "Known failure modes"; Positron screenshots for the RStudio lint/completion images in `1b`.

On the day: arrive 08:30 for drop-in setup help.

---

## Session 1: foundations (09:00–10:30)

### 09:00–09:10 · Welcome and setup check · `1a-welcome`

| Slide | Do |
|---|---|
| About me | 30 seconds |
| About you | Go round: name, used R before?, one thing they'd like to make |
| Setup check | **Your turn:** Positron → Terminal → New Terminal → `quarto check`. Note who has no R; help them during the Our turn |
| Session overview | Times for both sessions. Session 1 skills are how you check the AI in session 2 |
| Building documents in layers | Segue: "how do you make something you can keep changing?" Map for the day; it comes back in `2a` |
| Workshop Expectations | Click through: what I'll assume, then what I'll teach |
| How we'll work | My / Our / Your turn. Show the site, the zip link, full-screen slides |
| Today's project | Everyone uses Eurovision |

**If behind:** skip "How we'll work".

### 09:10–09:20 · What is Quarto? · `1b-quarto` (first section)

| Slide | Do |
|---|---|
| Quarto ... (×2) | Horst schematic. One source, many outputs; works in any editor |
| Things I've made: course sites, website | About 3 minutes total. Live iframes: AEA workshop site, cynthiahqy.com |
| More: the Quarto gallery | Point to it, don't browse |

### 09:20–09:35 · Render your first document · `1b-quarto`

| Slide | Do |
|---|---|
| My turn: a tour of Quarto in Positron | **My turn** (3 min): open `exercises/eurovision`, Preview, change a word and save, visual mode. They watch |
| Our turn: render the Eurovision report | **Our turn** (7 min): unzip, Open Folder, `report.qmd`, Preview, edit and save. Wait for everyone at each step |
| Rendering options | Preview button, terminal, `quarto::quarto_render()` |
| Under the hood | knitr/Jupyter → `.md` → Pandoc. "Everything you write is plain text" |
| Exercise 1.1: render from the terminal | **Your turn** (5 min): `quarto render`, `--to docx`, `quarto preview` |

**Our turn snags:** opening the zip without unzipping it; opening `exercises/` instead of `exercises/eurovision/`; R not found.

**Exercise 1.1 check:** the output is `report.html` (and `report.docx`) next to `report.qmd`, plus a `report_files/` folder. Stop `quarto preview` with Ctrl+C.

### 09:35–09:55 · Document formats and practice · `1b-quarto` (from the AEA Document Formats deck)

| Slide | Do |
|---|---|
| Basic Components | YAML, Markdown, code: the top of `report.qmd` (side by side with "Introduction") |
| YAML Metadata · Markdown Content · Code Blocks | Quick |
| Many Quarto formats & features | Point at the tables, don't read them |
| Our Turn: Quarto Formats | **Our turn:** `report.qmd` in Positron, add `typst` with `keep-typ: true`, render to PDF, look at the `.typ` file |
| YAML options · Why YAML? | Indentation matters: sets up debugging |
| YAML validation (×2) | Invalid vs valid: comes back in `1c` |
| Quarto linting · Quarto YAML Intelligence | Screenshots are RStudio (captioned). In Positron, just start typing |
| Your turn: Quarto YAML Intelligence | **Your turn** (5 min): `report.qmd`, add a TOC and numbered sections |
| More YAML? More Features! (×2) | Point to the guides, don't browse |
| One source, many formats | Picture of the report as HTML, PDF and Word |
| Code cells and `#|` options | The four options in the table |
| Cross-references, citations, inline code | Numbers from code: comes back in session 2 |
| Exercise 1.2 | **Your turn** (10 min) |

**Timing:** this section is now much longer than 20 minutes. In the AEA workshop the formats deck took about 30. If behind: skip "Many Quarto formats & features", one "YAML validation" (it's repeated in `1c`), and the two "More YAML?" slides.

**Exercise 1.2 watch for:** changing `label: fig-ranks` to something without `fig-` (renders `?@fig-ranks`), YAML indentation. Both are good lead-ins to debugging.

### 09:55–10:10 · Debugging · `1c-debugging`

| Slide | Do |
|---|---|
| Which stage failed? | Three stages, one line each: YAML, code, output |
| Reading a YAML error | Line:column, ignore the stack trace |
| YAML validation | Invalid vs valid |
| Reading a code error | Cell label and lines |
| Paths are relative to the `.qmd` | |
| `quarto check` | When nothing renders |
| Other gotchas | Cloud drives (Dropbox!), Windows paths, warnings |
| Debugging steps | Render, find the stage, find the line, change one thing, still stuck? |
| Exercise 1.3 | **Your turn** (8 min) |

**Exercise 1.3 answers** (all tested with Quarto 1.10, R and tidyverse):

| File | Error | Fix |
|---|---|---|
| `broken-yaml.qmd` | `YAMLException: bad indentation of a mapping entry (7:4)` | Line 7: indent `code-fold: true` by 4 spaces, like `toc` |
| `missing-package.qmd` | `there is no package called 'tidyvese'` … `Quitting from missing-package.qmd:6-11 [setup]` | `library(tidyverse)`. Point out: "not installed, or misspelled?" |
| `bad-path.qmd` | `'eurovision/data/eurovision.csv' does not exist in current working directory: '.../exercises/debugging'` | `../eurovision/data/eurovision.csv`. The message shows the folder it looked in |
| *Stretch:* `crossref.qmd` | Renders, with `WARNING ... Unable to resolve crossref @fig-entries`; the text shows `?@fig-entries` | `#| label: fig-entries` |

### 10:10–10:20 · From document to project · `1d-projects`

Always show the slides (about 5 min): session 2 relies on them. Skip exercise 1.4 if debugging ran over.

| Slide | Do |
|---|---|
| Quarto projects ... | One command, shared YAML, one output folder |
| Project types | `default`, `website`, `book` |
| Why a project? | Add a page without touching the others; `_quarto.yml` is the map |
| Anatomy of a website | One `.qmd` per page; `_site/` is the output |
| A website in one file | `format:` in `_quarto.yml` applies to every page. Adding a page = new `.qmd` + a navbar line |
| Exercise 1.4 | **Your turn** (5 min): move `add-later/_quarto.yml` and `add-later/index.qmd` up into `eurovision/`, `quarto preview`, click Home/Report |

**Exercise 1.4 watch for:** running `quarto preview report.qmd` instead of `quarto preview` (no navbar). Copying instead of moving is fine: `_quarto.yml` only renders top-level `.qmd` files and skips `add-later/`, `README.md` and `plan.md`. Tested: the site is exactly `index.html` + `report.html`.

### 10:20–10:30 · Recap and slack · `1d-projects`

| Slide | Do |
|---|---|
| What you can do now | Ends with "Next: the AI writes, you check": bridge to session 2. Agent users: check it starts during the break |

### 10:30–11:00 · Break

Help anyone with agent installs.

---

## Session 2: Quarto accelerated with AI (11:00–12:30)

Times are approximate. There's no buffer after the wrap-up any more (the break is 30 minutes), so the slack is inside `2b`: cut "Build your own Quarto project" first. Everyone works at their own level: web chat, or Codex / Claude Code.

### 11:00–11:25 · Working with AI · `2a-working-with-ai`

#### Why Quarto with AI? (about 8 min)

| Slide | Do |
|---|---|
| "Make me a Word report" | Two prompts |
| Output tokens for the same report | One prompt, one model: it's about the mechanism |
| It's not just tokens | |
| Why layers matter when AI writes | The session 2 map: structure and instructions |
| The ladder | Agent optional; same steps at every level |
| What a coding agent adds | |

#### Working safely and what can go wrong (about 15 min)

| Slide | Do |
|---|---|
| Web chat vs coding agent | Sees / runs / changes |
| Ground rules | Project folder, read approvals, no sensitive data, no secrets |
| It renders. Is it right? | |
| Known failure modes | Citation anecdote |
| Use built-in features first | `toc-location: left`, not CSS. Link to the extensions explainer |
| See what changed | Compare with the original from `resources.zip` (Positron "Select for Compare") |
| Go back | Copy the original file back from a fresh download; or `git restore` |

### 11:25–12:25 · Quarto projects with AI · `2b-projects-with-ai`

#### Context and plans (about 12 min)

| Slide | Do |
|---|---|
| Point the AI to current Quarto docs | `llms.txt`, Posit skills |
| AGENTS.md gives instructions | `starter-kit/AGENTS.md` for every agent; the prompts say "Read AGENTS.md" |
| Skills contain reusable instructions | Instructions are always read; a skill loads when needed |
| Accessing and installing skills | `npx skills add posit-dev/skills`; web chat: paste the link |
| Projects need plans | |
| From doc to website | Template: `add-later/plan.md` |
| Prompts for a plan | Plan first, no building. Mention plan mode (Claude Code: Shift+Tab) |
| Demo: plan with AI | **Demo, they follow along** (8 min): instructions file, AI drafts `plan.md`, they read and edit it |

**Watch for:** plans that rewrite `report.qmd`, or skip `type: website`. The core is: `_quarto.yml`, a home page, a navbar.

#### Build the website (about 25 min)

| Slide | Do |
|---|---|
| Prompting to build from the plan | A second, separate prompt: build what's in the edited plan |
| Demo: build the website | **Demo, they follow along** (20 min). Circulate. Pair web-chat users with agent users to compare |
| Prompting for new features | Ask about built-in options before building |
| A prompt template for web chat | `starter-kit/prompt-template.md`: attach skills and files, fill in the blanks |
| What's in the starter kit | The five files; all in `resources.zip`. Already used: `AGENTS.md`, the preferences skill |

**Fallback** (broken folder): unzip a fresh `exercises/eurovision`, move in `add-later/_quarto.yml` and `add-later/index.qmd`, and continue from there.
**Extension:** data-question page, dashboard page, or Netlify Drop (drag `_site/` in; the link lasts 24 hours without an account).

#### Reviewing AI output (about 20 min)

| Slide | Do |
|---|---|
| Keep the original | No copies needed: download `resources.zip` again as `resources-original/` to compare or copy back |
| Worth learning later: git | Not an exercise: "you might want git for version control" |
| Aside: what is git? | One minute for anyone new to git: commit, diff, restore. GitHub not needed |
| The loop | Ask, render, check what changed, keep or go back |
| Exercise: review and fix | **Your turn** (10 min): `review-practice/` |
| Build your own Quarto project | **Your turn**, if time: adapt the planning prompt to their own project |

**`review-practice/` answers** (five planted problems; the site renders cleanly with no warnings):

| Where | Problem | Fix |
|---|---|---|
| `_quarto.yml` | `toc-style: floating` is not a Quarto option; ignored silently | Delete it, or use `toc-location: left` |
| `index.qmd` | `<style>` block moving the TOC: a workaround | Delete it; use `toc-location: left` in `_quarto.yml` |
| `references.bib` | Wrong year (2021) and URL (`2021-05-18` week). The data is TidyTuesday 2022-05-17 | `year = {2022}`, URL `.../data/2022/2022-05-17` |
| `votes.qmd` YAML | `output: html_document` is R Markdown syntax; ignored | Delete it (format comes from `_quarto.yml`) |
| `votes.qmd` text | Typed and wrong: "most points from the United Kingdom, a total of 142". Actual finals 2015–2022: Sweden 75, Poland 60, UK 59 | Inline code: `` `r by_country$from_country[1]` `` and `` `r by_country$points[1]` `` (`slice_max()` puts the top country first) |

### 12:25–12:30 · Wrap-up · `2c-wrap-up`

| Slide | Do |
|---|---|
| What we built | |
| Four layers to take home | |
| Checklist | Its "Save a copy (or commit)" is for their own projects; today we compared with a fresh download |
| Starter kit | `AGENTS.md`, preferences skill, prompt template, checklist. More: Quarto/LaTeX gotchas skill, `_brand.yml` (and the brand.yml skill), publishing. Show the site URL so they can find it later |

---

## Where to cut if behind

### Plan B: session 1 runs long → debugging opens session 2

If `1b` runs past about 10:05, stop after exercise 1.2. Do the `1d` slides and recap (skip exercise 1.4), then break. Open session 2 with `1c` debugging. It works as a bridge: "this is how you'll check the AI's work".

Session 2 under plan B (about 90 minutes):

| Min | Deck | Cut |
|---|---|---|
| 15 | `1c` Debugging | Nothing. Skip the crossref stretch if needed |
| 5 | `2a` Working with AI: why | Skip the token table and the ladder |
| 10 | `2a` Working with AI: safety and what goes wrong | Skip "Use built-in features first" |
| 7 | `2b` Projects: plan | Skip the two skills slides. The plan template is enough |
| 25 | `2b` Projects: build | Nothing: this is the core |
| 13 | `2b` Projects: review | Skip the git slides and "Build your own Quarto project" |
| 5 | `2c` Wrap-up | Checklist and starter kit only |

Exercise 1.4 isn't needed: the AI builds `_quarto.yml` and `index.qmd` from the plan in session 2.

### Smaller cuts

1. `1d` exercise 1.4 (keep the slides; the AI builds the website in session 2 anyway)
2. `1b` "Many Quarto formats & features", one "YAML validation", the two "More YAML?" slides
3. `2a` skip the token table
4. `2b` skip the two skills slides (the preferences skill is in the starter kit)
5. `2b` skip "Build your own Quarto project"
