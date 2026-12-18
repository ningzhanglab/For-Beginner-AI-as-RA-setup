# 01 Literature Review

**Before sharing** · Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.

**Mia's goal:** a short, organized map of the literature on minimum wages and teen employment, with every reference real and checked.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Turning your question into search terms and synonyms | Choosing which databases to search, and running the searches |
| Sorting a list of real papers by method, data or finding | Deciding which papers matter most |
| Summarizing papers you upload, with page numbers | Reading the key papers yourself |
| Drafting a comparison table from your notes | Checking every row against the paper |
| Spotting gaps or tensions across papers | Deciding what your contribution is |

**The one rule:** the AI never supplies a reference from memory. References come from a database; the AI works on that list.

## Step 1: Sharpen the question and search terms

```text
My research question: do state minimum wage increases reduce teen employment?
1. Suggest 3 narrower versions of this question I could answer with county data.
2. For the broad question, list search terms and synonyms (e.g. "teen", "youth",
   "16-19") and JEL codes I should use in Google Scholar and RePEc.
Do not list any papers.
```

## Step 2: Search real databases

Run the searches yourself in Google Scholar, RePEc/IDEAS, Semantic Scholar or OpenAlex ([Choose your tools](../01_Setup_Guides/Choose_Your_Tools.md)). Save results in Zotero. Export a list (titles, authors, year, journal, abstract) as a CSV or `.bib`.

If you use a "deep research" mode instead, treat its report as a list of leads and check each citation in a database before it enters Zotero.

## Step 3: Sort the real list

Upload your exported list to the project.

```text
Attached is my list of 40 papers (title, authors, year, abstract).
Using ONLY this list:
1. Group them by identification strategy (e.g. border-county pairs, synthetic
   control, bunching, state panel with TWFE).
2. Within each group, order by year.
3. Flag papers whose abstract suggests they are not about teen or low-wage
   employment.
Do not add any paper that is not in the list.
```

## Step 4: Read the core papers with the AI beside you

Upload the 5 to 10 most important PDFs.

```text
For the attached paper, fill in this table. Give a page number for every cell.
| Question | Data and years | Unit | Treatment definition | Identification |
| Main estimate (as printed, with units) | Table/page | Stated limitations |
If something is not in the paper, write "not stated".
```

Then read the introduction and main results table yourself. The AI's summary helps you read faster; it does not replace reading.

## Step 5: Build the map

```text
Using the tables we filled in for these 8 papers, draft a one-page literature
map: where findings agree, where they disagree, and which design choices seem
to explain the disagreement. Cite only these 8 papers, by author and year.
Mark anything that is your inference rather than the papers' claim.
```

**Example row** · [Mia’s fictional paper](../00_Start_Here/Check_One_Answer.md) → Table 3, column 4 → −0.031 in log units → check page 19. This row illustrates the format. Keep it out of your real bibliography.

## Check

- [ ] Every paper in your notes is in Zotero, found through a database, not from the AI
- [ ] For each key paper: estimate, table and page checked against the PDF
- [ ] Claims about "the literature finds" are supported by the papers named
- [ ] The `.bib` file was exported from Zotero, not written by the AI
- [ ] Inferences are marked as yours

## Watch out

- **Plausible fakes.** An invented reference often has real author names and a believable journal. Search for the exact title.
- **Wrong version.** Working paper and published versions can report different numbers. Note which one you read.
- **Old training.** The AI's background knowledge stops at some date and may miss recent work. Your database search won't.

For a ready-made literature assistant that checks every reference against a database, see the `econ-research` skill in [Econ Agent Skills](https://github.com/ningzhanglab/Econ-Agent-Skills).
