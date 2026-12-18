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
"""
import html
import os
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
OUT = REPO / "site"
SITE_NAME = "AI as Your Research Assistant"
LAST_CHECKED = "18 December 2026"

# The guide: (section, [(Markdown file in the repo, menu title)])
GUIDE = [
    ("", [("README.md", "Home")]),
    ("Getting Started", [
        ("00_Start_Here/README.md", "Six short steps"),
        ("00_Start_Here/First_Conversation.md", "Your first conversation"),
        ("00_Start_Here/What_An_AI_RA_Can_Do.md", "What an AI RA can and can't do"),
        ("00_Start_Here/Ground_Rules.md", "Ground rules"),
        ("00_Start_Here/Check_One_Answer.md", "Check one answer"),
        ("00_Start_Here/First_Task_In_15_Minutes.md", "Your first task in 15 minutes"),
        ("00_Start_Here/Troubleshooting.md", "Troubleshooting"),
        ("00_Start_Here/Glossary.md", "Glossary"),
    ]),
    ("Setup guides", [
        ("01_Setup_Guides/README.md", "Setup guides"),
        ("01_Setup_Guides/Choose_Your_Tools.md", "Choose your tools"),
        ("01_Setup_Guides/Set_Up_A_Chat_Project.md", "Set up a chat project"),
        ("01_Setup_Guides/Set_Up_A_Coding_Agent.md", "Set up a coding agent (optional)"),
        ("01_Setup_Guides/Privacy_And_Data.md", "Privacy and data"),
    ]),
    ("Go Deeper", [
        ("02_RA_Workflows/README.md", "Five chapters"),
        ("02_RA_Workflows/01_Literature_Review.md", "Literature review"),
        ("02_RA_Workflows/02_Data_Cleaning.md", "Data cleaning"),
        ("02_RA_Workflows/03_Replication.md", "Replication (uses code)"),
        ("02_RA_Workflows/04_Coding_Stata_R_Python.md", "Coding in Stata, R and Python"),
        ("02_RA_Workflows/05_Writing_And_LaTeX.md", "Writing and LaTeX"),
    ]),
    ("Resources", [
        ("03_Templates/README.md", "Help and templates"),
        ("03_Templates/RA_Project_Instructions.md", "RA project instructions"),
        ("03_Templates/AGENTS_Template.md", "AGENTS.md template (optional)"),
        ("03_Templates/Task_Brief.md", "Task brief"),
        ("03_Templates/Prompt_Library.md", "Prompt library"),
        ("03_Templates/Verification_Checklist.md", "Verification checklist"),
        ("03_Templates/AI_Use_Log.md", "AI use log"),
    ]),
]
WALK_SECTION = "Step-by-step walkthroughs"
WALK_DIR = "walkthroughs"

# Walkthroughs: (section, [(slug, menu title)]), built into site/walkthroughs/
PAGES = [
    ("", [("index", "Walkthroughs home")]),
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
                f'hidden>Copy</button></div>'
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
    if "{{mia_check}}" in body:
        lesson = (REPO / "00_Start_Here/Check_One_Answer.md").read_text(encoding="utf-8")
        example = lesson.split("\n\n", 1)[1].split("\n\nYou can stop", 1)[0]
        body = body.replace("{{mia_check}}", example)
    return meta, body


def out_path(src):
    """Repo Markdown path -> site path: README.md files become index.html."""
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
        if target in known:
            new = rel(out_path(target), current) + (f"#{frag}" if frag else "")
            return f'<a href="{new}"{attrs}>{text}</a>'
        return text
    return LINK_RE.sub(sub, body)


def first_paragraph(body):
    m = re.search(r"<p>(.*?)</p>", body, re.S)
    text = re.sub(r"<[^>]+>", "", m.group(1)) if m else ""
    text = html.unescape(" ".join(text.split()))
    return text if len(text) <= 160 else text[:157].rsplit(" ", 1)[0] + "..."


# Words a reader who doesn't code may not know. The first time one appears on a
# page it links to the glossary and shows its meaning on hover:
# (pattern, glossary word in bold in 00_Start_Here/Glossary.md)
TERMS = [
    (r"large language models?|LLMs?", "Large language model (LLM)"),
    (r"context window", "Context window"),
    (r"hallucinat(?:e|es|ion|ions|ed)", "Hallucination"),
    (r"coding agents?", "Coding agent"),
    (r"pull requests?", "Pull request (PR)"),
    (r"branch(?:es)?", "Branch"),
    (r"deep research", "Deep research"),
    (r"repositor(?:y|ies)|repos?", "Repository (repo)"),
    (r"(?-i:Git)", "Git"),
    (r"terminal", "Terminal"),
    (r"Markdown", "Markdown"),
    (r"scripts?", "Script"),
    (r"replication packages?", "Replication package"),
    (r"prompts?", "Prompt"),
    (r"task briefs?", "Task brief"),
    (r"commits?", "Commit"),
    (r"diffs?", "Diff"),
]
GLOSSARY_SRC = "00_Start_Here/Glossary.md"
SKIP_TAGS = {"a", "code", "pre", "h1", "h2", "h3", "h4", "h5", "h6", "button", "summary", "label"}


def glossary():
    """{bold word: (row id, meaning)} from the guide's glossary table."""
    out = {}
    for line in (REPO / GLOSSARY_SRC).read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*\*\*(.+?)\*\*.*?\|\s*(.+?)\s*\|\s*$", line)
        if m:
            meaning = re.sub(r"[`*]", "", m.group(2))
            out[m.group(1)] = (slugify(m.group(1)), meaning)
    return out


GLOSSARY = glossary()


def add_glossary_ids(body):
    def sub(m):
        word = m.group(1)
        return f'<tr id="{GLOSSARY[word][0]}"><td><strong>{word}</strong>' if word in GLOSSARY else m.group(0)
    return re.sub(r"<tr>\s*<td><strong>(.+?)</strong>", sub, body)


def link_terms(body, current):
    """Link the first use of each glossary word on the page."""
    target = rel(out_path(GLOSSARY_SRC), current)
    pending = [(re.compile(rf"\b(?:{pat})\b", re.I), word) for pat, word in TERMS if word in GLOSSARY]
    parts = re.split(r"(<[^>]+>)", body)
    depth, in_bar = 0, False
    for i, part in enumerate(parts):
        if part.startswith("<"):
            if part.startswith('<div class="code-bar"'):
                in_bar = True          # the label over a code block
            elif part == "</span>" and in_bar:
                in_bar = False
            m = re.match(r"<(/?)([a-z0-9]+)", part)
            if m and m.group(2) in SKIP_TAGS and not part.endswith("/>"):
                depth += -1 if m.group(1) else 1
            continue
        if depth or in_bar or not part.strip():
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
        intro = intro.replace('<a href="00_Start_Here/First_Conversation.html"',
                              '<a class="primary" href="00_Start_Here/First_Conversation.html"')
        hero = (f'<section class="hero"><div><p class="eyebrow">Ning Zhang Lab</p>'
                f'<h1>{title}</h1>{intro}</div><blockquote>{example}</blockquote></section>')
        paths, resources = rest.split('<h2 id="resources">', 1)
        paths = paths.replace('<h2 id="go-deeper">', '</div><div><h2 id="go-deeper">')
        body = hero + '<div class="routes"><div>' + paths + '</div></div><h2 id="resources">' + resources
        prev_link = ""
        next_link = '<a class="next" href="00_Start_Here/First_Conversation.html"><span>Start</span>See a first conversation</a>'
    if current == "00_Start_Here/Ground_Rules.html":
        prev_link = '<a class="prev" href="What_An_AI_RA_Can_Do.html#what-can-ai-actually-see"><span>Previous</span>What AI can see</a>'
    if current == "00_Start_Here/First_Task_In_15_Minutes.html":
        next_link = '<a class="next" href="First_Conversation.html#keep-your-brief"><span>Next</span>Keep your work</a>'
    if current == "00_Start_Here/First_Conversation.html":
        body = body.replace('<h2 id="read-the-request">', '<details class="explain"><summary>First time seeing the word “prompt”?</summary><p>A prompt is the request you give the assistant. Here, you ask for a chart idea.</p></details><h2 id="read-the-request">')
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
        if src == GLOSSARY_SRC:
            body = add_glossary_ids(body)
        else:
            body = link_terms(body, current)
        prev_link, next_link = pager(gpages, n, current, out_path)
        if n == len(gpages) - 1:
            next_link = (f'<a class="next" href="{rel(walk_path("index"), current)}">'
                         f'<span>Next</span>{WALK_SECTION}</a>')
        write(current, fill(current, inline(title), title if src == "README.md" else f"{title} | {SITE_NAME}",
                            first_paragraph(body), sec or "Guide", "",
                            "home guide" if src == "README.md" else "doc guide", body, prev_link, next_link))

    # 2. The step-by-step walkthroughs, from website/pages/
    wpages = walk_pages()
    for n, (sec, slug, short) in enumerate(wpages):
        current = walk_path(slug)
        meta, src = read_page(slug)
        body = link_terms(postprocess(render(src)), current)
        prev_link, next_link = pager(wpages, n, current, walk_path)
        info = [WALK_SECTION] + ([sec] if sec else [])
        if meta.get("minutes"):
            info.append(f"About {meta['minutes']} minutes")
        
        write(current, fill(current, html.escape(meta["title"]), f'{meta["title"]} | {SITE_NAME}',
                            meta.get("description", ""), " · ".join(info), inline(meta.get("lede", "")),
                            "home" if slug == "index" else "doc", body, prev_link, next_link))

    # 3. Not-found page, served at any depth, so it uses root-relative links
    page = fill("404.html", "Page not found", f"Page not found | {SITE_NAME}", "", "",
                "That page doesn't exist. Try the menu, or go back to the home page.", "doc", "", "",
                '<a class="next" href="/index.html"><span>Go to</span>Home</a>')
    page = re.sub(r'(href|src)="(?!https?:|/|#)([^"]+)"', r'\1="/\2"', page)
    write("404.html", page)
    print(f"Built {len(gpages)} guide pages and {len(wpages)} walkthrough pages into {OUT}")


if __name__ == "__main__":
    build()
