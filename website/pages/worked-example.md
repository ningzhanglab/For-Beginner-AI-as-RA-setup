title: A full week, worked example
description: Follow Mia, a made-up economics PhD student, through one week of AI-assisted research, Monday to Friday, with every prompt, check and log entry.
lede: Mia's week before an advisor meeting, start to finish: what she asked, what came back, what she checked, what went wrong and what she logged. Every name, file and number is made up.
minutes: 20
---

::: mia The setup
**Mia** is a second-year economics PhD student. Her question: do state minimum wage increases reduce teen employment? She has a [project](chat-project.html) in her chat assistant with instructions from the template, six papers, the codebook for her county employment data, and a decisions file. Her advisor meeting is Friday at 2 pm. She wants to bring: a short literature map, a first clean dataset with summary statistics, and a one-paragraph research design.
:::

[Review the five chapters](../02_RA_Workflows/index.html). Read the week in order or jump to the sociology example at the end. All files here are invented and cleared for the simulated tasks.

## Monday: literature (2 hours)

**9:00.** Mia asks for search terms, not papers ([Literature review, step 1](literature-review.html#steps)). She gets synonyms and three Google Scholar search strings.

**9:20.** She runs the searches in Google Scholar and RePEc, keeps 34 papers in a Zotero collection, and exports it as a CSV.

**9:50.** She uploads the CSV and asks the AI to group the papers by research design, using only the list. She spot-checks five titles from the answer against her export: all five are there. ✓

**10:15.** She uploads the 6 most relevant PDFs and fills in the comparison table one paper at a time ([Read and understand a paper](reading-papers.html)).

**11:00.** Checking the table, she finds one wrong column (again) and one page number off by the journal's page offset. She fixes both in her notes.

**Log entry:**

| Date | Tool | Task | What I used | How I checked |
|---|---|---|---|---|
| Mon | Chat assistant | Search terms; grouped 34 Zotero papers; comparison table for 6 papers | Groupings; table after corrections | 5 titles vs export; every table cell vs PDF (2 fixes) |

## Tuesday: data (3 hours)

**9:00.** She uploads the first 20 rows of each of her three public files and asks the AI to describe them **before** writing code ([Data and code, step 1](data-and-code.html#steps)). It asks whether population is from the same year as employment. She decides yes, and adds it to her decisions file.

**9:30.** She asks for `01_clean.do` with comments and row counts after every step.

**10:00.** Running it, the merge with the state minimum wage file loses 440 rows. She asks which rows and why, **without changing the merge**. The answer: in one state's rows, county codes were saved without their leading zero, so 44 counties over 10 years (440 rows) didn't match. The AI proposes a one-line fix. She reads it, understands it, runs it: 0 rows lost. ✓

**11:00.** She asks for assertions. One fails: a county-year appears twice. A county changed codes during her period; she decides how to handle it (with a note to ask her advisor) and records it.

**12:00.** Hand checks: three county-years against the raw files. All match. ✓

## Wednesday: design (1.5 hours)

**10:00.** She writes three sentences describing her design, then asks the AI to play a skeptical referee ([Ideas and identification](research-ideas.html)). It lists five threats; two she had thought of, one she hadn't (states that raise minimum wages may also be in stronger labor markets at the time), and two she judges unimportant for her setting.

**10:40.** She asks for a plain-English explanation of why her two-way fixed effects estimate could be biased with staggered timing, and for the names of estimators designed for this. She confirms the explanation in the methods paper her advisor recommended.

**11:15.** She writes her one-paragraph design **herself**, then asks for feedback without rewriting ([Writing](writing.html#feedback-without-rewriting)). The AI's one-sentence summary of her contribution matches what she meant. ✓

## Thursday: analysis and table (2 hours)

**9:00.** She asks for `02_analysis.do`, then a simulation check: fake data with a known effect of −0.05 ([Check AI output](checking.html#code)). Her code recovers −0.049. ✓

**10:00.** On the real data, it runs. She checks N and the number of clusters against her expectations, and exports the table to LaTeX **from Stata**, so no number passes through a chat.

**11:00.** She asks the AI to explain each coefficient in plain words, and checks two against the table.

## Friday: prepare and meet (1 hour)

**10:00.** She asks the AI to quiz her on her own design, one hard question at a time ([Ideas, step 6](research-ideas.html#steps)). Two questions stump her; she prepares answers.

**11:00.** She updates the decisions file and the AI use log, and adds two rules to her project instructions:

- "Report the authors' preferred specification and name the column."
- "Store all geographic codes as zero-padded strings."

**2:00 pm.** Advisor meeting. Her advisor asks how she found the 34 papers, and whether she checked the merge. She can answer both in a sentence.

## What made the week work

| Habit | Where it showed up |
|---|---|
| Real databases for references | Monday: all 34 papers were real |
| Scripts, not cleaned files | Tuesday: the 440-row problem was visible and fixable |
| Checks that fail loudly | Tuesday: the duplicate county surfaced before analysis |
| Asking for objections | Wednesday: a threat she hadn't considered |
| Simulation | Thursday: confidence that the estimator code works |
| A log and a decisions file | Friday: two-minute preparation, clear answers |

::: other The same week, in sociology
**Jordan** (also made up) studies how gig workers manage income volatility, with 30 interviews. Monday: literature, same as Mia. Tuesday: Jordan's IRB doesn't approve AI tools for transcripts, so Jordan writes 8 made-up excerpts in the style of the interviews and drafts a codebook with the AI from those. Wednesday: Jordan codes 5 real transcripts by hand, offline, and refines the codebook. Thursday: the AI critiques Jordan's interview guide for leading questions. Friday: Jordan asks the AI to play a skeptical discussant on case selection. No transcript ever leaves Jordan's university-approved storage.
:::
