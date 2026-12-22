# Privacy and Data

**Before you share** · Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.

Before you share anything with an AI tool, answer one question: **am I allowed to give this to this company, under these settings?** If unsure, pause and use an invented example. This page is for the times it isn't.

*This is general guidance, not legal advice. Your data agreement, IRB protocol and university policy come first.*

<a id="the-traffic-light"></a>

## Traffic-light guide

| Light | Examples | What to do |
|---|---|---|
| **Green**: check terms first | Published papers; public data (BLS, Census, FRED, World Bank); your own code; your own drafts; made-up example data | Use invented material or confirm permission for this service |
| **Yellow**: check first | A coauthor's draft; a working paper someone sent you privately; course materials from an instructor | Ask the owner, or read the journal's or course's policy |
| **Red**: don't share unless approved | Restricted-use survey data; administrative records; anything covered by a data use agreement; data with names, addresses, ID numbers or health information; anything under an IRB protocol | Only in a tool your institution has approved for that data, if at all |

<a id="questions-to-ask-before-uploading-red-or-yellow-material"></a>

## Questions to ask before sharing yellow or red material

Work down the list. Stop at the first "no" or "I don't know".

1. <a id="step-does-my-agreement-or-protocol-allow-it"></a>**Does my agreement or approval allow it?** Read your data use agreement, ethics approval and consent forms. Look for "third party", "cloud", "transmit" or "approved computing environment". If they are silent, ask the data provider or ethics office and keep the reply.
2. <a id="step-is-the-tool-one-my-institution-approved-for-this"></a>**Is this tool approved for this kind of data?** Ask your IT office or research computing group.
3. <a id="step-are-the-settings-right"></a>**Are the settings right?** See below.
4. <a id="step-would-the-people-in-the-data-be-surprised"></a>**Would the people in the data be surprised?** If participants would not expect their words or records to go to an AI company, do not send them.

## Settings to check once

Open your AI app's settings and look for:

- **Model training.** Whether your chats can be used to improve the company's models. Consumer apps usually offer a switch. For Claude, see [model improvement privacy settings](https://privacy.claude.com/en/articles/12109829-what-are-the-model-improvement-privacy-settings); ChatGPT and Gemini have similar controls in their settings.
- **Memory.** What the app remembers about you across chats, and how to view or delete it.
- **Connected apps.** Which services (Drive, email, GitHub) the AI can read. Connect only what the task needs.
- **Sharing.** Whether shared chat links are public, and who can see your projects.

## Ask about a university license

Many universities license an AI tool under an agreement that adds protections (for example, no training on your data). Ask your IT office or research computing group:

- Which AI tools are approved, and for which kinds of data?
- Is there a version for restricted or IRB data, such as a secure computing environment?

<a id="getting-ai-help-with-red-data-without-uploading-it"></a>

<a id="share-the-structure-not-the-values"></a>

## Working with red data safely

You can still get AI help without sharing the data itself:

1. **Use invented or explicitly permitted structure.** Give the AI the variable names, types and a codebook, and have it write the code. Run the code yourself on the real data.
2. <a id="make-fake-data-with-the-same-shape"></a>**Make synthetic data.** Ask the AI to write a script that creates fake data with the same columns and rough patterns. Develop and test code on that. For example: *"Write R code that creates 2,000 made-up people with these columns. No real data."*
3. <a id="share-only-outputs-you-could-publish"></a>**Share only outputs you're allowed to publish.** Aggregated tables that pass your data provider's disclosure rules are usually fine; check the rules.
4. **Keep agents away from it.** Don't open a coding agent in a folder that contains red data unless your institution approved that setup.

## Interview and fieldwork data

Transcripts are among the most identifying data in social science. People describe their employer, town, family and health. Unless your approval covers the tool:

- Do not upload recordings or transcripts.
- Write made-up excerpts in the style of your interviews, or use passages you have already published.
- Ask about method, such as how to write a codebook.

If a tool is approved, follow its conditions exactly and record it in your methods section.

## Peer review material

A manuscript or grant you are reviewing is confidential and belongs to its authors. Do not upload it unless the journal or funder explicitly allows a specific tool. See [disclosure and peer review](../website/pages/disclosure.md#peer-review).

<a id="paste-error-messages-carefully"></a>

## Error messages

Read an error message before you paste it. Some include a row of data or a file path with a name in it. Replace anything identifying with `XXXX`.

## Keys and passwords

Never paste passwords, API keys, tokens or login cookies into a chat or an instructions file. If code needs a key, store it in an environment variable or a file listed in `.gitignore`, and tell the AI only the variable name.

## Public repositories

Keep raw data out of Git. Making a repository private does not grant permission to share restricted material. Anything that was ever pushed to a public repository should be treated as public.

## Checklist

- [ ] I know which of my materials are green, yellow and red
- [ ] For anything red: I've read my DUA, IRB protocol and consent forms, or asked
- [ ] I know which AI tools my university approves, for which data
- [ ] Training, memory and connected-app settings checked
- [ ] No keys, passwords or identifying details in any chat
