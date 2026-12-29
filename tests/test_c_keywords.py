"""Run with python -m unittest discover -s tests."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from keyword_trends import coverage
from verify import term_re


class KeywordTests(unittest.TestCase):
    def test_c_is_distinct_from_cpp_and_csharp(self):
        md = "## Experience\n- Built firmware in C++.\n## Skills\n- Languages: C#."
        self.assertEqual(coverage(["C"], md), "-")
        self.assertEqual(coverage(["C++"], md), "bullet")
        self.assertEqual(coverage(["C#"], md), "skills")
        self.assertEqual(coverage(["C", "C++"], md), "bullet")

    def test_explicit_c_still_counts(self):
        for text in ("C/C++", "C, Python", "Written in C.", "embedded c"):
            self.assertRegex(text, term_re("C"))
