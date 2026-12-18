title: Writing, LaTeX and slides
description: Use AI as an editor that keeps your voice, numbers and citations intact; get LaTeX help, slide outlines and referee-response drafts; and know where your own words are required.
lede: The best use of AI in writing is as an editor and a reader, not an author. You write the draft; it helps you see what's unclear, tighten sentences, fix LaTeX and prepare slides, without touching your numbers or your argument.
minutes: 15
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

**Goal:** clearer writing in your own voice, with every number, term and citation unchanged.

::: mia
Mia's second-year paper introduction is three pages long and her advisor wrote "too long, what's the contribution?" in the margin. She uses AI to find the problem, then rewrites it herself.
:::

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Line edits for clarity and concision | The argument, the claims and the structure |
| Finding unclear sentences and undefined terms | Deciding what to say |
| Reader feedback: "what's the contribution, as you understand it?" | Your contribution statement |
| LaTeX errors, tables and formatting | Checking the compiled output |
| Slide outlines from your paper | The story you tell |
| A first draft of a referee-response table | Every response's substance and tone |
| Grammar and style in a second language | Your voice |

## Check the meaning after an edit

Teaching simulation, separate from Mia. Imagine you have checked the 2007 country chart and its source notes.

> **Original** · Higher GDP per person is associated with longer life expectancy in this sample.

> **Suggestion** · Higher income causes people to live longer.

**Reject** the new causal claim. It also drops the sample restriction and switches from countries to people.

```text
Keep the year, the country comparison and the association.
Make the sentence easier to read without adding a causal claim.
```

**Possible revision** · In this 2007 sample, countries with higher GDP per person tended to have longer life expectancy.

In *LaTeX for Academic Writing*, compare the sentence in the `.tex` source, then reopen the finished PDF. In *GitHub for Research*, review the text difference. Without files, compare the two sentences above. If you only have the original brief, leave the finding open.

## Editing without changing meaning

::: step Ask for an edit with explicit limits
```prompt
Edit the paragraph below for clarity and concision.
- Don't change any numbers, variable names, citations, equations
  or technical terms.
- Keep my argument and voice. This is an edit, not a rewrite.
- Show the edited paragraph, then a list of every change and why.

[paste one or two paragraphs]
```

Work a paragraph or two at a time. Long passages get rewritten more aggressively than you want.
:::

::: step Compare side by side
Read your version and the edit side by side. Accept changes one at a time. Check every number, citation and term against your original.

::: tip Word's Compare feature
In Microsoft Word, paste the edited text into a new document and use **Review → Compare** to see every change as tracked changes. In Overleaf, the history view shows changes between versions.
:::
:::

## Feedback without rewriting

Often the most useful thing is a reader, not an editor:

```prompt
Read my introduction below as a busy referee would. Don't rewrite it.
1. In one sentence each: what's the question, the answer, and the
   contribution, as you understand them?
2. Where did you get lost or bored? Quote the sentence.
3. Which claims need a citation or evidence?

[paste introduction]
```

If its one-sentence contribution doesn't match what you meant, the problem is in your text, and now you know where.

::: mia
The AI summarized Mia's contribution as "a new estimate of minimum wage effects". She meant "county-level estimates that separate effects in high- and low-wage labor markets". She rewrote her second paragraph to say that in its first sentence, and cut a page of background.
:::

## LaTeX help

| You want | Ask |
|---|---|
| Fix a compile error | "This LaTeX error appears: [paste the whole log section]. What's wrong and what's the smallest fix?" |
| A regression table | "Turn this Stata/R output into a LaTeX table with booktabs: coefficients and standard errors in parentheses, stars at 10/5/1%, N and controls rows. Don't change any number." |
| An equation | "Write this in LaTeX: [describe or paste]." Then compile and compare. |
| A figure layout | "Two figures side by side with subcaptions, using subcaption." |

Better still: produce tables **from your code** (with `esttab` in Stata or `modelsummary`/`etable` in R), so numbers never pass through a chat. Ask the AI to write that export code instead of typing the table.

New to LaTeX? See [LaTeX for Beginners](https://github.com/ningzhanglab/LaTeX-for-Beginners).

## Slides

```prompt
From my paper (attached), draft an outline for a 15-minute talk:
10 slides, one message per slide as a full sentence title, and what
goes on each (figure, table, or 3 bullets max). Use only results in
the paper.
```

Build the slides yourself from the outline. Check every number against your tables.

## Referee responses

```prompt
Here are comments on my own draft that I have permission to share. Make a response table:
| Comment (quoted exactly) | My planned response | Where in the paper |
Leave "My planned response" blank for me to fill in. Group related
comments. Don't paraphrase the referee.
```

Then write each response yourself. The AI can help polish tone ("make this more courteous and concise without changing what I'm agreeing to"), but the substance, and any promise of new analysis, is yours.

## Writing in a second language

AI editing is a real equalizer for non-native English writers. Two cautions: keep your own voice (ask it to "fix grammar and awkward phrasing only"), and check the AI policy of your course, program or journal, since some ask you to disclose language editing (Springer Nature, for example, asks for AI-assisted copy editing to be declared; Elsevier doesn't require disclosure of basic grammar and spelling checks). See [Disclosure and ethics](disclosure.html).

## Where your own words are required

- **Course assignments** where the syllabus restricts AI.
- **Personal statements and applications** (fellowships, jobs, grants) that say the text must be your own.
- **Exams and qualifying papers**, unless explicitly allowed.
- **Peer reviews** you write for journals or funders.

When in doubt, ask, and keep your [AI use log](templates.html#ai-use-log).

## Check

- [ ] Numbers, citations, equations and terms unchanged
- [ ] No new claims or citations I didn't add myself
- [ ] It reads in my voice
- [ ] Tables produced by code, or checked number by number
- [ ] AI use recorded and disclosed as required

## Watch out

- **Inflation.** AI edits tend to add words like "crucial", "robust" and "novel". Delete them unless they're true and needed.
- **Hedging changes.** "May reduce" becoming "reduces" (or the reverse) changes your claim. Check every hedge.
- **Citations sneaking in.** An editor shouldn't add references. If one appears, it may not exist.
- **Sameness.** Everyone's AI-edited prose starts to sound alike. Keep what's distinctive about yours.
