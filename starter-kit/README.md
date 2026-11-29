# Starter kit: writing Quarto with AI

Take these home and adapt them.

| File | What it's for | Works with |
|---|---|---|
| `skills/my-quarto-preferences/SKILL.md` | Your personal rules for writing Quarto | Any tool: install as a skill, add to a chat project, or paste |
| `CLAUDE.md` | Project instructions for coding agents (copy to `AGENTS.md` for Codex and others) | Claude Code, Codex, Copilot |
| `prompt-template.md` | A prompt for web chat | ChatGPT, Claude, Gemini, Copilot |
| `checklist.md` | What to check before you trust AI-written documents | Everyone |

## Also install Posit's Quarto skills

<https://github.com/posit-dev/skills/tree/main/quarto> (`quarto-authoring`, `brand-yml`, `alt-text`)

- **Claude Code:** `/plugin marketplace add posit-dev/skills`, then `/plugin install quarto@posit-dev-skills`
- **Other agents:** `npx skills add posit-dev/skills`
- **Web chat:** download `SKILL.md` from the repo and attach it to your chat or project

## Where skills live

| Tool | Personal | Project |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex, Gemini CLI, Copilot, Posit Assistant | `~/.agents/skills/` | `.agents/skills/` |
| Claude.ai | Upload in settings | — |
