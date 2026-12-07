#!/usr/bin/env python3
"""Tests for validate.py — the corpus structural gate.

Run: python3 sync-fabric-patterns/scripts/test_validate.py
"""
import pathlib
import re
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import validate  # noqa: E402


class ParseFrontmatterTest(unittest.TestCase):
    """Breaks caught: the parser misreading flat key: value frontmatter."""

    def test_flat_fields(self):
        fields, body = validate.parse_frontmatter(
            "---\nname: x\ndescription: Use when y\n---\n# Body\n")
        self.assertEqual(fields, {"name": "x", "description": "Use when y"})
        self.assertEqual(body.lstrip(), "# Body\n")

    def test_rejects_missing_close_and_non_flat_lines(self):
        self.assertEqual(validate.parse_frontmatter("---\nname: x\n# Body\n"),
                         (None, None))
        self.assertEqual(
            validate.parse_frontmatter("---\nname x\n---\n# Body\n"),
            (None, None))


class StripFencesTest(unittest.TestCase):
    """Breaks caught: fence mispairing swallowing prose (an inline ``` mention
    in prose must not open a fence; a 4-backtick fence must swallow the
    3-backtick fences inside it)."""

    def test_inline_backticks_do_not_open_a_fence(self):
        text = ("The template starts with ```mermaid.\n"
                "\n"
                "## Output\n"
                "\n"
                "Shape:\n"
                "\n"
                "````\n"
                "```mermaid\n"
                "graph LR\n"
                "```\n"
                "````\n"
                "\n"
                "Tail prose.\n")
        self.assertEqual(
            validate.strip_fences(text).splitlines(),
            ["The template starts with ```mermaid.",
             "", "## Output", "", "Shape:", "", "", "Tail prose."])

    def test_tilde_fence_contents_are_stripped(self):
        text = ("Intro.\n"
                "\n"
                "~~~~\n"
                "## Shape Heading\n"
                "## Shape Heading\n"
                "````\n"
                "not a closer: wrong char\n"
                "```\n"
                "inner\n"
                "```\n"
                "~~~~\n"
                "\n"
                "Outro.\n")
        self.assertEqual(validate.strip_fences(text).splitlines(),
                         ["Intro.", "", "", "Outro."])

    def test_unmatched_opener_swallows_rest(self):
        self.assertEqual(validate.strip_fences("Keep.\n```\ndrop\n").splitlines(),
                         ["Keep."])


class CheckTest(unittest.TestCase):
    """Breaks caught: the gate missing or inventing errors on real files."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._old_root = validate.ROOT
        validate.ROOT = pathlib.Path(self._tmp.name)

    def tearDown(self):
        validate.ROOT = self._old_root
        self._tmp.cleanup()

    def write_skill(self, name, body):
        d = validate.ROOT / name
        d.mkdir()
        (d / "SKILL.md").write_text(
            "---\nname: {}\ndescription: Use when testing. Triggers: \"t\"\n"
            "---\n\n{}".format(name, body))

    def test_accepts_valid_skill(self):
        self.write_skill("good-skill", (
            "# Good Skill\n"
            "\n"
            "Overview.\n"
            "\n"
            "## Output\n"
            "\n"
            "```\n"
            "{shape}\n"
            "```\n"
            "\n"
            "Adapted from the Fabric pattern test.\n"))
        self.assertEqual(validate.check("good-skill"), [])

    def test_flags_input_placeholder_after_inline_backticks(self):
        # The inline ``` mention must not hide the INPUT: line that follows.
        self.write_skill("inline-ticks", (
            "# Inline Ticks\n"
            "\n"
            "The template starts with ```mermaid.\n"
            "\n"
            "INPUT:\n"
            "\n"
            "## Output\n"
            "\n"
            "````\n"
            "```mermaid\n"
            "graph\n"
            "```\n"
            "````\n"
            "\n"
            "Adapted from the Fabric pattern test.\n"))
        errs = validate.check("inline-ticks")
        self.assertTrue(any("INPUT" in e for e in errs), errs)

    def test_requires_output_heading_outside_fences(self):
        self.write_skill("output-in-fence", (
            "# Output In Fence\n"
            "\n"
            "## Steps\n"
            "\n"
            "1. Do.\n"
            "\n"
            "````\n"
            "## Output\n"
            "{shape}\n"
            "````\n"
            "\n"
            "Adapted from the Fabric pattern test.\n"))
        errs = validate.check("output-in-fence")
        self.assertTrue(any("Output" in e for e in errs), errs)

    def test_ignores_headings_inside_templates(self):
        self.write_skill("template-headings", (
            "# Template Headings\n"
            "\n"
            "## Output\n"
            "\n"
            "````\n"
            "## Points\n"
            "## Points\n"
            "{text}\n"
            "````\n"
            "\n"
            "Adapted from the Fabric pattern test.\n"))
        self.assertEqual(validate.check("template-headings"), [])


class SkillNamesTest(unittest.TestCase):
    """Breaks caught: infrastructure dirs (.git, .superpowers) counted as skills."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._old_root = validate.ROOT
        validate.ROOT = pathlib.Path(self._tmp.name)

    def tearDown(self):
        validate.ROOT = self._old_root
        self._tmp.cleanup()

    def test_skips_hidden_dirs_process_ware_and_plain_files(self):
        for name in ("alpha", "docs", "sync-fabric-patterns", ".git", ".superpowers", "__pycache__"):
            (validate.ROOT / name).mkdir()
        (validate.ROOT / "README.md").write_text("x")
        self.assertEqual(validate.skill_names(), ["alpha"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
