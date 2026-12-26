#!/usr/bin/env python3
"""The foundation is complete, needs nothing installed, and the download matches it.

    python3 tests/test_foundation.py
"""
import re
import unittest
import zipfile
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
BASE = KIT / "foundation"
FILES = {p.relative_to(BASE).as_posix(): p.read_text(encoding="utf-8") for p in BASE.rglob("*") if p.is_file()}


class Foundation(unittest.TestCase):
    def test_the_download_is_the_foundation(self):
        with zipfile.ZipFile(KIT / "My-CNS.zip") as z:
            packed = {n: z.read(n).decode("utf-8").replace("\r\n", "\n") for n in z.namelist()}
        self.assertEqual(packed, {f"My CNS/{k}": v for k, v in FILES.items()})
        self.assertIn("My CNS/START-HERE.md", packed)

    def test_text_files_only(self):
        self.assertEqual([f for f in FILES if not f.endswith(".md")], [])

    def test_every_route_exists(self):
        # skills/build-cns/ belongs to a layer that may be added later; setup checks whether it is there.
        paths = set(re.findall(r"`([A-Za-z./-]+(?:/|\.md))`", FILES["AGENTS.md"])) - {"SKILL.md"}
        for text in FILES.values():
            paths |= set(re.findall(r"`(skills/[a-z-]+/(?:SKILL\.md)?)`", text))
        self.assertEqual([p for p in sorted(paths) if not p.startswith("skills/build-cns/") and not (BASE / p).exists()], [])

    def test_every_skill_is_routed(self):
        for skill in (BASE / "skills").iterdir():
            self.assertIn(f"`skills/{skill.name}/`", FILES["AGENTS.md"])


if __name__ == "__main__":
    unittest.main()
