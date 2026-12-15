#!/usr/bin/env python3
"""Build the AI as Your RA website.

Reads Markdown pages from website/pages/ and writes plain HTML to site/.
The output in site/ is committed, so hosting needs no build step.

    python3 -m pip install markdown   # once
    python3 website/build.py

Page order, titles and the sidebar come from PAGES below. Custom blocks:

    ::: step Title          a numbered step card
    ::: see                 "What you should see" (inside a step)
    ::: if                  "If it looks different" (inside a step)
    ::: tip / warn / mia / other / note / key   callout boxes
    :::                     closes the block

Fenced code blocks marked ```prompt get a "Prompt" label and a Copy button.
"""
import html
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "site"
SITE_NAME = "AI as Your RA"
LAST_CHECKED = "15 December 2026"

# (section, [(slug, short title)])
PAGES = [
    ("", [("index", "Home")]),
    ("Start here", [
        ("start", "How to use this site"),
        ("what-ai-can-do", "What AI can and can't do"),
        ("ground-rules", "Three ground rules"),
        ("first-hour", "Your first hour"),
    ]),
    ("Set up", [
        ("choose-tools", "Choose your tools"),
        ("chat-project", "Set up a research project"),
        ("asking-well", "How to ask well"),
        ("privacy", "Privacy, IRB and data"),
        ("coding-agent", "Coding agents (optional)"),
    ]),
    ("Research tasks", [
        ("reading-papers", "Read and understand a paper"),
        ("literature-review", "Literature review"),
        ("research-ideas", "Ideas and identification"),
        ("data-and-code", "Data and code, for non-coders"),
        ("replication", "Replicate a published table"),
        ("qualitative", "Interviews, text and surveys"),
        ("writing", "Writing, LaTeX and slides"),
        ("teaching", "Teaching and TA work"),
    ]),
    ("Check and disclose", [
        ("checking", "Check AI output"),
        ("disclosure", "Disclosure and ethics"),
        ("mistakes", "What not to do"),
    ]),
    ("Toolkit", [
        ("worked-example", "A full week, worked example"),
        ("prompts", "Prompt library"),
        ("templates", "Templates"),
        ("troubleshooting", "Troubleshooting"),
        ("glossary", "Glossary"),
        ("sources", "Sources and dates"),
    ]),
]

CALLOUTS = {
    "tip": "Tip",
    "warn": "Careful",
    "mia": "Mia's project",
    "other": "In other fields",
    "note": "Note",
    "key": "The key idea",
    "see": "What you should see",
    "if": "If it looks different",
}
LANG_LABELS = {"prompt": "Prompt", "text": "Text", "r": "R", "stata": "Stata",
               "python": "Python", "latex": "LaTeX", "markdown": "Markdown",
               "bash": "Terminal"}

OPEN_RE = re.compile(r"^:::\s*([a-z]+)\s*(.*)$")
CLOSE_RE = re.compile(r"^:::\s*$")


def md_to_html(text):
    return markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "sane_lists", "attr_list", "toc"],
        extension_configs={"toc": {"permalink": False}},
    )


def render(text):
    """Markdown plus ::: blocks (nestable)."""
    lines = text.split("\n")
    out, blocks, i = [], {}, 0
    while i < len(lines):
        m = OPEN_RE.match(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        kind, title = m.group(1), m.group(2).strip()
        depth, j = 1, i + 1
        while j < len(lines):
            if OPEN_RE.match(lines[j]):
                depth += 1
            elif CLOSE_RE.match(lines[j]):
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if depth:
            raise ValueError(f"Unclosed ::: {kind} block: {title}")
        inner = render("\n".join(lines[i + 1:j]))
        key = f"BLOCKTOKEN{len(blocks)}X"
        blocks[key] = wrap_block(kind, title, inner)
        out += ["", key, ""]
        i = j + 1
    body = md_to_html("\n".join(out))
    for key, value in blocks.items():
        body = body.replace(f"<p>{key}</p>", value)
    return body


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def wrap_block(kind, title, inner):
    if kind == "step":
        sid = "step-" + slugify(re.sub(r"<[^>]+>", "", title))[:48]
        return (f'<section class="step" id="{sid}"><h3>{inline(title)}</h3>'
                f'<div class="step-body">{inner}</div></section>')
    if kind not in CALLOUTS:
        raise ValueError(f"Unknown block type: {kind}")
    label = inline(title) if title else CALLOUTS[kind]
    return (f'<aside class="callout {kind}"><p class="callout-label">{label}</p>'
            f'{inner}</aside>')


def inline(text):
    h = md_to_html(text).strip()
    return re.sub(r"^<p>(.*)</p>$", r"\1", h, flags=re.S)


def postprocess(body):
    # Code blocks: label + copy button
    def code(m):
        lang = m.group(1) or "text"
        label = LANG_LABELS.get(lang, lang.capitalize())
        return (f'<div class="code {html.escape(lang)}"><div class="code-bar">'
                f'<span>{label}</span><button type="button" class="copy" '
                f'aria-label="Copy {label.lower()}">Copy</button></div>'
                f'<pre><code>')
    body = re.sub(r'<pre><code(?: class="language-([\w-]+)")?>', code, body)
    body = body.replace("</code></pre>", "</code></pre></div>")
    # Task lists
    body = re.sub(r"<li>\[ \]\s*", '<li class="task"><label><input type="checkbox"> ', body)
    body = re.sub(r'(<li class="task"><label>.*?)</li>', r"\1</label></li>", body, flags=re.S)
    # Wide tables scroll on phones
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # External links open normally but are marked
    body = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" rel="noopener">', body)
    return body


def read_page(slug):
    raw = (ROOT / "pages" / f"{slug}.md").read_text(encoding="utf-8")
    head, _, body = raw.partition("\n---\n")
    meta = {}
    for line in head.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, body


def flat_pages():
    return [(sec, slug, short) for sec, items in PAGES for slug, short in items]


def sidebar(current):
    parts = ['<nav class="sidebar-nav" aria-label="All pages">']
    for sec, items in PAGES:
        if sec:
            parts.append(f'<p class="nav-section">{sec}</p>')
        parts.append("<ul>")
        for slug, short in items:
            cur = ' aria-current="page"' if slug == current else ""
            parts.append(f'<li><a href="{href(slug)}"{cur}>{short}</a></li>')
        parts.append("</ul>")
    parts.append("</nav>")
    return "\n".join(parts)


def href(slug):
    return "index.html" if slug == "index" else f"{slug}.html"


def toc(body):
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    if len(heads) < 3:
        return ""
    items = "".join(f'<li><a href="#{i}">{re.sub(r"<[^>]+>", "", t)}</a></li>' for i, t in heads)
    return f'<nav class="toc" aria-label="On this page"><p>On this page</p><ol>{items}</ol></nav>'


TEMPLATE = (ROOT / "template.html").read_text(encoding="utf-8")


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for f in (ROOT / "assets").iterdir():
        shutil.copy(f, OUT / "assets" / f.name)
    pages = flat_pages()
    for n, (sec, slug, short) in enumerate(pages):
        meta, src = read_page(slug)
        body = postprocess(render(src))
        prev_link = next_link = ""
        if n > 0:
            p = pages[n - 1]
            prev_link = f'<a class="prev" href="{href(p[1])}"><span>Previous</span>{p[2]}</a>'
        if n < len(pages) - 1:
            q = pages[n + 1]
            next_link = f'<a class="next" href="{href(q[1])}"><span>Next</span>{q[2]}</a>'
        minutes = meta.get("minutes")
        info = []
        if sec:
            info.append(sec)
        if minutes:
            info.append(f"About {minutes} minutes")
        info.append(f"Last checked {LAST_CHECKED}")
        page = (TEMPLATE
                .replace("{{title}}", html.escape(meta["title"]))
                .replace("{{doc_title}}", html.escape(meta["title"] if slug == "index" else f'{meta["title"]} | {SITE_NAME}'))
                .replace("{{description}}", html.escape(meta.get("description", "")))
                .replace("{{kicker}}", " · ".join(info))
                .replace("{{lede}}", inline(meta.get("lede", "")))
                .replace("{{page_class}}", "home" if slug == "index" else "doc")
                .replace("{{sidebar}}", sidebar(slug))
                .replace("{{toc}}", toc(body))
                .replace("{{prev}}", prev_link)
                .replace("{{next}}", next_link)
                .replace("{{last_checked}}", LAST_CHECKED)
                .replace("{{body}}", body))
        (OUT / ("index.html" if slug == "index" else f"{slug}.html")).write_text(page, encoding="utf-8")
    (OUT / "404.html").write_text(TEMPLATE
        .replace("{{title}}", "Page not found").replace("{{doc_title}}", f"Page not found | {SITE_NAME}")
        .replace("{{description}}", "").replace("{{kicker}}", "").replace("{{page_class}}", "doc")
        .replace("{{lede}}", "That page doesn't exist. Try the menu, or go back to the home page.")
        .replace("{{sidebar}}", sidebar("")).replace("{{toc}}", "").replace("{{prev}}", "")
        .replace("{{next}}", '<a class="next" href="index.html"><span>Go to</span>Home</a>')
        .replace("{{last_checked}}", LAST_CHECKED).replace("{{body}}", ""), encoding="utf-8")
    print(f"Built {len(pages)} pages into {OUT}")


if __name__ == "__main__":
    build()
