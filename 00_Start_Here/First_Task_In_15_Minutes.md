# Your First Task in 15 Minutes

**Goal:** set up a small project in a chat assistant, give it one paper, and check its summary against the PDF. You learn the whole supervisor loop (brief, work, check) on something you can verify yourself.

**You need:** an account with a chat assistant that has projects or a similar workspace (for example ChatGPT or Claude; see [Choose your tools](../01_Setup_Guides/Choose_Your_Tools.md)), and the PDF of **one paper you already know well**. Use a published paper, not anything confidential.

## Step 1: Create a project (3 minutes)

Create a new project (it may be called a *project*, *workspace* or *notebook* in your app) named after your research topic, for example `Minimum wage RA`.

Paste this into the project's instructions box:

```text
You are my research assistant for an economics PhD project.
- Answer only from the files I give you. If something is not in them, say "not in the files".
- When you summarize a paper, give page numbers for each claim.
- Never invent references, numbers or quotes. If unsure, say so.
- Keep answers short. Use plain English.
```

## Step 2: Add the paper (1 minute)

Upload the PDF to the project's files, or attach it to the first chat.

## Step 3: Brief the task (1 minute)

```text
Summarize the attached paper for me in this format:
1. Research question (one sentence)
2. Data (source, years, unit of observation)
3. Identification strategy (2-3 sentences)
4. Main result, with the key number and its table or page
5. One limitation the authors mention
Give a page number for every item.
```

## Step 4: Check it (8 minutes)

Open the PDF beside the answer and check each item:

- [ ] Is each page number right?
- [ ] Is the key number exactly what the table says, with the right units and sign?
- [ ] Did it describe the identification strategy the way the authors do, or a generic version?
- [ ] Is the limitation one the authors actually mention?

Count how many of the five items were fully right. That number is your first measure of how much to trust this tool for summaries.

## Step 5: Improve one thing (2 minutes)

If anything was off, ask about it directly:

```text
Item 4 says the effect is 3.2%. Table 2 shows 0.032 log points.
Which is it, and where exactly did you read it?
```

Then add one line to the project instructions that would have prevented the mistake, for example *"Report coefficients exactly as printed, with their units."* This is how a project gets better over time.

## What you just learned

- Instructions you write once apply to every chat in the project.
- The AI is most reliable when it answers from files you gave it, with page numbers you can check.
- Checking takes longer than asking. That is normal, and it gets faster as you learn where this tool slips.

Next: set up properly with the [Setup Guides](../01_Setup_Guides/), or keep [Troubleshooting](Troubleshooting.md) handy.
