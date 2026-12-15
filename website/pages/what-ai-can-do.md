title: What AI can and can't do
description: A plain-language mental model of AI assistants for researchers: what they are good at, where they fail, and why.
lede: You don't need to know how the technology works to use it well. You do need a good mental model of its strengths and its failure modes. Here it is, in plain language.
minutes: 10
---

## The new-RA model

Picture an RA on their first week who has read a huge amount of everything, works at superhuman speed, never gets bored, and has no ego about rewrites. Now add three quirks:

1. **They haven't read your files** unless you hand them over in this conversation.
2. **When they don't know, they often guess**, and their guesses sound exactly as confident as their facts.
3. **They want to please you.** If you hint at the answer you want, they tend to give it to you.

Every good habit on this site follows from those three quirks. Give it the files. Make its answers checkable. Don't lead the witness.

## How it works, in three sentences

An AI assistant is built on a **large language model**: a program trained on an enormous amount of text to predict what words are likely to come next. When you ask a question, it writes the most plausible answer given its training and **everything currently in front of it** (your instructions, files and the chat so far). That's why it is fluent about almost anything, and also why fluency tells you nothing about accuracy.

::: key
An AI's answer is a **draft from a fast, well-read assistant**, not a fact from a database. Treat every citation, number and line of code as a claim until you've checked it.
:::

Some assistants can also **search the web**, **run code**, or **read files in a folder**. Those tools help a lot, because they let the AI look things up or compute them instead of guessing. They don't remove the need to check.

## Good tasks to hand over

| Task | Why it works | Economics example | Other social science example |
|---|---|---|---|
| Summarize a paper you give it | It reads fast; you can check against the PDF | "Summarize the identification strategy in this PDF in five bullets, with page numbers." | "Summarize the sampling frame and interview protocol in this ethnography's methods appendix." |
| Explain a method at your level | Patient, adjustable, never judges | "Explain why two-way fixed effects can be biased with staggered treatment timing, for someone who knows OLS." | "Explain multilevel models using students nested in schools." |
| Draft code for a small, clear job | Code can be run and tested | "Write Stata code that merges these two files on county and year and lists unmatched rows." | "Write R code that reverse-codes items 3, 7 and 9 of this scale and computes Cronbach's alpha." |
| Translate between formats | Mechanical and checkable | Stata do-file to R; regression output to a LaTeX table | Interview notes to a codebook table; survey export to a tidy file |
| Edit your writing | Every change is visible | "Tighten this paragraph. Don't change numbers, terms or citations." | Same |
| Brainstorm and critique | Ideas are cheap to throw away | "Give me the three strongest threats to identification in this design." | "What would a skeptical reviewer say about my case selection?" |
| Structure messy material | Good at organizing what you provide | Turn meeting notes into a to-do list | Turn 40 open-ended survey answers into draft themes, each with quotes |

## Tasks to keep, or check twice

| Task | The risk | Do this instead |
|---|---|---|
| Listing references from memory | It can invent papers with real-sounding authors and journals | Search a real database; let the AI sort and summarize what you found ([Literature review](literature-review.html)) |
| Stating a number it didn't compute | A plausible but wrong figure, with no warning | Ask for code that computes it, then run the code |
| Choosing your research question or identification strategy | It's your judgment and your name on the paper | Use it to stress-test ideas, not to choose them ([Ideas and identification](research-ideas.html)) |
| Anything with confidential, licensed or IRB data | The data may leave your control | Check your agreement first ([Privacy, IRB and data](privacy.html)) |
| Final wording of anything you submit | Integrity rules, and your own voice | Write it yourself; use the AI as an editor ([Writing](writing.html)) |
| Grading students or judging people | Bias, inconsistency, and often against policy | Use it to draft rubrics and explanations, not to decide grades ([Teaching](teaching.html)) |
| Peer review of a manuscript or grant you were sent | Confidentiality; many publishers and funders forbid it | Write the review yourself ([Disclosure and ethics](disclosure.html#peer-review)) |

## Five ways it goes wrong

### 1. Making things up ("hallucination")

It produces a reference, a quote, a number or a function that doesn't exist. This is most common when you ask for **specifics from memory**: "list ten papers on...", "what was the coefficient in Table 3 of...". It is much rarer when the answer is **in a file you gave it**.

**Defense:** give it the source, ask for page numbers, and check. See [Check AI output](checking.html).

### 2. Filling gaps silently

Ask it to "clean the data" without saying how to treat missing values, and it will pick a rule without telling you. Ask it to "summarize the results" of a paper it can't see, and it will summarize what such a paper probably says.

**Defense:** say what to do when information is missing: *"If something isn't in the file, write 'not stated'."* *"Don't impute; flag missing values."*

### 3. Agreeing with you

If you write "I think the effect is negative, right?", you'll usually get "Yes, ...". This is called **sycophancy**.

**Defense:** ask neutral questions, and regularly ask it to argue the other side. *"Give the three strongest objections to my design."*

### 4. Forgetting

It only sees what's in the current conversation and your project's instructions and files. In a very long chat, early details can fall out of view. A new chat starts from zero unless you use a project.

**Defense:** put lasting facts in [project instructions](chat-project.html), keep a short decisions file, and start a fresh chat for each task.

### 5. Declaring victory

"Done! The code runs and produces the table" is a claim, not proof. It may have run a different version, skipped a step or misread an error.

**Defense:** run it yourself, look at the output yourself.

## How good is it, really?

Good enough to save you hours a week on reading, coding, organizing and editing. Not good enough to trust without checking. The exact error rate depends on the task, the tool and how you ask, and it changes as products update. That's why [Your first hour](first-hour.html) has you **measure it yourself** on a paper you know, and why you should keep measuring.

::: tip A useful rule of thumb
The more an answer depends on **what you gave it** (a PDF, a dataset, your draft), the more reliable it is. The more it depends on **what it remembers** (references, statistics, who said what), the more you must check.
:::

## The supervisor's loop

<ol class="loop">
<li><b>Brief</b>What to do, with which files, what "done" means</li>
<li><b>Work</b>The AI does it</li>
<li><b>Check</b>Run it, read it, compare to the source</li>
<li><b>Accept</b>Keep what passed; log it</li>
<li><b>Improve</b>Mistake twice? Add a rule</li>
</ol>

Next: the [Three ground rules](ground-rules.html) that keep this safe.
