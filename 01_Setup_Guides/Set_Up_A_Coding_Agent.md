# Set Up a Coding Agent

> **Optional page.** This is for later, when you're ready to let an AI edit and run code in your project folder. If you don't write code, skip it for now: everything in [Set up a chat project](Set_Up_A_Chat_Project.md) works without it.

A coding agent can read your whole project, edit many files, and run code. That makes it powerful for data work and replication, and it is why it needs guardrails. The setup below takes about 30 minutes and makes every later task safer.

**Before you start:** you should be comfortable opening a folder in an editor and running a script. If not, start with [Python for Beginners](https://github.com/ningzhanglab/Python-for-Beginners). For branches and pull requests without the command line, see [GitHub for Beginners, Lesson 7: Work with an AI assistant](https://github.com/ningzhanglab/Github-for-Beginners/blob/main/lessons/07-work-with-ai.md).

## Step 1: Organize the project folder

A predictable layout tells the agent where things are and what it may touch:

```text
min-wage-project/
├── AGENTS.md            ← rules for AI agents (Step 3)
├── README.md            ← what the project is, for humans
├── data/
│   ├── raw/             ← original downloads. Never edited.
│   └── clean/           ← produced by code only
├── code/
│   ├── 01_clean.R
│   ├── 02_analysis.R
│   └── 03_figures.R
├── output/
│   ├── tables/
│   └── figures/
└── paper/
    ├── main.tex
    └── references.bib
```

The most important rule: **raw data is read-only.** Every cleaned file is produced by a script you can rerun.

## Step 2: Put it under Git

Git lets you see every change the agent makes and undo any of them. Commit your current state before the agent's first task, so you always have a clean point to return to.

Keep **restricted or licensed data out of Git** and out of any online repository. List those folders in `.gitignore`.

## Step 3: Write AGENTS.md

[AGENTS.md](https://agents.md/) is an open format: a Markdown file at the top of your project that coding agents read before they work. OpenAI Codex, GitHub Copilot's coding agent and Cursor read it. Recent versions of Claude Code read it too when the project has no `CLAUDE.md`; if you also keep a `CLAUDE.md`, put the line `@AGENTS.md` in it so Claude Code includes the same rules ([Claude Code docs](https://code.claude.com/docs/en/memory)).

Copy the [AGENTS.md template](../03_Templates/AGENTS_Template.md) and fill it in. The essentials:

```markdown
## Rules
- Never edit or delete anything in data/raw/.
- Never commit data files, passwords or API keys.
- Work on a new branch. Do not merge, push to main, or force push.
- After any change to data code, report row counts before and after each step.
- Do not change a regression specification unless the task says to.
```

## Step 4: Use a branch for every task

Ask the agent to create a branch such as `agent/clean-qcew` before it edits. Your `main` branch stays untouched until you review and merge. If the agent goes wrong, delete the branch and nothing is lost.

## Step 5: Give one small task with a clear "done"

Use the [Task brief](../03_Templates/Task_Brief.md):

```text
Task: Write code/01_clean.R to build data/clean/county_panel.csv from the
three raw files in data/raw/.
Done when: the script runs from a fresh R session, the output has one row per
county-year, and you report row counts after each merge.
Don't: edit raw files, change folder layout, or start the analysis.
```

## Step 6: Review every change before you accept it

- [ ] Only the files the task needed were changed
- [ ] Nothing in `data/raw/` changed
- [ ] The code runs for you, from a fresh session
- [ ] Row counts and summary statistics make sense
- [ ] No numbers were typed in by hand where they should be computed
- [ ] No hard-coded paths to the agent's own machine

Then merge the branch, ideally through a pull request so the record stays on GitHub.

## Permissions: start strict

Most agents ask before running commands or editing files, and let you allow more as you gain trust. Start with approval required for edits and commands. Never give an agent passwords, API keys or tokens in chat; if code needs a key, keep it in an environment variable or a file listed in `.gitignore`.

## Local or cloud?

| | Agent on your computer | Agent in the cloud |
|---|---|---|
| Sees | Your local folder, including files not in Git | Only the repository you connect |
| Good for | Data you can't upload; quick iteration | Tasks you hand off and review later as a pull request |
| Watch out | It can reach any file in the folder you open | Restricted data must never be in that repository |

Next: [Privacy and data](Privacy_And_Data.md).
