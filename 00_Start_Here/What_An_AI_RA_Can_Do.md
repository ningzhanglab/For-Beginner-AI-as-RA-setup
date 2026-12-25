# What is AI?

**What is AI, and why does it sound sure when it is wrong?**

*The replies on this page were written for teaching.*

**Nothing is needed before this page.** You do not need an account.

**The short answer:** tools such as ChatGPT and Claude write the words that are likely to come next. That makes them good at language. It does not make every sentence true.

## You will learn

- Say in plain words what an LLM does.
- Tell the app, the model and your chat apart.
- Know which answers need checking first.

## It writes what is likely to come next

**LLM** means *large language model*. It is a computer program that has learned patterns from a very large amount of text. People then trained it further to follow instructions and give useful answers.

When you ask something, it builds the reply in small pieces. Each time, it asks: after everything so far, what is likely to come next?

Read this sentence and finish it yourself:

> The minimum wage is the lowest wage that an employer may ...

You probably thought of *pay*. An LLM does something similar. These numbers are made up, to show the idea:

| Next word | How likely |
| --- | --- |
| pay | 90% |
| offer | 8% |
| eat | less than 1% |

"Pay" fits, so the sentence comes out right. Now try this one:

> The study was published in the journal ...

Many journal names fit here. The model can write one that **sounds** right, even if it has never seen the study. That is how a made-up reference is born. Nobody is lying. A likely word filled a gap.

A made-up answer like this is often called a **hallucination**.

<div data-econ-kit>
<fieldset class="quiz"><legend>Which answer is most likely to be made up?</legend>
<div><label><input type="radio" name="made"> A clearer version of a paragraph you pasted</label><p><b>Less likely.</b> The words are in front of it. Still check that the meaning did not change.</p></div>
<div><label><input type="radio" name="made"> Five references on a narrow topic, with page numbers, from memory</label><p class="ok"><b>Yes.</b> You asked for exact details and gave no source. Many names and numbers would sound right.</p></div>
<div><label><input type="radio" name="made"> An explanation of what an average is</label><p><b>Less likely.</b> This is explained in many texts. A detail can still be wrong.</p></div></fieldset>
</div>

## The app, the model and your chat

People say "AI" for three different things.

| Word | What it is | Example |
| --- | --- | --- |
| **App** | What you open and type in | ChatGPT, Claude |
| **Model** | The part that writes the reply. One app can offer several | See [Which model?](../01_Setup_Guides/Choose_Your_Tools.md) |
| **Context** | Everything the model can use for this reply | Your messages, the files you added, saved instructions |

**Context explains many surprises.** If you write "summarize my paper" and forget to attach it, the paper is not in the context. A good reply says so. A bad reply describes a paper that does not exist.

Think of a very well-read assistant on the first day of work. They know a lot in general. They have not seen your files, and they do not know what you decided last week.

<details><summary>More: is there a limit to the context?</summary>
<p>Yes. Think of a desk with limited space. When a chat gets very long, early details can be left out or missed. Start a new chat for a new task and paste the facts it needs.</p>
<p>Other words that confuse you? See <a href="Glossary.md">Words explained</a></p>
</details>

## It can also look things up

Many apps can now do more than write. They can search the web, open a file or run code. That helps, because the reply can rest on something real.

It can still go wrong:

- It opens a page and misreads it.
- It finds a weak source.
- It reads only part of a long file.
- It answers from memory although you expected a search.

So look for the source, and open it.

## Why does the answer change when I ask again?

Often several next words are almost equally likely, and the app does not always pick the same one. Two good answers can use different words. If two answers give different **numbers**, do not choose the one you like. Go to the source.

<details><summary>More: does it learn from my chat?</summary>
<p>Two different things are easy to mix up.</p>
<ul>
<li><strong>In this chat,</strong> it uses what you wrote earlier. Some apps can also save facts about you for later chats. This is often called <em>memory</em>.</li>
<li><strong>For future models,</strong> the company may use chats for training, depending on your account and settings. You can change this. See <a href="../01_Setup_Guides/Privacy_And_Data.md">May I share this?</a></li>
</ul>
<p>Correcting a mistake in your chat does not repair the model for everybody else.</p>
</details>

## What should I check first?

| Rests on | Examples | What to do |
| --- | --- | --- |
| **Text you gave it** | Shorten my paragraph, explain this page | Compare with your text |
| **Common knowledge** | What is inflation? | Check anything that surprises you |
| **Exact details from memory** | References, quotations, statistics | Do not use them until you find the source |

A simple rule: **the more exact the detail, and the less you gave it, the more you check.**

## Practice

**1. Sort these.** Which one do you check first, and why?

- a) "Rewrite this email so that it is polite."
- b) "What was the unemployment rate in Spain in March 2009?"
- c) "Explain this formula from the page I pasted."

<details><summary>Solution 1</summary>
<p>Check (b) first. It asks for an exact number and gives no source. Look it up at a statistics office. For (a), read the email before you send it. For (c), compare each symbol with your page.</p>
</details>

**2. Find the problem.** Somebody writes:

> **You** · Summarize the attached article in two sentences.
>
> **AI · Simulated reply** · The article shows that higher wages improve job satisfaction. The authors use survey data from several countries.

The file was never attached. What should have made them careful?

<details><summary>Solution 2</summary>
<p>The reply could describe hundreds of articles. It has no title, no country, no number and no page. Ask: "Copy the first sentence of the article." If it cannot, or if the sentence is not in your copy, it has not read the file.</p>
</details>

**3. Say it yourself.** A friend says: "It must be true. It gave me an exact page number." Answer in one or two sentences.

<details><summary>Solution 3</summary>
<p>For example: "It writes what is likely, and a page number can look likely too. Open that page and see whether the sentence is there."</p>
</details>

## Common problems

**It says it is sure.** That is more text, not proof. Ask where the statement comes from, and look there.

**I asked "Are you sure?" and it changed its answer.** It may change a right answer too. Show it the evidence, or look at the source yourself.

**It says it cannot open the file or the link.** Paste a short passage that you are allowed to share.

## Remember

- It writes what is likely, not what is checked.
- It can use only what is in the context.
- Exact details from memory need a source.

**Next:** [How do I start?](First_Conversation.md)
