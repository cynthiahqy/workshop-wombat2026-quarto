# Introduction to Publishing with Quarto (WOMBAT 2026)

Workshop materials for the **Introduction to Publishing with Quarto** tutorial at [WOMBAT 2026](https://wombat2026.numbat.space/program/tutorials/GH98C8.html), Monday 30 November 2026, 09:00–12:30, Room 8.53, Monash University. To be repeated online for BERD@NFDI.

Instructor: Cynthia Huang (LMU Munich)

**Angle:** make something you can keep changing. Two 90-minute sessions: session 1 teaches you to render, edit and fix Quarto yourself; session 2 uses AI (a web chat, or optionally a coding agent) to build a small website, and you check its changes and go back when needed (git is a stretch task). The four layers (content, style, structure, instructions) frame session 2.

## Structure

| Path | Contents |
|---|---|
| `index.qmd`, `about.qmd`, `pre-work.qmd` | Landing page, abstract/bio, setup |
| `1a-…` – `1d-…` | Session 1 blocks: `index.qmd` (page) + `slides.qmd` (revealjs outline) |
| `2a-…` – `2f-…` | Session 2 blocks, same layout |
| `exercises/demo-eurovision/` | Instructor's worked example (R and Python) and fallback project |
| `exercises/my-report/` | Participant template for any TidyTuesday dataset, plus files to add later |
| `exercises/debugging/` | Broken files for session 1 (R and Python) |
| `exercises/review-practice/` | A small AI-written site with five planted problems (session 2) |
| `starter-kit/` | Take-home: preferences skill, CLAUDE.md, web chat prompt, checklist |

## Build

```bash
quarto preview
quarto render
```

## Licence

Materials: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Demo data: TidyTuesday (CC0). Funded by the DFG under NFDI 27/2 – 460037581 – BERD@NFDI.
