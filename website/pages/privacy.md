title: Privacy, IRB and data
description: What you may and may not upload to an AI tool, settings to check, questions for your university, and how to get AI help with restricted data without uploading it.
lede: Before you share anything with an AI tool, ask one question: am I allowed to give this to this company, under these settings? If unsure, pause and use an invented example. This page is for the times it isn't.
minutes: 15
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

::: warn Not legal advice
Your data use agreement, IRB protocol, consent forms and university policy come first. When they're silent or unclear, ask the people responsible for them **before** uploading, not after.
:::

## The traffic light

| Light | Examples | What to do |
|---|---|---|
| **Green: check terms first** | Published papers; public data (BLS, Census public tables, FRED, World Bank, public-use survey files where their terms allow); your own code; your own drafts; made-up data | Use invented material or confirm permission for this service |
| **Yellow: check first** | A coauthor's draft; a working paper someone sent you privately; course materials; unpublished results from your lab; public-use data whose license restricts redistribution | Ask the owner, or read the license or policy |
| **Red: don't, unless approved** | Restricted-use files (e.g. geocoded survey data, Census Research Data Center work); administrative records (tax, school, health, court, employment); anything under a DUA or IRB protocol; interview recordings and transcripts; data with names, addresses, ID numbers or health details; a manuscript or grant proposal you're reviewing | Only in a tool your institution has approved **for that specific data**, if at all |

## Questions to ask before uploading red or yellow material

Work down the list. Stop at the first "no" or "I don't know".

::: step Does my agreement or protocol allow it?
Read your **data use agreement** and your **IRB protocol and consent forms**. Look for words like "third party", "cloud", "transmit", "store", "disclose", "approved computing environment". Most restricted-data agreements say the data may be stored and processed only in specified places. An AI company's servers usually aren't one of them.

::: if
If the documents are silent, email the data provider or your IRB office. A short email is enough: "May I use [tool, through my university's license] to help write code for [dataset]? I would share only variable names and the codebook, not the data." Keep the reply.
:::
:::

::: step Is the tool one my institution approved for this kind of data?
Many universities license AI tools under agreements with stronger protections, and some approve particular tools for particular data classes. Ask your IT office, research computing group, or library:

- Which AI tools are approved, and for which classes of data?
- Is there a version inside a secure research environment for restricted or IRB data?
- Do chats get used to train models under our license?
:::

::: step Are the settings right?
Even for green data, set your account deliberately (next section).
:::

::: step Would the people in the data be surprised?
For interview, survey and administrative data about real people, apply the test of the consent form: would participants reasonably expect their words or records to be sent to an AI company? If not, don't, even if no rule explicitly forbids it.
:::

## Settings to check once

Open your AI app's **settings** and look for:

| Setting | What it controls | What we suggest |
|---|---|---|
| **Model training / improvement** | Whether your chats may be used to improve the company's models | Decide deliberately. For Claude, see [model improvement privacy settings](https://privacy.claude.com/en/articles/12109829-what-are-the-model-improvement-privacy-settings); ChatGPT and Gemini have similar controls in their settings |
| **Memory** | What the app remembers about you across chats | Look at what it stored; turn it off or delete entries for anything sensitive |
| **Connected apps** | Which services (Drive, email, GitHub) the AI can read | Connect only what the task needs; disconnect when done |
| **Chat sharing** | Whether shared links are public | Don't share links to chats with yellow or red content |
| **History and retention** | How long chats are kept and how to delete them | Know where the delete button is |

## Getting AI help with red data, without uploading it

You can still get a lot of help. These techniques keep the data on your approved computer.

### Use invented or explicitly permitted structure {#share-the-structure-not-the-values}

Use fictional names and types unless sharing the real structure and codebook is explicitly allowed. It writes code; you run it in your approved environment.

```prompt
I can't share my data. Here is its structure:
- person_id (string, unique)
- year (2005-2020)
- earn (annual earnings, 2020 dollars, top-coded at 250000)
- educ (1-5, labels: 1=less than HS ... 5=graduate degree)
- county (5-digit FIPS string)
Write Stata code that creates an earnings-by-education table by year,
suppressing any cell with fewer than 11 people (my data provider's rule).
I'll run it myself.
```

### Make fake data with the same shape

```prompt
Write R code that creates a fake dataset with the same columns as
above: 2,000 made-up people over 2005-2020, plausible values, some
missing earnings. No real data. I'll use it to test my code before
running it on the real file in the secure environment.
```

Develop and debug on the fake file. Run the final code on the real data yourself.

### Paste error messages, carefully

Error messages are usually safe to share, **but read them first**: some echo a row of data or a file path with names in it. Replace anything identifying with `XXXX`.

### Share only outputs you could publish

Aggregated tables that pass your data provider's disclosure rules (minimum cell sizes, no small counts) are usually fine to discuss with an AI. Check the rules; some providers require their own disclosure review before any output leaves the secure environment, even to a coauthor.

::: other Interview and ethnographic data
Transcripts are among the most identifying data in social science: people describe their employer, town, family and health. Unless your IRB approved an AI tool for transcripts:

- Don't upload recordings or full transcripts to consumer AI apps.
- To get help building a codebook, write **made-up example excerpts** in the style of your interviews, or use passages that are already published in your own papers.
- Ask the AI about **method**: "How do I write a codebook for thematic analysis? Give an example with made-up excerpts."

If your IRB approves a tool, follow its conditions exactly (de-identification first, a specific licensed tool, deletion after use) and note it in your methods section.
:::

## Peer review material

A manuscript or grant proposal you're reviewing belongs to its authors and is confidential. Elsevier and Springer Nature tell reviewers not to upload manuscripts to AI tools, and NIH prohibits its peer reviewers from using generative AI on applications. See [Disclosure and ethics](disclosure.html#peer-review).

## Keys and passwords

Never paste passwords, API keys, tokens or login links into a chat or an instructions file. If code needs a key, keep it in an environment variable or a file that's never shared or uploaded, and tell the AI only the variable's name.

## Public repositories

Keep raw data out of Git. A private repository still requires permission to share the material. Anything ever pushed to a public repository should be treated as public, even after you delete it.

::: mia
Mia's main data is public (county employment counts and state minimum wage histories), so it's green. But her advisor also has a restricted administrative extract that Mia may use in Chapter 3. For that, she'll share only the codebook with the AI, test code on a fake dataset, and run it herself on the university's secure server. She asked the data office first and saved their reply.
:::

## Checklist

- [ ] I know which of my materials are green, yellow and red
- [ ] For anything red: I've read my DUA, IRB protocol and consent forms, or asked
- [ ] I know which AI tools my university approves, for which data
- [ ] Training, memory and connected-app settings checked
- [ ] No keys, passwords or identifying details in any chat
