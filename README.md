# AI as Your RA: A Setup Guide for Beginners

**A practical starter kit for using an AI assistant as your research assistant (RA).** Set it up once, hand it real research tasks, and check its work the way a careful supervisor checks a new RA.

Written for students and researchers in economics and nearby fields. No programming experience is needed for the first half; the coding-agent part assumes you can open a folder and run a script.

## The idea in one paragraph

A good RA is fast, tireless and eager to help, but new to your project and sometimes confidently wrong. An AI assistant is the same. It does excellent work when you give it **clear instructions, the right files, a small task and a way to check the result**, and poor work when you don't. This guide shows how to set each of those up, with economics examples (literature reviews, data cleaning, replication, Stata/R/Python, LaTeX).

## Start in 15 minutes

1. Read [What an AI RA can and can't do](00_Start_Here/What_An_AI_RA_Can_Do.md) (5 minutes).
2. Read the [Ground rules](00_Start_Here/Ground_Rules.md): verify, protect data, disclose.
3. Do [Your first task in 15 minutes](00_Start_Here/First_Task_In_15_Minutes.md): set up a project in a chat assistant and have it summarize one paper you know well, then check it.
4. Keep the [Prompt library](03_Templates/Prompt_Library.md) and [Verification checklist](03_Templates/Verification_Checklist.md) open while you work.

## Contents

| Section | Contents | When to use it |
|---|---|---|
| [Start Here](00_Start_Here/) | What an AI RA is; ground rules; first task; troubleshooting; glossary | First day, and whenever something goes wrong |
| [Setup Guides](01_Setup_Guides/) | Choosing tools; setting up a chat project; setting up a coding agent; privacy and data | Before you hand over real work |
| [RA Workflows](02_RA_Workflows/) | Literature review; data cleaning; replication; Stata/R/Python; writing and LaTeX | When you have a specific research task |
| [Templates](03_Templates/) | Project instructions; AGENTS.md; task brief; prompt library; verification checklist; AI use log | Copy, fill in, and start |

### Start from a template

| Goal | Copy this file |
|---|---|
| Give a chat assistant standing instructions for one research project | [RA Project Instructions](03_Templates/RA_Project_Instructions.md) |
| Give a coding agent rules for your code and data folder | [AGENTS.md template](03_Templates/AGENTS_Template.md) |
| Hand over one task clearly | [Task Brief](03_Templates/Task_Brief.md) |
| Find a ready prompt for a common RA job | [Prompt Library](03_Templates/Prompt_Library.md) |
| Check the AI's output before you use it | [Verification Checklist](03_Templates/Verification_Checklist.md) |
| Keep a record of how you used AI, for disclosure | [AI Use Log](03_Templates/AI_Use_Log.md) |

## Which kind of AI tool?

| If you want the AI to... | Use | Read |
|---|---|---|
| Explain, summarize, draft or brainstorm with you | A chat assistant with a project or workspace | [Set up a chat project](01_Setup_Guides/Set_Up_A_Chat_Project.md) |
| Answer only from papers you give it, with citations | A source-grounded notebook tool | [Choose your tools](01_Setup_Guides/Choose_Your_Tools.md) |
| Find and check real references | A scholarly database, with the AI helping you search and sort | [Literature review](02_RA_Workflows/01_Literature_Review.md) |
| Read, write and run code in your project folder | A coding agent | [Set up a coding agent](01_Setup_Guides/Set_Up_A_Coding_Agent.md) |

Most people need only the first row at the start. Add the others when a task calls for them.

## Website version

The [`site/`](site/) folder holds a website version of this guide, written for social science PhD students who don't code. It walks through every step in more detail: what to click, what you'll see, what to do when something goes wrong, and worked examples from economics, political science, sociology, psychology and public health. Its sources are in [`website/`](website/README.md). It is not published yet.

## The five habits that matter most

1. **Write the instructions down once.** Put your project's context and rules in a project instructions file instead of retyping them in every chat.
2. **Give small tasks with a clear "done".** "Clean `wages_2019.csv` and report what you dropped" beats "help with my data".
3. **Give it the files, not your memory of the files.** The AI can only be as accurate as what it reads.
4. **Check before you use.** Every citation, number and line of code the AI gives you is a claim until you verify it.
5. **Keep a log.** Note what you asked and what you used, so you can disclose it honestly and reproduce it later.

## Running example

The workflows follow **Mia**, a second-year PhD student studying how state minimum wage increases affect teen employment, using a county-level panel. Mia, her files and all numbers are made up for teaching. If you have read [GitHub for Beginners](https://github.com/ningzhanglab/Github-for-Beginners), this is the same Mia and the same small wage study.

## Product facts change quickly

AI products rename features, change limits and retire tools often. For example, in late 2026 Google turned Gemini "Gems" into "skills" for personal accounts, and OpenAI retired custom GPTs in favor of plugins. This guide describes **what each kind of tool does** and links to the official help pages. When a menu name here does not match your screen, trust the official page. Facts in this guide were last checked in **December 2026**.

## Companion collections

- [Python for Beginners](https://github.com/ningzhanglab/Python-for-Beginners): learn enough Python to read and check what an AI writes for you.
- [Markdown for Beginners](https://github.com/ningzhanglab/Markdown-for-Beginners): instructions files, research notes and logs are all Markdown.
- [LaTeX for Beginners](https://github.com/ningzhanglab/LaTeX-for-Beginners): papers, problem sets and slides.
- [GitHub for Beginners](https://github.com/ningzhanglab/Github-for-Beginners): branches and pull requests, the safest way to accept an AI's edits.
- [Econ Agent Skills](https://github.com/ningzhanglab/Econ-Agent-Skills): ready-made instructions that make an AI assistant work like a careful colleague in an economics PhD program.

## License

Copyright (c) 2026 Ning Zhang. Everything in this repository is licensed under the [MIT License](LICENSE). You may use, copy, modify, and share it for any purpose, including commercially, as long as you keep the copyright notice and license text with the files. What you write using the templates belongs to you.

## Source and maintenance

Folders are numbered 00 to 03 in reading order. The guide is plain Markdown, so it reads on GitHub with nothing to install. The website's sources and build steps are in [website/README.md](website/README.md). Rules for AI assistants that edit this repository are in [AGENTS.md](AGENTS.md).

Keep personal, confidential or licensed research data out of AI tools you have not cleared, and out of public repositories.
