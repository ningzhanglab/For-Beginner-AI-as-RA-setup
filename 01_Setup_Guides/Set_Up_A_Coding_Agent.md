# Set Up a Coding Agent

**Before sharing** · Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.

> **Optional page.** This is for later, when you're ready to let an AI edit and run code in your project folder. If you don't write code, skip it for now: everything in [Set up a chat project](Set_Up_A_Chat_Project.md) works without it.

A coding agent can read your whole project, edit many files, and run code. That makes it powerful for data work and replication, and it is why it needs guardrails. The setup below takes about 30 minutes and makes every later task safer.

**Before you start:** you should be comfortable opening a folder in an editor and running a script. If not, start with [Python for Beginners](https://github.com/ningzhanglab/Python-for-Beginners). For branches and pull requests without the command line, see [GitHub for Beginners, Lesson 7: Work with an AI assistant](https://github.com/ningzhanglab/Github-for-Beginners/blob/main/lessons/07-work-with-ai.md).

## Where did the edit go?

**Example** · You asked for a data dictionary only. In Mia’s fictional wage notes, unemployment fell from 5.0% to 4.5%, a drop of 0.5 percentage points. A suggestion changes 4.5% to 4.6%. Reject the extra edit. Compare with the source, then check the revised files again.

| Access granted | Where to look | Your decision |
|---|---|---|
| Chat only | Compare the reply with your note. Nothing has been pasted yet. | Apply only the lines you want in a practice copy. |
| Local file edit | Open the right folder and branch in GitHub Desktop. Look in **Changes**. If already committed, look in **History**. | Review each changed file and reopen the result before recording it. |
| Remote proposal | Open the specific pull request and inspect **Files changed**. | Ask for corrections before accepting. Without a proposal, ask for a link or compare the two texts yourself. |

A commit is a recorded version. A branch keeps a separate history of commits. Neither protects unrecorded work or files outside version control. Keep a separate backup. Written instructions cannot enforce access limits.

In *GitHub for Research*, read the branch and review lessons before [Lesson 7 on GitHub](https://github.com/ningzhanglab/Github-for-Beginners/blob/main/lessons/07-work-with-ai.md). Without that course, use the example above. Never upload real data to practice.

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

Git lets you see changes to tracked files and revisit committed versions. Commit your current state before the agent's first task, so you always have a clean point to return to.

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

Ask the agent to create a branch such as `agent/clean-qcew` before it edits. Your `main` branch stays untouched until you review and merge. If an edit goes wrong, pause and compare with your saved copy before restoring only the affected file.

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
| Sees | Your local folder, including files not in Git | The authorized workspace and connected resources |
| Good for | Approved local work. Verify what the service transmits first | Tasks you hand off and review later as a pull request |
| Watch out | Check the files it can reach and what it transmits | Restricted data must never be in that repository |

Next: [Privacy and data](Privacy_And_Data.md).
