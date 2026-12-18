title: Prompt library
description: Copy-ready prompts for every research-assistant task on this site, for economics and other social sciences.
lede: Copy, paste, and replace anything in [square brackets]. Each prompt is written so the answer is checkable. Edit freely, and save the ones that work for you.
minutes: 5
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

::: tip Use them inside a project
These prompts assume your [project instructions](chat-project.html) already say who you are, what your project is, and the rules (no invented references, page numbers, "not stated"). If you're in a plain chat, paste the key rules at the top.
:::

## Understanding a concept

```prompt
Explain [concept, e.g. the parallel trends assumption] to a
[first-year economics PhD student]. Use one concrete example from
[my setting: minimum wages and teen employment]. Then give one common
misunderstanding and why it's wrong. Under 300 words.
```

```prompt
I think [concept] means [my understanding]. Is that right? Point out
anything wrong or incomplete. Don't just agree with me.
```

```prompt
Give me a five-question quiz on [concept], one question at a time.
Wait for my answer each time, then explain what I got right or wrong.
```

## Reading a paper

```prompt
From the attached paper only, fill in this table with a page number for
every cell ("not stated" if absent): research question | setting, data,
years, unit | sample size | treatment definition | outcome | identification
strategy in the authors' terms | key assumption | main estimate (preferred
spec, exactly as printed, with SE, table, column) | stated limitations.
```

```prompt
On page [P], equation ([N]): explain each symbol, then what the equation
says in plain English, then which coefficient in Table [T] corresponds to
which term.
```

```prompt
Table [T] on page [P]: write one sentence per coefficient in column [C],
with units and whether it's significant at 5%. Don't round differently
from the table.
```

## Literature

```prompt
My question: [question]. Suggest search terms, synonyms and JEL codes, and
three search strings for Google Scholar. Do not list any papers.
```

```prompt
Attached is my list of papers exported from Zotero. Using ONLY this list,
group them by [research design / data / finding], order by year within
groups, and flag any that seem off-topic. Do not add any paper.
```

```prompt
Using only the comparison table for these [N] papers, draft a one-page
literature map: agreements, disagreements, which design choices explain
them, and where my question fits. Cite only these papers. Mark your
inferences with [INFERENCE].
```

## Ideas and design

```prompt
Act as a skeptical referee at a top [field] journal. Here's my design:
[2-4 sentences]. List the 5 strongest threats to identification, with a
concrete story for each in my setting, the direction of bias, and a test
or design change. Be blunt.
```

```prompt
Imagine this project failed two years from now. Give the 5 most likely
reasons and, for each, what I could check this month.
```

```prompt
Ask me the 8 hardest questions faculty would ask about this idea in a
10-minute workshop slot, one at a time. After each of my answers, show
me how to make it shorter and clearer.
```

## Data and code

```prompt
Before writing code: here are the first 20 rows and columns of [files] and
the codebook. Describe each file's unit of observation, the merge keys,
format problems, and anything ambiguous. Ask me questions.
```

```prompt
Write a [Stata do-file / R script] that [task]. I'm a beginner: comment
every line in plain English. Print row counts after every step and list
unmatched keys after every merge. Don't fill in missing values; flag them.
Read raw files from data/raw/ and never change them.
```

```prompt
Running the script stops with this output: [paste the last lines and the
whole error]. Explain the error in plain English and give the smallest fix.
Don't change anything else.
```

```prompt
After [step], rows went from [A] to [B]. Which rows were lost and why?
Write code that lists them, without changing [the step].
```

```prompt
Add checks that stop the script with a clear message if: [no duplicate
unit-years; values within range; missing share below X%]. Explain each.
```

```prompt
Write code that simulates data where the true effect of [X] on [Y] is
[value], then runs my estimation code on it and shows whether it
recovers that value.
```

```prompt
Translate this [Stata] code into [R with tidyverse and fixest], same steps
and comments. Then list where the languages behave differently (missing
values, strings, sorting) and how you handled it.
```

## Replication

```prompt
Read the README and every script in this replication package. Don't run
anything. Make a table: output | script | input data | software needed.
Then list what will likely break today.
```

```prompt
Compare each coefficient and SE in Table [T] of the paper with our output.
Show both and the difference; flag differences larger than rounding.
Don't explain them yet.
```

## Qualitative and survey work

```prompt
My research question: [question]. Here are [N] made-up example excerpts in
the style of my interviews. Draft a codebook of 8-12 codes: name,
definition, when to use, when not to use, example. Flag overlaps.
```

```prompt
Using ONLY the attached codebook, code each response below. Output:
response_id | codes | exact words that justify each code. NONE if no code
fits. Don't create new codes.
```

```prompt
For each draft survey item below, say whether it's double-barreled,
leading, ambiguous, uses jargon, or has unbalanced options, and suggest
a neutral rewording measuring the same construct.
```

## Writing

```prompt
Edit for clarity and concision. Don't change numbers, variable names,
citations, equations or technical terms. Keep my voice. Show the edit,
then list every change and why.
[paste]
```

```prompt
Read this as a busy referee. Don't rewrite. In one sentence each: the
question, the answer, the contribution as you understand them. Then quote
where you got lost, and list claims that need evidence.
[paste]
```

```prompt
Turn this regression output into a LaTeX table with booktabs: coefficients,
SEs in parentheses, stars at 10/5/1%, N and controls rows. Don't change
any number.
```

```prompt
Here are fictional comments on my own draft. Make a table: comment (quoted exactly) | my
planned response (leave blank) | where in the paper. Group related comments.
```

## Teaching

```prompt
Write [N] practice problems in the style of the attached problem set on
[topic], with different numbers and contexts, and full solutions. Mark the
step where students usually go wrong.
```

```prompt
Draft a rubric for this assignment: [N] criteria, full/partial/no credit
descriptions, points summing to [total], and an example answer at each
level for one criterion.
```

## Wrapping up a chat

```prompt
Summarize this chat in five bullets I can paste into a new chat: the task,
decisions made, open questions, files used, next step.
```

## Prompt habits that help

- **Name the files** to use, and say "only these".
- **Ask for checkable output:** page numbers, table cells, runnable code, exact quotes.
- **Say what to do when information is missing:** "not stated", "UNSURE", "ask me".
- **Say what must not change** when editing.
- **Give the audience and length.**
- **Tell it how you'll check:** "I'll compare three rows to the PDF."
