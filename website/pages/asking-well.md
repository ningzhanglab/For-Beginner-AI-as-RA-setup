title: How to ask well
description: The task brief: how to turn a vague request into one an AI can do well and you can check, with before and after examples from economics and social science.
lede: Most disappointing AI answers come from vague requests. A short task brief, the same one you'd give a human RA, fixes most of them. No "prompt engineering" tricks needed.
minutes: 15
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

[See a first request and reply](../00_Start_Here/First_Conversation.html) or [open the full task brief](../03_Templates/Task_Brief.html).

## The five parts of a good request

| Part | Question it answers | Example |
|---|---|---|
| **Task** | What exactly should it do? | "Write a one-page summary table of these four papers." |
| **Materials** | Which files or text should it use? | "Use only the four attached PDFs." |
| **Done means** | What does a finished answer look like? | "A table with columns: question, data, identification, main estimate with table and page." |
| **Rules** | What must it not do? | "Don't add papers. If a cell isn't in the paper, write 'not stated'." |
| **Audience and format** | Who is it for, how long? | "For my advisor meeting. Under 300 words." |

You don't need all five every time. A quick question ("what does `xtset` do in Stata?") needs only the task. A task whose output you'll **use** needs all five.

::: key
Ask for answers you can **check**: page numbers, table numbers, code you can run, quotes you can search for. An answer you can't check is an answer you can't use.
:::

## Before and after

### Reading a paper

**Before:**

```prompt
What does this paper find?
```

**After:**

```prompt
From the attached PDF only:
1. The main estimate in the authors' preferred specification, exactly
   as printed (number, standard error, units), with table, column and page.
2. In two sentences, what population and period it applies to.
3. One robustness check that changes the result, if any, with page.
If something isn't in the paper, write "not stated".
```

The second version tells it where to look, what counts as "the result", and what to do when unsure.

### Writing code

**Before:**

```prompt
Write Stata code for a diff in diff.
```

**After:**

```prompt
I use Stata 18 and I'm a beginner. My data is a county-year panel in
county_panel.dta with variables: county_fips (string), state_fips,
year (2010-2019), teen_emp (count), treated (1 if the state's minimum
wage is above the federal level that year), pop.

Write a do-file that:
1. Loads the data and declares it as a panel.
2. Runs a two-way fixed effects regression of log(teen_emp) on treated
   with county and year fixed effects, clustering by state.
3. Prints the number of observations and counties used.
Comment every line in plain English. Then tell me in two sentences
what the coefficient on treated means and one reason it could be biased.
```

### Editing writing

**Before:**

```prompt
Make this better.
```

**After:**

```prompt
Edit the paragraph below for clarity and concision. It's the second
paragraph of my paper's introduction, for an economics audience.
- Don't change any numbers, variable names, citations or technical terms.
- Keep my argument and my voice; this is an edit, not a rewrite.
- Show the edited version, then list every change you made and why.

[paste paragraph]
```

## Five habits that make answers better

### 1. Give it the files, not your memory of the files

"The paper I'm thinking of uses border counties" invites a guess. Uploading the paper doesn't.

### 2. Make the task small

"Help with my data" is too big. "Write code that merges these two files on county and year and lists rows that didn't match" is the right size. A good test: **could you check the answer in under 15 minutes?** If not, split the task.

### 3. Say what to do when information is missing

Add one of these lines to anything important:

- "If it isn't in the file, write 'not stated'."
- "Mark anything you're unsure of as UNSURE."
- "Ask me before making an assumption about [X]."

### 4. Don't lead the witness

| Leading (gets agreement) | Neutral (gets an answer) |
|---|---|
| "The effect is negative, right?" | "What sign is the effect in Table 2, column 4?" |
| "My instrument is valid, isn't it?" | "List the conditions for this instrument to be valid and, for each, the strongest reason it might fail here." |
| "This paragraph is clear, yes?" | "Which sentence in this paragraph is hardest to follow, and why?" |

### 5. Ask for the opposite case

Once a week, ask it to argue against you:

```prompt
Act as a skeptical referee at a top field journal. Give the three
strongest objections to the research design described in my
decisions file. For each, say what evidence would answer it.
```

## Follow-ups that work

When the first answer isn't right, a precise follow-up beats starting over.

| Problem | Follow-up |
|---|---|
| Too long | "Cut this to five bullets. Keep only what I need to decide X." |
| Too generic | "Make it specific to my data: county-year panel, 2010 to 2019, public QCEW counts." |
| A wrong fact | "You said X. Page 12 says Y. Which is right, and where did you read X?" |
| Code error | "Running it gives this error: [paste the whole error]. What's wrong, and what's the smallest fix?" |
| It changed too much | "Undo everything except the changes to sentences 2 and 4." |
| Unclear | "Explain that again for someone who has taken one semester of econometrics. Use an example from my project." |

## When to start a new chat

Start fresh when:

- you're switching to a different task;
- the chat has gone on for a long time and answers start ignoring earlier details;
- it keeps repeating the same mistake despite corrections.

Before you leave the old chat, ask for a hand-off note:

```prompt
Summarize what we decided in this chat in five bullets I can paste
into a new chat: the task, decisions, open questions, and files used.
```

Paste anything lasting into your decisions file.

## The task brief template

For anything you'll actually use, fill in this brief. It takes two minutes, and it's the same note you'd give a human RA.

```prompt
TASK: [one sentence]
FILES: [which files to use; "only these"]
DONE MEANS: [the exact output: a table with these columns / a do-file
that runs and prints X / a list of N items]
RULES: [what not to change; what to do if information is missing]
CHECK: [how I will check it, e.g. "I'll compare 3 rows to the PDF"]
FORMAT: [length, audience]
```

Telling the AI how you'll check its work, the CHECK line, tends to make it more careful about exactly those things.

::: mia
Mia's first briefs were one line long, and she spent more time fixing the answers than she saved. Her briefs now take two minutes to write, using the template, and she saves the good ones in a "prompts" document so she can reuse them. The [prompt library](prompts.html) on this site is a starting point for yours.
:::

::: other In other fields
- **Interview research:** "From transcript T07 only, list every passage where the respondent talks about job search. Quote each passage exactly with its line numbers. Don't interpret yet."
- **Survey research:** "Here are my draft items. For each, say whether it's double-barreled, leading or ambiguous, and suggest a neutral rewording. Don't change the construct being measured."
:::
