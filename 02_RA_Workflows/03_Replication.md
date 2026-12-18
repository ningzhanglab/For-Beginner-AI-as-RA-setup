# 03 Replication

**Before sharing** · Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.

> **Uses code.** This workflow works best with a coding agent. If you don't write code, read it to see what's possible, and start with the [literature review](01_Literature_Review.md) or [writing](05_Writing_And_LaTeX.md) workflows instead.

**Mia's goal:** reproduce the main table of a published minimum wage paper from its replication package, before extending it to her own data.

Replication is where a coding agent shines: it can read a whole package, trace which script makes which table, and fix broken paths. It is also where it can quietly "fix" a result to match the paper. The rules below prevent that.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Mapping the package: which script makes which table or figure | Getting the data legally (some packages need you to request it) |
| Fixing paths, package versions and small breakages | Deciding whether a difference from the paper matters |
| Translating old Stata or R to a version that runs today | Judging whether a translation changed the method |
| Writing a comparison table: paper vs. your run | Contacting authors if something is unclear |

## Step 1: Set up a clean folder

Download the replication package (for AEA journals, from the AEA Data and Code Repository on openICPSR). Save an untouched copy. Make the first commit with permitted code and documentation only. Read the package's README yourself first: it lists the software, data sources and run order.

Follow [Set up a coding agent](../01_Setup_Guides/Set_Up_A_Coding_Agent.md). Add these rules to AGENTS.md:

```markdown
## Replication rules
- Never change estimation code, sample restrictions or variable definitions
  to make a result match the paper. Report the difference instead.
- Only change file paths, package installs and syntax that no longer runs.
  List every such change in REPLICATION_LOG.md with the reason.
- Never edit files in the original package's data/ folder.
```

## Step 2: Map before you run

```text
Read README and every script in this replication package. Don't run anything
yet. Make a table: output (table/figure number) | script that creates it |
input data files | software and packages needed. Then list anything that
looks like it will break today (absolute paths, old package versions,
missing data). Save it as REPLICATION_PLAN.md.
```

Read the plan. Fix anything that needs a human (requesting data, installing software).

## Step 3: Run one table at a time

```text
On a new branch, get Table 2 to run. Change only paths and syntax that no
longer works, and log every change in REPLICATION_LOG.md. Run it and save
the output to output/table2.txt. Do not touch the estimation code.
```

## Step 4: Compare

```text
Make a comparison table for Table 2: each coefficient and standard error as
printed in the paper (I've attached the PDF) next to our output, and the
difference. Flag any difference larger than rounding.
```

Check five or six cells yourself against the PDF.

## Step 5: Investigate differences honestly

Small differences often come from software versions, random seeds or clustering options. Ask the agent to **list possible causes and test each one** on a branch, without changing the published method. If a difference remains, write it down; that is a finding, not a failure.

**Before a first run** · Keep an untouched local copy. Record only permitted code and documentation in Git. If data are missing, make the script map first and label the result unverified.

## Check

- [ ] Original package is backed up and was never edited in place
- [ ] REPLICATION_LOG.md lists every change, each one about paths or syntax only
- [ ] You checked a sample of the comparison table against the PDF yourself
- [ ] Differences are reported, not hidden
- [ ] The full run works from a fresh session on your machine

## Watch out

- **"It matches now."** If a result suddenly matches after a change to estimation code, that change is suspect. Look at the diff.
- **Translation drift.** Stata and R can differ in default standard errors, dropping singletons and handling of missing values. Ask the agent to list default differences when it translates.
- **Data you can't share.** Some packages use restricted data. Keep it off cloud agents and out of Git.
