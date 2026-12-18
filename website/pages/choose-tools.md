title: Choose your tools
description: The four kinds of AI tool a research assistant job needs, what each is good for, current names as of December 2026, and a sensible starting kit.
lede: You don't need every tool. Most research-assistant work needs one chat assistant. Add the others when a task calls for them.
minutes: 12
---

::: note Last checked 15 December 2026
Products change names and features often, and plans and limits change even faster, so this page names no prices or limits. Each row links to the official help page, which is the final word. See [Sources and dates](sources.html).
:::

## The four kinds of tool

| Kind | What it does | Good for | Watch out |
|---|---|---|---|
| **1. Chat assistant with projects** | A chat with standing instructions and uploaded files | Explaining, summarizing, drafting, editing, small code | Answers from memory unless you give it files |
| **2. Source-grounded notebook** | Draws on documents you add, citing passages | Reading a set of papers, a codebook, lecture notes | Only as good as the sources you add |
| **3. Scholarly search** | Searches real bibliographic databases | Finding references that actually exist | Coverage differs; economics working papers are best on RePEc and Google Scholar |
| **4. Coding agent** | Reads, edits and runs code in a folder | Data cleaning, replication, translating Stata, R and Python | Can change many files at once; needs a safe setup |

If you're a non-coder, you'll live in **kind 1** for months, add **kind 3** for literature work, maybe **kind 2** for heavy reading, and possibly never need **kind 4**.

## 1. Chat assistant with projects

Pick **one** to start. All three below can hold standing instructions and files for a group of chats.

| Assistant | Feature to use | What it holds | Official help |
|---|---|---|---|
| **ChatGPT** (OpenAI) | **Projects** | Chats grouped with shared instructions and files; you may be able to choose project-only memory when you create one | [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| **Claude** (Anthropic) | **Projects** | Project instructions plus files in "project knowledge" | [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects) |
| **Gemini** (Google) | **Skills** | Reusable instructions (and files) you call by typing **/** and the skill's name | [Transition from Gems to skills](https://support.google.com/gemini/answer/18560919) |

### Recent changes that make old tutorials wrong

- **Gemini Gems are now skills.** For personal Google accounts, Gems became read-only on 17 November 2026 and are removed on **17 December 2026**. Workspace business accounts move in March 2027 and Workspace education accounts in June 2027 ([Google's transition page](https://support.google.com/gemini/answer/18560919)). If you have Gems you rely on, recreate them as skills now.
- **ChatGPT migration dates vary by workspace.** OpenAI scheduled custom GPTs to stop running on 11 December 2026, with plugins as the replacement ([OpenAI's FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)). For a research project, a ChatGPT **project** is the simpler choice.
- **NotebookLM is now Gemini Notebook.** Google renamed it on 16 July 2026 ([Google's announcement](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/)).

If a YouTube video or blog post tells you to "make a custom GPT" or "make a Gem", use a project or skill instead.

### How to choose

1. **Does your university license one?** Ask your IT office or library, or search your university's site for "generative AI". A licensed version often comes with a contract that adds data protections (for example, your chats aren't used to train models). Use it, especially for anything yellow on the [privacy traffic light](privacy.html).
2. **Otherwise, use the one you already like.** The habits on this site work the same in all three. Switching later costs you only your instructions, which are a text file.
3. **Check the free version is enough.** Free tiers usually have tighter usage limits and fewer features. Try the [first hour](first-hour.html) on the free version before paying for anything.

::: tip Don't collect tools
Using one assistant well beats using four badly. Your project instructions, decisions file and sense of where it slips are what make it useful, and those build up in one place.
:::

## 2. Source-grounded notebook

**Gemini Notebook** (Google, formerly NotebookLM) answers from the sources you add to a notebook and cites the passages it used. Good fits:

- "Across these 15 papers, how does each define the treatment?"
- "Answer only from this codebook: what's the universe for variable `EMPSTAT`?"
- "Using these lecture notes, make me 10 practice questions with answers and page references."

To start: create a new notebook, then upload your sources ([Create a notebook](https://support.google.com/notebooklm/answer/16206563)).

You can get much of the same effect in a chat project by uploading files and adding the instruction *"Answer only from the files; give page numbers; say 'not in the files' otherwise."*

## 3. Scholarly search

Use a real database to **find** papers. Use the AI to **sort, summarize and compare** what you found.

| Database | Strength |
|---|---|
| [Google Scholar](https://scholar.google.com/) | Broadest coverage, including working papers and books |
| [RePEc / IDEAS](https://ideas.repec.org/) | Economics working papers and journals |
| [NBER working papers](https://www.nber.org/papers) | Recent economics working papers |
| [SSRN](https://www.ssrn.com/) | Working papers in economics, law, finance and social science |
| [Semantic Scholar](https://www.semanticscholar.org/) | Free; citation links and short paper summaries |
| [OpenAlex](https://openalex.org/) | Free, open catalog; good for long lists |
| Your library's databases (e.g. JSTOR, EconLit, Sociological Abstracts, PsycINFO, Web of Science) | Field-specific indexes; access through your library |

Save what you find in a reference manager such as [Zotero](https://www.zotero.org/) and export a `.bib` file for LaTeX or a citation style for Word.

Some chat assistants also offer **web search** or a **deep research** mode that writes a cited report after searching for a while. Treat its report as a list of leads: open every citation and confirm it before it enters Zotero.

## 4. Coding agent

A coding agent works inside a project folder on your computer or in the cloud: it reads your files, edits code, runs it, and reports back. Common ones in late 2026:

| Agent | Where it works |
|---|---|
| **Claude Code** (Anthropic) | Terminal, VS Code and JetBrains editors, a desktop app, and the web ([overview](https://code.claude.com/docs/en/overview)) |
| **OpenAI Codex** | Terminal, editor or app, or as a cloud task on a repository |
| **GitHub Copilot coding agent** | On GitHub: you assign it an issue and it opens a pull request |
| **Cursor** | A code editor with a built-in agent |

Many read an [AGENTS.md](https://agents.md/) file with your project's rules ([template](templates.html#agents-md)). **Non-coders don't need one to start.** Read [Coding agents (optional)](coding-agent.html) to decide whether you do.

## A sensible starting kit

| Stage | Tools |
|---|---|
| **Week 1** | One chat assistant, with one project for your current research question |
| **Starting a literature review** | Add a scholarly database and Zotero |
| **A pile of PDFs to read closely** | Add Gemini Notebook, or upload the PDFs to your project |
| **Writing code for a paper** | Keep using the chat assistant to draft code you run yourself. Add a coding agent only when you're ready for [its setup](coding-agent.html) |

## What about specialized "AI for research" apps?

There are many apps built for academics: literature search assistants, PDF chat tools, transcription services, writing checkers. Some are good. Before you use one, ask three questions:

1. **Where do my files go, and are they used for training?** Read its privacy page. If it doesn't say, assume yes.
2. **Does it show its sources** so I can check them?
3. **Is it allowed** for my data, course or journal? Check the [privacy page](privacy.html) and [disclosure page](disclosure.html).

If the answers are fuzzy, stick with your main assistant and a real database.
