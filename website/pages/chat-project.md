title: Set up a research project
description: Click-by-click setup of a research project in ChatGPT, Claude or Gemini, with project instructions, the right files and a decisions file.
lede: A project is the AI's desk for one piece of research: standing instructions, the key files, and every chat about it. Twenty minutes here saves you hours of retyping context later.
minutes: 25
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

[Check permissions and settings](privacy.html) first. Keep a local copy of the [full instructions](../03_Templates/RA_Project_Instructions.html). The example below illustrates one adaptation.

## One project per research question

Make **one project per research question or chapter**, not one for everything. A narrow project keeps the instructions and files relevant, so answers stay focused.

| Good project names | Too broad |
|---|---|
| `Min wage and teen employment` | `Research` |
| `Ch2: School choice survey experiment` | `PhD` |
| `Labor II problem sets (TA)` | `Everything` |

## Where the buttons are

Checked 15 December 2026. If your screen differs, follow the official help link.

| App | Create it | Instructions | Files | Help |
|---|---|---|---|---|
| **ChatGPT** | **Projects** in the left-hand menu, then create a new project and name it | Set project instructions inside the project | Add files inside the project | [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| **Claude** | **Projects** in the left sidebar, then **New project** | Project instructions, on the project page | Project knowledge, on the project page | [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects) |
| **Gemini** | Sidebar: **Customize**, then **Skills** (click **More** first if Customize isn't shown), then **Create** and **Create manually** | Paste into the skill's instructions | Add files to the skill | [Gems to skills](https://support.google.com/gemini/answer/18560919) |

In Gemini, a skill is called up by typing **/** and its name in any chat, rather than by opening a project. For "answer only from these files" work, Gemini Notebook is closer to a project (see [Choose your tools](choose-tools.html#2-source-grounded-notebook)).

## Step by step

::: step Create the project and name it after your question
Use the table above to create a new project (or skill). Name it after the question, e.g. `Min wage and teen employment`.

::: see
An empty project with places for instructions and files, and no chats yet.
:::
:::

::: step Write your project instructions
Copy the template below into a text editor first (Word, Google Docs, Notepad), fill in the `[brackets]`, then paste the result into the project's instructions box and save. Save your own copy so you can reuse the instructions elsewhere.

```prompt
## Who I am and the project
I'm a [second-year PhD student in economics]. My project asks:
[does X affect Y, in what setting, with what data].
My advisor expects [e.g. a 20-page draft by May].

## How to work
- Field conventions: [e.g. applied micro; difference-in-differences;
  cluster standard errors by state].
- Software: I use [Stata 18 / R with fixest / Python]. I am a
  [beginner] coder: explain code line by line in comments.
- Writing: [American English; LaTeX; Chicago author-date citations].

## Rules
- Answer from the files in this project when the question is about
  them, and give page numbers. If it isn't there, say "not in the files".
- Never invent references, quotes, numbers, variable names or
  package functions. Mark anything you're unsure of as UNSURE.
- Never list references from memory. Work only from lists I provide.
- When you make an assumption, say so in one line.
- If my request is ambiguous, ask one clarifying question first.
- Disagree with me when you have reason to. Don't just agree.

## How to answer
- Short answer first, then detail.
- Plain English; define any technical term the first time.
- For code: complete, runnable, commented, with the expected output.
```

::: see
The instructions saved on the project page.
:::

::: tip Keep it under one page
Long instructions get followed less reliably than short ones. Start with this template and add a rule only when a mistake happens twice.
:::
:::

::: step Add three to ten key files
Upload only the files that matter for this question:

| Add | Don't add |
|---|---|
| The 3 to 10 papers closest to your question | Every PDF you've ever downloaded |
| Your current draft or proposal | Old drafts that contradict the current one |
| A codebook or data dictionary | Restricted or licensed data ([Privacy, IRB and data](privacy.html)) |
| Your `decisions` file (next step) | Anything you're not allowed to share with this company |
| Your advisor's written comments, if they're fine with it | Someone else's confidential draft or a manuscript you're reviewing |

**Name files clearly before uploading**: `Card_Krueger_1994_AER.pdf`, not `download (3).pdf`. The AI uses file names to find things, and so will you.

::: if
If a PDF won't read, it may be a scanned image. Download the journal's version, or one where you can select the text.
:::
:::

::: step Start a decisions file
Create a short document called `decisions` (Word, Google Doc, or a `.md` text file) and write down choices as you make them, with the date and the reason:

```markdown
# Decisions: min wage project

- 2026-11-02: Sample is counties with population over 20,000
  (small counties have noisy teen counts).
- 2026-11-09: Treatment = first year a state raises its minimum
  above the federal level.
- 2026-11-20: Main estimator: Callaway-Sant'Anna; TWFE as comparison.
```

Upload it to the project, and re-upload it whenever it changes (delete the old copy). This single file fixes most "it forgot what we agreed" problems.
:::

::: step Use one chat per task
Inside the project, start a **new chat for each task**: "summarize Neumark-Wascher", "draft the cleaning code", "edit the intro". Short, focused chats stay accurate. When a chat produces a decision, copy it into your decisions file.

::: see
A list of chats inside the project, each named for one task. Most apps let you rename a chat; do it, so you can find things later.
:::
:::

::: step Check your settings once
Open the app's **settings** and look for:

- **Model training / improve the model**: whether your chats can be used to improve the company's models. Decide deliberately. Your university's licensed version may handle this by contract.
- **Memory**: whether the app remembers facts about you across all chats. Look at what it stored. Turn it off for anything sensitive.
- **Connected apps**: which services (Google Drive, email, GitHub) the AI can read. Connect only what you need.
- **Sharing**: whether shared chat links are public.

Details and links: [Privacy, IRB and data](privacy.html#settings-to-check-once).
:::

::: step Improve the instructions once a week
Five minutes every Friday: when the AI made the same mistake twice, add one rule. When a rule never mattered, delete it. Re-upload your decisions file if it changed.
:::

## Project memory vs. app memory

Some apps can remember things about you across all chats ("memory"). That's convenient, but less predictable than project instructions: you can't always see what it inferred. For research, rely on **instructions and files you wrote**. If you use memory, review what it saved from time to time.

::: mia
Mia's project, after two weeks: instructions of 25 lines (she added "report the authors' preferred specification and name the column" after her [first hour](first-hour.html)), eight PDFs renamed `Author_Year_Journal.pdf`, the codebook for her employment data, and a decisions file with nine entries. Every chat is named after its task.
:::

::: other Project instructions in other fields
- **Qualitative sociology:** add your theoretical framing, your codebook, and a rule: "Never invent quotes. Every quote must be copied exactly from a transcript I uploaded, with the file name and line or page."
- **Political science survey experiments:** add your pre-registration and the exact treatment wording, and a rule: "Distinguish pre-registered from exploratory analyses."
- **Psychology:** add your preregistered hypotheses, exclusion criteria and analysis plan.
:::

## Checklist

- [ ] One project per research question, named after the question
- [ ] Instructions filled in from the template, saved outside the app too
- [ ] Three to ten key files, clearly named, nothing restricted
- [ ] A decisions file, uploaded
- [ ] Settings for training, memory and connected apps checked

Next: [How to ask well](asking-well.html).
