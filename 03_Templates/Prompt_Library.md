# Prompt library

**Before you share** · Check that you are allowed to share the material with this service. [May I share this?](../01_Setup_Guides/Privacy_And_Data.md)

Ready prompts for common RA jobs. Copy, replace the `[brackets]`, and attach the files mentioned. Each prompt asks for something you can check.

<a id="understanding-a-concept"></a>

## Understanding

| Job | Prompt |
|---|---|
| Explain a concept | `Explain [concept] to a first-year economics PhD student: intuition first, then the formal statement, then a simple example.` |
| Explain an equation in a paper | `Explain equation [n] on page [p] of the attached paper in the paper's own notation. What does each term mean, and where does it come from?` |
| Check my understanding | `Here is my explanation of [concept]. Point out anything wrong or imprecise. Don't rewrite it.` |
| Check what I think | `I think [concept] means [my understanding]. Point out anything wrong or incomplete. Don't just agree with me.` |
| Quiz me | `Ask me 5 questions, one at a time, to test whether I understand [topic]. Wait for my answer before the next.` |

<a id="reading-a-paper"></a>

## Reading papers

| Job | Prompt |
|---|---|
| Structured summary | `Summarize the attached paper: question, data, identification, main estimate (as printed, with table and page), limitations. Page number for each item. Write "not stated" if missing.` |
| Compare papers | `Using only the attached papers, make a table comparing their data, treatment definition, design and main estimate. Cite page numbers.` |
| Explain a table | `Table [T] on page [P]: write one sentence per coefficient in column [C], with units. Don't round differently from the table.` |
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

## Replication

| Job | Prompt |
|---|---|
| Map a package | `Read the README and every script. Don't run anything. Make a table: output, script, input data, software needed. List what will likely break today.` |
| Compare results | `Compare each coefficient and standard error in Table [T] with our output. Show both and the difference. Don't explain them yet.` |

## Qualitative and survey work

| Job | Prompt |
|---|---|
| Draft a codebook | `Here are [N] made-up excerpts in the style of my interviews. Draft codes with name, definition, when to use, when not to use and an example. Flag overlaps.` |
| Code responses | `Using ONLY the attached codebook, code each response. Output: response_id, codes, exact words that justify each code. NONE if no code fits.` |
| Check survey items | `For each item, say whether it is double-barreled, leading, ambiguous or unbalanced, and suggest a neutral rewording of the same construct.` |

## Writing

| Job | Prompt |
|---|---|
| Edit safely | `Edit for clarity. Don't change numbers, citations, equations, variable names or technical terms. List every change.` |
| Referee-style review | `Review this [section] as a skeptical referee. List the 5 biggest problems. Don't rewrite.` |
| LaTeX table | `Turn this output into a booktabs LaTeX table. Copy numbers exactly.` |
| Read as a referee | `Read this as a busy referee. Don't rewrite. In one sentence each: the question, the answer and the contribution as you understand them. Quote where you got lost.` |
| Referee response table | `Here are comments on my own draft that I may share. Make a table: comment quoted exactly, my planned response (leave blank), where in the paper.` |
| Fix LaTeX | `This fails to compile with the log below. Explain the cause and give the smallest fix.` |

<a id="ideas-and-design"></a>

## Thinking

| Job | Prompt |
|---|---|
| Devil's advocate | `Argue that my design fails. Give the three strongest objections and what evidence would answer each.` |
| Research ideas | `Given these facts about [setting], suggest 5 research questions I could answer with [data]. For each, name the identifying variation.` |
| Pre-mortem | `Imagine this project failed two years from now. Give the 5 most likely reasons and what I could check this month.` |
| Seminar practice | `Ask me the hardest questions faculty would ask about this idea, one at a time. After each answer, show me how to make it clearer.` |
| Plan a project | `Break [goal] into tasks of under one day each, in order, with what "done" means for each.` |

## Teaching

| Job | Prompt |
|---|---|
| Practice problems | `Write [N] new problems in the style of the attached set on [topic], with full solutions. Mark where students usually go wrong.` |
| Rubric | `Draft a rubric with [N] criteria, points summing to [total], and an example answer at each level for one criterion.` |

## Wrapping up a chat

```text
Summarize this chat in five bullets I can paste into a new chat: the
task, decisions made, open questions, files used, next step.
```

## Prompt habits that help

- **Check the file.** Confirm you may share it and that the tool can read it.
- **Say what not to do.** "Don't add references" prevents the most common problem.
- **Ask for checkable output.** Page numbers, row counts, code, lists of changes.
- **Ask it to ask you.** "Ask me questions before starting" saves a wrong first draft.
- **One task per chat.** Start fresh when the topic changes.
