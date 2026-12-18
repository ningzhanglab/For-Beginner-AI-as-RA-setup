# 05 Writing and LaTeX

**Before sharing** · Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.

**Mia's goal:** turn her notes and results into a clear 3-page research proposal in LaTeX, in her own voice, with every number and citation correct.

The AI is an excellent editor and LaTeX helper. It is a risky author: it can smooth away your meaning, change a number, or add a claim you didn't make. Keep the ideas and the words yours; let the AI help with clarity and formatting.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Tightening and clarifying your draft | The argument, the claims and the contribution |
| Pointing out unclear sentences and gaps in logic | Deciding what to change |
| LaTeX formatting: tables, equations, figures, Beamer slides | Checking numbers in tables against your output |
| Converting regression output to a LaTeX table | Citations: from Zotero, not from the AI |
| Feedback as a skeptical reader or referee | Final wording of anything submitted under your name |

## Prompts

### Edit without changing meaning

```text
Edit this paragraph for clarity and concision. Rules:
- Do not change any number, variable name, citation, equation or technical term.
- Keep my voice; don't add claims.
- Show the edited version, then list each change and why.
```

### Review without rewriting

```text
Read my introduction as a skeptical economics referee. List the 5 biggest
problems (unclear question, weak motivation, missing identification
discussion, overclaiming). Don't rewrite it.
```

### LaTeX help

```text
Turn this regression output into a LaTeX table with booktabs: coefficients
with standard errors in parentheses, stars at 10/5/1%, a note row for fixed
effects and clustering. Copy the numbers exactly; don't round them further.
```

```text
This LaTeX document fails to compile with the log below. Explain the cause
and give the smallest fix.
```

### Slides

```text
Make a 10-slide Beamer outline for a 15-minute talk on this proposal:
question, why it matters, data, design, preliminary result, next steps.
One idea per slide. Use only facts from the attached proposal.
```

## Applications and personal statements

Statements of purpose and personal statements should be your own story in your own words; many programs say so explicitly. Using AI as a reviewer ("which paragraph is weakest?") is usually fine; letting it write your experiences is not. Read each program's policy.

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

## Check

- [ ] Every number in the text and tables matches your output files
- [ ] Every citation key is in your Zotero-exported `.bib`
- [ ] No claim appears that you didn't make
- [ ] The document compiles cleanly
- [ ] AI use is noted in your [AI use log](../03_Templates/AI_Use_Log.md) and disclosed where required

## Watch out

- **Number drift.** Editing can change "0.032" to "3.2%" or round it. Compare tables cell by cell.
- **Citation creep.** An AI may add "(Smith, 2019)" to support a sentence. Delete any citation you didn't put there.
- **Voice loss.** Text that sounds generic usually is. Read it aloud; if it doesn't sound like you, revise.

For LaTeX basics and templates, see [LaTeX for Beginners](https://github.com/ningzhanglab/LaTeX-for-Beginners). For an editing assistant that never changes your terms, symbols, numbers or citations, see the `econ-write` skill in [Econ Agent Skills](https://github.com/ningzhanglab/Econ-Agent-Skills).
