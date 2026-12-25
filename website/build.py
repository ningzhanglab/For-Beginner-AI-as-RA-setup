#!/usr/bin/env python3
"""Build the AI as Your RA website.

The site shows this repository's own guide: README.md and the pages in
00_Start_Here, 01_Setup_Guides, 02_RA_Workflows and 03_Templates, in the
order of GUIDE below. Links between guide pages become links between web
pages. The longer step-by-step walkthroughs in website/pages/ are built into
site/walkthroughs/. The output in site/ is committed, so hosting needs no
build step.

    python3 -m pip install markdown   # once
    python3 website/build.py

Order and menu titles come from GUIDE and PAGES below. Custom blocks
(walkthrough pages only):

    ::: step Title          a numbered step card
    ::: see                 "What you should see" (inside a step)
    ::: if                  "If it looks different" (inside a step)
    ::: tip / warn / mia / other / note / key   callout boxes
    :::                     closes the block

Fenced code blocks marked ```prompt get a "Prompt" label and a Copy button.

A walkthrough can reuse guide text, so each explanation has one source:

    {{page:path/in/repo.md}}    the whole guide page, without its title
    {{block:path/in/repo.md}}   the first fenced block of that page

econ101.catalog.json lists lessons, topics, reference and error entries. The
build checks every address in it and makes the site's search index from it.
"""
import html
import json
import os
import re
import shutil
from pathlib import Path

import markdown
from markdown.extensions.toc import slugify as heading_id

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
OUT = REPO / "site"
SITE_NAME = "AI as Your Research Assistant"
LAST_CHECKED = "24 December 2026"
CATALOG = REPO / "econ101.catalog.json"
# Checklist text and position before checkbox keys existed, so saved ticks move
# to the same item and never to a different one.
LEGACY_CHECKS = json.loads((ROOT / "legacy_checks.json").read_text(encoding="utf-8"))
GUIDE_DIRS = ("00_Start_Here", "01_Setup_Guides", "02_RA_Workflows", "03_Templates")
STARTERS = (".txt", ".csv")

# The guide: (section, [(Markdown file in the repo, menu title)])
GUIDE = [
    ("", [("README.md", "Home")]),
    ("Getting Started", [
        ("00_Start_Here/README.md", "Learning path"),
        ("00_Start_Here/What_An_AI_RA_Can_Do.md", "What is AI?"),
        ("00_Start_Here/First_Conversation.md", "How do I start?"),
        ("01_Setup_Guides/Privacy_And_Data.md", "What may I share?"),
        ("00_Start_Here/Check_One_Answer.md", "Ask and check"),
        ("01_Setup_Guides/Choose_Your_Tools.md", "Which model?"),
        ("01_Setup_Guides/Usage_Limits.md", "The five-hour limit"),
        ("01_Setup_Guides/Set_Up_A_Chat_Project.md", "Projects"),
        ("01_Setup_Guides/Drive_And_Dropbox.md", "Drive and Dropbox"),
        ("01_Setup_Guides/Web_Desktop_Or_Phone.md", "Web, desktop or phone?"),
    ]),
    ("Go Deeper", [
        ("01_Setup_Guides/AI_With_GitHub.md", "AI with GitHub"),
        ("01_Setup_Guides/Set_Up_A_Coding_Agent.md", "Let AI change files"),
        ("01_Setup_Guides/Stop_Repeating_Yourself.md", "Stop repeating myself"),
        ("02_RA_Workflows/01_Literature_Review.md", "Read and find papers"),
        ("02_RA_Workflows/05_Writing_And_LaTeX.md", "Edit my text"),
        ("02_RA_Workflows/02_Data_Cleaning.md", "Data and code"),
        ("02_RA_Workflows/10_Reporting_AI_Use.md", "Say that I used AI"),
        ("02_RA_Workflows/08_Screening_And_Batch_Checks.md", "Screen many items"),
    ]),
    ("Resources", [
        ("00_Start_Here/Troubleshooting.md", "What went wrong?"),
        ("03_Templates/Reference.md", "ChatGPT and Claude"),
        ("03_Templates/Cheat_Sheet.md", "Cheat sheet"),
        ("00_Start_Here/Glossary.md", "Words explained"),
        ("03_Templates/Examples.md", "Examples"),
        ("03_Templates/README.md", "Templates"),
        ("03_Templates/Prompt_Library.md", "Prompt library"),
        ("03_Templates/Task_Brief.md", "Task brief"),
        ("03_Templates/RA_Project_Instructions.md", "Project instructions"),
        ("03_Templates/AGENTS_Template.md", "AGENTS.md template"),
        ("03_Templates/Verification_Checklist.md", "Checklist"),
        ("03_Templates/AI_Use_Log.md", "AI use log"),
    ]),
]
# Two guide pages keep the web addresses that other Econ101 pages link to.
KEPT_ADDRESS = {
    "00_Start_Here/Troubleshooting.md": "walkthroughs/troubleshooting.html",
    "02_RA_Workflows/10_Reporting_AI_Use.md": "walkthroughs/disclosure.html",
}
# Old addresses: {old page: page that readers are sent to}
FORWARDS = json.loads((ROOT / "forwards.json").read_text(encoding="utf-8"))
WALK_SECTION = "More research uses"
WALK_DIR = "walkthroughs"

# Walkthroughs: (section, [(slug, menu title)]), built into site/walkthroughs/
PAGES = [
    ("More research uses", [
        ("checking", "Check in detail"),
        ("research-ideas", "Ideas and design"),
        ("qualitative", "Interviews and surveys"),
        ("replication", "Replicate a table"),
        ("teaching", "Teaching"),
    ]),
    ("Resources", [
        ("worked-example", "Mia's week"),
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
                f'hidden>Copy</button></div>'
                f'<pre><code>')
    body = re.sub(r'<pre><code(?: class="language-([\w-]+)")?>', code, body)
    body = body.replace("</code></pre>", "</code></pre></div>")
    # Component markers: a comment on GitHub, a hook for assets/widgets.js here
    body = re.sub(r"<!-- widget: ([a-z]+)(?: (\d+))? -->",
                  lambda m: f'<span class="w-mark" data-widget="{m.group(1)}{"-" + m.group(2) if m.group(2) else ""}" hidden></span>', body)
    # Task lists
    body = re.sub(r"<li>\[ \]\s*", '<li class="task"><label><input type="checkbox"> ', body)
    body = re.sub(r'(<li class="task"><label>.*?)</li>', r"\1</label></li>", body, flags=re.S)
    # Wide tables scroll on phones
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # External links open normally but are marked
    body = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" rel="noopener">', body)
    return body


def plain(fragment):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def key_checkboxes(body, current):
    """Give each checkbox a key from its words; note its old position."""
    old = [" ".join(x.split()) for x in LEGACY_CHECKS.get(current, [])]
    seen = {}

    def sub(m):
        words = " ".join(html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).split())
        key = slugify(words)[:80]
        seen[key] = seen.get(key, 0) + 1
        if seen[key] > 1:
            key += f"-{seen[key]}"
        was = f' data-old="{old.index(words)}"' if words in old else ""
        return (f'<li class="task"><label><input type="checkbox" data-key="{key}"{was}> '
                f'{m.group(1)}</label></li>')
    return re.sub(r'<li class="task"><label><input type="checkbox"> (.*?)</label></li>', sub, body, flags=re.S)


def guide_body(src, current, known):
    """One guide page as HTML, without its title, linked for page `current`."""
    text = (REPO / src).read_text(encoding="utf-8")
    text = re.sub(r"\A\s*#\s+.+\n", "", text)
    return fix_guide_links(postprocess(render(text)), src, current, known)


def first_block(src):
    text = (REPO / src).read_text(encoding="utf-8")
    m = re.search(r"^```[^\n]*\n.*?^```[ \t]*$", text, re.S | re.M)
    if not m:
        raise ValueError(f"No fenced block in {src}")
    return m.group(0)


def read_page(slug):
    raw = (ROOT / "pages" / f"{slug}.md").read_text(encoding="utf-8")
    head, _, body = raw.partition("\n---\n")
    meta = {}
    for line in head.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    body = re.sub(r"\{\{block:([^}]+)\}\}", lambda m: first_block(m.group(1)), body)
    return meta, body


def out_path(src):
    """Repo Markdown path -> site path: README.md files become index.html."""
    if src in KEPT_ADDRESS:
        return KEPT_ADDRESS[src]
    path = Path(src)
    if path.name == "README.md":
        return (path.parent / "index.html").as_posix().lstrip("./") or "index.html"
    return path.with_suffix(".html").as_posix()


def walk_path(slug):
    return f"{WALK_DIR}/{'index' if slug == 'index' else slug}.html"


def rel(target, current):
    """Relative link from site page `current` to site page `target`."""
    return os.path.relpath(target, os.path.dirname(current) or ".").replace(os.sep, "/")


def root_of(current):
    depth = current.count("/")
    return "../" * depth


def guide_pages():
    return [(sec, src, short) for sec, items in GUIDE for src, short in items]


def walk_pages():
    return [(sec, slug, short) for sec, items in PAGES for slug, short in items]


def sidebar(current):
    """One menu for the whole site; the walkthrough list opens on its pages."""
    def link(target, short):
        cur = ' aria-current="page"' if target == current else ""
        return f'<li><a href="{rel(target, current)}"{cur}>{short}</a></li>'
    parts = ['<nav class="sidebar-nav" aria-label="All pages">']
    for sec, items in GUIDE:
        if sec:
            parts.append(f'<p class="nav-section">{sec}</p>')
        parts.append("<ul>" + "".join(link(out_path(src), short) for src, short in items) + "</ul>")
    parts.append(f'<p class="nav-section">{WALK_SECTION}</p>')
    if current.startswith(WALK_DIR + "/"):
        for sec, items in PAGES:
            if sec:
                parts.append(f'<p class="nav-subsection">{sec}</p>')
            parts.append("<ul>" + "".join(link(walk_path(slug), short) for slug, short in items) + "</ul>")
    else:
        parts.append("<ul>" + link(walk_path("index"), "Open the walkthroughs") + "</ul>")
    parts.append("</nav>")
    return "\n".join(parts)


def toc(body):
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    if len(heads) < 3:
        return ""
    items = "".join(f'<li><a href="#{i}">{re.sub(r"<[^>]+>", "", t)}</a></li>' for i, t in heads)
    return f'<nav class="toc" aria-label="On this page"><p>On this page</p><ol>{items}</ol></nav>'


TEMPLATE = (ROOT / "template.html").read_text(encoding="utf-8")
LINK_RE = re.compile(r'<a href="([^"]+)"([^>]*)>(.*?)</a>', re.S)


def fix_guide_links(body, src, current, known):
    """Point links to other guide pages at their web pages.

    Links to repo files that aren't web pages (AGENTS.md, LICENSE, folders
    like site/) keep their text and lose the link."""
    def sub(m):
        href, attrs, text = m.groups()
        if re.match(r"(https?:|mailto:|#)", href):
            return m.group(0)
        path, _, frag = href.partition("#")
        target = os.path.normpath(os.path.join(os.path.dirname(src), path)).replace(os.sep, "/")
        if path.endswith("/") or (REPO / target).is_dir():
            target = f"{target}/README.md"
        if target.startswith("site/") and target.endswith(".html"):
            return f'<a href="{rel(target[5:], current)}{"#" + frag if frag else ""}"{attrs}>{text}</a>'
        if target.startswith("website/pages/") and target.endswith(".md"):
            slug = Path(target).stem
            if any(slug == name for _, name, _ in walk_pages()):
                new = rel(walk_path(slug), current) + (f"#{frag}" if frag else "")
                return f'<a href="{new}"{attrs}>{text}</a>'
        if (target.startswith(GUIDE_DIRS) and target.endswith(STARTERS)
                and (REPO / target).is_file()):
            return f'<a href="{rel(target, current)}" download{attrs}>{text}</a>'
        if target.startswith("website/pages/") and target.endswith(".html"):
            slug = Path(target).stem
            new = rel(walk_path(slug), current) + (f"#{frag}" if frag else "")
            return f'<a href="{new}"{attrs}>{text}</a>'
        if target in known:
            new = rel(out_path(target), current) + (f"#{frag}" if frag else "")
            return f'<a href="{new}"{attrs}>{text}</a>'
        return text
    return LINK_RE.sub(sub, body)


def first_paragraph(body):
    # Not a quoted passage or the sharing reminder: the reading shell lifts this text
    body = re.sub(r"<blockquote>.*?</blockquote>|<p><strong>Before you share</strong>.*?</p>", "", body, flags=re.S)
    m = re.search(r"<p>(.*?)</p>", body, re.S)
    text = re.sub(r"<[^>]+>", "", m.group(1)) if m else ""
    text = html.unescape(" ".join(text.split()))
    return text if len(text) <= 160 else text[:157].rsplit(" ", 1)[0] + "..."


# Words a reader who doesn't code may not know. The first time one appears on a
# page it links to the glossary and shows its meaning on hover:
# (pattern, heading in 00_Start_Here/Glossary.md)
TERMS = [
    (r"context window", "Context"),
    (r"agents?", "Agent"),
    (r"AGENTS\.md", "AGENTS.md"),
    (r"prompts?", "Prompt"),
    (r"tokens?", "Token"),
    (r"skills?", "Skill"),
]
GLOSSARY_SRC = "00_Start_Here/Glossary.md"
SKIP_TAGS = {"a", "code", "pre", "h1", "h2", "h3", "h4", "h5", "h6", "button", "summary", "label", "fieldset"}


def glossary():
    """{word: (heading id, short meaning)} from the glossary page: a ### heading
    followed by a paragraph that starts with the meaning in bold."""
    text = (REPO / GLOSSARY_SRC).read_text(encoding="utf-8")
    return {m[1]: (heading_id(m[1], "-"), m[2])
            for m in re.finditer(r"^### (.+)\n\n\*\*(.+?)\*\*", text, re.M)}


GLOSSARY = glossary()


def link_terms(body, current):
    """Link the first use of each glossary word on the page."""
    target = rel(out_path(GLOSSARY_SRC), current)
    pending = [(re.compile(rf"\b(?:{pat})\b", re.I), word) for pat, word in TERMS if word in GLOSSARY]
    parts = re.split(r"(<[^>]+>)", body)
    depth, in_bar, kit = 0, False, 0   # kit: inside an Econ101 component
    for i, part in enumerate(parts):
        if part.startswith("<"):
            if part.startswith("<div data-econ-kit") or (kit and part.startswith("<div")):
                kit += 1
            elif kit and part == "</div>":
                kit -= 1
            if part.startswith('<div class="code-bar"'):
                in_bar = True          # the label over a code block
            elif part == "</span>" and in_bar:
                in_bar = False
            m = re.match(r"<(/?)([a-z0-9]+)", part)
            if m and m.group(2) in SKIP_TAGS and not part.endswith("/>"):
                depth += -1 if m.group(1) else 1
            continue
        if depth or in_bar or kit or not part.strip():
            continue
        hits = []
        for pat, word in pending:
            m = pat.search(part)
            if m:
                hits.append((m.start(), m.end(), pat, word))
        hits.sort()
        out, pos, last_end = [], 0, -1
        for start, end, pat, word in hits:
            if start < last_end:
                continue           # overlaps a word already linked here
            rid, meaning = GLOSSARY[word]
            out.append(part[pos:start])
            out.append(f'<a class="term" href="{target}#{rid}" data-tip="{html.escape(meaning, quote=True)}">'
                       f'{part[start:end]}</a>')
            pos = last_end = end
            pending.remove((pat, word))
        out.append(part[pos:])
        parts[i] = "".join(out)
    return "".join(parts)


def plain_title(title):
    """'01 Literature Review' -> 'Literature Review' for the web page."""
    return re.sub(r"^\d+\s+", "", title)


def course_section(current):
    part = current.split("/")[0]
    if part == "00_Start_Here":
        return "Getting Started", "00_Start_Here/index.html"
    if part == "03_Templates" or current in {
        walk_path(name) for name in ("sources", "templates", "glossary", "prompts", "troubleshooting")
    }:
        return "Resources", "03_Templates/index.html"
    return "Go Deeper", "02_RA_Workflows/index.html"


def fill(current, title, doc_title, description, kicker, lede, page_class, body, prev_link, next_link):
    root = root_of(current)
    section, parent = course_section(current)
    crumb = (f'<a href="{rel("index.html", current)}">Course home</a> / '
             f'<a href="{rel(parent, current)}">{section}</a>')
    if current in ("index.html", "404.html"):
        crumb = ""
    if current == "index.html":
        # The short sample stays readable as a blockquote on GitHub.
        intro, sample = body.split("<blockquote>", 1)
        example, rest = sample.split("</blockquote>", 1)
        intro = intro.replace('<a href="00_Start_Here/What_An_AI_RA_Can_Do.html"',
                              '<a class="primary" href="00_Start_Here/What_An_AI_RA_Can_Do.html"', 1)
        hero = (f'<section class="hero"><div><p class="eyebrow">Ning Zhang Lab</p>'
                f'<h1>{title}</h1>{intro}</div><blockquote>{example}</blockquote></section>')
        paths, resources = rest.split('<h2 id="resources">', 1)
        paths = paths.replace('<h2 id="go-deeper">', '</div><div><h2 id="go-deeper">')
        body = hero + '<div class="routes"><div>' + paths + '</div></div><h2 id="resources">' + resources
        prev_link = ""
        next_link = '<a class="next" href="00_Start_Here/What_An_AI_RA_Can_Do.html"><span>Start</span>What is AI?</a>'
    template = TEMPLATE
    if current == "index.html":
        template = re.sub(r'<header class="page-head">.*?</header>', '', template, flags=re.S)
    if kicker == section:
        kicker = ""
    return (template
            .replace("{{crumb}}", crumb)
            .replace("{{root}}", root)
            .replace("{{title}}", title)
            .replace("{{doc_title}}", html.escape(doc_title))
            .replace("{{description}}", html.escape(description))
            .replace("{{kicker}}", kicker)
            .replace("{{lede}}", lede)
            .replace("{{lede_class}}", "lede" if lede else "lede empty")
            .replace("{{page_class}}", page_class)
            .replace("{{sidebar}}", sidebar(current))
            .replace("{{toc}}", "" if current == "index.html" or current.startswith("00_Start_Here/") or current.endswith("/checking.html") or current.endswith("/index.html") else toc(body))
            .replace("{{prev}}", prev_link)
            .replace("{{next}}", next_link)
            .replace("{{last_checked}}", LAST_CHECKED)
            .replace("{{body}}", body))


def pager(pages, n, current, to_path):
    prev_link = next_link = ""
    if n > 0:
        p = pages[n - 1]
        prev_link = f'<a class="prev" href="{rel(to_path(p[1]), current)}"><span>Previous</span>{p[2]}</a>'
    if n < len(pages) - 1:
        q = pages[n + 1]
        next_link = f'<a class="next" href="{rel(to_path(q[1]), current)}"><span>Next</span>{q[2]}</a>'
    return prev_link, next_link


def write(current, page):
    dest = OUT / current
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(page, encoding="utf-8")


def page_ids(path, cache={}):
    if path not in cache:
        cache[path] = re.findall(r'\bid="([^"]+)"', (OUT / path).read_text(encoding="utf-8"))
    return cache[path]


def check_catalog():
    """Stop the build if the catalog points at something that is not there."""
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    ids = [x["id"] for x in data["items"]]
    routes = [x["path"] for x in data["items"]] + [r for x in data["items"] for r in x["legacy"]]
    for label, values in (("id", ids), ("address", routes)):
        twice = sorted({v for v in values if values.count(v) > 1})
        if twice:
            raise ValueError(f"Catalog {label} used twice: {twice}")
    by_id = {x["id"]: x for x in data["items"]}
    for x in data["items"]:
        path, _, frag = x["path"].partition("#")
        if not (OUT / path).is_file():
            raise ValueError(f"Catalog {x['id']}: no page {path}")
        if frag and page_ids(path).count(frag) != 1:
            raise ValueError(f"Catalog {x['id']}: anchor #{frag} missing or repeated in {path}")
        for ref in x["requires"] + x["related"]:
            if ref not in by_id or ref == x["id"]:
                raise ValueError(f"Catalog {x['id']}: bad reference {ref}")
    for name, path_ids in data["paths"].items():
        if not path_ids or any(i not in by_id for i in path_ids):
            raise ValueError(f"Catalog path {name} is empty or names an unknown entry")

    def visit(item, stack):
        if item in stack:
            raise ValueError(f"Catalog prerequisites loop at {item}")
        for other in by_id[item]["requires"]:
            visit(other, stack | {item})
    for item in ids:
        visit(item, frozenset())
    return data


def write_search_index(catalog):
    """Entries first, then each page section for full-text matches."""
    pages = []
    for f in sorted(OUT.rglob("*.html")):
        path = f.relative_to(OUT).as_posix()
        text = f.read_text(encoding="utf-8")
        if path == "404.html" or path in FORWARDS:
            continue
        title = plain(re.search(r"<h1>(.*?)</h1>", text, re.S).group(1))
        body = text.split('<div class="content">', 1)[1].split('<nav class="pager"', 1)[0]
        body = re.sub(r'<(script|details class="finder-all")\b.*?</(script|details)>', " ", body, flags=re.S)
        anchor, heading = "", ""
        for part in re.split(r'(<h[23] id="[^"]+">.*?</h[23]>)', body, flags=re.S):
            m = re.match(r'<h[23] id="([^"]+)">(.*?)</h[23]>', part, re.S)
            if m:
                anchor, heading = m.group(1), plain(m.group(2))
            words = plain(part)
            if words:
                pages.append({"p": path + (f"#{anchor}" if anchor else ""),
                              "t": title, "h": heading, "x": words})
    entries = [{k: x[k] for k in ("title", "path", "summary", "aliases", "literals", "topics")}
               for x in catalog["items"]]
    data = json.dumps({"entries": entries, "sections": pages}, ensure_ascii=False, separators=(",", ":"))
    (OUT / "assets" / "search-index.js").write_text(f"window.AIRRA_SEARCH={data};\n", encoding="utf-8")


def write_forward(old, new):
    """An old address: a plain page that sends the reader on."""
    if (OUT / old).exists():
        raise ValueError(f"Old address is still a page: {old}")
    if new in FORWARDS or not (OUT / new).is_file():
        raise ValueError(f"{old} points at {new}, which is not a page")
    href = rel(new, old)
    title = re.search(r"<h1>(.*?)</h1>", (OUT / new).read_text(encoding="utf-8"), re.S)[1]
    title = re.sub(r"<[^>]+>", "", title).strip()
    write(old, f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>This page has moved</title>
<meta http-equiv="refresh" content="0; url={href}">
</head>
<body>
<main><h1>This page has moved</h1><p>Go to <a href="{href}">{title}</a>.</p></main>
</body>
</html>
""")


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for f in (ROOT / "assets").iterdir():
        shutil.copy(f, OUT / "assets" / f.name)

    # 1. The guide itself, from the repo's own Markdown files
    gpages = guide_pages()
    known = {src for _, src, _ in gpages}
    for n, (sec, src, short) in enumerate(gpages):
        current = out_path(src)
        text = (REPO / src).read_text(encoding="utf-8")
        m = re.match(r"\s*#\s+(.+)\n", text)
        title = m.group(1).strip() if m else short
        if m:
            text = text[m.end():]
        body = fix_guide_links(postprocess(render(text)), src, current, known)
        title = plain_title(title)
        if src != GLOSSARY_SRC:
            body = link_terms(body, current)
        body = key_checkboxes(body, current)
        prev_link, next_link = pager(gpages, n, current, out_path)
        if n == len(gpages) - 1:
            next_link = (f'<a class="next" href="{rel(walk_path(PAGES[0][1][0][0]), current)}">'
                         f'<span>Next</span>{WALK_SECTION}</a>')
        write(current, fill(current, inline(title), title if src == "README.md" else f"{title} | {SITE_NAME}",
                            first_paragraph(body), sec or "Guide", "",
                            "home guide" if src == "README.md" else "doc guide", body, prev_link, next_link))

    # 2. The step-by-step walkthroughs, from website/pages/
    wpages = walk_pages()
    for n, (sec, slug, short) in enumerate(wpages):
        current = walk_path(slug)
        meta, src = read_page(slug)
        body = postprocess(render(src))

        def include(m):
            return guide_body(m.group(1), current, known)
        body = re.sub(r"<p>\{\{page:([^}]+)\}\}</p>", include, body)
        body = link_terms(body, current)
        body = key_checkboxes(body, current)
        prev_link, next_link = pager(wpages, n, current, walk_path)
        info = [WALK_SECTION] + ([sec] if sec else [])
        if meta.get("minutes"):
            info.append(f"About {meta['minutes']} minutes")
        
        write(current, fill(current, html.escape(meta["title"]), f'{meta["title"]} | {SITE_NAME}',
                            meta.get("description", ""), " · ".join(info), inline(meta.get("lede", "")),
                            "doc", body, prev_link, next_link))

    # 3. Not-found page, served at any depth, so it uses root-relative links
    page = fill("404.html", "Page not found", f"Page not found | {SITE_NAME}", "", "",
                "That page doesn't exist. Try the menu, or go back to the home page.", "doc", "", "",
                '<a class="next" href="/index.html"><span>Go to</span>Home</a>')
    page = re.sub(r'(href|src)="(?!https?:|/|#)([^"]+)"', r'\1="/\2"', page)
    write("404.html", page)
    # 4. Old addresses
    for old, new in FORWARDS.items():
        write_forward(old, new)
    # 5. Starting files, the catalog and the search index
    for folder in GUIDE_DIRS:
        for f in sorted((REPO / folder).rglob("*")):
            if f.suffix in STARTERS:
                dest = OUT / f.relative_to(REPO)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(f, dest)
    catalog = check_catalog()
    shutil.copy(CATALOG, OUT / CATALOG.name)
    write_search_index(catalog)

    print(f"Built {len(gpages)} guide pages and {len(wpages)} walkthrough pages into {OUT}")


if __name__ == "__main__":
    build()
