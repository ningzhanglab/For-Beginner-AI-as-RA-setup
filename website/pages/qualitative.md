title: Interviews, text and surveys
description: Use AI carefully for qualitative and survey research: codebooks, coding open-ended responses with human checks, transcripts and IRB, and survey question design.
lede: AI can speed up qualitative and survey work: drafting codebooks, pre-coding open-ended responses, and finding problems in survey questions. It also raises the hardest privacy questions and the most subtle validity ones. This page covers both.
minutes: 20
---

**Goal:** use AI to make qualitative and survey work faster without giving up confidentiality, transparency or rigor.

::: warn Start with your IRB and consent forms
Interview recordings, transcripts and open-ended survey answers often identify people even after names are removed. **Before uploading any of it to an AI tool, check your IRB protocol and consent forms** and ask your IRB if they're silent. See [Privacy, IRB and data](privacy.html). Everything below assumes you're working with data you're allowed to share with the tool, or with made-up examples.
:::

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Drafting a codebook from your research question and examples | Deciding the codes and their definitions |
| A first-pass coding of text against your codebook | Coding a sample yourself and comparing |
| Finding candidate passages on a theme, with exact quotes | Reading the passages in context |
| Spotting double-barreled, leading or unclear survey items | Deciding the final wording |
| Translating questionnaires, as a draft | Professional or back-translation and piloting |
| Summarizing themes across many short answers | Interpreting what they mean |

## Try one fictional interview

::: other Jordan’s interview guide
**Draft** · How has the unpredictable schedule made your life more stressful?

**Suggestion** · Can you describe how your work schedule affects your daily life?

**Decision** · The first wording assumes both stress and unpredictability. Keep the open question if it fits your purpose. Ask about notice separately.

**Invented answer** · “I get my shifts on Sunday night for Monday.”

**Possible code** · Short notice. The quote supports timing. It tells us nothing yet about stress. Keep the original words alongside the code.
:::

[See the same idea with line numbers, coding rules and a start file](../03_Templates/Example_Interview_Coding.html).

## Building a codebook

::: step Draft codes from your question and a few examples
```prompt
My research question: [how do young workers decide whether to take a
second job?]. Here are 6 made-up example excerpts in the style of my
interviews: [paste]. Draft a codebook with 8-12 codes. For each code:
name, one-sentence definition, when to use it, when NOT to use it, and
one example from the excerpts. Flag codes that overlap.
```

Using **made-up excerpts** written in the style of your data lets you get help without sharing real transcripts.
:::

::: step Refine it yourself
Edit the definitions until they say what **you** mean. Merge overlapping codes. Add codes that come from your theory. The codebook is a research decision; record changes in your decisions file.
:::

## Coding open-ended text with AI, and checking it

If you're allowed to share the text with the tool (for example, anonymous open-ended survey answers covered by your protocol), AI can do a first pass. Treat it like a new human coder: train, test, measure agreement.

::: step Code a sample yourself first
Code 50 to 100 responses yourself, blind to any AI output. This is your reference set.
:::

::: step Have the AI code the same sample
```prompt
Using ONLY the codebook attached, assign one or more codes to each
response below. Output a table: response_id | codes | the exact
words that justify each code. If no code fits, write NONE. Don't
create new codes.
[paste responses with IDs]
```
:::

::: step Measure agreement
Compare its codes with yours, code by code. Compute agreement (simple percent agreement, and Cohen's kappa if your field expects it; ask the AI for code to compute it and check the result on a small example by hand). Read every disagreement: is the AI wrong, are you, or is the codebook unclear?

::: if Agreement is low
Fix the codebook definitions first (that usually helps most), then try again on a **new** sample. Don't keep tuning on the same sample, or you'll overfit to it.
:::
:::

::: step Decide, and report it
If agreement is good enough by your field's standards, you might let the AI code the rest and **hand-check a random sample** of its codes. Report the whole procedure in your methods section: tool, date, prompt, codebook, agreement statistics, and how you checked.
:::

## Finding passages and quotes

```prompt
From the transcripts attached (allowed under my IRB protocol), find
passages where respondents talk about [scheduling uncertainty].
Quote each passage EXACTLY, with the file name and line numbers.
Don't paraphrase, summarize or combine passages.
```

Then **open each transcript and find each quote**. AIs can blend two passages, tidy up spoken grammar or invent a fitting quote. A quote in your paper must be word for word what the person said.

## Survey design

::: step Critique your items
```prompt
Here are my draft survey items for [measuring job search effort among
unemployed young adults]. For each item, say whether it is
double-barreled, leading, ambiguous, uses jargon, or has unbalanced
response options, and suggest a neutral rewording that measures the
same construct. Don't add new items.
```
:::

::: step Check your treatments (survey experiments)
```prompt
These are my control and treatment vignettes. List every way they
differ besides the intended manipulation (length, tone, details,
reading level). Suggest edits so they differ only in [the manipulation].
```
:::

::: step Then pilot with people
AI critique is a cheap first pass. It does not replace cognitive interviews and a pilot with real respondents. Use the AI to draft the cognitive interview protocol if you like.
:::

::: warn Don't use AI to fake respondents
Using AI-generated answers in place of real respondents, or to "fill in" missing survey responses, is not data about people. If you study AI-simulated respondents as a research topic, say so explicitly and follow your field's emerging standards.
:::

## Transcription

Automated transcription tools are widely used and can save many hours. Before using one: check that your IRB allows it, where the audio is processed and stored, and whether it's used for training. Always proofread transcripts against the audio for anything you'll quote.

## Check

- [ ] IRB and consent forms allow the tool for this data, or I used made-up examples
- [ ] Codebook definitions are mine, edited and recorded
- [ ] I coded a sample myself and measured agreement with the AI
- [ ] Every quote found and checked word for word in the original
- [ ] AI's role described in my methods section

## Watch out

- **Smoothing.** AIs tend to make spoken language tidier. That changes your data.
- **Majority themes.** Summaries favor what's common and can miss the rare but important case. Read the outliers yourself.
- **Leading the analysis.** If you tell it what you expect to find, it will tend to find it. Give it the codebook, not your hypothesis.
- **Language and dialect.** Quality drops for less common languages and dialects. Check more heavily.
