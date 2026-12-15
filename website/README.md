# Website sources

The website is a longer, step-by-step version of this guide for social science PhD students who don't code. It lives in two folders:

| Folder | What it holds | Edit it? |
|---|---|---|
| `website/` | Page sources (`pages/*.md`), the HTML template, CSS, JavaScript and the build script | Yes |
| `site/` | The finished HTML that hosting serves | No: rebuild it |

## Edit a page

1. Open the page in `website/pages/`. The file name is the page address: `checking.md` becomes `checking.html`.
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

To add a page, add its file and a line in the `PAGES` list in `website/build.py`. When you re-check product facts, update `LAST_CHECKED` in `build.py` and the table in `pages/sources.md`.

## Build

You need Python 3 once:

```bash
python3 -m pip install markdown
python3 website/build.py
```

This rewrites `site/`. Open `site/index.html` in a browser to look at it. Commit `website/` and `site/` together, so hosting needs no build step.

## Hosting (not turned on)

`wrangler.jsonc` is ready for a Cloudflare Worker that serves `site/` as static files, the same way ning.im is hosted. Nothing is live until someone connects this repository in Cloudflare (Workers & Pages, then Create application, then connect to GitHub, with deploy command `npx wrangler deploy`) and, if wanted, adds a custom domain.
