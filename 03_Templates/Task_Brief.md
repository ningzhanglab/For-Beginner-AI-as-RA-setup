# Task Brief (template)

New to this? [Start with the four-line brief](../00_Start_Here/First_Conversation.md#keep-your-brief). Put the question under Task, materials under Inputs and limits under Don't. For Done when, write “Each dot is a country and the answer gives no finding.”

A good brief is what you would give a human RA: what to do, with what, what "done" looks like, and what not to touch. Copy the box, fill it in, and paste it at the start of a chat or an agent task.

```text
Task: [one sentence, starting with a verb]

Context: [why this matters, in 1-2 sentences; link to decisions.md if relevant]

Inputs: [files, with names and where they are]

Output: [file name and format, or the shape of the answer]

Done when:
- [a check you can verify, e.g. "script runs from a fresh session"]
- [e.g. "one row per county-year"]
- [e.g. "every claim has a page number"]

Don't:
- [e.g. edit raw data / change the specification / add references]

When finished, report: what you did, what you checked, and anything uncertain.
```

## Build a short one

Four lines are enough for a small task.

<!-- widget: builder -->
```text
Question:
Materials:
Limits:
Output:
```

## What each field is for

| Field | Question it answers |
|---|---|
| Task | What exactly should it do? |
| Context | Why does it matter, and for whom? |
| Inputs | Which files or text, and only those? |
| Output | What shape should the answer take? |
| Done when | How will I check it? |
| Don't | What must not change or be guessed? |

A quick question needs only the task. A task whose answer you will use needs all six. [See a filled and blank brief side by side](Example_Task_Brief.md).

## Example

```text
Task: Write a data dictionary for data/clean/county_panel.csv.

Context: My advisor wants to see exactly how each variable is built.

Inputs: data/clean/county_panel.csv, code/01_clean.R, docs/qcew_codebook.pdf

Output: data/clean/README.md as a Markdown table:
variable | type | unit | source file | how it is built

Done when:
- every column in the CSV appears exactly once
- each "how it is built" matches a line in 01_clean.R

Don't:
- guess definitions; write "check codebook" where unsure
- change the script or the data

When finished, report: what you did, what you checked, and anything uncertain.
```

## Is the task the right size?

| Too big | Right size |
|---|---|
| "Do my literature review" | "Group these 40 papers by identification strategy" |
| "Clean the data" | "Merge these two files on county and year and report unmatched rows" |
| "Write the paper" | "Tighten this paragraph without changing numbers or citations" |

If you can't write the "Done when" lines, split the task.
