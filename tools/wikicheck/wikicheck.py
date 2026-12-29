#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Looks for things that must not be published on this site. Needs only Python 3.9 or newer.

  python -I tools/wikicheck/wikicheck.py                 check the files in this folder
  python -I tools/wikicheck/wikicheck.py --range A..B    check every version of every file in those commits
  python -I tools/wikicheck/wikicheck.py --tree REV      check all files of one commit
  python -I tools/wikicheck/wikicheck.py --repin         accept the current text of the pinned policy files

It never prints the text it found, only the file, the line and the rule. A clean result is not
proof: a person still reads every change.
"""
import argparse
import hashlib
import json
import math
import os
import re
import struct
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zlib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RULES = json.loads((HERE / "rules.json").read_text(encoding="utf-8"))
TERMS = [(t["rule"], re.compile(t["find"], re.I if t.get("any_case", True) else 0), t["say"]) for t in RULES["terms"]]
NAMES = set(RULES["restricted_names_sha256_12"])
PINNED = RULES["pinned_files"]
FONTS = set(RULES["fonts_sha256_24"])
PINS_FILE = "tools/wikicheck/pins.json"
MAX_BYTES = 500_000
TEXT = {".md", ".yml", ".yaml", ".txt", ".css", ".js", ".json", ".py", ".cmd", ".svg"}
BARE = {"LICENSE", "LICENSE-CODE", ".gitignore", ".gitattributes", "CODEOWNERS"}
PROTECTED = re.compile(r"(\.github/|tools/|LICENSE|requirements\.txt$|check\.cmd$|\.git|docs/assets/fonts/|docs/assets/[^/]+\.(js|css)$)")
SVG_TAGS = {"svg", "g", "title", "desc", "rect", "circle", "ellipse", "line", "polyline", "polygon", "path", "text",
            "tspan", "defs", "marker", "clipPath", "linearGradient", "radialGradient", "stop"}
PNG_CHUNKS = {b"IHDR", b"PLTE", b"IDAT", b"IEND", b"tRNS", b"gAMA", b"cHRM", b"sRGB", b"pHYs", b"sBIT", b"bKGD"}
SEP = r"[\s,|:;\"'`{}\[\]()]{1,8}"
HEX_RUN = re.compile(r"(?<![0-9a-z])(?:0x)?[0-9a-f]{32,}(?![0-9a-z])", re.I)
HEX_BYTES = re.compile(r"(?:(?<![0-9a-z])(?:0x)?[0-9a-f]{2}(?![0-9a-z])%s){15,}(?:0x)?[0-9a-f]{2}(?![0-9a-z])" % SEP, re.I)
HEX_ESC = re.compile(r"(?:\\x[0-9a-f]{2}){16,}|(?:%[0-9a-f]{2}){16,}", re.I)
HEX_DASH = re.compile(r"(?<![0-9a-z])(?:[0-9a-f]{2,8}[-_.]){7,}[0-9a-f]{2,8}(?![0-9a-z])", re.I)
HEX_WORDS = re.compile(r"(?:(?<![0-9a-z])(?:0x)?[0-9a-f]{8}(?![0-9a-z])%s){7,}" % SEP, re.I)
HEX_SMALL = re.compile(r"(?:(?<![0-9a-z])(?:0x)?[0-9a-f]{3,6}(?![0-9a-z])%s){9,}(?:0x)?[0-9a-f]{3,6}(?![0-9a-z])" % SEP, re.I)
HEX_LONGS = re.compile(r"(?:(?<![0-9a-z`])(?:0x)?[0-9a-f]{16}(?![0-9a-z`])%s){3,}(?:0x)?[0-9a-f]{16}" % SEP, re.I)
DEC_BYTES = re.compile(r"(?<![\d.])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\s*,\s*){23,}\d{1,3}(?![\d.])")
B64 = re.compile(r"[A-Za-z0-9+/_-]{40,}={0,2}")
FULL_HASH = re.compile(r"(?<![0-9a-z])(?:0x)?([0-9a-f]{16})(?![0-9a-z])", re.I)
USES = re.compile(r"^\s*-?\s*uses:\s*[\w./-]+@[0-9a-f]{40}(\s+#.*)?$", re.M)
PUBLIC_DOC = re.compile(r"https://docs\.google\.com/document/d/[\w-]{44}(?![\w-])")
URL = re.compile(r"https?://[^\s<>()\"']+")
ACTIVE = re.compile(r"<\s*(script|iframe|object|embed|form|meta|link|base|style)\b|\son\w+\s*=\s*[\"']|javascript:|data:text/html", re.I)
HIDDEN = {"\u200b", "\u200c", "\u200d", "\u2060", "\ufeff", "\u00ad"}
SESSION = re.compile(r"^Claude-Session: https://claude\.ai/code/session_\w{10,40}$", re.M)
WORD = re.compile(r"[a-z0-9]+")


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def entropy(s):
    n = len(s)
    return -sum(c / n * math.log2(c / n) for c in Counter(s).values())


def blank(rx, text):
    return rx.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)


def check_keys(path, text, add):
    t = blank(PUBLIC_DOC, text)
    if path.startswith(".github/workflows/"):
        t = blank(USES, t)
    for rx in (HEX_RUN, HEX_BYTES, HEX_ESC, HEX_DASH, HEX_SMALL, HEX_WORDS, HEX_LONGS, DEC_BYTES):
        for m in rx.finditer(t):
            if rx is HEX_BYTES and not re.search(r"[a-f]|0x", m.group(0), re.I):
                continue
            if rx in (HEX_DASH, HEX_SMALL) and not re.search(r"[a-f]", m.group(0), re.I):
                continue
            add(line_of(t, m.start()), "key-like", "A long run of raw bytes or hex. Keys and raw file data never go here.")
    # In a link, look at each part between slashes on its own.
    links = URL.sub(lambda m: m.group(0).replace("/", " "), t)
    for m in B64.finditer(links):
        s = m.group(0).rstrip("=")
        kinds = [sum(map(f, s)) for f in (str.isupper, str.islower, str.isdigit)]
        if min(kinds) >= 3 and entropy(s) > 4.3:
            add(line_of(t, m.start()), "key-like", "A long random-looking string. Keys and tokens never go here.")


def check_terms(text, add):
    for rule, rx, say in TERMS:
        for m in rx.finditer(text):
            add(line_of(text, m.start()), rule, say)
    for n, line in enumerate(text.lower().split("\n"), 1):
        w = WORD.findall(line)
        for i in range(len(w)):
            for size in (1, 2, 3):
                if i + size <= len(w) and hashlib.sha256("".join(w[i:i + size]).encode()).hexdigest()[:12] in NAMES:
                    add(n, "restricted-name", "Names a project whose owner has not agreed to be named here.")


def check_shape(path, text, add):
    rows = 0
    fence = None
    hashes = set()
    for n, line in enumerate(text.split("\n"), 1):
        rows = rows + 1 if line.lstrip().startswith("|") else 0
        if rows == 151:
            add(n, "bulk", "A table of more than 150 rows looks like a data dump. Describe it instead.")
        if line.lstrip().startswith(("```", "~~~")):
            fence = None if fence else n
        elif fence and n - fence == 151:
            add(n, "bulk", "A code block of more than 150 lines. Link to the code instead.")
        if len(line) > 3000:
            add(n, "bulk", "A line of more than 3,000 characters.")
        hashes.update(h.lower() for h in FULL_HASH.findall(line))
    if len(hashes) > 80:
        add(1, "bulk", "More than 80 different full hashes on one page. Name lists do not belong here.")


def check_svg(text, add):
    if re.search(r"<!(DOCTYPE|ENTITY)|<\?xml-stylesheet", text, re.I):
        return add(1, "svg", "A drawing may not hold a DOCTYPE, entities or outside style sheets.")
    try:
        root = ET.fromstring(text)
    except ET.ParseError:
        return add(1, "svg", "This drawing cannot be read.")
    for el in root.iter():
        if not isinstance(el.tag, str) or el.tag.rpartition("}")[2] not in SVG_TAGS:
            add(1, "svg", "A drawing may hold only plain shapes and text.")
        for k, v in el.attrib.items():
            k = k.rpartition("}")[2].lower()
            if k.startswith("on") or k in ("href", "src", "style") or re.search(r"url\(\s*[^#\s]", v, re.I):
                add(1, "svg", "A drawing may not hold links, events or outside pictures.")


def check_png(data, add):
    try:
        if data[:8] != b"\x89PNG\r\n\x1a\n":
            raise ValueError
        pos = 8
        while True:
            size, kind = struct.unpack(">I4s", data[pos:pos + 8])
            end = pos + 12 + size
            if end > len(data) or zlib.crc32(data[pos + 4:end - 4]) != struct.unpack(">I", data[end - 4:end])[0]:
                raise ValueError
            if kind not in PNG_CHUNKS:
                return add(1, "png", "The picture holds notes or extra data. Save it again without metadata.")
            pos = end
            if kind == b"IEND":
                break
        if pos != len(data):
            add(1, "png", "There is extra data after the end of the picture.")
    except (ValueError, struct.error):
        add(1, "png", "This is not a sound PNG file.")


def check_jpeg(data, add):
    """Only the parts that draw the picture: no camera notes, no comments, nothing after the end."""
    try:
        if data[:2] != b"\xff\xd8":
            raise ValueError
        pos = 2
        while True:
            if data[pos] != 0xFF:
                raise ValueError
            kind = data[pos + 1]
            if kind == 0xD9:
                break
            size = struct.unpack(">H", data[pos + 2:pos + 4])[0]
            body = data[pos + 4:pos + 2 + size]
            if size < 2 or len(body) != size - 2:
                raise ValueError
            if not (kind in (0xC0, 0xC2, 0xC4, 0xDA, 0xDB, 0xDD) or
                    (kind == 0xE0 and body[:5] == b"JFIF\0" and len(body) == 14)):
                return add(1, "jpeg", "The picture holds notes or extra data. Save it again without metadata.")
            pos += 2 + size
            if kind == 0xDA:
                while data[pos] != 0xFF or data[pos + 1] == 0 or 0xD0 <= data[pos + 1] <= 0xD7:
                    pos += 1
        if pos + 2 != len(data):
            add(1, "jpeg", "There is extra data after the end of the picture.")
    except (ValueError, IndexError, struct.error):
        add(1, "jpeg", "This is not a sound JPEG file.")


def check_config(text, add):
    m = re.search(r"^\s*(hooks|custom_dir|INHERIT)\s*:|!!python|!ENV", text, re.M)
    if m:
        add(line_of(text, m.start()), "config", "The site settings may not run code or read outside files.")
    for m in re.finditer(r"pymdownx\.snippets|\bmacros\b|\bexec\b", text):
        add(line_of(text, m.start()), "config", "This extension can read files or run code, so it is not allowed.")


def check_blob(path, data, mode="100644", pins=None):
    """All findings for one version of one file, as a list of (path, line, rule, advice)."""
    found = {}

    def add(line, rule, say):
        found.setdefault((line, rule), say)

    p = Path(path)
    ext = p.suffix.lower()
    if mode in ("120000", "160000"):
        add(1, "file-type", "Links to other files or repositories are not allowed.")
    elif len(data) > MAX_BYTES:
        add(1, "file-size", "Larger than 500 KB.")
    elif ext == ".png":
        if not path.startswith("docs/"):
            add(1, "file-type", "Pictures belong under docs/.")
        check_png(data, add)
    elif ext == ".jpg":
        if not path.startswith("docs/assets/pictures/"):
            add(1, "file-type", "JPEG pictures belong in docs/assets/pictures/.")
        check_jpeg(data, add)
    elif ext == ".woff2":
        if hashlib.sha256(data).hexdigest()[:24] not in FONTS:
            add(1, "font", "Only the two fonts the owner chose are allowed.")
    elif ext not in TEXT and p.name not in BARE:
        add(1, "file-type", "This kind of file is not allowed. Text, SVG, PNG and JPEG only.")
    else:
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            add(1, "text", "Not plain UTF-8 text.")
            text = None
        if text is not None:
            for n, line in enumerate(text.split("\n"), 1):
                if any(c in HIDDEN or unicodedata.category(c) == "Cf" or
                       (unicodedata.category(c) == "Cc" and c not in "\t\r") for c in line):
                    add(n, "hidden-text", "Invisible characters.")
            # Look at the plain form too, so full-width or look-alike digits do not slip by.
            text = "\n".join(unicodedata.normalize("NFKC", x) for x in text.split("\n"))
            if p.name not in ("LICENSE", "LICENSE-CODE"):
                check_keys(path, text, add)
                pin = hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()[:24]
                if path in PINNED:
                    if (pins or {}).get(path) != pin:
                        add(1, "pin", "This policy file changed. The owner reads it again and runs --repin.")
                else:
                    check_terms(text, add)
            if ext == ".md":
                check_shape(path, text, add)
                m = ACTIVE.search(text)
                if m:
                    add(line_of(text, m.start()), "active-content", "Pages may not hold scripts, frames, forms or styles.")
            if ext == ".svg":
                check_svg(text, add)
            if p.name == "mkdocs.yml":
                check_config(text, add)
    return [(path, line, rule, say) for (line, rule), say in sorted(found.items())]


def check_message(label, text):
    found = {}

    def add(line, rule, say):
        found.setdefault((line, rule), say)

    check_keys("", text, add)
    check_terms(text, add)
    return [(label, line, rule, say) for (line, rule), say in sorted(found.items())]


def git(root, *args, data=None):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    return subprocess.run(["git", "-C", str(root), *args], input=data, stdout=subprocess.PIPE, check=True, env=env).stdout


def show(text):
    """A path or label that is safe to print in a build log."""
    return re.sub(r"[^\w ./@+-]", "?", text)[:160]


def load_pins(raw):
    try:
        pins = json.loads(raw)
        return pins if isinstance(pins, dict) else {}
    except ValueError:
        return {}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(HERE.parent.parent))
    ap.add_argument("--range", dest="range_")
    ap.add_argument("--tree")
    ap.add_argument("--event", help="GitHub event file: also check the title and text of the proposal")
    ap.add_argument("--outsider", action="store_true", help="fail when protected files change")
    ap.add_argument("--repin", action="store_true")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()

    if args.repin:
        pins = {f: hashlib.sha256((root / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:24]
                for f in PINNED if (root / f).is_file()}
        (root / PINS_FILE).write_text(json.dumps(pins, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"Pinned {len(pins)} policy files.")
        return 0

    problems, count = [], 0
    if args.range_:
        base, _, head = args.range_.partition("..")
        if not re.fullmatch(r"[\w./~^-]+", base) or not re.fullmatch(r"[\w./~^-]+", head) or "-" in (base[0], head[0]):
            ap.error("--range needs two commits, like main..HEAD")
        commits = git(root, "rev-list", "--reverse", f"{base}..{head}").decode().split()
        seen = set()
        for c in commits:
            parents = git(root, "rev-list", "--parents", "-n", "1", c).decode().split()[1:]
            row = git(root, "ls-tree", c, PINS_FILE).split()
            pins = load_pins(git(root, "cat-file", "blob", row[2].decode())) if row else {}
            changes = {}
            for turn, par in enumerate(parents or [None]):
                cmd = ["diff-tree", "-r", "-z", "--no-renames", "--no-commit-id"] + (["--root", c] if par is None else [par, c])
                f = git(root, *cmd).decode("utf-8", "replace").split("\0")
                now = {}
                for meta, path in zip(f[0::2], f[1::2]):
                    _, mode, _, sha, kind = meta.lstrip(":").split()
                    now[path] = (mode, sha, kind)
                # For a merge, only files that differ from every parent are new work.
                changes = now if turn == 0 else {p: v for p, v in now.items() if p in changes}
            for path, (mode, sha, kind) in changes.items():
                if args.outsider and PROTECTED.match(path):
                    problems.append((path, 1, "protected", "Only the owner changes the checks, workflows, scripts and licences."))
                if kind == "D" or (path, sha) in seen:
                    continue
                seen.add((path, sha))
                data = b"" if mode == "160000" else git(root, "cat-file", "blob", sha)
                problems += check_blob(path, data, mode, pins)
                problems += check_message("(file name)", path) and [(path, 1, "file-name", "The file name itself breaks a rule.")]
                count += 1
            info = git(root, "show", "-s", "--format=%an%n%ae%n%cn%n%ce%n%B", c).decode("utf-8", "replace")
            info = SESSION.sub("", info)
            problems += check_message(f"commit {c[:10]}", info)
        print(f"Read {len(commits)} commit(s), {count} file version(s).")
    else:
        if args.tree:
            files = []
            for row in git(root, "ls-tree", "-r", "-z", args.tree).decode("utf-8", "replace").split("\0"):
                if row:
                    meta, path = row.split("\t", 1)
                    mode, _, sha = meta.split()
                    files.append((path, mode, None if mode == "160000" else sha))
            pins = load_pins(b"".join(git(root, "cat-file", "blob", s) for p, _, s in files if p == PINS_FILE and s) or b"{}")
            read = lambda sha: git(root, "cat-file", "blob", sha) if sha else b""
        else:
            skip = {".git", "site", "__pycache__", ".cache", "venv", ".venv"}
            files = []
            for folder, dirs, names in os.walk(root):
                dirs[:] = sorted(d for d in dirs if d not in skip)
                for n in sorted(names) + [d for d in dirs if (Path(folder) / d).is_symlink()]:
                    f = Path(folder) / n
                    files.append((f.relative_to(root).as_posix(), "120000" if f.is_symlink() else "100644", f))
            pins = load_pins((root / PINS_FILE).read_bytes() if (root / PINS_FILE).is_file() else b"{}")
            read = lambda f: b"" if f.is_symlink() else f.read_bytes()
        for path, mode, ref in files:
            problems += check_blob(path, read(ref), mode, pins)
            count += 1
        print(f"Read {count} file(s).")

    if args.event:
        pr = json.loads(Path(args.event).read_text(encoding="utf-8")).get("pull_request") or {}
        problems += check_message("title or text of the proposal", f"{pr.get('title') or ''}\n{pr.get('body') or ''}")

    for path, line, rule, say in problems:
        print(f"STOP  {show(path)}:{line}  [{rule}]  {say}")
    print("Nothing found." if not problems else
          f"{len(problems)} problem(s). See docs/contribute/closed-topics.md, or ask in an issue without the details.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
