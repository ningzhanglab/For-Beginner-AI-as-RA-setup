# AGENTS.md (template)

These instructions guide behavior. Set access separately, use an approved practice folder and [review each edit](../01_Setup_Guides/Set_Up_A_Coding_Agent.md#where-did-the-edit-go).

> **Optional page.** You only need this if you use a coding agent. If you use a chat app, use the [RA project instructions](RA_Project_Instructions.md) template instead.

Save the part below the line as `AGENTS.md` at the top of your research project folder. Coding agents such as OpenAI Codex, GitHub Copilot's coding agent, Cursor and recent versions of Claude Code read it before they work. If you also keep a `CLAUDE.md`, add the line `@AGENTS.md` to it so Claude Code reads these rules too. See [Set up a coding agent](../01_Setup_Guides/Set_Up_A_Coding_Agent.md).

Replace each `[bracket]` and delete what doesn't apply.

---

```markdown
# Instructions for AI agents

## Project
[One-sentence research question.] Data: [sources, years, unit]. Main
language: [R / Stata / Python]. Paper: paper/main.tex.

## Folder layout
- data/raw/      original downloads. READ-ONLY.
- data/clean/    produced by code only
- code/          numbered scripts, run in order: 01_clean, 02_analysis, 03_figures
- output/        tables and figures, produced by code only
- paper/         LaTeX source and references.bib

## How to run
- [e.g. Rscript code/01_clean.R, then code/02_analysis.R]
- [Package setup, e.g. renv::restore()]

## Rules
- Never edit, move or delete anything in data/raw/.
- Never commit data files, passwords, API keys or tokens.
- Work on a new branch named agent/<task>. Do not merge, push to main,
  force push or rewrite history.
- Change only the files the task needs. Ask before reorganizing folders.
- Do not change a regression specification, sample restriction or variable
  definition unless the task says to.
- Never type a result into the paper by hand; generate tables and figures
  with code.
- After any change to data code, report row counts before and after each step.
- Never invent references. Citations come from paper/references.bib only.
- Never install software or packages without asking.

## Done means
- The changed scripts run from a fresh session without errors.
- You list: files changed, what changed and why, checks you ran and their
  results, and anything left unresolved.
```
