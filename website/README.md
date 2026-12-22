# Website sources

The website shows this guide. Every page in `README.md`, `00_Start_Here`, `01_Setup_Guides`, `02_RA_Workflows` and `03_Templates` becomes a web page at the same path, with `.html` in place of `.md` and `index.html` in place of `README.md`. Links between guide pages keep working. Links to repo files that aren't web pages, such as `AGENTS.md` and `LICENSE`, show as plain text.

The site also has a **Step-by-step walkthroughs** section at `walkthroughs/`: longer, click-by-click pages for social science PhD students who don't code.

| Folder | What it holds | Edit it? |
|---|---|---|
| The guide's folders | The guide pages the site shows | Yes, as usual |
| `website/` | The walkthrough pages (`pages/*.md`), the HTML template, CSS, JavaScript and the build script | Yes |
| `site/` | The finished HTML that hosting serves | No: rebuild it |

## Edit a guide page

Edit the Markdown file as usual, then rebuild (below). To add a guide page, also add a line to `GUIDE` in `website/build.py`, which sets the order and menu titles.

The first time a technical word appears on a page, such as *branch*, *script* or *repository*, the site underlines it, shows its meaning when you point at it, and links it to the glossary. The meanings come from `00_Start_Here/Glossary.md`, and the list of words is `TERMS` in `website/build.py`. To add a word, add it to both.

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

The main README supplies the home conversation blockquote and the Getting Started, Go Deeper and Resources headings. Keep these headings and the first blockquote when editing. The three indexes live in 00, 02 and 03. Setup guides remain in 01. Use ordinary Markdown links for GitHub reading. Guide links into website/pages are mapped to walkthrough pages in the downloaded site.

The checking walkthrough uses `{{mia_check}}` to insert the worked evidence from `00_Start_Here/Check_One_Answer.md` up to “You can stop”. Keep the source fictional. The first conversation owns the four-line handoff. Avoid reordering existing checkbox items because local state uses their positions. Recheck old URLs and heading IDs, the no-script menu, manual copying, keyboard focus, both themes and narrow screens after rebuilding.

## Catalog, search and reused text

- `econ101.catalog.json` (repo root) lists lessons, topics, reference and error entries, and the four learning paths. Add an entry when you add a lesson. The build stops if an address or anchor is missing, an id repeats or prerequisites loop. Keep published ids.
- The search box on the Reference page reads `assets/search-index.js`, which the build writes from the catalog and page text.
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
