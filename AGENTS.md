# Instructions for AI Agents Working on This Teaching Repository

This repository teaches beginners how to set up and use an AI assistant as a research assistant (RA), with economics examples.

## Scope and style

- The guide itself is plain Markdown. The maintainer asked for a website: its sources are in `website/` and its built HTML in `site/` (see [website/README.md](website/README.md)). Add no other build step or scripts unless the maintainer asks.
- After changing anything in `website/`, run `python3 website/build.py` and commit `website/` and `site/` together. Don't edit `site/` by hand.
- Don't turn on hosting, add a custom domain or change `wrangler.jsonc` unless the maintainer asks.
- Write for beginners: plain English, short sentences, terms defined in [00_Start_Here/Glossary.md](00_Start_Here/Glossary.md).
- Keep the folder pattern: `00_Start_Here`, `01_Setup_Guides`, `02_RA_Workflows`, `03_Templates`, each with a `README.md` index.
- Workflow pages follow one shape: goal, "Hand over / keep" table, prompts in `text` blocks, a **Check** list, and **Watch out** notes.
- The running example is Mia's made-up minimum wage project. Keep data, names and numbers fictional.

## Accuracy

- Describe what kinds of tools do, and link to official help pages for product details. Don't state prices, plan limits or model names; they go stale fast.
- Before changing any product fact, check the vendor's current documentation and update the "last checked" date. On the website, that means `LAST_CHECKED` in `website/build.py` and the table in `website/pages/sources.md`.
- Never add a reference, statistic or quote you have not verified at its source.

## Edits and branch safety

- Work on a feature branch and open a pull request. Don't push to `main`, merge, force push, or change repository settings.
- Don't reorganize folders or delete teaching material unasked.
- After edits, check that every relative link in changed files resolves.
- Report files changed, checks performed, and anything unresolved.
