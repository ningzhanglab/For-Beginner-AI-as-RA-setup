# Prompt Library

**Before sharing** · Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.

Ready prompts for common RA jobs. Copy, replace the `[brackets]`, and attach the files mentioned. Each prompt asks for something you can check.

## Understanding

| Job | Prompt |
|---|---|
| Explain a concept | `Explain [concept] to a first-year economics PhD student: intuition first, then the formal statement, then a simple example.` |
| Explain an equation in a paper | `Explain equation [n] on page [p] of the attached paper in the paper's own notation. What does each term mean, and where does it come from?` |
| Check my understanding | `Here is my explanation of [concept]. Point out anything wrong or imprecise. Don't rewrite it.` |
| Quiz me | `Ask me 5 questions, one at a time, to test whether I understand [topic]. Wait for my answer before the next.` |

## Reading papers

| Job | Prompt |
|---|---|
| Structured summary | `Summarize the attached paper: question, data, identification, main estimate (as printed, with table and page), limitations. Page number for each item. Write "not stated" if missing.` |
| Compare papers | `Using only the attached papers, make a table comparing their data, treatment definition, design and main estimate. Cite page numbers.` |
| Find the weak spot | `What is the most important threat to identification in the attached paper, and how do the authors address it? Quote the relevant passage with its page.` |

## Literature

| Job | Prompt |
|---|---|
| Search terms | `Suggest search terms, synonyms and JEL codes for the question: [question]. Do not list any papers.` |
| Sort a real list | `Using ONLY the attached list of papers, group them by [method / data / finding]. Do not add papers.` |
| Literature map | `From the attached paper summaries, draft a one-page map of where findings agree and disagree, and why. Cite only these papers. Mark your own inferences.` |

## Data and code

| Job | Prompt |
|---|---|
| Understand a dataset | `Here are the column names, 20 sample rows and the codebook. Describe the unit of observation, merge keys and anything inconsistent. Ask me about anything ambiguous before writing code.` |
| Write a cleaning script | `Write [language] code that [steps]. Read raw files without modifying them. Print row counts after every step. Comment each step.` |
| Add checks | `Add assertions that stop the script if [duplicates / impossible values / too many missing].` |
| Translate | `Translate this [Stata] code to [R]. List every default that differs between the two.` |
| Debug | `Explain the cause of this error in one sentence, then give the smallest fix. Change nothing else.` |
| Test on fake data | `Simulate data where the true effect is [value], run my code on it, and check it recovers that value.` |

## Writing

| Job | Prompt |
|---|---|
| Edit safely | `Edit for clarity. Don't change numbers, citations, equations, variable names or technical terms. List every change.` |
| Referee-style review | `Review this [section] as a skeptical referee. List the 5 biggest problems. Don't rewrite.` |
| LaTeX table | `Turn this output into a booktabs LaTeX table. Copy numbers exactly.` |
| Fix LaTeX | `This fails to compile with the log below. Explain the cause and give the smallest fix.` |

## Thinking

| Job | Prompt |
|---|---|
| Devil's advocate | `Argue that my design fails. Give the three strongest objections and what evidence would answer each.` |
| Research ideas | `Given these facts about [setting], suggest 5 research questions I could answer with [data]. For each, name the identifying variation.` |
| Plan a project | `Break [goal] into tasks of under one day each, in order, with what "done" means for each.` |

## Prompt habits that help

- **Check the file.** Confirm you may share it and that the tool can read it.
- **Say what not to do.** "Don't add references" prevents the most common problem.
- **Ask for checkable output.** Page numbers, row counts, code, lists of changes.
- **Ask it to ask you.** "Ask me questions before starting" saves a wrong first draft.
- **One task per chat.** Start fresh when the topic changes.
