"""The portal's security scan read "pass `limit=60`" as a password with a value next to the MCP URL.

A skill document tells the agent to "set", "use" or "give" a parameter, never to "pass" it.
Run: python3 -m unittest discover tests.
"""

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# "pass" as a verb whose object is code: "pass `limit=60`", "pass it exactly to `search_icons`".
# A line break may sit between the words, so the match runs over the whole text.
PASS_BEFORE_CODE = re.compile(r"\bpass\s+(?:it\s+(?:exactly\s+)?to\s+)?`", re.IGNORECASE)
# A reader of the changelog is a person, not the scan of a skill document.
SKIPPED = {"CHANGELOG.md"}


def tracked_documents():
    names = subprocess.run(
        ["git", "ls-files", "*.md"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.splitlines()
    return [ROOT / n for n in names if n not in SKIPPED and (ROOT / n).is_file()]


class NoPassVerb(unittest.TestCase):
    def test_pattern_catches_the_known_phrases(self):
        for phrase in ("pass\n`limit=60`", "Pass `style` as", "pass it exactly to `search_icons`"):
            self.assertTrue(PASS_BEFORE_CODE.search(phrase), phrase)

    def test_pattern_leaves_other_uses_alone(self):
        for phrase in ("a design pass over", "in one pass, with", "pass through `wrap_keys`", "passes `x`"):
            self.assertFalse(PASS_BEFORE_CODE.search(phrase), phrase)

    def test_no_document_tells_the_agent_to_pass_code(self):
        found = []
        for path in tracked_documents():
            text = path.read_text(encoding="utf-8")
            for m in PASS_BEFORE_CODE.finditer(text):
                found.append(f"{path.relative_to(ROOT)}:{text.count(chr(10), 0, m.start()) + 1}")
        self.assertEqual(found, [], "use set, use or give instead of pass")


if __name__ == "__main__":
    unittest.main()
