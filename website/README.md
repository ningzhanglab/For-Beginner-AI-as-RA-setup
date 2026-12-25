# Website sources

The website shows this course. `website/build.py` turns the pages listed in `GUIDE` into web pages at the same path, with `.html` in place of `.md` and `index.html` in place of `README.md`. Links between pages keep working.

Two guide pages keep an older web address, because other Econ101 pages link to it. They are listed in `KEPT_ADDRESS`.

**Old addresses.** Pages that were merged in the beginner redesign still open. `website/forwards.json` lists each old address and the page it leads to. The build stops if a target is missing. The matching `.md` file in the guide folders is a one-line pointer for people who read on GitHub. If you retire a page, add a line there instead of deleting the address.

Seven longer research pages live in `website/pages/` and are built into `walkthroughs/`.

| Folder | What it holds | Edit it? |
|---|---|---|
| The guide's folders | The guide pages the site shows | Yes, as usual |
| `website/` | The walkthrough pages (`pages/*.md`), the HTML template, CSS, JavaScript and the build script | Yes |
| `site/` | The finished HTML that hosting serves | No: rebuild it |

## Edit a guide page

Edit the Markdown file as usual, then rebuild (below). To add a guide page, also add a line to `GUIDE` in `website/build.py`, which sets the order and menu titles.

The first time a word such as *prompt* or *token* appears on a page, the site links it to the page of words. The meanings are the headings of `00_Start_Here/Glossary.md` and the bold text below them. The list of words is `TERMS` in `website/build.py`.

## Edit a walkthrough page

1. Open the page in `website/pages/`. The file name is the page address: `checking.md` becomes `walkthroughs/checking.html`.
2. The lines above `---` are the page's title, description, lede (the sentence under the title) and reading time.
3. Below `---` is ordinary Markdown, plus a few boxes:

| Write | You get |
|---|---|
| `::: step Title` … `:::` | A numbered step card |
| `::: see What you'll see` … `:::` | A description of the screen |
| `::: if If something goes wrong` … `:::` | A fix-it box |
| `::: tip`, `::: warn`, `::: note`, `::: key` | Tip, warning, note and key-point boxes |
| `::: mia Mia's example` … `:::` | The running example (keep it made up) |
| `::: other Other fields` … `:::` | Examples from other social sciences |
| a ```` ```prompt ```` block | A prompt with a Copy button |
| `- [ ] item` | A checkbox that remembers its state in the reader's browser |

To add a walkthrough page, add its file and a line in the `PAGES` list in `website/build.py`. When you re-check product facts, update `LAST_CHECKED` in `build.py` and the table in `pages/sources.md`.

## Build

You need Python 3 once:

```bash
python3 -m pip install markdown
python3 website/build.py
```

This rewrites `site/`. Open `site/index.html` in a browser to look at it. Commit the rebuilt `site/` with your change, so hosting needs no build step.

## Hosting (not turned on)

`wrangler.jsonc` is ready for a Cloudflare Worker that serves `site/` as static files, the same way ning.im is hosted. Nothing is live until someone connects this repository in Cloudflare (Workers & Pages, then Create application, then connect to GitHub, with deploy command `npx wrangler deploy`) and, if wanted, adds a custom domain.

## Course maintenance · Research Tools 1.0.0

The main README supplies the home conversation blockquote and the Getting Started, Go Deeper and Resources headings. Keep these headings and the first blockquote when editing.

Other pages and checks depend on the anchors in `00_Start_Here/Troubleshooting.md`, `#peer-review` in `02_RA_Workflows/10_Reporting_AI_Use.md`, `#check-one-sentence` in `website/pages/checking.md` and the short checklist in `00_Start_Here/First_Conversation.md`. Keep them.

Markdown inside `<details>` is not converted. Write the text inside a fold as HTML.

## Catalog, search and reused text

- `econ101.catalog.json` (repo root) lists lessons, topics, reference and error entries, and the page order for each menu group. Add an entry when you add a lesson. The build stops if an address or anchor is missing, an id repeats or prerequisites loop. Keep published ids.
- `assets/search-index.js` holds the search data, which the build writes from the catalog and page text.
- In a walkthrough, `{{page:path.md}}` shows a whole guide page and `{{block:path.md}}` its first fenced block. Edit the guide file, not a copy.
- `.txt` and `.csv` files under the four guide folders are copied to the site as starting files.
- `legacy_checks.json` records checklist items as they were before checkbox keys. It moves a reader's saved ticks to the same item. Don't edit it.

## Lesson components

`assets/widgets.js` upgrades plain content. Every page must still read correctly on GitHub and without scripts.

| Component | Write |
|---|---|
| Card (think first, common mistake, side path) | `<details class="card">`, or `card side` to float it right on wide screens |
| Claim and evidence | `<span data-claim="a">` on the claim, `<span data-e="a">` on the source words |
| Review changes | `<!-- widget: review -->` before a table: line, Keep or Reject, reason |
| Quick check | `<!-- widget: quiz 2 -->` before a list (2 = right option), then `<details>` with the reason |
| Brief builder | `<!-- widget: builder -->` before a block |

## The reading shell

The block at the end of `assets/site.js` is generated by the main Econ101 site repository. Don't edit it by hand. After adding or renaming pages, build the site, run `python lesson/build.py ai <path to site/> <new file>` in that repository, replace the block with the new file, and build again.
