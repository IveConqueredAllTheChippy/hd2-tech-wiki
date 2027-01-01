"""Gives every built page a title, a text and a picture for when somebody shares its link.

  python tools/link_preview.py site      run it after "mkdocs build"

Chat programs such as Discord read these lines from the page. Running it twice changes nothing.
"""
import html
import re
import sys
from pathlib import Path

PICTURE = "assets/pictures/link-card.png"
SIZE = (1200, 630)
ALT = "A grinning skull badge with square glasses and buck teeth, one finger raised, next to the words HD2 Technical Reference"
START, END = "<!-- link-preview -->", "<!-- /link-preview -->"


def find(rx, text):
    m = re.search(rx, text, re.S)
    return html.unescape(m.group(1)).strip() if m else ""


def main(folder):
    site = Path(folder)
    home = (site / "index.html").read_text(encoding="utf-8")
    base = find(r'<link rel="canonical" href="([^"]+)"', home)
    if not base or not (site / PICTURE).is_file():
        sys.exit(f"STOP: no site address or no {PICTURE} in {folder}")
    name = find(r"<title>(.*?)</title>", home).rsplit(" - ", 1)[-1]
    count = 0
    for page in sorted(site.rglob("*.html")):
        text = page.read_bytes().decode("utf-8")
        text = re.sub(re.escape(START) + ".*?" + re.escape(END), "", text, flags=re.S)
        title = find(r"<title>(.*?)</title>", text)
        if not title or "</head>" not in text:
            continue
        rows = [
            ("property", "og:type", "website"),
            ("property", "og:site_name", name),
            ("property", "og:title", title.removesuffix(" - " + name) or name),
            ("property", "og:description", find(r'<meta name="description" content="([^"]*)"', text)),
            ("property", "og:url", find(r'<link rel="canonical" href="([^"]+)"', text) or base),
            ("property", "og:image", base + PICTURE),
            ("property", "og:image:type", "image/png"),
            ("property", "og:image:width", str(SIZE[0])),
            ("property", "og:image:height", str(SIZE[1])),
            ("property", "og:image:alt", ALT),
            ("name", "twitter:card", "summary_large_image"),
            ("name", "theme-color", "#ffe710"),
        ]
        block = START + "".join(f'<meta {k}="{n}" content="{html.escape(v)}">' for k, n, v in rows if v) + END
        page.write_bytes(text.replace("</head>", block + "</head>", 1).encode("utf-8"))
        count += 1
    print(f"{count} pages have a link picture.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
