# AI use log

Example for a first chat, if you actually tried it. “Asked for a chart plan. Kept one dot per country. Compared with my question and removed an unsupported number.” Reading a teaching simulation alone does not mean you used an AI service.

Keep one log per project. One line per task takes 30 seconds, and turns disclosure into copy and paste. It also helps you reproduce your work and notice which uses actually save time.

Copy the table below into `ai_use_log.md` in your project folder.

```markdown
# AI use log: [project name]

| Date | Tool | Task | What I used | How I checked it |
|---|---|---|---|---|
| 2026-11-03 | [Chat assistant] | Summarized 8 core papers | Notes only; not in the paper | Spot-checked 3 claims each against PDFs |
| 2026-11-10 | [Coding agent] | Drafted code/01_clean.R | Script, after my edits | Ran it; row counts; hand-checked 3 county-years |
| 2026-11-24 | [Chat assistant] | Edited introduction for clarity | About half of the suggested edits | Compared side by side; numbers and citations unchanged |
```

## Writing a disclosure from the log

Group the rows by kind of use. For example:

> I used [tool(s)] to summarize papers during the literature review, to draft data cleaning code that I reviewed, tested and revised, and to suggest edits for clarity. I verified all references, numbers and code myself and am responsible for the content.

Adjust to the wording your course, journal or program asks for, and leave out nothing material.

## What counts as worth logging

| Log it | Usually no need |
|---|---|
| Code, text, tables or figures that went into your work | A quick definition you looked up |
| Summaries you relied on | Spell-checking |
| Ideas or framings you adopted | Chats you threw away entirely |

## Also useful: a list of decisions

Write down what you decided and why. Then a coauthor, a new chat or you in three months can follow it. Save it as `decisions.md`.

```markdown
# Decisions: [project name]

- [YYYY-MM-DD]: [decision]. Reason: [why].

## Open questions
- [question], to ask [person] by [date]
```

When a decision changes, add a new line. Do not erase the old one.
