# What an AI RA Can and Can't Do

Think of the AI as a **new RA on their first week**: very fast, widely read, never tired, happy to do boring work, but new to your project and willing to guess when unsure. You are the supervisor. You decide the question, hand out the tasks, and check the work.

## What can AI actually see?

Imagine asking “What does my file `notes.md` say?” A file name alone gives no evidence that the assistant read it.

| Situation | What you can check |
|---|---|
| Chat only | You pasted “Check the year”. It can discuss those words. You still apply any edit yourself. |
| Project | You added an approved note. Check the version, ask for an exact sentence and compare it with your copy. |
| Assistant with file access | Check the folder or remote proposal it actually used. Inspect changes before accepting anything. |

A request to ignore a file is an instruction. Limit actual access separately. Without evidence of file access, treat the exchange as chat only.

### Paste, upload or give access?

<details class="card side">
<summary><b>Common mistake</b> “I mentioned the file, so it has read it.”</summary>
<p>A file name is only text. Ask for a sentence you can compare with your copy.</p>
</details>

| What you did | What the assistant can use | Before you do it |
|---|---|---|
| Pasted text | Only the words you pasted | Read what you paste. Remove names and secrets |
| Uploaded a file | A copy of that file, possibly only parts of it | [Check that you may share it](../01_Setup_Guides/Privacy_And_Data.md) |
| Gave access to a folder or service | What the permission covers, which may be more than one file | Grant the smallest access the task needs |

**Test it.** Ask for an exact sentence from near the end of your file and compare it with your copy. A match shows it reached that part. It does not show it read everything. Details differ by product and change over time.

Next, [ask one clear question](Ground_Rules.md#ask-one-clear-question).

## Good tasks to hand over

| Task | Why it works well | Example |
|---|---|---|
| Summarize a paper you give it | It reads quickly and you can check against the PDF | "Summarize the identification strategy in this PDF in 5 bullets." |
| Explain a method or derivation | It explains patiently and at your level | "Explain why staggered difference-in-differences with two-way fixed effects can be biased." |
| Draft code for a clear, small job | Code can be run and tested | "Write R code that merges these two CSVs on `county_fips` and `year`, and reports unmatched rows." |
| Clean and document data | Rules can be written down and checked | "Write a data dictionary for `panel.csv` from its columns and this codebook." |
| Translate between languages | Stata to R, R to Python, notes to LaTeX | "Translate this Stata do-file into Python with pandas and statsmodels." |
| Edit your writing | You can see every change | "Tighten this paragraph. Don't change numbers, terms or citations." |
| Brainstorm and critique | Ideas are cheap to throw away | "What are three threats to identification in this design?" |

## Tasks to keep for yourself, or check twice

| Task | The risk | What to do instead |
|---|---|---|
| Listing references from memory | It can invent papers that look real | Search a scholarly database; have the AI sort and summarize real results ([Literature review](../02_RA_Workflows/01_Literature_Review.md)) |
| Reporting a number it did not compute | It can state a plausible but wrong figure | Have it write code that computes the number, then run the code |
| Deciding your research question or identification strategy | It is your judgment, and your name on the paper | Use it to stress-test your ideas, not to choose them |
| Anything with confidential or licensed data | The data may leave your control | Check your data agreement and IRB first ([Privacy and data](../01_Setup_Guides/Privacy_And_Data.md)) |
| Final wording of anything you submit | Integrity rules and your own voice | Write it yourself; use the AI as an editor |

## Why it sometimes gets things wrong

An AI assistant writes the most likely next words given what it has read and what you gave it. That makes it fluent, but fluency is not accuracy:

- **It fills gaps by guessing.** If you don't give it the file, it guesses what the file says.
- **It sounds equally sure when right and wrong.** Confidence tells you nothing.
- **It may miss earlier details.** Check which project, memory and files a conversation can use.
- **It wants to finish.** "Done" from an AI is a claim, not proof.

None of this is a reason to avoid it. It is the reason for the habits in this guide: written instructions, the right files, small tasks, and checking.

## The supervisor's loop

```text
1. Brief    →  what to do, with which files, and what "done" looks like
2. Work     →  the AI does it
3. Check    →  run it, read it, compare to the source
4. Accept   →  keep what passed, log what you used
5. Improve  →  if it went wrong twice, add a rule to your instructions
```

Next: [Ground rules](Ground_Rules.md).
