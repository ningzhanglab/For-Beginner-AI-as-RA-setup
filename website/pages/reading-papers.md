title: Read and understand a paper
description: Use AI to read empirical papers faster and more deeply: structured summaries, identification strategies, notation, tables, and self-quizzing, with page numbers you can check.
lede: AI is an excellent reading companion: it explains notation, unpacks identification strategies and quizzes you. It is not a substitute for reading. Used well, it helps you read more papers more deeply.
minutes: 15
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

**Goal:** understand a paper well enough to explain its question, design, main result and weaknesses to your advisor, in less time than reading alone.

::: mia
Mia has 12 papers on her reading list before her next advisor meeting. She reads the 4 central ones closely with AI help, and uses AI summaries to decide which of the other 8 deserve a close read.
:::

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| A first structured summary, with page numbers | Reading the introduction, main results table and conclusion yourself |
| Explaining notation, equations and jargon at your level | Deciding whether the explanation matches the paper |
| Explaining the identification strategy and its assumptions | Judging whether those assumptions are believable |
| Turning a results table into plain sentences | Checking the numbers against the table |
| Quizzing you on the paper | Answering without looking |

## Steps

[See a finished check with fictional evidence](checking.html). For your own work, confirm licence and sharing permission before attaching a paper.

::: step Upload the paper to your project
Add the PDF to your [research project](chat-project.html), named `Author_Year_Journal.pdf`. Use the published version if you can, and note which version (working paper or published) you're reading; they can differ.
:::

::: step Get a structured summary
```prompt
From the attached paper only, fill in this table. Give a page number
for every cell. If something isn't in the paper, write "not stated".

| Item | Answer | Page |
| Research question (one sentence) | | |
| Setting, data source, years, unit of observation | | |
| Sample size used in the main estimates | | |
| Treatment or main explanatory variable, as defined | | |
| Outcome(s), as defined | | |
| Identification strategy (2-3 sentences, authors' terms) | | |
| Key assumption(s) the strategy relies on | | |
| Main estimate, preferred spec, exactly as printed, with SE | | |
| Robustness checks that matter most | | |
| Limitations the authors state | | |
```

::: see
A filled table. Some cells may say "not stated", which is a good sign that it's not guessing.
:::
:::

::: step Read the key parts yourself
With the table beside you, read the **abstract, introduction, main results table and conclusion** yourself. This takes 20 to 40 minutes for a typical empirical paper. While you read, tick or correct each cell of the table.

::: tip
The AI summary makes your reading faster because you know what to look for. It doesn't replace it. Advisors and referees can tell within a minute whether you've read a paper.
:::
:::

::: step Ask it to explain what you don't understand
Point to the exact place:

```prompt
On page 14, equation (3). Explain each symbol, then explain in plain
English what the equation says, for someone who knows OLS but not
event studies. Then tell me which coefficient in Table 2 corresponds
to which term in the equation.
```

```prompt
The paper says identification "relies on the parallel trends assumption
conditional on region-by-year fixed effects" (page 9). Explain what that
means for this specific setting, give a concrete story in which it would
fail, and tell me which figure or test in the paper speaks to it.
```
:::

::: step Turn a results table into sentences
```prompt
Table 3 on page 18: write one plain-English sentence for each
coefficient in column 4, including its units and whether it is
statistically different from zero at the 5% level. Don't round
differently from the table.
```

Then check two or three of the sentences against the table yourself.
:::

::: step Quiz yourself
```prompt
Quiz me on this paper. Ask one question at a time, in this order:
question, data, identification, main result, one weakness. Wait for
my answer before you reply, then tell me what I got right and wrong,
citing page numbers.
```

This is the fastest way to find out whether you understood the paper or just recognized it.
:::

::: step Save what you learned
Paste the corrected table into your reading notes (or a literature spreadsheet), and add one line to your [AI use log](templates.html#ai-use-log).
:::

## Reading many papers quickly (triage)

When you have a long list, use AI to decide which papers deserve a close read:

```prompt
Attached are 8 papers. For each, in two lines: the identification
strategy and the main estimate with its page. Then rank them by how
relevant they are to my question, which is in the project
instructions, and explain the ranking in one sentence each.
Use only these papers.
```

Then read the top few closely. Don't cite a paper you know only from an AI summary.

## Check

- [ ] Every cell of the summary table checked against the PDF, with correct page numbers
- [ ] Main estimate matches the preferred specification, with units and sign
- [ ] I read the introduction, main table and conclusion myself
- [ ] I can explain the identification strategy without looking
- [ ] Noted which version of the paper I read

## Watch out

- **Wrong column.** Results tables have many columns. AIs often report column 1 instead of the authors' preferred specification. Ask for the column explicitly.
- **Generic identification stories.** "Uses difference-in-differences to compare treated and control groups" is true of hundreds of papers. Ask for the authors' own terms, with a quote.
- **Mixing papers.** With several PDFs in a project, it can attribute one paper's result to another. Ask about one paper at a time, and name the file.
- **Page numbers.** The printed page number and the PDF's page count often differ. Say which you want.
- **Paywalled papers.** Check whether the library licence permits sending the PDF to this service before uploading.

::: other In other fields
- **Qualitative and historical work:** ask for the argument, the evidence types (interviews, archives, observation), how cases were selected, and two passages that best support the main claim, each quoted exactly with a page number. Then check the quotes.
- **Political science and psychology experiments:** ask for the pre-registration status, the exact treatment wording, exclusions, the main test statistic as printed, and any deviations from the pre-analysis plan.
- **Theory papers:** ask for the model's primitives, the key assumption that drives the main result, and a simple numerical example of the main proposition. Work the example by hand.
:::
