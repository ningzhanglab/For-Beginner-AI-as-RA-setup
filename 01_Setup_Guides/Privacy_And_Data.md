# Privacy and Data

**Before sharing** · Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.

Before you share anything with an AI tool, answer one question: **am I allowed to give this to this company, under these settings?** If unsure, pause and use an invented example. This page is for the times it isn't.

*This is general guidance, not legal advice. Your data agreement, IRB protocol and university policy come first.*

## Traffic-light guide

| Light | Examples | What to do |
|---|---|---|
| **Green**: check terms first | Published papers; public data (BLS, Census, FRED, World Bank); your own code; your own drafts; made-up example data | Use invented material or confirm permission for this service |
| **Yellow**: check first | A coauthor's draft; a working paper someone sent you privately; course materials from an instructor | Ask the owner, or read the journal's or course's policy |
| **Red**: don't share unless approved | Restricted-use survey data; administrative records; anything covered by a data use agreement; data with names, addresses, ID numbers or health information; anything under an IRB protocol | Only in a tool your institution has approved for that data, if at all |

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

## Working with red data safely

You can still get AI help without sharing the data itself:

1. **Use invented or explicitly permitted structure.** Give the AI the variable names, types and a codebook, and have it write the code. Run the code yourself on the real data.
2. **Make synthetic data.** Ask the AI to write a script that creates fake data with the same columns and rough patterns. Develop and test code on that.
3. **Share only outputs you're allowed to publish.** Aggregated tables that pass your data provider's disclosure rules are usually fine; check the rules.
4. **Keep agents away from it.** Don't open a coding agent in a folder that contains red data unless your institution approved that setup.

## Keys and passwords

Never paste passwords, API keys, tokens or login cookies into a chat or an instructions file. If code needs a key, store it in an environment variable or a file listed in `.gitignore`, and tell the AI only the variable name.

## Public repositories

Keep raw data out of Git. Making a repository private does not grant permission to share restricted material. Anything that was ever pushed to a public repository should be treated as public.
