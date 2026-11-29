# Introduction to Publishing with Quarto (WOMBAT 2026)

Workshop materials for the **Introduction to Publishing with Quarto** tutorial at [WOMBAT 2026](https://wombat2026.numbat.space/program/tutorials/GH98C8.html), Monday 30 November 2026, 09:00–12:30, Room 8.53, Monash University. To be repeated online for BERD@NFDI.

Instructor: Cynthia Huang (LMU Munich)

**Angle:** structure your documents so AI writes less and you check more. About 2/3 Quarto, 1/3 AI workflows, built around four layers: content, style, structure and instructions.

## Structure

| Path | Contents |
|---|---|
| `index.qmd`, `about.qmd`, `pre-work.qmd` | Landing page, abstract/bio, setup |
| `00-opening/` … `05-wrap-up/` | One folder per block: `index.qmd` (page) + `slides.qmd` (revealjs outline) |
| `exercises/demo-eurovision/` | Instructor's worked example (R and Python) and fallback project |
| `exercises/my-report/` | Participant template for any TidyTuesday dataset, plus files to add later |
| `exercises/byod/` | Bring-your-own-document track (block 4) |
| `starter-kit/` | Take-home: preferences skill, CLAUDE.md, web chat prompt, checklist |

## Build

```bash
quarto preview
quarto render
```

## Licence

Materials: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Demo data: TidyTuesday (CC0). Funded by the DFG under NFDI 27/2 – 460037581 – BERD@NFDI.
