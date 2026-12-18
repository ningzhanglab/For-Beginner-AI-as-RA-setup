title: Coding agents (optional)
description: What a coding agent is, whether a non-coder needs one, and a safe first setup with a project folder, an AGENTS.md file, a branch and a review routine.
lede: A coding agent can read a whole project folder, edit many files and run code. That's powerful for data work and replication, and it's why it needs guardrails. If you don't write code yet, you can skip this page for now.
minutes: 20
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

## Do you need one?

| You... | Recommendation |
|---|---|
| Write little or no code; mostly read, write and run a few do-files | **Not yet.** Ask a chat assistant for code and run it yourself ([Data and code, for non-coders](data-and-code.html)). |
| Have a project folder with several scripts that depend on each other | **Maybe.** An agent can trace and fix the whole pipeline. Do the setup below first. |
| Are replicating a paper from its replication package | **Often yes.** Mapping a big package is where agents shine ([Replication](replication.html)). |
| Work with restricted data | **Only** if your institution approved an agent in that environment. Otherwise, no. |

## Chat assistant vs. coding agent

| | Chat assistant | Coding agent |
|---|---|---|
| Sees | In this example, only what you paste or upload | Files within its actual access |
| Runs code? | Sometimes, in its own sandbox | Yes, on your computer or a cloud copy of your project |
| Edits your files? | In chat alone, you paste the edit | Yes, directly |
| Risk | Wrong advice | Wrong advice **plus** changed files |
| Safety net you need | Checking | Checking **plus** version control (Git) |

## Where did the edit go?

**Example** · You asked for a data dictionary only. In Mia’s fictional wage notes, unemployment fell from 5.0% to 4.5%, a drop of 0.5 percentage points. A suggestion changes 4.5% to 4.6%. Reject the extra edit. Compare with the source, then check the revised files again.

| Access granted | Where to look | Your decision |
|---|---|---|
| Chat only | Compare the reply with your note. Nothing has been pasted yet. | Apply only the lines you want in a practice copy. |
| Local file edit | Open the right folder and branch in GitHub Desktop. Look in **Changes**. If already committed, look in **History**. | Review each changed file and reopen the result before recording it. |
| Remote proposal | Open the specific pull request and inspect **Files changed**. | Ask for corrections before accepting. Without a proposal, ask for a link or compare the two texts yourself. |

A commit is a recorded version. A branch keeps a separate history of commits. Neither protects unrecorded work or files outside version control. Keep a separate backup. Written instructions cannot enforce access limits.

In *GitHub for Research*, read the branch and review lessons before [Lesson 7 on GitHub](https://github.com/ningzhanglab/Github-for-Beginners/blob/main/lessons/07-work-with-ai.md). Without that course, use the example above. Never upload real data to practice.

## The safe setup

This takes about 30 minutes the first time. You'll need a project folder and, ideally, Git. If Git is new to you, [GitHub for Beginners](https://github.com/ningzhanglab/Github-for-Beginners) covers it without the command line, including a lesson on working with an AI assistant.

::: step Organize the project folder
A predictable layout tells the agent where things are and what it may touch:

```text
min-wage-project/
├── AGENTS.md          rules for AI agents (step 3)
├── README.md          what the project is, for humans
├── data/
│   ├── raw/           original downloads, never edited
│   └── clean/         produced by code only
├── code/
│   ├── 01_clean.do
│   ├── 02_analysis.do
│   └── 03_figures.do
├── output/            tables and figures, produced by code
└── paper/             your LaTeX or Word draft
```

**Raw data is never edited by hand or by an agent.** Everything in `clean/` and `output/` can be rebuilt by running the code.
:::

::: step Put it under version control
Version control (Git) lets you compare tracked files with a recorded version. Use GitHub Desktop if you don't like the command line. Make a first commit before the agent touches anything.

::: warn
Keep raw data out of Git and store it in an approved location: list `data/` in a file called `.gitignore`. Make sure any GitHub repository holding project code is **private** unless you mean to publish it.
:::
:::

::: step Write an AGENTS.md file
`AGENTS.md` is a plain-text file of rules that many coding agents read when they start in your folder. (Claude Code reads `CLAUDE.md`, and can read `AGENTS.md` instead when there's no `CLAUDE.md`, per its [documentation](https://code.claude.com/docs/en/overview).) Start from the [AGENTS.md template](templates.html#agents-md). The most important rules:

```markdown
## Rules
- Never edit or delete anything in data/raw/.
- Never change sample restrictions, variable definitions or the
  estimating equation unless I ask. If you think one is wrong, tell me.
- Make the smallest change that does the task. List every file you changed.
- Run the code after changing it and report the exact output.
- Never install software or packages without asking me first.
- Don't print or copy data rows into the chat; show counts and summaries.
```
:::

::: step Use a branch for every task
A **branch** is a separate line of recorded changes. Check which branch is active. If the assistant proposes a **pull request**, open it and review the actual edits.
:::

::: step Give one small task with a clear "done"
```prompt
Task: in code/01_clean.do, the merge with state_minwage.dta drops
about 400 rows. Find out which rows and why.
Done means: a short explanation, a list of the unmatched keys saved
to output/unmatched.csv, and NO change to the merge itself yet.
Work on a new branch.
```
:::

::: step Review every change before you accept it
Read the list of changed files and the "diff" (the before-and-after of each changed line). Ask yourself:

- [ ] Did it change only the files the task needed?
- [ ] Did it touch `data/raw/`? (It must not.)
- [ ] Did it change a sample restriction, variable definition or specification without being asked?
- [ ] Does the code run for me, from a fresh start, and give the output it claimed?

If anything is off, say so and ask for a fix on the same branch. Merge only when all four pass.
:::

## Permissions: start strict

Agents can usually run in modes from "ask me before every command" to "do anything". Start with the most restrictive mode and loosen only for commands you understand. Never let an agent run with broad permissions in a folder that holds restricted data or your only copy of anything.

## Local or cloud?

- **On your computer:** the agent works on your files directly. Simple, but be sure about permissions and backups.
- **In the cloud:** the agent works on a copy of your repository and proposes changes. Safer for your files, but the code (and any data in the repository) is sent to the provider, so keep restricted data out.

::: mia
Mia waits until her second semester. By then she has four do-files that depend on each other and a replication package to work through. She sets up the folder, a private GitHub repository with `data/` ignored, and an AGENTS.md copied from the template. Her first agent task is the "why are 400 rows dropping?" question above. The agent finds that county codes lost their leading zeros in one file, explains it, and proposes a one-line fix, which she reviews and accepts.
:::
