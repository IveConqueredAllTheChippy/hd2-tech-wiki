#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Tests for wikicheck.py:  python -I tools/wikicheck/test_wikicheck.py

The bad samples are made up on the spot, so this file holds no real key and no real data.
"""
import base64
import contextlib
import hashlib
import io
import json
import os
import random
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wikicheck as w  # noqa: E402

RND = random.Random(7)
RAW = bytes(RND.randrange(256) for _ in range(32))


def rules(text, path="docs/formats/x.md", data=None, mode="100644", pins=None):
    return {r for _, _, r, _ in w.check_blob(path, text.encode() if data is None else data, mode, pins)}


def png(extra=(), tail=b""):
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    out = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 0, 0, 0, 0))
    for kind, body in extra:
        out += chunk(kind, body)
    return out + chunk(b"IDAT", zlib.compress(b"\0\0")) + chunk(b"IEND", b"") + tail


def jpeg(extra=b"", tail=b""):
    def part(kind, body):
        return bytes((0xFF, kind)) + struct.pack(">H", len(body) + 2) + body
    return (b"\xff\xd8" + part(0xE0, b"JFIF\0" + bytes(9)) + extra + part(0xDB, bytes(65)) + part(0xC0, bytes(9)) +
            part(0xDA, bytes(6)) + b"\x12\xff\x00\x34\xff\xd0\x56" + b"\xff\xd9" + tail)


class Jpeg(unittest.TestCase):
    AT = "docs/assets/pictures/x.jpg"

    def test_clean_picture_passes(self):
        self.assertEqual(rules("", self.AT, jpeg()), set())

    def test_notes_tail_and_cut_are_stopped(self):
        note = b"\xff\xe1" + struct.pack(">H", 8) + b"Exif\0\0"
        comment = b"\xff\xfe" + struct.pack(">H", 5) + b"abc"
        for bad in (jpeg(note), jpeg(comment), jpeg(tail=RAW), jpeg()[:-4], b"hello", b""):
            self.assertIn("jpeg", rules("", self.AT, bad))

    def test_place_and_fonts(self):
        self.assertIn("file-type", rules("", "docs/x.jpg", jpeg()))
        self.assertIn("font", rules("", "docs/assets/fonts/other.woff2", b"wOF2" + RAW))


class Keys(unittest.TestCase):
    def test_every_way_of_writing_32_bytes(self):
        u32 = struct.unpack("<8I", RAW)
        u64 = struct.unpack("<4Q", RAW)
        for name, text in {
            "hex": RAW.hex(),
            "upper": RAW.hex().upper(),
            "0x": "0x" + RAW.hex(),
            "half": RAW.hex()[:32],
            "spaced": " ".join(f"{b:02x}" for b in RAW),
            "c array": ", ".join(f"0x{b:02X}" for b in RAW),
            "lines": "\n".join(f"0x{b:02X}," for b in RAW),
            "table": "| " + " | ".join(f"{b:02X}" for b in RAW) + " |",
            "escaped": "".join(f"\\x{b:02x}" for b in RAW),
            "dashes": "-".join(f"{b:02x}" for b in RAW),
            "colons": ":".join(f"{b:02x}" for b in RAW),
            "u16 lines": "\n".join(RAW.hex()[i:i + 4] for i in range(0, 64, 4)),
            "u32": ", ".join(f"0x{v:08x}" for v in u32),
            "u64": ", ".join(f"0x{v:016x}" for v in u64),
            "decimal": ", ".join(map(str, RAW)),
            "base64": base64.b64encode(RAW).decode(),
            "url base64": base64.urlsafe_b64encode(RAW).decode(),
            "in a link": "https://example.org/a/" + base64.urlsafe_b64encode(RAW).decode().rstrip("="),
        }.items():
            with self.subTest(name):
                self.assertIn("key-like", rules(f"Some words.\n\n{text}\n"))

    def test_ordinary_numbers_pass(self):
        for text in (
            "Offsets `0x78`, `0x7C`, `0x80` and the shader `20ae4503d874818e`.",
            "`9fc2c6b713891a3b`, `d3701fc725106c09`, `3f8549c59ce6d71d`, `e6c456c92bb7380a`, `c6042e3403385d40`",
            "On 2026-12-08, 2026-12-10, 2024-02-08, 2024-03-06, 2025-07-15, 2025-10-23, 2026-01-22, 2026-10-20",
            "https://github.com/xypwn/filediver/blob/master/stingray/unit/unit.go and more words after it",
            "content/env_ship/hologram/materials/galaxy_view_planets/planet_surface_01",
        ):
            with self.subTest(text):
                self.assertEqual(set(), rules(text))

    def test_the_found_text_is_never_printed(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.md").write_text(RAW.hex())
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(1, w.main(["--root", d]))
        self.assertNotIn(RAW.hex()[:8], out.getvalue())

    def test_a_path_cannot_give_orders_to_the_build_log(self):
        self.assertNotIn("\n", w.show("a\n::warning::x"))
        self.assertNotIn("::", w.show("a\n::warning::x"))


class Words(unittest.TestCase):
    def test_rules(self):
        for rule, text in (
            ("anti-cheat", "How the anti-cheat starts"),
            ("anti-cheat", "EAC"),
            ("running-game", "Hook the function"),
            ("running-game", "at 0x14" + "0f3a210"),
            ("protected-data", "decrypted with the key"),
            ("protected-data", "from data/game/x.dl_bin"),
            ("servers", "an auth token"),
            ("private", "C:\\Users\\someone\\x"),
            ("private", "write to someone@example.org"),
            ("private", "/mnt/files/x"),
            ("private", "192.168.1.20"),
            ("internal", "ROBO-" + "12"),
            ("held-topic", "from the .pdb"),
            ("unreleased", "a leaked weapon"),
        ):
            with self.subTest(text):
                self.assertIn(rule, rules(text))

    def test_look_alike_letters_are_read_as_plain_ones(self):
        self.assertIn("protected-data", rules("ｄｅｃｒｙｐｔ"))

    def test_invisible_characters(self):
        self.assertIn("hidden-text", rules("de\u200bcrypt"))
        self.assertIn("hidden-text", rules("abc \u202e txt"))

    def test_restricted_name(self):
        old, w.NAMES = w.NAMES, {hashlib.sha256(b"someproject").hexdigest()[:12]}
        try:
            for text in ("SomeProject does this", "Some Project", "some-project"):
                self.assertIn("restricted-name", rules(text))
        finally:
            w.NAMES = old

    def test_ordinary_words_pass(self):
        self.assertEqual(set(), rules("The keyframes, the keyed clip and a coat hanger. Peace and each."))
        self.assertEqual(set(), rules("2026 noreply 1234+name@users.noreply.github.com"))


class Pins(unittest.TestCase):
    path = "docs/contribute/closed-topics.md"

    def test_pinned_text_may_name_the_rules_but_not_change(self):
        text = "- **Anti-cheat.** Nothing."
        pin = {self.path: hashlib.sha256(text.encode()).hexdigest()[:24]}
        self.assertEqual(set(), rules(text, self.path, pins=pin))
        self.assertEqual({"pin"}, rules(text + " More.", self.path, pins=pin))
        self.assertIn("key-like", rules(RAW.hex(), self.path, pins=pin))


class Files(unittest.TestCase):
    def test_types(self):
        self.assertIn("file-type", rules("x", "docs/a.exe"))
        self.assertIn("file-type", rules("x", "docs/a.zip"))
        self.assertIn("file-type", rules("x", "docs/a.md", mode="120000"))
        self.assertIn("file-size", rules("", data=b"a" * 500_001))
        self.assertIn("text", rules("", data=b"\xff\xfe\x00"))

    def test_png(self):
        self.assertEqual(set(), rules("", "docs/a.png", png()))
        self.assertIn("png", rules("", "docs/a.png", png([(b"tEXt", b"a\0b")])))
        self.assertIn("png", rules("", "docs/a.png", png(tail=b"PK")))
        self.assertIn("png", rules("", "docs/a.png", b"MZ"))

    def test_svg(self):
        ok = '<svg xmlns="http://www.w3.org/2000/svg"><rect width="1" height="1"/></svg>'
        self.assertEqual(set(), rules(ok, "docs/a.svg"))
        for bad in ("<script>1</script>", '<rect onload="x()"/>', "<foreignObject/>", '<image href="http://a/b"/>',
                    '<rect fill="url(http://a/b)"/>', '<rect style="x"/>'):
            with self.subTest(bad):
                self.assertIn("svg", rules(ok.replace("</svg>", bad + "</svg>"), "docs/a.svg"))
        self.assertIn("svg", rules('<!DOCTYPE svg [<!ENTITY a "b">]>' + ok, "docs/a.svg"))

    def test_page_with_active_parts(self):
        for bad in ("<script src=x>", '<img src=x onerror="a()">', "<iframe>", "[a](javascript:b)"):
            self.assertIn("active-content", rules(bad))

    def test_bulk(self):
        self.assertIn("bulk", rules("| a |\n" * 151))
        self.assertIn("bulk", rules("\n\n".join(f"{RND.getrandbits(64):016x} x" for _ in range(81))))

    def test_settings(self):
        self.assertIn("config", rules("hooks:\n  - a.py\n", "mkdocs.yml"))
        self.assertIn("config", rules("x: !!python/name:os.system\n", "mkdocs.yml"))


class Commits(unittest.TestCase):
    """A bad file that is added and then removed again must still be found."""

    def test_range(self):
        with tempfile.TemporaryDirectory() as d:
            env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}

            def git(*a):
                subprocess.run(["git", "-C", d, "-c", "user.name=T", "-c", "user.email=t@users.noreply.github.com", *a],
                               check=True, env=env, stdout=subprocess.DEVNULL)

            def run(*a):
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    return w.main(["--root", d, *a]), out.getvalue()

            git("init", "-q", "-b", "main")
            (Path(d) / "a.md").write_text("Hello\n")
            git("add", "."), git("commit", "-qm", "one"), git("tag", "one")
            (Path(d) / "b.md").write_text(RAW.hex())
            git("add", "."), git("commit", "-qm", "two")
            git("rm", "-q", "b.md"), git("commit", "-qm", "three"), git("tag", "three")
            self.assertEqual(0, run("--tree", "HEAD")[0])
            code, out = run("--range", "one..three")
            self.assertEqual(1, code)
            self.assertIn("b.md:1", out)
            (Path(d) / "tools").mkdir()
            (Path(d) / "tools/x.py").write_text("print(1)\n")
            git("add", "."), git("commit", "-qm", "four")
            self.assertEqual(0, run("--range", "three..HEAD")[0])
            self.assertEqual(1, run("--range", "three..HEAD", "--outsider")[0])
            git("commit", "-q", "--allow-empty", "-m", "see C:\\Users\\someone")
            self.assertEqual(1, run("--range", "HEAD~1..HEAD")[0])
            git("checkout", "-q", "-b", "side", "three")
            (Path(d) / "c.md").write_text("Side\n")
            git("add", "."), git("commit", "-qm", "side"), git("merge", "-q", "-m", "merge", "main~1")
            self.assertEqual(0, run("--range", "main~1..HEAD", "--outsider")[0])
            event = Path(d) / "e.json"
            event.write_text(json.dumps({"pull_request": {"title": "x", "body": RAW.hex()}}))
            self.assertEqual(1, run("--range", "HEAD..HEAD", "--event", str(event))[0])


if __name__ == "__main__":
    unittest.main()
