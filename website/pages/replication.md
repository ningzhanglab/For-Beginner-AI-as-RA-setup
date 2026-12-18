title: Replicate a published table
description: Use AI to map, run and compare a published replication package, without letting it quietly "fix" results to match the paper.
lede: Replicating a published table is the best way to learn a literature's methods and the best warm-up for your own paper. AI helps you map the package, fix broken paths and compare results. The rules below stop it from quietly bending results to match.
minutes: 20
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

**Goal:** reproduce one main table of a published paper from its replication package, and document every difference honestly.

::: mia
Mia replicates the main table of a published minimum wage paper before extending its design to her own data. She uses a chat assistant for most steps. Her friend in the cohort, who codes more, does the same with a coding agent.
:::

## Where replication packages live

Most economics journals now require them. For AEA journals, packages are deposited in the AEA Data and Code Repository (on openICPSR), and the AEA Data Editor runs reproducibility checks before publication ([AEA Data and Code Availability Policy](https://www.aeaweb.org/journals/data/data-code-policy)). Look for a "Replication package" or "Data and code" link on the article page. Political science journals often use Dataverse; others use Zenodo or OSF.

Every good package has a **README** that lists the software needed, where the data comes from, and the order to run things. Many follow the [template README](https://social-science-data-editors.github.io/template_README) written by social science data editors.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Mapping the package: which script makes which table | Getting the data legally (some packages require a data request) |
| Explaining what each script does | Reading the README yourself first |
| Fixing file paths, package installs and old syntax | Deciding whether a fix changes the method |
| Building a paper-vs-your-run comparison table | Deciding whether a difference matters |
| Drafting an email to the authors | Deciding whether to send it |

## Replication rules

Put these in your project instructions (or AGENTS.md, if you use a [coding agent](coding-agent.html)):

```markdown
## Replication rules
- Never change estimation code, sample restrictions or variable
  definitions to make a result match the paper. Report differences.
- Only change file paths, package installs, and syntax that no
  longer runs. List every such change with the reason.
- Never edit the package's original data files.
```

::: warn Why this matters
An AI asked to "make Table 2 match" may succeed by changing the sample, dropping a control or switching the clustering. You'd have a matching table and a meaningless replication. The rules turn that into a reported difference, which is what you want.
:::

## Steps

::: step Download the package and keep an untouched copy
Download and unzip the package into its own folder. Make a copy called `original` and never open files from it in an editor; work only in the other copy. (If you use Git, commit only permitted code and documentation and store the original separately.)
:::

::: step Read the README yourself
Read it end to end before asking the AI anything. Note: software and versions, data sources and whether any must be requested, the run order, and expected run time.
:::

::: step Map the package
Upload the README and the scripts (not large data files) to your project:

```prompt
Read the README and every script in this replication package. Don't
run anything. Make a table:
| Output (table/figure) | Script that creates it | Input data | Software and packages |
Then list anything that will likely break today: absolute file paths,
old package versions, missing data files, commands that have changed.
```

::: see
A map from each table to its script. Check two rows yourself by searching the scripts for the table's output filename.
:::
:::

::: step Fix paths and setup, nothing else
Most packages fail first on file paths (`C:\Users\author\...`). Ask for the minimal change:

```prompt
In master.do, the paths point to the author's computer. Show me the
smallest change so everything runs relative to one folder I set at
the top. Change nothing else, and list every line you changed.
```

Install any packages the README lists. In Stata, user-written commands are usually installed with `ssc install name`; in R, with `install.packages("name")`.
:::

::: step Run one table at a time
Run only the script for the table you want. If it fails, paste the full error back (see [Data and code](data-and-code.html#steps)) and ask for the smallest fix. **Keep a log** of every change: file, line, what changed, why.
:::

::: step Compare to the paper
```prompt
Here is the output from our run of Table 2 and the PDF of the paper.
Make a comparison table: each coefficient and standard error as
printed in the paper, next to our output, and the difference.
Flag any difference larger than rounding. Don't explain differences
yet.
```

Then check five or six cells yourself against the PDF and your output.
:::

::: step Investigate differences honestly
Differences are normal: software versions, random seeds, data vintages, and errors in either the paper or your run. Ask for **hypotheses**, not fixes:

```prompt
Column 3 differs from the paper (0.041 vs 0.047). List possible
reasons in order of likelihood, and for each, what I could check
without changing the estimation code.
```

Record what you find. If a difference remains, it goes in your write-up as a difference, not a mystery solved by editing the code.
:::

## Check

- [ ] Original package untouched; all changes logged with reasons
- [ ] Only paths, installs and broken syntax changed
- [ ] Comparison table checked against the PDF and the output by me
- [ ] Every remaining difference documented, with what I checked

## Watch out

- **Silent method changes.** Re-read the change log: anything that touches sample, variables, specification or clustering is a method change.
- **Wrong data vintage.** Public data gets revised. The README should say which vintage was used.
- **Seeds and bootstraps.** Results that use random numbers will differ slightly unless the seed and software version match.
- **Contacting authors.** If you write to the authors, be specific and courteous, and say what you checked. Draft with AI if you like; send it yourself.

::: other In other fields
- **Political science:** Dataverse packages often include R scripts and a codebook; the same steps apply. Many journals in the field verify packages before publication too.
- **Psychology:** replication often means re-running an analysis from shared data on OSF. Check the preregistration against the analysis script: did the analysis follow the plan?
- **Sociology:** many packages rely on restricted survey data you must request. The AI can still help you map the code and prepare everything while you wait for access.
:::
