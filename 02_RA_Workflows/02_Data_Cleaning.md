# 02 Data Cleaning

**Before you share** · Check that you are allowed to share the material with this service. [May I share this?](../01_Setup_Guides/Privacy_And_Data.md)

**Which language?** Mia knows some Stata. This page shows R. The [step-by-step page](../website/pages/data-and-code.md) shows the same work in Stata. Use the one you can run.

**Mia's goal:** one clean county-year panel (2010 to 2019) built from three raw public files: county employment counts, state minimum wage histories, and county population. Every step scripted, every dropped row explained.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Writing cleaning, merging and reshaping code | Deciding the sample and what counts as an error |
| Drafting a data dictionary from columns and the codebook | Checking definitions against the official documentation |
| Writing checks: duplicates, missing values, ranges, row counts | Reading the check results and deciding what to do |
| Explaining a confusing codebook entry | Confirming it with the data provider's documentation |

## Step 1: Describe the data without uploading what you shouldn't

For public data (Mia's case), upload a sample of each file or the whole file if small. For restricted data, give only the column names, types and codebook (see [Privacy and data](../01_Setup_Guides/Privacy_And_Data.md)).

```text
Here are the first 20 rows and the column list of three files:
- qcew_county.csv (county employment by industry and age group)
- state_minwage.csv (state minimum wage by year)
- county_pop.csv (county population by year)
Plus the codebook for qcew_county.csv.

Before writing any code: describe each file's unit of observation, the key
columns for merging, and anything that looks inconsistent (codes, formats,
missing values). Ask me questions about anything ambiguous.
```

Answer its questions. Record the answers in `decisions.md`.

**Practice files** (fictional, tiny): [county employment](examples/qcew_county.csv), [state minimum wage](examples/state_minwage.csv) and [county population](examples/county_pop.csv). One county code has lost its leading zero. Find it before you merge: 3 counties over 2 years should give 6 rows, and a careless merge gives 4.

## Step 2: Ask for a script, not a cleaned file

```text
Write code/01_clean.R (R, tidyverse) that:
1. Reads the three raw files from data/raw/ without modifying them.
2. Pads county FIPS codes to 5 digits and state FIPS to 2.
3. Keeps 2010-2019 and counties with population over 20,000.
4. Merges to one row per county-year.
5. Prints row counts after every step and lists unmatched keys from each merge.
6. Writes data/clean/county_panel.csv.
Comment each step in plain English. Don't impute missing values; flag them.
```

Asking for a script, not a finished file, means every choice is visible and rerunnable.

## Step 3: Run it yourself and read the log

Run the script from a fresh session. Paste the printed row counts back if something looks off:

```text
After the merge with state_minwage, rows went from 18,200 to 17,760.
Which 440 rows were lost, and why? Write code to list them.
```

## Step 4: Add checks that fail loudly

```text
Add assertions at the end of 01_clean.R that stop the script if:
- any county-year appears twice
- teen employment is negative or above total employment
- the effective minimum wage (the higher of the state and federal rates) is
  below the federal minimum for that year
- more than 5% of rows have missing teen employment
```

## Step 5: Document it

```text
Write data/clean/README.md: a data dictionary for county_panel.csv
(variable, type, unit, source file, construction), followed by a list of
every sample restriction with the number of rows it removed.
Use only what the script and codebook say.
```

**Read the result** · In this fictional example 18,200 rows go into a merge and 17,760 come out. The difference is 440. Check unmatched keys and duplicates before interpreting that difference as 440 lost observations. In *Reading Python for Research*, compare the selected year with the chart title. Matching row counts alone cannot confirm the year.

## Check

- [ ] Raw files unchanged (check file dates or Git)
- [ ] Script runs start to finish on your computer
- [ ] Row counts at each step make sense; unmatched keys explained
- [ ] Spot-check 3 county-years by hand against the raw files
- [ ] Summary statistics (means, min, max by year) look plausible
- [ ] Data dictionary definitions match the official codebook

## Watch out

- **Leading zeros.** FIPS codes read as numbers lose them; merges then fail silently.
- **Silent drops.** Inner joins drop unmatched rows without warning. Always print counts.
- **Invented fixes.** An AI may "clean" a strange value by guessing. Ask it to flag, not fix.
- **Units.** Thousands vs. units, nominal vs. real dollars. State units in the brief.
