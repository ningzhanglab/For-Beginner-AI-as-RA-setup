title: Literature review
description: Build a literature review where every reference is real and checked: search terms with AI, real databases for finding papers, AI for sorting and comparing, and a literature map you can defend.
lede: Literature reviews are where AI saves the most time and causes the most embarrassment. The rule that makes it safe is simple: references come from a database, never from the AI's memory.
minutes: 20
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

**Goal:** a short, organized map of the literature on your question, with every reference real, opened and checked.

::: mia
Mia needs a two-page literature section on minimum wages and teen employment for her second-year paper, and a sense of where her county-level design fits.
:::

## The one rule

::: key
**The AI never supplies a reference from memory.** You find papers in real databases. The AI helps you search, sort, read and compare the papers **you** found.
:::

Why so strict? Ask an AI for "ten papers on X" and you'll usually get a mix of real papers, real papers with wrong details (year, journal, finding), and papers that don't exist but look exactly like they do. Telling them apart costs more time than searching properly.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Turning your question into search terms, synonyms and JEL codes | Choosing databases and running the searches |
| Sorting a list of real papers by method, data or finding | Deciding which papers matter most |
| Summarizing papers you upload, with page numbers | Reading the key papers yourself |
| Drafting a comparison table from your notes | Checking each row against the paper |
| Spotting tensions and gaps across papers | Deciding what your contribution is |

## Steps

[Look at a corrected example row](checking.html) before uploading anything. It uses invented evidence and must stay outside your bibliography.

::: step Sharpen the question and the search terms
```prompt
My research question: [do state minimum wage increases reduce teen
employment?]
1. Suggest 3 narrower versions I could answer with [county-level
   public data].
2. List search terms and synonyms for the broad question (e.g.
   "teen", "youth", "16-19", "low-wage"), and relevant JEL codes.
3. Suggest 3 search strings I can paste into Google Scholar.
Do not list any papers.
```

::: see
Lists of terms and search strings, and no paper titles. If it lists papers anyway, ignore them.
:::
:::

::: step Search real databases
Run the searches yourself in two or three databases from [Choose your tools](choose-tools.html#3-scholarly-search): for economics, Google Scholar and RePEc/IDEAS are a good pair; add NBER for recent work, and your field's index (EconLit, Sociological Abstracts, PsycINFO) through your library.

Useful moves while searching:

- Sort by date, and also by citations, so you see both recent and foundational work.
- Open a key paper's **"Cited by"** list to find later work, and its reference list to find earlier work.
- Look for a recent **survey or review article** on the topic; it's the best map you'll get.

Save everything you keep in **Zotero** (or another reference manager) with its PDF.

::: tip If you use a deep research mode
Some assistants can search the web and write a cited report. Treat that report as a **list of leads**: look up each citation in a database, open it, and only then add it to Zotero.
:::
:::

::: step Export your real list
From Zotero, export your collection as a CSV or BibTeX file (right-click the collection, then **Export Collection…**). Include title, authors, year, journal and abstract.
:::

::: step Sort the list with AI
Upload the export to your project:

```prompt
Attached is my list of [40] papers (title, authors, year, journal,
abstract). Using ONLY this list:
1. Group them by research design (e.g. border-county pairs, synthetic
   control, bunching, state panel with two-way fixed effects, other).
2. Within each group, order by year.
3. Flag papers whose abstract suggests they're not about [teen or
   low-wage employment].
4. Suggest which 8 to read closely first, and why, in one line each.
Do not add any paper that is not in the list.
```

::: see
Groups of papers, every one from your list. Spot-check: pick five titles from its answer and find them in your export.
:::
:::

::: step Read the core papers with AI beside you
Upload the 5 to 10 most important PDFs and use [Read and understand a paper](reading-papers.html) for each. Fill in a comparison table as you go:

```prompt
For the attached paper, add one row to this table. Page numbers for
every cell; "not stated" if absent.
| Paper | Data and years | Unit | Treatment definition | Design |
| Main estimate (as printed, with units) | Table/page | Key limitation |
```
:::

::: step Build the map
```prompt
Using only the comparison table we built for these [8] papers, draft a
one-page literature map:
- where findings agree,
- where they disagree,
- which design choices seem to explain the disagreement,
- where my question fits (see project instructions).
Cite only these 8 papers, by author and year. Mark anything that is
your inference rather than the papers' own claim with [INFERENCE].
```

Then rewrite it in your own words for your paper. Use the AI's draft as an outline, not as text to paste.
:::

::: step Check every reference
Before anything goes into your draft:

- [ ] Every paper cited is in Zotero, found through a database, with its PDF
- [ ] For each claim like "X find Y", you've seen Y in X's paper (note the page)
- [ ] The `.bib` file or Word citations come from Zotero, not typed by the AI
- [ ] Inferences are marked as yours
:::

## Watch out

- **Plausible fakes.** An invented reference often has real author names and a believable journal. Search for the exact title in quotes.
- **Right paper, wrong claim.** A real paper cited for something it doesn't say is harder to catch than a fake paper, and just as damaging. Check the claim, not just the citation.
- **Working paper vs. published.** Numbers can change between versions. Cite the version you read.
- **Recency.** The AI's background knowledge stops at some date and may miss the newest work. Your database search won't.
- **The literature "finds".** Be careful with sweeping summaries ("the literature finds small effects") unless the papers you cite support them.

::: other In other fields
- **Sociology and political science:** add discipline indexes (Sociological Abstracts, Worldwide Political Science Abstracts) and look for annual reviews (*Annual Review of Sociology*, *Annual Review of Political Science*) as starting maps.
- **Psychology:** for a systematic review or meta-analysis, follow your field's reporting standard (for example PRISMA) and record your search strings and dates. AI can help screen abstracts against your inclusion criteria, but have a human double-screen a sample and report agreement.
- **Public health:** PubMed is the main database; MeSH terms make searches precise. Ask the AI to help translate your question into MeSH terms, then run the search yourself.
:::
