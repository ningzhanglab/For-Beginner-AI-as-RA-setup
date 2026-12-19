# What can I ask before I have data?

You are preparing for a seminar. Your supervisor wants a way to compare countries in 2007. You have a question and no data yet.

> **Finished plan** · Draw a scatter plot. Each dot represents one country. Put GDP per person on the horizontal axis and life expectancy at birth in years on the vertical axis. Leave the finding open.

Read here without an account. The conversation below is a teaching simulation. No files or tools are connected.

## Where do I type?

Read the two messages below first. If you want to try the exchange, open a new chat in a tool your institution allows. Find the box where you type a message. Copy just the request below, press Send and read the reply. You can ask a second question in the same conversation. No attachment is needed.

**Which assistant am I using?** Look at the materials you actually shared and the permissions you granted.

| In this example | What the assistant has | What you check |
|---|---|---|
| Chat | Your question only | A proposed chart is a plan. There is no evidence for a number yet. |
| Chat with a file | A copy of an approved teaching table | Compare one quoted row with your copy. A newer file on your laptop may differ. |
| Agent with editing access | Permission to work in a particular folder or repository | Check the actual files and changes before keeping an edit. |

An **agent** can take actions using tools it has permission to use. A file name in a message gives no such permission. Use only public practice material here. [See how to check access](What_An_AI_RA_Can_Do.md#what-can-ai-actually-see).

## Read the request

A **prompt** is the task you give the assistant. Notice how this one names the year and says what is missing.

```text
I want to compare income and life expectancy across countries in 2007. I have not shared any data. Suggest one chart, explain what each point would mean, and tell me what you cannot conclude. Do not invent results or write code.
```

## Look at the reply

> **AI · Example reply**  
> Use a scatter plot. Each point could represent one country. I would need the data to describe the pattern. This comparison alone would not establish causation.

A dot farther right represents a country with higher GDP per person. A dot higher up represents longer life expectancy. Until we see the data, we cannot describe the pattern.

**Keep** the chart idea. **Check** that each dot is a country. An average for a country tells us little about which individuals live longer.

## Catch an unsupported number

> **Invented mistake** · “The correlation is 0.82.”

Look back at the request. There are no observations and no calculation. Leave that number out, even if the assistant repeats it. Ask for this repair.

```text
List the evidence you actually had. Remove results you cannot support.
```

**A usable revision** · We can plan a country comparison for 2007. The pattern is still unknown.

## Try it yourself

Optional. In an approved chat tool, open a new conversation. Sign in only if required. Paste the first request alone and send it. Look for one chart, one country per point and a clear limit. Different wording is fine.

**No account or no copy button?** Read both replies here. You can select the text manually. If the tool tries to use other sources, keep the exercise on this page.

## Keep your brief

A brief is a short note telling someone what work you need. Here is yours.

```text
Question — In 2007, did countries with higher GDP per person tend to have longer life expectancy?
Materials — Use only this question. No data supplied.
Limits — Do not invent figures, report a result or infer causation.
Output — Plan a scatter plot with one point per country and explain what data are needed.
```

Copy these four lines into a new plain-text document. Save it under a new name and reopen it. Copying alone leaves the text on the clipboard. Nothing was saved by this page.

**You can stop here.** You have a plan for a chart. In *Markdown for Research Notes*, [open the guided editor](https://ningzhanglab.github.io/Markdown-for-Beginners/start-here/practice/?example=brief) or [read the starter on GitHub](https://github.com/ningzhanglab/Markdown-for-Beginners/blob/main/00_Start_Here/Markdown_First_Note.md). Use a new practice folder, separate from Mia’s GitHub example. Put your question under **Question**, the chart you need under **Evidence to find**, and your materials and restrictions under **Limits**. If the course is unavailable, copy this example into a fresh file called `notes.md` and reopen it. Avoid overwriting an existing note.

```markdown
# Seminar note

## Question
In 2007, did countries with higher GDP per person tend to have longer life expectancy?

## Evidence to find
- A scatter plot for 2007 with one point per country
- Check the source, units and data needed for each axis.

## Limits
- Use only the question. No data supplied.
- Do not invent figures, report a result or infer causation.
```

**When the assistant starts editing files.** Ask it to change only the heading. Compare every changed line with your saved copy. If it also changed 2007, keep the original year. [Watch Mia spot an extra edit in GitHub](https://ningzhanglab.github.io/Github-for-Beginners/#step-14). Her wage study is a separate fictional example.

Continue with [what the assistant saw](What_An_AI_RA_Can_Do.md#what-can-ai-actually-see), or [expand this into a full task brief](../03_Templates/Task_Brief.md).
