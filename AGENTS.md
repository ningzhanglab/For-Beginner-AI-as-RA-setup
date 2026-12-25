# Instructions for AI Agents Working on This Teaching Repository

## Owner rule for every AI agent — preserve the approved template

**Fit content to the template. Only the project owner can authorize a change to the template, page design, structure or behavior.** This applies to every page, preview, standalone build and integrated build, including changes made indirectly through generators, importers, configuration, scripts or prompts. Pass this rule to any agent you delegate to.

- **What you can change.** Write, shorten, split or reorder teaching content within the existing content slots. Choose, repeat and combine components from the approved Econ101 library as the lesson needs. Use their documented options and limits in `SPEC.md`. Preserve existing teaching interactions, including simulations and charts, inside the lesson body.
- **What stays fixed.** Keep the approved page skeleton, element hierarchy, order and roles. Preserve the header, navigation, sidebar, progress bar, article and notes regions, section links, controls, Previous/Next and footer behavior. Do not add a new region, wrapper, menu, link row, widget or page layout. Keep typography, spacing, colors, icons, logo, favicon and responsive behavior unchanged. Do not introduce CSS, inline styles, script overrides or local template forks to work around these limits.
- **Content and structure are separate.** A request to change a directory, label, lesson order or destination authorizes only the requested content or data edits. For example, a plain group heading must stay plain text. Do not turn it into a link, button or accordion. Using approved tags and classes in a new arrangement can still violate the template.
- **Permission must be explicit and specific.** A request to improve usability, fix a problem, update content, merge or publish does not authorize a redesign. Neither a repeated issue nor a passing build grants permission. If the content still cannot fit, describe the limitation and the exact change needed. Leave that part unchanged until the owner explicitly approves it. Continue independent content work. Implement only the approved change in the central `ningzhanglab/econ101.net` template or renderer. Course repositories consume the official release.
- **Check the rendered result.** For page changes, compare affected pages with the approved template on desktop and mobile. Check structure, appearance and click behavior, including the mobile menu. Revert any unapproved design changes you introduced. Never weaken a check to accept a deviation. Report the checks run, anything unverified and the scope of any owner-approved exception.


This repository teaches beginners how to set up and use an AI assistant as a research assistant (RA), with economics examples.

## Scope and style

- The guide itself is plain Markdown. The maintainer asked for a website that shows this guide: `website/build.py` turns the guide's pages, plus the longer research pages in `website/pages/`, into HTML in `site/` (see [website/README.md](website/README.md)). Add no other build step or scripts unless the maintainer asks.
- After changing any guide page or anything in `website/`, run `python3 website/build.py` and commit the rebuilt `site/` in the same pull request. Don't edit `site/` by hand. A new guide page also needs a line in `GUIDE` in `website/build.py`.
- Don't turn on hosting, add a custom domain or change `wrangler.jsonc` unless the maintainer asks.
- Write for beginners: plain English, short sentences, terms defined in [00_Start_Here/Glossary.md](00_Start_Here/Glossary.md).
- Keep the folder pattern: `00_Start_Here`, `01_Setup_Guides`, `02_RA_Workflows`, `03_Templates`, each with a `README.md` index.
- Workflow pages give the goal, prompts in `text` blocks, a **Check** list, and **Watch out** notes. A "Hand over / keep" table is optional.
- The running example is Mia's made-up minimum wage project. Keep data, names and numbers fictional.

## Accuracy

- Describe what kinds of tools do, and link to official help pages for product details. Don't state subscription prices or message counts; they go stale fast. Keep model names and developer prices in one dated table, taken from the companies' official pages.
- Before changing any product fact, check the vendor's current documentation and update the "last checked" date. On the website, that means `LAST_CHECKED` in `website/build.py` and the table in `website/pages/sources.md`.
- Never add a reference, statistic or quote you have not verified at its source.

## Edits and branch safety

- Work on a feature branch and open a pull request. Don't push to `main`, merge, force push, or change repository settings.
- Don't reorganize folders or delete teaching material unasked.
- After edits, check that every relative link in changed files resolves.
- Report files changed, checks performed, and anything unresolved.

## Course publishing

Use `econ101.catalog.json` for course paths, levels and page order. The shared renderer resolves sidebar placement. Keep the existing group structure unless the owner explicitly authorizes a change. The owner has approved regrouping pages for the beginner redesign, with the site template unchanged.

Run `python econ101.py` for the standalone template checks after a native build. Keep the archive in `design-system/` intact. Extract a temporary copy to read the library and `SPEC.md`. See [the standalone build](ECON101.md).
