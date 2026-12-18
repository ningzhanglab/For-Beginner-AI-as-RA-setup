title: Data and code, for non-coders
description: Get Stata, R or Python code from an AI that you can run, understand and check, even if you barely code: describe the data, ask for a script, run it, read the log, add checks.
lede: You don't have to be a programmer to get good code from an AI. You have to be a good supervisor: describe the data precisely, ask for a script rather than a finished file, run it yourself, and check what it did.
minutes: 25
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

**Goal:** a clean dataset and analysis built by scripts you can rerun, where every step is visible and every dropped row explained.

::: mia
Mia needs one county-year panel (2010 to 2019) built from three public files: county employment counts, state minimum wage histories and county population. She has used Stata in one class. She's never written a merge from scratch.
:::

## Read the result first

Mia’s fictional merge starts at 31,420 rows and ends at 30,980. The net change is −440. Look for duplicate keys and missing matches before deciding why. Ask for a list of mismatches before changing the rule.

## Why a script, not a cleaned file

You could upload a spreadsheet and ask the AI to "clean it". Don't. You'd get a file back with changes you can't see, can't repeat and can't explain to your advisor. Instead, ask for a **script**: a do-file, R script or Python file that does the cleaning. You run it. Every choice is written down, and you can run it again when the data updates.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Writing cleaning, merging and reshaping code | Deciding the sample and what counts as an error |
| Explaining code line by line | Running the code and reading the output |
| Drafting a data dictionary from the columns and codebook | Checking definitions against official documentation |
| Writing checks for duplicates, missing values and ranges | Deciding what to do when a check fails |
| Explaining error messages | Deciding whether the fix changes the method |

## Before you start: running code at all

If you've never run a script:

| Software | How to run a script |
|---|---|
| **Stata** | Open Stata. **File → New → Do-file** (or <kbd>Ctrl</kbd>+<kbd>9</kbd>). Paste the code. Click **Do** (the icon on the right of the Do-file Editor toolbar), or select a few lines and press <kbd>Ctrl</kbd>+<kbd>D</kbd> (<kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>D</kbd> on Mac) to run only those. Results appear in the main window. |
| **R (RStudio)** | **File → New File → R Script**. Paste the code. Put the cursor on a line and press <kbd>Ctrl</kbd>+<kbd>Enter</kbd> (<kbd>Cmd</kbd>+<kbd>Enter</kbd> on Mac) to run it, or click **Source** to run the whole file. Output appears in the Console below. |
| **Python** | Easiest for beginners: a notebook in JupyterLab or VS Code. Paste code into a cell and press <kbd>Shift</kbd>+<kbd>Enter</kbd>. |

::: tip Run a little at a time
Run a script a few lines at a time the first time through, and look at the result after each step (`describe` and `list in 1/5` in Stata; `head()` and `nrow()` in R). You'll learn more Stata or R in a month this way than in a semester of copying.
:::

## Steps

::: step Describe the data precisely
For **public** data, upload a small sample of each file (the first 20 to 50 rows) and the codebook. For **restricted** data, share only column names, types and the codebook (see [Privacy, IRB and data](privacy.html)).

```prompt
I'm building a county-year panel. Here are the first 20 rows and the
column list of three files, plus the codebook for the first:
- qcew_county.csv: county employment by age group and year
- state_minwage.csv: state minimum wage by year
- county_pop.csv: county population by year

Before writing any code:
1. Describe each file's unit of observation (what one row is).
2. Name the columns I should merge on, and any format problems you
   see (e.g. codes stored as numbers, different spellings).
3. List anything ambiguous and ask me about it.
```

::: see
A short description of each file, the merge keys (here, county and state FIPS codes and year), and a few questions. Answer them, and write the answers in your decisions file.
:::
:::

::: step Ask for a script, with row counts after every step
```prompt
Write a Stata do-file, 01_clean.do, that:
1. Reads the three raw files from data/raw/ without changing them.
2. Stores county FIPS as a 5-digit string and state FIPS as 2 digits,
   with leading zeros.
3. Keeps years 2010-2019 and counties with population over 20,000.
4. Merges everything into one row per county-year.
5. After every step, displays the number of rows; after each merge,
   shows how many rows matched and lists unmatched keys.
6. Saves data/clean/county_panel.dta.
I'm a beginner: comment every line in plain English. Don't fill in
missing values; flag them in a variable instead.
```

::: see
A do-file with comments on every line. Look for `merge` commands followed by `tabulate _merge` (or similar), and `count` or `display _N` after each step.
:::
:::

::: step Ask it to explain anything you don't understand
```prompt
Explain lines 12 to 20 of the do-file as if I'd never seen Stata.
What does each command do, and what would go wrong if I deleted it?
```

You should be able to say in one sentence what each block of the script does. If you can't, ask.
:::

::: step Run it yourself and read the log
Run the script from a fresh start (in Stata, type `clear all` first; in R, restart the session). Read the row counts as they print.

::: if It stops with an error
Copy the **whole** error message, plus the few lines of output above it, and paste them back:

```prompt
Running 01_clean.do stops at line 23 with this output:
[paste everything from the last few lines of output through the error]
What does the error mean in plain English, and what's the smallest
change that fixes it? Don't change anything else.
```
Read the fix before running it. If it changes **what** the code does (drops different rows, changes a definition) rather than **how**, make that decision yourself.
:::

::: if The counts look wrong
Ask about the specific number:

```prompt
After the merge with state_minwage, rows went from 31,420 to 30,980.
Which 440 rows were lost, and why? Write code that lists them
without changing the merge.
```
:::
:::

::: step Add checks that fail loudly
```prompt
Add checks at the end of 01_clean.do that stop the script with a
clear message if:
- any county-year appears more than once
- teen employment is negative or larger than total employment
- the minimum wage is below the federal minimum for that year
- more than 5% of rows have missing teen employment
Use Stata's assert or isid, and explain each check in a comment.
```

Here's roughly what such checks look like in Stata, so you know what to expect:

```stata
* Each county-year should appear exactly once
isid county_fips year

* Teen employment must be between 0 and total employment
assert teen_emp >= 0 & teen_emp <= total_emp if !missing(teen_emp)

* No more than 5% of rows missing teen employment
count if missing(teen_emp)
assert r(N) / _N <= 0.05
```

A check that **fails** is good news: it caught a problem before your advisor did.
:::

::: step Check the result by hand
Pick **three county-years** (one ordinary, one small county, one from a state that raised its minimum wage) and look them up in the raw files yourself. Do the values match the clean file?

Then look at summary statistics by year:

```stata
tabstat teen_emp total_emp minwage, by(year) statistics(mean min max N)
```

Anything strange (a year with half the observations, a minimum wage of 0, a sudden jump) is a question to investigate.
:::

::: step Document it
```prompt
Write a data dictionary for county_panel.dta: for each variable, its
name, type, unit, source file and how it was constructed. Then list
every sample restriction with the number of rows it removed, using
the counts from this log: [paste log]. Use only what the script,
log and codebook say.
```

Save it next to the data as `README` or `data_dictionary`.
:::

::: step Ask for the analysis the same way
Once the data is clean, ask for the analysis script with the same discipline: a separate file (`02_analysis.do`), comments on every line, printed sample sizes, and an explanation of what each coefficient means.

```prompt
Write 02_analysis.do that estimates [your specification], clusters
standard errors by [state], and exports the main table to
output/table1.tex using [esttab]. Print N and the number of clusters.
Then explain in plain English what the main coefficient means and
what assumption it relies on.
```

If the AI suggests a package (for example `reghdfe` or `estout` in Stata, `fixest` or `modelsummary` in R), check it's real and current by looking at its help file (`help reghdfe` in Stata after installing; the package's CRAN page for R).
:::

## Translating between Stata, R and Python

```prompt
Translate this Stata do-file into R using tidyverse and fixest.
Keep the same steps in the same order, with the same comments.
After translating, list any place where the two languages behave
differently (e.g. missing values, string handling, sorting) and how
you handled it.
```

Then run both versions and compare the results: same number of rows, same coefficients to several decimal places. Missing values are the most common difference: in Stata, a missing number counts as larger than any number, so `if x > 5` is true for missing `x` unless you also write `& !missing(x)`.

## Check

- [ ] Raw files unchanged
- [ ] Script runs from start to finish on my computer, from a fresh session
- [ ] Row counts at each step make sense; unmatched keys explained
- [ ] Three observations checked by hand against the raw files
- [ ] Summary statistics by year look plausible
- [ ] I can explain each block of the script in one sentence
- [ ] Any package the AI used exists, and I've read its help file
- [ ] Data dictionary matches the official codebook

## Watch out

- **Leading zeros.** FIPS codes, ZIP codes and ID numbers read as numbers lose their leading zeros, and merges then fail silently.
- **Silent drops.** Merges and filters can drop rows without warning. Always print counts.
- **Invented fixes.** An AI may "fix" a strange value by guessing. Ask it to flag, not fix.
- **Units and dollars.** Thousands vs. units, nominal vs. real, annual vs. quarterly. Say the units in the brief.
- **Made-up functions and options.** AIs sometimes use commands or options that don't exist, or existed in an old version. An error like "command not found" or "option not allowed" is often this.
- **"It ran" is not "it's right".** Code can run perfectly and compute the wrong thing. Hand checks are what tell you.

::: other In other fields
- **Survey data (sociology, political science, psychology):** ask for code that applies survey weights, recodes "don't know" and "refused" to missing (check the codebook's codes, often values like -1, -8 or 98), reverse-codes negatively worded items, and builds scales with a reliability check. Compare weighted and unweighted means as a sanity check.
- **Education and public health administrative data:** you'll usually be in a secure environment, so share only the structure and develop on fake data (see [Privacy](privacy.html#getting-ai-help-with-red-data-without-uploading-it)). Ask the AI to build in your provider's small-cell suppression rules from the start.
- **Text as data:** for counting words or matching names across files, ask for code, run it on a sample, and hand-check 20 matches before trusting the rest.
:::
