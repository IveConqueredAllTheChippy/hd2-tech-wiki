#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Check the lines at the top of every page, and build the info box, contents box,
source list, link box and status page from them.

  python tools/pages.py            check only; exit code 1 if something is wrong
  python tools/pages.py --write    also rewrite those parts and docs/start/status.md

No packages needed.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MARKS = ("page-info", "tiles", "contents", "page-foot")
KIND = {"format": "File format", "concept": "Concept", "build": "Game version", "tool": "Tool", "question": "Open question"}
PICTURE = {"formats": "icons/supply-pack.svg", "rendering": "pictures/helmet.jpg", "concepts": "icons/modules.svg",
           "history": "icons/list.svg", "start": "icons/eye.svg", "open-questions": "icons/target.svg"}
STATUS = {
    "confirmed": "Confirmed",
    "partly": "Partly confirmed",
    "unknown": "Not solved",
}
TYPES = ("format", "concept", "build", "tool", "question", "index", "policy")
FIELDS = ("title", "description", "type", "confidence", "builds", "verified", "sources")
STATUS_PAGE = "start/status.md"
DATE = re.compile(r"\d{4}-\d{2}-\d{2}\Z")


def unquote(text):
    text = text.strip()
    if len(text) >= 2 and text[0] == text[-1] == '"':
        return text[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    return text


def parse(text):
    """Read the simple front matter this site uses. Returns (fields, body)."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError("no block of --- lines at the top")
    out, key = {}, None
    for line in m.group(1).split("\n"):
        if re.match(r"\s+-\s", line):
            if key is None or not isinstance(out[key], list):
                raise ValueError(f"list item without a list: {line.strip()}")
            out[key].append(unquote(line.strip()[2:]))
        elif line.strip():
            key, sep, value = line.partition(":")
            if not sep or key != key.strip():
                raise ValueError(f"cannot read this line: {line}")
            if key in out:
                raise ValueError(f"'{key}' appears twice")
            out[key] = unquote(value) if value.strip() else []
    return out, text[m.end():]


def check(meta):
    problems = [f"'{f}' is missing" for f in FIELDS if not meta.get(f)]
    if meta.get("confidence") and meta["confidence"] not in STATUS:
        problems.append(f"confidence must be one of: {', '.join(STATUS)}")
    if meta.get("type") and meta["type"] not in TYPES:
        problems.append(f"type must be one of: {', '.join(TYPES)}")
    if meta.get("verified") and not DATE.match(str(meta["verified"])):
        problems.append("verified must be a date like 2026-12-29")
    if meta.get("picture") and not (DOCS / "assets" / meta["picture"]).is_file():
        problems.append("picture must name a file under docs/assets, like icons/exosuit.svg")
    if "sources" in meta and not isinstance(meta["sources"], list):
        problems.append("sources must be a list, one '- ' line each")
    if len(str(meta.get("description", ""))) > 160:
        problems.append("description is longer than 160 characters")
    return problems


def wrap(mark, lines):
    return "\n".join([f"<!-- {mark}:start -->", *lines, f"<!-- {mark}:end -->"])


def box(meta, rel):
    """The info box on the right of the page."""
    if meta["type"] in ("index", "policy"):
        return ""
    up = "../" * rel.count("/")
    picture = meta.get("picture") or PICTURE.get(rel.split("/")[0], "icons/eye.svg")
    kind = "photo" if picture.endswith(".jpg") else "icon"
    rows = [("Type", KIND[meta["type"]]),
            ("How sure", f'[{STATUS[meta["confidence"]]}]({up}start/confidence.md){{ .sure }}'),
            ("Builds", meta["builds"].replace(", ", "<br>")), ("Last checked", meta["verified"])]
    return wrap("page-info", [
        f'<div class="infobox {meta["confidence"]}" markdown>', "",
        f'**{meta["title"]}**{{ .infobox-title }}', "",
        f"![]({up}assets/{picture}){{ .infobox-{kind} }}", "",
        "| | |", "|---|---|", *[f"| {k} | {v} |" for k, v in rows], "", "</div>"])


def contents(body):
    """The contents box, for pages long enough to need one."""
    text = re.sub(r"^(```|~~~).*?^\1", "", body, flags=re.S | re.M)
    if len(re.findall(r"^## ", text, re.M)) < 3:
        return ""
    return wrap("contents", ['<details class="contents" open markdown>', "<summary>Contents</summary>", "", "[TOC]", "", "</details>"])


def read_nav(text):
    """The nav of mkdocs.yml as (depth, label, page or None)."""
    out = []
    for line in text.partition("\nnav:\n")[2].split("\n"):
        m = re.match(r"( *)- (?:(.+?): ?)?([\w./-]+\.md)?$", line)
        if m:
            out.append((len(m.group(1)), m.group(2), m.group(3)))
    return out


def navbox(rel, nav):
    """The box at the end of a page that links every page of the same part of the site."""
    top, part = None, []
    parts = []
    for depth, label, page in nav:
        if depth == 2:
            part = []
            parts.append((label, part))
        part.append((depth, label, page))
    for label, rows in parts:
        if any(p == rel for _, _, p in rows) and len(rows) > 2:
            top, part = label, rows
    if not top:
        return []
    up = "../" * rel.count("/")
    groups, group = [], None
    index = next((p for d, l, p in part if p and not l), None)
    for depth, label, page in part[1:]:
        if not page:
            group = (label, [])
            groups.append(group)
        elif label:
            if depth == 6 and (group is None or group[0]):
                group = ("", [])
                groups.append(group)
            group[1].append(f"**{label}**" if page == rel else f"[{label}]({up}{page})")
    head = f"[{top}]({up}{index})" if index and index != rel else top
    out = ['<div class="navbox" markdown>', "", f"**{head}**{{ .navbox-title }}", "", "| | |", "|---|---|"]
    return out + [f"| {g} | {' · '.join(links)} |" for g, links in groups] + ["", "</div>"]


def tiles(rel, nav, pages):
    """Picture links to the pages of a section, on the section's own front page."""
    if not rel.endswith("/index.md"):
        return ""
    folder, shown = rel[: -len("index.md")], []
    for _, label, page in nav:
        if page and label and page.startswith(folder):
            picture = pages[page][0].get("picture") if page in pages else None
            if not picture:
                return ""
            shown.append(f"[![](../assets/{picture}) {label}](../{page}){{ .tile }}")
    return wrap("tiles", ['<div class="tiles small" markdown>', "", *shown, "", "</div>"]) if len(shown) > 2 else ""


def foot(meta, rel, nav):
    lines = []
    if meta["type"] not in ("index", "policy"):
        lines += ["## Sources", "", *[f"{n}. {s}" for n, s in enumerate(meta["sources"], 1)], ""]
    lines += navbox(rel, nav)
    return wrap("page-foot", lines) if lines else ""


def dress(body, meta, rel, nav, pages):
    """The page text with its made parts put in the right places."""
    for mark in MARKS:
        body = re.sub(rf"\n*<!-- {mark}:start -->.*?<!-- {mark}:end -->\n*", "\n\n", body, flags=re.S)
    m = re.search(r"^# .+\n", body, re.M)
    if not m:
        raise ValueError("no '# Title' line")
    if m.group(0)[2:].strip() != meta["title"]:
        raise ValueError(f"title '{meta['title']}' and heading '{m.group(0)[2:].strip()}' differ")
    if re.search(r"^## Sources$", body, re.M):
        raise ValueError("'## Sources' is made from the lines at the top; remove it from the text")
    head, rest = body[: m.end()].lstrip("\n"), body[m.end():].strip("\n")
    if meta["type"] not in ("index", "policy"):
        made = contents(rest)
        if made:
            first, _, later = rest.partition("\n\n")
            rest = f"{first}\n\n{made}\n\n{later}"
    # A section page with picture links does not need the link box as well.
    grid = tiles(rel, nav, pages) if meta["type"] == "index" else ""
    if grid:
        first, _, later = rest.partition("\n\n")
        rest = f"{first}\n\n{grid}\n\n{later}"
    parts = [head.rstrip("\n"), box(meta, rel), rest, "" if grid else foot(meta, rel, nav)]
    return "\n\n".join(p for p in parts if p) + "\n"


def status_page(pages):
    newest = max((m["verified"] for m, _ in pages.values()), default="2026-12-29")
    out = [
        "---",
        'title: "Status of every page"',
        'description: "All pages with how sure we are, which builds were checked, and when."',
        "type: index",
        "confidence: confirmed",
        'builds: "all"',
        f"verified: {newest}",
        "sources:",
        '  - "Made from the lines at the top of every page"',
        "---",
        "# Status of every page",
        "",
        "This list is made by `tools/pages.py`. Do not edit it by hand.",
        "[How sure are we?](confidence.md) explains the words.",
    ]
    for status, label in STATUS.items():
        rows = [(m["title"], rel, m) for rel, (m, _) in pages.items()
                if m["confidence"] == status and m["type"] not in ("index", "policy")]
        if not rows:
            continue
        out += ["", f"## {label} ({len(rows)})", "", "| Page | Builds checked | Last checked |", "|---|---|---|"]
        for title, rel, m in sorted(rows, key=lambda r: r[0].lower()):
            out.append(f"| [{title}](../{rel}) | {m['builds']} | {m['verified']} |")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args(argv)
    errors, stale, pages = [], [], {}
    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(DOCS).as_posix()
        if rel == STATUS_PAGE:
            continue
        try:
            meta, body = parse(path.read_text(encoding="utf-8"))
            bad = check(meta)
            errors += [f"docs/{rel}: {p}" for p in bad]
            if not bad:
                pages[rel] = (meta, body)
        except (ValueError, UnicodeDecodeError) as e:
            errors.append(f"docs/{rel}: {e}")
    config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    nav = read_nav(config)
    wanted = {}
    for rel, (meta, body) in pages.items():
        raw = (DOCS / rel).read_text(encoding="utf-8")
        try:
            wanted[rel] = raw[: len(raw) - len(body)] + dress(body, meta, rel, nav, pages)
        except ValueError as e:
            errors.append(f"docs/{rel}: {e}")
    wanted[STATUS_PAGE] = status_page(pages)
    listed = {page for _, _, page in nav if page}
    if len(listed) != len(re.findall(r"\.md\s*$", config.partition("\nnav:")[2], re.M)):
        errors.append("mkdocs.yml: a line of the nav cannot be read, or a page is listed twice")
    errors += [f"docs/{r}: not in the nav of mkdocs.yml" for r in sorted(set(wanted) - listed)]
    errors += [f"mkdocs.yml: nav names {r}, which does not exist" for r in sorted(listed - set(wanted))]
    for rel, text in wanted.items():
        path = DOCS / rel
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            stale.append(rel)
            if args.write and not errors:
                path.write_text(text, encoding="utf-8", newline="\n")
    for e in errors:
        print("ERROR ", e)
    if stale and not errors:
        print(f"{'Rewrote' if args.write else 'Out of date (a maintainer runs --write at merge)'}: {len(stale)} page(s)")
    print(f"{len(pages)} pages read, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
