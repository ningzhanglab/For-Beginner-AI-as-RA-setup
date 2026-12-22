# Instructions for AI Agents Working on This Teaching Repository

This repository teaches beginners how to set up and use an AI assistant as a research assistant (RA), with economics examples.

## Scope and style

- The guide itself is plain Markdown. The maintainer asked for a website that shows this guide: `website/build.py` turns the guide's pages, plus the walkthroughs in `website/pages/`, into HTML in `site/` (see [website/README.md](website/README.md)). Add no other build step or scripts unless the maintainer asks.
- After changing any guide page or anything in `website/`, run `python3 website/build.py` and commit the rebuilt `site/` in the same pull request. Don't edit `site/` by hand. A new guide page also needs a line in `GUIDE` in `website/build.py`.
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

## Published design: template only (required)

These rules come from the owner and apply to every page this repository publishes.

1. **Use only the Econ101 template.** Do not publish a page design or layout that the template does not have. That covers layout, colors, type, spacing, navigation, sidebar, buttons, icons and footers. Add no page-level CSS, theme or style overrides.
2. **Small components may be used freely.** Choose and combine any component from the template's library, such as Think first, Common mistake, Definition, Warning, Data table, Quiz, Two versions or Three places. Change only what is inside a component, and keep to the limits in the template's `SPEC.md`.
3. **Use the template's logo.** The header logo and the browser tab icon come from the template. Do not add another logo or redraw it.
4. **Fit the content to the template.** If something does not fit, rewrite or split the content. If it still does not fit, stop and ask the owner.
5. **Keep teaching activities**, and present them with the template's components.
6. **Page order and sidebar groups come from `paths` in `econ101.catalog.json`.** Update it when you add or move a page.

`python econ101.py` checks every page against the template and stops when it finds an element, class or style that the template does not have. Do not weaken that check or edit the archive in `design-system/`. The template, its library and `SPEC.md` are in that archive; design changes are made only in [econ101.net](https://github.com/ningzhanglab/econ101.net). See [the standalone build](ECON101.md).
