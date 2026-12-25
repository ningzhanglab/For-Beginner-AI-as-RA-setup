title: Ideas and design
description: Use AI to brainstorm research questions, find data, stress-test identification strategies and prepare for seminars, while keeping the judgment that makes the project yours.
lede: AI is a tireless brainstorming partner and a harsh referee on demand. It is not a good judge of what's interesting or what's true in your setting. Use it to generate and to attack ideas; keep the choosing for yourself.
minutes: 15
---

**Goal:** a research question and design you've stress-tested from several angles before you invest months in it.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Generating many candidate questions or angles | Deciding which question is interesting and feasible |
| Listing possible data sources to check | Confirming the data exists and you can get it |
| Listing threats to identification | Judging which threats are serious in your setting |
| Playing referee, discussant or skeptical advisor | Deciding how to respond |
| Explaining a method you're considering | Confirming in a textbook or methods paper |

## Steps

::: other Try a case comparison
Two fictional districts both changed school hours. Only one also changed bus routes. Keep transport as an alternative explanation. Look for dated route records before attributing an attendance change to school hours.
:::

::: step Brainstorm wide
```prompt
I'm a [second-year economics PhD student] interested in [minimum wages
and young workers]. I have access to [public county-level employment
data, state policy histories]. Suggest 10 research questions that:
- could be answered with data like mine,
- have a plausible source of variation for identification,
- would interest a [labor economics] audience.
For each: one sentence for the question, one for the variation, one
for the biggest obstacle. Don't cite papers.
```

::: see
Ten short ideas. Most will be unoriginal or infeasible; that's fine. You're looking for one or two angles you hadn't thought of.
:::
:::

::: step Check whether it's been done
Take your two or three favorites to a **real database** (see [Read and find papers](../02_RA_Workflows/01_Literature_Review.html)). Don't ask the AI "has this been done?": it may confidently say no when it has, or invent a paper that did it.
:::

::: step Find data, then verify it exists
```prompt
For the question "[your question]", list kinds of data sources that
could measure [outcome] and [treatment] in [setting, years]. For each,
say what I should check on the provider's website (coverage, years,
geography, access rules). Mark any specific dataset name you're not
certain about as UNVERIFIED.
```

Then go to each provider's website and confirm coverage, years and access rules yourself. AI is often wrong about which years or variables a dataset includes.
:::

::: step Attack the design
```prompt
Here's my design: [2-4 sentences: data, treatment, comparison,
estimator]. Act as a skeptical referee at a top [labor] journal.
1. List the 5 strongest threats to identification, most serious first.
2. For each, describe a concrete story in my setting in which it
   would bias the estimate, and in which direction.
3. For each, suggest a test, robustness check or design change.
Be blunt. Don't reassure me.
```

```prompt
Now argue the opposite: what's the strongest case that my design is
credible? What would a supportive discussant say?
```

Read both. The truth for your setting is your call; the lists make sure you've considered the main threats before your advisor or a referee raises them.
:::

::: step Run a pre-mortem
```prompt
Imagine it's two years from now and this project failed. Write the
5 most likely reasons, from "the data didn't have X" to "the effect
was too small to detect". For each, what could I check this month to
find out early?
```
:::

::: step Rehearse the seminar
```prompt
I'm presenting this idea in a 10-minute slot at our student workshop.
Ask me the 8 hardest questions faculty are likely to ask, one at a
time. After each answer I give, tell me how to make it shorter and
clearer.
```
:::

::: step Write down what you decided
Copy your decisions (and the reasons) into your decisions file. The AI's lists are notes, not decisions.
:::

## Check

- [ ] Novelty checked in real databases, not by asking the AI
- [ ] Data coverage, years and access confirmed on the provider's site
- [ ] Each identification threat judged by you, with a planned response
- [ ] Methods the AI suggested confirmed in a textbook or methods paper

## Watch out

- **Everything sounds plausible.** AIs are fluent at generating reasonable-sounding ideas. Feasibility, novelty and interest are judgments only you and your advisor can make.
- **Agreeing with you.** If you describe your idea enthusiastically, you'll get enthusiasm back. Ask for objections explicitly.
- **Method fashion.** It may suggest the newest estimator for everything. Ask why it fits your setting, and what the simpler alternative would give.
- **Ownership.** Ideas you develop are yours, but note significant AI contributions in your [AI use log](../03_Templates/AI_Use_Log.html), in case a disclosure asks about idea generation.

::: other In other fields
- **Qualitative research:** "Here's my research question and field site. What are three alternative explanations for the pattern I expect, and what evidence in interviews would distinguish them?"
- **Survey experiments:** "Here's my treatment wording. What are the possible confounds in the treatment itself (it changes more than one thing), and how could I design a cleaner contrast?"
- **Comparative politics and case studies:** "Here's my case selection. What would a critic say about selection on the dependent variable, and which additional case would address it?"
:::
