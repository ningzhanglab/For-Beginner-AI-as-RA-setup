title: Templates
description: Copy-ready templates for AI-assisted research: project instructions, a task brief, a decisions file, a verification checklist, an AI use log and an AGENTS.md file.
lede: Six templates. Copy them into your own files, fill in the [brackets], and delete what doesn't apply. They're also in the companion guide as Markdown files.
minutes: 5
---

[Open the maintained templates](../03_Templates/index.html). The examples below show shorter variants and a decisions file. Check your project rules before reusing one.

## Project instructions {#project-instructions}

Paste into your project's instructions box. How to use it: [Set up a research project](chat-project.html).

```prompt
## Who I am and the project
I'm a [second-year PhD student in economics]. My project asks:
[does X affect Y, in what setting, with what data].

## How to work
- Field conventions: [e.g. applied micro; cluster SEs by state].
- Software: [Stata 18 / R with fixest / Python]. I'm a [beginner]
  coder: comment code line by line in plain English.
- Writing: [American English; LaTeX; author-date citations].

## Rules
- Answer from the files in this project when the question is about
  them, with page numbers. If it isn't there, say "not in the files".
- Never invent references, quotes, numbers, variable names or package
  functions. Mark anything you're unsure of as UNSURE.
- Never list references from memory. Work only from lists I provide.
- Report the authors' preferred specification and name the column.
- State assumptions in one line. Ask one clarifying question if my
  request is ambiguous.
- Disagree with me when you have reason to.

## How to answer
- Short answer first, then detail. Plain English; define terms.
- Code: complete, runnable, commented, with expected output.
```

## Task brief {#task-brief}

For any task whose output you'll use. How to use it: [How to ask well](asking-well.html#the-task-brief-template).

```prompt
TASK: [one sentence, starting with a verb]
CONTEXT: [why it matters, 1-2 sentences]
FILES: [file names; "use only these"]
DONE MEANS:
- [a check I can verify, e.g. "script runs from a fresh session"]
- [e.g. "one row per county-year"]
- [e.g. "every claim has a page number"]
DON'T:
- [e.g. change raw data / the specification / add references]
CHECK: [how I'll check, e.g. "I'll compare 3 rows to the PDF"]
FORMAT: [length, audience]
When finished, report what you did, what you checked, and anything
uncertain.
```

Is the task the right size? If you can't write the DONE MEANS lines, split it.

| Too big | Right size |
|---|---|
| "Do my literature review" | "Group these 40 papers by research design" |
| "Clean the data" | "Merge these two files on county and year and report unmatched rows" |
| "Write the paper" | "Tighten this paragraph without changing numbers or citations" |

## Decisions file {#decisions-file}

Upload to your project; re-upload when it changes.

```markdown
# Decisions: [project name]

- [YYYY-MM-DD]: [decision]. Reason: [why].
- [YYYY-MM-DD]: [decision]. Reason: [why].

## Open questions
- [question], to ask [advisor] on [date]
```

## Verification checklist {#verification-checklist}

Before AI-assisted work goes into a paper, problem set, presentation or application. Tick on this page (saved on this device only), or copy into your notes. Method: [Check AI output](checking.html).

**References**

- [ ] Every reference found in a database, not taken from the AI
- [ ] Each one opened, and it says what my text claims
- [ ] Correct version noted (working paper or published)
- [ ] Citations exported from my reference manager

**Numbers**

- [ ] Every number traces to code I ran or a table and page I checked
- [ ] Units, signs and rounding match the source

**Code**

- [ ] Runs from a fresh session on my computer
- [ ] Right answer on a small or simulated example
- [ ] Row counts make sense at each step; raw data unchanged
- [ ] Specification, sample and clustering are what I intended
- [ ] Commands and options exist in current documentation

**Summaries and explanations**

- [ ] At least 3 claims checked against the source, with pages
- [ ] Inferences marked as inferences
- [ ] One derivation step redone; a special case checked

**Writing**

- [ ] Numbers, citations, equations and terms unchanged
- [ ] No claims or citations I didn't add myself
- [ ] Reads in my own voice

**Data and disclosure**

- [ ] Nothing shared that my data agreement, IRB or coauthors don't allow
- [ ] AI use recorded in my log, and disclosed as required

## AI use log {#ai-use-log}

One line per task, 30 seconds each. It turns disclosure into copy and paste ([Disclosure and ethics](disclosure.html#writing-a-disclosure-statement)).

```markdown
# AI use log: [project name]

| Date | Tool | Task | What I used | How I checked it |
|---|---|---|---|---|
| 2026-11-03 | [Chat assistant] | Summarized 8 core papers | Notes only | Spot-checked 3 claims each vs PDFs |
| 2026-11-10 | [Chat assistant] | Drafted 01_clean.do | Script, after my edits | Ran it; row counts; 3 county-years by hand |
| 2026-11-24 | [Chat assistant] | Edited introduction | About half the edits | Side by side; numbers and citations unchanged |
```

| Log it | Usually no need |
|---|---|
| Code, text, tables or figures that went into your work | A quick definition you looked up |
| Summaries you relied on | Spell-checking |
| Ideas or framings you adopted | Chats you threw away entirely |

## AGENTS.md for coding agents {#agents-md}

Save as `AGENTS.md` at the top of your project folder if you use a [coding agent](coding-agent.html). If you also keep a `CLAUDE.md` for Claude Code, add the line `@AGENTS.md` to it so the same rules apply.

```markdown
# Instructions for AI agents

## Project
[One-sentence research question.] Data: [sources, years, unit].
Main language: [Stata / R / Python]. Paper: paper/main.tex.

## Folder layout
- data/raw/     original downloads. READ-ONLY.
- data/clean/   produced by code only
- code/         numbered scripts, run in order
- output/       tables and figures, produced by code only
- paper/        LaTeX source and references.bib

## How to run
- [e.g. do code/master.do]

## Rules
- Never edit, move or delete anything in data/raw/.
- Never commit data files, passwords, API keys or tokens.
- Work on a new branch. Don't merge, push to main, force push or
  rewrite history.
- Change only the files the task needs. Ask before reorganizing.
- Don't change a specification, sample restriction or variable
  definition unless the task says to.
- Never type a result into the paper by hand; generate it with code.
- Report row counts before and after each data step.
- Never invent references. Cite only from paper/references.bib.
- Never install software without asking.

## Done means
- Changed scripts run from a fresh session without errors.
- You list: files changed and why, checks run and results, and
  anything unresolved.
```
