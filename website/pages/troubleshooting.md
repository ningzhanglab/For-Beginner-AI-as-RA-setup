title: Troubleshooting
description: What to do when an AI assistant invents references, gets numbers wrong, forgets, changes too much, agrees with everything, refuses, or doesn't match this guide's screenshots.
lede: The problems people hit most often, and what to do about each. Find your symptom.
minutes: 10
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

## I cannot start

[Read the example](../00_Start_Here/First_Conversation.html) without a service account. If Copy is unavailable, select the text yourself. No PDF? Use [Mia’s fictional table](checking.html).

## "It gave me a reference that doesn't exist"

The most common and most dangerous failure. Don't ask it to "double-check"; it may confirm its own invention.

1. Search the exact title in Google Scholar or RePEc yourself.
2. From now on, find references in a database first and give the AI the real list ([Literature review](literature-review.html)).
3. Add to your instructions: *"Never list a reference from memory. Mark anything not in my files or a search result as UNVERIFIED."*

## "The number is wrong", or "it changed between answers"

Check the source, version and calculation before using it.

1. If it came from a paper: ask for the table, column and page, and look yourself.
2. If it came from data: ask for code that computes it, and run the code.
3. If it came from memory: find it at the official source.

## "It forgot what we agreed earlier"

Long chats push early details out of view; a new chat may have different context.

1. Put lasting facts and rules in **project instructions**, not a chat message.
2. Keep a **decisions file** in the project and re-upload it when it changes.
3. Start a fresh chat per task, with the hand-off summary prompt from [How to ask well](asking-well.html#when-to-start-a-new-chat).

## "It changed things I didn't ask it to change"

1. Say what must not change: *"Don't change numbers, variable names, citations or equations."*
2. Ask it to list every change it made.
3. Work on smaller pieces: one or two paragraphs, one function.
4. For code agents, review the changes on a branch before accepting ([Coding agents](coding-agent.html)).

## "The code runs but the result looks off"

1. Print row counts before and after every merge, filter and reshape.
2. Hand-check three observations against the raw data.
3. Run the code on simulated data with a known answer ([Check AI output](checking.html#code)).
4. Ask: *"List every assumption this code makes about the data."* Check each.

## "The code doesn't run"

1. Paste the **whole** error message and the lines just above it, not a summary.
2. Ask for the **smallest** fix and an explanation.
3. If it says a command or option doesn't exist, it may be invented or outdated: check the help file (`help commandname` in Stata; `?functionname` in R).
4. If you're on a different software version than it assumed, say which: *"I'm on Stata 17"*.

## "It agrees with everything I say"

1. Ask neutral questions; don't reveal the answer you hope for.
2. Ask for the strongest objections, explicitly.
3. Add to your instructions: *"Disagree with me when you have reason to."*

## "It refuses, or the answer is vague"

1. Give it the files and context it needs; vague often means guessing.
2. Make the task smaller.
3. Say who the answer is for: *"for a second-year PhD student who knows OLS"*.
4. If it refuses for safety reasons on a legitimate research topic, explain the research context briefly. If it still refuses, use other sources.

## "It can't read my PDF"

The PDF is probably a scan. Download the publisher's version, or one where you can select text. For a scanned archival document, ask your library about text recognition (OCR) tools.

## "I can't find the button this guide mentions"

Apps rename and move features often.

1. Search the app's official help for the **purpose** ("project instructions", "upload files") rather than the exact name.
2. Check [Sources and dates](sources.html) for when we last checked.
3. Your university's version may look different from the consumer app.

## "Is this allowed?"

| Question | Where to look |
|---|---|
| Can I upload this data? | Your DUA, IRB protocol and consent forms; [Privacy, IRB and data](privacy.html) |
| Can I use AI in this course? | The syllabus; ask the instructor |
| Can I use AI for this paper? | The journal's instructions for authors; [Disclosure and ethics](disclosure.html) |
| Can I use AI on a review I'm writing? | Usually no; see [peer review](disclosure.html#peer-review) |
| Can I use AI for my application essay? | The program's instructions |

## Still stuck?

Write down what you asked, what you got and what you expected. Start a fresh chat with a smaller version of the task. If you're still stuck, ask a classmate or your library's research support; many libraries now run AI clinics.
