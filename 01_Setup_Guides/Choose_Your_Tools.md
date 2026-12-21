# Choose Your Tools

For one question, [read the sample chat](../00_Start_Here/First_Conversation.md). To find references, start with a database. To edit a folder, check permissions and save a copy first.

You don't need every tool. Most RA work needs one chat assistant. Add the others when a task calls for them.

*Product transitions and project features last checked 21 December 2026. Products change names and features often; the official help pages linked below are the final word.*

<a id="how-to-choose"></a>

## The four kinds of tool

| Kind | What it does | Good for | Watch out |
|---|---|---|---|
| **1. Chat assistant with projects** | Chats with standing instructions and uploaded files | Explaining, summarizing, drafting, editing, small code | Answers from memory unless you give it files |
| **2. Source-grounded notebook** | Draws on the documents you add, with citations back to them | Reading a set of papers, lecture notes or a codebook | Only as good as the sources you add |
| **3. Scholarly search** | Searches real bibliographic databases | Finding references that actually exist | Coverage differs by database; economics working papers are best on RePEc and Google Scholar |
| **4. Coding agent** | Reads, edits and runs code in a folder or repository | Data cleaning, replication, translating Stata/R/Python | Can change many files at once; needs a branch and review |

## 1. Chat assistant with projects

Pick **one** to start. All three below can hold standing instructions and files for a group of chats.

| Assistant | Feature to use | Official help |
|---|---|---|
| ChatGPT (OpenAI) | **Projects**: a set of chats with shared instructions and files | [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| Claude (Anthropic) | **Projects**: project instructions plus "project knowledge" files | [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects) |
| Gemini (Google) | **Skills**: reusable instructions and files. Personal accounts have moved from Gems to skills. Some Workspace accounts move in 2027 | [Transition from Gems to skills](https://support.google.com/gemini/answer/18560919) |

<a id="recent-changes-that-make-old-tutorials-wrong"></a>

**If an old tutorial says "make a custom GPT" or "make a Gem":** use a project or skill instead. OpenAI retired custom GPTs for standard accounts on December 11, 2026; some Enterprise and FedRAMP workspaces with an exception keep them until February 28, 2027 ([OpenAI's FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)). Google removed Gems from personal accounts on December 17, 2026; Workspace business accounts move in March 2027 and education accounts in June 2027 ([Google's page](https://support.google.com/gemini/answer/18560919)).

**How to choose:** use the one your university licenses, if any (it often has better data protections; see [Privacy and data](Privacy_And_Data.md)). Otherwise use the one you already like. The habits in this guide work the same in all of them.

## 2. Source-grounded notebook

[Gemini Notebook](https://support.google.com/notebooklm/answer/16179559) (Google; called NotebookLM until it was [renamed on 16 July 2026](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/)) answers from the sources you add to a notebook and cites the passages it used. It is a good fit for "read these 15 papers and tell me how each defines the treatment" or "answer from this codebook only".

You can get much of the same effect in a chat project by uploading the files and instructing it to answer only from them, with page numbers.

## 3. Scholarly search

Use a real database to **find** papers. Use the AI to **sort, summarize and compare** what you found.

| Database | Strength |
|---|---|
| [Google Scholar](https://scholar.google.com/) | Broadest coverage, including working papers |
| [RePEc / IDEAS](https://ideas.repec.org/) | Economics working papers and journals |
| [Semantic Scholar](https://www.semanticscholar.org/) | Free, with paper summaries and citation links |
| [OpenAlex](https://openalex.org/) | Free open catalog; good for bulk lists |
| [NBER](https://www.nber.org/papers) | Recent economics working papers |

Keep what you find in a reference manager such as [Zotero](https://www.zotero.org/), and export a `.bib` file for LaTeX.

Some chat assistants also offer a web search or "deep research" mode that writes a cited report. Treat it as a starting list: open and check every citation.

Economics and social science also use [SSRN](https://www.ssrn.com/) for working papers, and your library's field indexes (for example EconLit, Sociological Abstracts or PsycINFO).

## 4. Coding agent

A coding agent works inside a project folder: it reads your files, edits code, runs it and reports back. Common ones (late 2026):

| Agent | Where it works |
|---|---|
| Claude Code (Anthropic) | In a terminal, editor or desktop app, on your computer or in the cloud ([docs](https://code.claude.com/docs/en/memory)) |
| OpenAI Codex | In a terminal, editor or app, or as a cloud task on a repository |
| GitHub Copilot coding agent | On GitHub: you assign it an issue and it opens a pull request |
| Cursor | A code editor with a built-in agent |

All four can read an [AGENTS.md](https://agents.md/) file with your project's rules ([template](../03_Templates/AGENTS_Template.md)). Start with whichever your editor or plan already includes. Read [Set up a coding agent](Set_Up_A_Coding_Agent.md) before the first real task.

## A sensible starting kit

| Stage | Tools |
|---|---|
| Week 1 | One chat assistant with a project for your current research question |
| When you start a literature review | Add a scholarly database and Zotero |
| When you have a pile of PDFs to read closely | Add a source-grounded notebook, or upload them to your project |
| When you start writing code for a paper | Add a coding agent, on a branch, with an AGENTS.md file |

<a id="what-about-specialized-ai-for-research-apps"></a>

## Specialized research apps

Before you use one, ask: Where do my files go, and are they used for training? Does it show sources I can check? Is it allowed for my data, course or journal? If the answers are unclear, keep to your main assistant and a real database.
