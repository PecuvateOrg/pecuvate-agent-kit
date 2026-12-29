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
        self.assertIn("My CNS/START-HERE.txt", packed)

    def test_the_method_is_credited(self):
        for text in (FILES["README.md"], (KIT / "README.md").read_text(encoding="utf-8")):
            self.assertIn("Jake Van Clief and David McDermott", text.replace("**", ""))
        self.assertIn("Model Workspace Protocol Contributors", (KIT / "THIRD-PARTY-NOTICES.md").read_text(encoding="utf-8"))

    def test_the_foundation_names_no_ai_company_as_required(self):
        self.assertEqual([f for f, t in FILES.items() if f != "START-HERE.txt" and re.search(r"claude|chatgpt|codex", t, re.I)], [])

    def test_text_files_only(self):
        self.assertEqual({f for f in FILES if not f.endswith(".md")}, {"START-HERE.txt", "cns.json"})

    def test_every_route_exists(self):
        paths = set(re.findall(r"`([A-Za-z./-]+(?:/|\.md))`", FILES["AGENTS.md"])) - {"SKILL.md"}
        for text in FILES.values():
            paths |= set(re.findall(r"`(skills/[a-z-]+/(?:SKILL\.md)?)`", text))
        self.assertEqual([p for p in sorted(paths) if not (BASE / p).exists()], [])

    def test_its_tasks_are_readable_by_the_developer_skills(self):
        source = (KIT / "skills/session/outstanding/scripts/tasks.py").read_text(encoding="utf-8")
        line = re.compile(re.search(r'^LINE = re\.compile\(r"(.+)"\)$', source, re.M)[1])
        example = re.search(r"`(- \[ \] owner · due [^`]+)`", FILES["tasks.md"])[1].replace("YYYY-MM-DD", "2027-01-15")
        self.assertEqual(line.match(example)[2], "2027-01-15")

    def test_every_skill_is_routed(self):
        for skill in (BASE / "skills").iterdir():
            self.assertIn(f"`skills/{skill.name}/`", FILES["AGENTS.md"])


if __name__ == "__main__":
    unittest.main()
