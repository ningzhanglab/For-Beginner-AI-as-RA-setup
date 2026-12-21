# Troubleshooting

Find the words that match what you see. Each entry says what to do first, what you should see, what to try next and why.

[Cannot start](#i-cannot-start) · [Cannot see my file](#it-says-it-cant-see-my-file) · [Made up a reference](#it-gave-me-a-reference-that-doesnt-exist) · [Wrong number](#the-number-is-wrong-or-the-number-changed-between-answers) · [Forgot](#it-forgot-what-we-agreed-earlier) · [Changed too much](#it-changed-things-i-didnt-ask-it-to-change) · [Code](#the-code-runs-but-the-result-looks-off) · [Permission](#is-this-allowed)

## I cannot start

**No account or PDF?** [Read a complete conversation](First_Conversation.md) or [inspect Mia’s fictional table](Check_One_Answer.md). If copying fails, select the text yourself and paste it into a new document.

<a id="it-cant-read-my-pdf"></a>

## "It says it can't see my file"

Also: it answers as if it had read a file it never received.

**Do this** · Ask: “Quote the first sentence of the second section of the file.” Compare with your copy.

**You should see** the same words. That shows it can reach that part. It does not show it read the whole file.

**If not**

1. Check that the file is attached to this chat or project, not only to another one.
2. Open your PDF and try to select a sentence. If you cannot, it may be a scanned image. Get a copy with selectable text, or ask your library about text recognition (OCR).
3. Still nothing? Paste a short passage you are allowed to share and work from that.

**Why** · A file name in a message gives no evidence that anything was read. See [paste, upload or give access?](What_An_AI_RA_Can_Do.md#paste-upload-or-give-access)

## "It gave me a reference that doesn't exist"

Also: a made up citation, a fake paper. This is one of the most damaging failures.

**Do this** · Search the exact title yourself in Google Scholar, Semantic Scholar, OpenAlex or RePEc.

**You should see** a record with the same authors, year and journal. Then open the paper and find the claim.

**If not** · Treat it as unverified and remove it. Do not ask the assistant to “double-check”. It may confirm its own invention. From now on, search a database first and give it the real list ([literature review](../02_RA_Workflows/01_Literature_Review.md)). Add to your instructions: *"Never list a reference from memory. Mark anything you have not seen in my files or a search result as UNVERIFIED."*

**Why** · It writes likely text. A likely looking reference can be invented.

<a id="the-number-is-wrong-or-it-changed-between-answers"></a>

## "The number is wrong" or "The number changed between answers"

**Do this** · If it came from a paper, ask for the table, column and page, then look. If it came from data, ask for the code, then run it. If it came from memory, find it at the official source.

**You should see** the same number at the source, with the same units and sign.

**If not** · Do not use it. Write what the source says.

**Why** · The figure may lack evidence. [Check one sentence](Check_One_Answer.md).

## "It forgot what we agreed earlier"

Also: lost context, a long chat drifting.

**Do this** · Paste your current [decision log](../03_Templates/Decision_Log.md) into a new chat.

**You should see** the reply follow the decisions. Check one of them.

**If not** · Put lasting rules in the project instructions, upload the latest decision file and [recover the task step by step](../02_RA_Workflows/09_Recovering_A_Task.md).

**Why** · Long chats can push early details out of view, and a new chat may have different context.

## "It changed things I didn't ask it to change"

Also: it edited extra files, it rewrote too much.

**Do this** · Stop. Compare with your saved copy, line by line, or read the diff.

**You should see** only the lines you named.

**If not** · Restore the extra lines. Then say what may change: *"Change only the heading. Do not change numbers, variable names, citations or equations. List every line you changed."* For code, work on a branch and review before accepting.

**Why** · An instruction is not a lock. See [only change what I asked](Limit_What_Changes.md).

## "The code doesn't run"

**Do this** · Paste the whole error message and the lines just above it.

**You should see** an explanation and one small fix.

**If not** · If a command or option is “not found”, it may be invented or outdated. Check the help file (`help commandname` in Stata, `?functionname` in R). Tell it your software version.

**Why** · It may assume a different version than yours.

## "The code runs but the result looks off"

**Do this** · Print row counts before and after every merge, filter and reshape.

**You should see** counts you can explain.

**If not** · Hand check three observations against the raw data. Run the code on a tiny example where you know the answer. Ask: *"List every assumption this code makes about the data."* Then check each one.

**Why** · Code that runs can still compute the wrong thing.

## "It refuses, or the answer is vague"

Give it the context and files it needs. Break the task into a smaller first step. Say who the answer is for, for example *"a first-year PhD student"*. If it still refuses a legitimate task, use other sources.

## "It agrees with everything I say"

Ask neutral questions and do not reveal the answer you hope for. Ask for the opposite case: *"Argue that my identification strategy fails. Give the three strongest objections."*

<a id="i-cant-find-the-button-this-guide-mentions"></a>

## "I can't find the feature the guide mentions"

Apps rename and move features often. Search the app's official help for the purpose, for example "project instructions" or "upload files". Your university's version may look different.

## "Is this allowed?"

| Question | Where to look |
|---|---|
| Can I upload this data? | Your data use agreement, ethics approval and consent forms; [privacy and data](../01_Setup_Guides/Privacy_And_Data.md) |
| Can I use AI in this course? | The syllabus. Ask the instructor |
| Can I use AI for this paper? | The journal's instructions; [disclosure](../website/pages/disclosure.md) |
| Can I use AI on a review I am writing? | Usually no; see [disclosure and peer review](../website/pages/disclosure.md#peer-review) |

## Still stuck?

Write down what you asked, what you got and what you expected. Start a fresh chat with a smaller version of the task. You can also ask a classmate or your library's research support.
