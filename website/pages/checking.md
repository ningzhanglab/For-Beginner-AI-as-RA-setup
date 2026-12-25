title: Check in detail
description: A practical method for checking AI-generated citations, numbers, code, summaries and derivations quickly, with a worked example and the red flags to look for.
lede: Checking is the skill that makes AI useful for research. It's faster than it sounds once you have a routine. This page gives you one for each kind of output.
minutes: 20
---

## Check one sentence

::: mia Mia’s fictional paper
**Teaching illustration** · Mia studies minimum wages. The paper and figures here are fictional. There is no real PDF to find or cite.

> **Suggested summary** · “The minimum wage increase reduced teen employment by 6 percent (p. 14).”

**Evidence** · Page 14 describes data. Page 18 calls column 4 the preferred model. Here is the relevant part of the fictional table.

| Page 19 · Table 3 | Column 2 | Column 4 · Preferred |
|---|---|---|
| Log teen employment | −0.062 | **−0.031** |

**Decision** · Reject the sentence. It points to the wrong page and rounds the other column into a percentage. Keep the original units.

> **Mia’s note** · The preferred model reports a coefficient of −0.031 on log teen employment (Table 3, column 4, p. 19).

```text
Report the authors' preferred specification exactly as printed.
Give the sign, units, table, column and page. Say if you cannot find them.
```

A revised reply still needs comparison with the table. If the paper is missing, leave the claim unverified.
:::

New to checking? Start with [Ask and check](../00_Start_Here/Check_One_Answer.html)

## The principle

::: key
**Check against the source, not against the AI.** Asking "are you sure?" gets you a second draft, not a check. Open the paper, run the code, look at the table.
:::

How much to check depends on where the output is going:

| Where it's going | How much to check |
|---|---|
| Your own understanding (a quick explanation) | Sanity check; confirm anything surprising |
| Notes you'll rely on later | Spot-check three claims against the source |
| Your advisor, a seminar, a coauthor | Check every number and citation |
| A paper, thesis, grant or problem set | Full [verification checklist](../03_Templates/Verification_Checklist.html) |

## Citations

::: step Search for the exact title
Copy the title into Google Scholar (in quotation marks) or RePEc. No result, or only results that are similar but not identical: treat it as **unverified** until you find the source.
:::

::: step Confirm the details
Authors, year, journal, volume and pages should match the record. Real papers with wrong years or journals are common.
:::

::: step Open it and find the claim
Open the paper and find the specific claim the AI attributed to it. Note the page. This is the step people skip, and it's where "real paper, wrong claim" errors hide.
:::

::: step Get the reference from your reference manager
Add it to Zotero from the database record (not by typing the AI's version), and cite it from there.
:::

## Numbers

| Where the number came from | Check by |
|---|---|
| A paper you uploaded | Open the PDF at the table and page; check number, sign, units, decimals, and which column |
| Your data | Ask for the code that computes it; run the code yourself |
| The AI's memory ("the US teen unemployment rate in 2019 was...") | Find it at the official source (BLS, Census, World Bank...) and cite that source |
| A calculation | Redo it with a calculator or one line of code |

::: warn Numbers that change
If you ask the same question twice and get different numbers, pause and check the original source and version. Never use such a number without finding it at the source.
:::

## Code

- [ ] It **runs** from a fresh session on your computer
- [ ] It gives the **right answer on a tiny example** where you know the answer (5 rows you can check by hand, or simulated data with a known effect)
- [ ] **Row counts** at each step make sense
- [ ] It does **what you asked**: same sample, variables, specification, clustering
- [ ] **Commands and options exist**: check the help file of anything unfamiliar
- [ ] **Raw data unchanged**

A powerful trick for analysis code is **simulation**: ask for code that creates fake data where the true effect is known (say, 0.5), run your estimation code on it, and check you get about 0.5.

```prompt
Write [Stata] code that simulates a county-year panel where the true
effect of treated on log(teen_emp) is -0.05, with county and year
effects and staggered treatment timing. Then run my estimation code
from 02_analysis.do on it and show whether it recovers -0.05.
```

## Summaries

- [ ] Spot-check **three claims** against the source, with page numbers
- [ ] Check the claim **most important to you** no matter what
- [ ] Look for **generic** statements that could describe any paper
- [ ] Inferences (the AI's interpretation) are **marked** as such

## Explanations and derivations

- [ ] Redo **one step** by hand
- [ ] Check a **special case** (what happens when a parameter is 0 or 1?)
- [ ] Check the **sign and units** make sense
- [ ] For a method, confirm the key claim in a **textbook or methods paper**

## Writing edits

- [ ] Numbers, citations, equations and terms **unchanged**
- [ ] Hedges ("may", "suggests") **unchanged** unless you meant to change them
- [ ] No **new claims** or citations

## A worked check

[Return to the fictional evidence and corrected note](#check-one-sentence).

## Red flags

Slow down when you see:

- **Very specific numbers** with no table or page
- **Perfectly apt quotes**: real quotes are rarely that convenient
- **References you've never heard of** in a literature you know
- **"Studies show..."** with no named study
- **Agreement** right after you suggested the answer
- **Code that "works" on the first try** for a complicated task (run it anyway)
- **Smooth summaries of a paper you didn't upload**

## How to ask for a re-check that works

| Weak | Strong |
|---|---|
| "Are you sure?" | "Quote the sentence and give the page where the paper says this." |
| "Double-check the references." | (Check them yourself in a database.) |
| "Is the code right?" | "Here's the output on a 5-row example where the answer should be 3. It gives 4. Why?" |
| "Is this correct?" | "Table 2, column 4, row 1 says 0.032. You wrote 3.2%. Which is right?" |

## Keep score

Record the error, evidence and correction if useful. Each check describes that answer only.
