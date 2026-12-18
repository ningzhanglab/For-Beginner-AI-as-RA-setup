title: Your first hour
description: Set up a research project in an AI chat assistant, give it one paper you know well, get a page-numbered summary, and verify the claims yourself.
lede: In one hour you'll learn the whole supervisor loop on something you can verify: set up a project, give it one paper you know well, ask for a structured summary, and check the claims against the paper.
minutes: 60
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

## Before you start

This is the longer version of the [15-minute task](../00_Start_Here/First_Task_In_15_Minutes.html). Choose either. Marks describe one reply only. Skip them if you prefer. Without a permitted PDF or account, [read the worked check](checking.html).

You need:

- An account with **one** chat assistant: ChatGPT, Claude or Gemini. If your university offers one through single sign-on, use that (it usually has stronger data protections). If you're unsure which to pick, read [Choose your tools](choose-tools.html) first; any of the three works for this exercise.
- The PDF of **one published paper you know well**: ideally one you've presented in a reading group or used in your own work. Not a confidential draft.
- A way to take notes: a Word document, Google Doc or paper.

::: mia
Mia uses a classic minimum wage paper she presented in her first-year labor class. She knows its main table almost by heart, which makes it a perfect test.
:::

## Part 1: Set up (15 minutes)

::: step Sign in and find the projects area
Open your assistant in a web browser on a laptop and sign in. Look in the **left sidebar** for an area that groups chats:

- **ChatGPT:** **Projects** in the left-hand menu.
- **Claude:** **Projects** in the left sidebar, then **New project**.
- **Gemini:** there is no "projects" area with the same name. Use a **skill** for standing instructions: in the sidebar, **Customize**, then **Skills** (if you don't see Customize, click **More** first). Or use **Gemini Notebook** for answers grounded in your files (see [Choose your tools](choose-tools.html)).

::: see
A button to create a new project (or skill), and a list of any you already have. If you've never used it, the list is empty.
:::

::: if
Menu names change. If you can't find it, search the app's official help for "projects" (links on [Set up a research project](chat-project.html#where-the-buttons-are)). Some features depend on your plan or your university's settings. If projects aren't available to you, you can still do this exercise: paste the instructions from Step 3 at the top of a new chat.
:::
:::

::: step Create a project named after one question
Click the button to create a new project. Name it after **one research question**, not "Research":

- Good: `Test: [paper author year] summary`
- Later, for real work: `Min wage and teen employment`

::: see
An empty project page with a place for **instructions** and a place for **files** (Claude calls them project knowledge).
:::
:::

::: step Paste the instructions
Find the project's **instructions** box (in some apps it's under a settings or edit icon on the project page). Paste this, and save:

```prompt
You are my research assistant for an economics PhD project.
- Answer only from the files I give you. If something is not in them,
  say "not in the files".
- When you summarize a paper, give a page number for each claim.
- Never invent references, numbers or quotes. If unsure, say so.
- Quote numbers exactly as printed, with their units.
- Keep answers short. Use plain English.
```

::: see
The instructions saved on the project page. Start a chat in the project and check that the instructions apply.
:::

::: tip
If you're not in economics, change the first line to your field: "for a sociology PhD project", "for a political science dissertation".
:::
:::

::: step Add the paper
Upload the PDF to the project's **files** (or **project knowledge**). Give it a clear name first if it's called something like `download (3).pdf`: `AuthorYear_Journal.pdf`.

::: see
The file listed in the project. Some apps show a small progress bar while they process it.
:::

::: if
If upload fails, the PDF may be a scan (an image of text). Try a different copy from the journal's site. Check a sentence against your copy before relying on the extraction.
:::
:::

## Part 2: Ask (5 minutes)

::: step Start a chat inside the project and send the brief
Click **New chat** from **inside the project** (so the instructions and file apply). Paste:

```prompt
Summarize the attached paper in this format:
1. Research question (one sentence)
2. Data: source, years, unit of observation, sample size
3. Identification strategy (2 to 3 sentences, in the authors' terms)
4. Main result: the key estimate exactly as printed, with its
   units, standard error, and the table and page where it appears
5. One limitation the authors themselves mention, with page number
Give a page number for every item. If an item isn't in the paper,
write "not stated".
```

::: see
A structured answer with five numbered items and page numbers, usually within a minute.
:::

::: if
If the answer has **no page numbers**, reply: "Add a page number to every item." If it seems to describe a **different paper**, check the file actually uploaded to this project.
:::
:::

## Part 3: Check (30 minutes)

This is the part most people skip, and it's the most valuable 30 minutes on this site.

::: step Put the paper and the answer side by side
Open the PDF in one window and the AI's answer in another. On a laptop, drag them to the left and right halves of the screen.
:::

::: step Score each item
Optional. Go through the five items. For each, write down one of three marks:

| Mark | Meaning |
|---|---|
| ✓ **Right** | Correct, and the page number is right |
| ~ **Partly** | Roughly right but vague, generic, or the page is wrong |
| ✗ **Wrong** | Incorrect, invented, or about something the paper doesn't say |

Check these things in particular:

- [ ] Is each **page number** right?
- [ ] Is the key estimate **exactly** as printed: same number, sign, units and decimal places?
- [ ] Is the identification strategy described **the way the authors describe it**, or in generic textbook terms?
- [ ] Is the limitation one **the authors mention**, or one the AI thought of?
- [ ] Is the sample size right, and for the right sample (full sample vs. estimation sample)?

::: mia
Mia scores 3 right, 1 partly, 1 wrong. The research question, data and limitation were right. The identification strategy was "partly": accurate but generic. The main result was **wrong**: the AI reported the coefficient from column 1 instead of the preferred specification in column 4, and the page number pointed to the abstract.
:::
:::

::: step Ask about anything that's off
For each item that wasn't fully right, ask directly and specifically. Don't ask "are you sure?"; it may simply agree with itself or flip without reason. Point to the evidence:

```prompt
Item 4 says the main estimate is [number]. Table [N] on page [P]
shows [number] in column [C], which the authors call their preferred
specification on page [P2]. Which is right, and where exactly did
you read your number?
```

::: see
Usually a correction that names the right table and column. Note whether it **admits** the error cleanly or **defends** it. Both are useful to know about this tool.
:::
:::

## Part 4: Improve (10 minutes)

::: step Add one rule that would have prevented the mistake
Go back to the project's instructions and add **one line** that targets what went wrong. Examples:

- "Report the authors' **preferred** specification unless I ask otherwise, and say which column it is."
- "Describe identification strategies in the authors' own terms, with a quote and page number."
- "Page numbers refer to the printed page number on the page, not the PDF page count."

This is how a project gets better: one rule per repeated mistake.
:::

::: step Write down your score
Write a line in your notes, for example: *"Summaries, [tool], [date], this reply only: 3/5 right. Main estimate wrong (wrong column)."* This is the start of your [AI use log](templates.html#ai-use-log) and your personal evidence about where this tool slips.
:::

## What you just learned

- **Project instructions can guide later chats.** Check the reply follows them.
- **Check each source.** A page number gives you a place to look.
- **Checking takes longer than asking.** That's normal. It gets faster as you learn where the tool slips, and you can record the corrections you made.
- **"Are you sure?" is a weak question.** "Table 2 says X, where did you get Y?" is a strong one.

::: other The same exercise in other fields
- **Sociology or anthropology:** use an article you know well and ask for the field site, sampling, number of interviews, analytic approach, and the main argument with a supporting quote and page number.
- **Political science:** a survey experiment paper; ask for the treatment wording, sample and its source, the main effect with its standard error, and any pre-registration.
- **Psychology:** ask for the preregistered hypotheses, N after exclusions, the key test statistic exactly as printed, and the stated limitations.
:::

Next: set up your real project. Start with [Choose your tools](choose-tools.html).
