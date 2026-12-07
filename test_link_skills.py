import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path

import link_skills


def make_repo(root: Path) -> Path:
    root.mkdir(parents=True)
    for name in ("alpha", "beta"):
        (root / name).mkdir()
        (root / name / "SKILL.md").write_text("# skill")
    (root / "not-a-skill").mkdir()
    (root / "README.md").write_text("# repo")
    for name in ("docs", "sync-fabric-patterns"):
        (root / name).mkdir()
        (root / name / "SKILL.md").write_text("# process-ware")
    return root


class SkillDirsTest(unittest.TestCase):
    def test_finds_only_skill_dirs(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            self.assertEqual(link_skills.skill_dirs(repo), [repo / "alpha", repo / "beta"])


class LinkSkillsTest(unittest.TestCase):
    def test_creates_links_when_target_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            target = Path(tmp) / "skills"  # does not exist yet
            report = link_skills.link_skills(repo, target)
            self.assertEqual(report.created, 2)
            self.assertEqual((target / "alpha").resolve(), (repo / "alpha").resolve())

    def test_second_run_changes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            target = Path(tmp) / "skills"
            link_skills.link_skills(repo, target)
            report = link_skills.link_skills(repo, target)
            self.assertEqual(report, link_skills.LinkReport(created=0, unchanged=2, skipped=[]))

    def test_stale_link_is_skipped_and_left_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            target = Path(tmp) / "skills"
            target.mkdir()
            other = Path(tmp) / "other"
            other.mkdir()
            os.symlink(other, target / "alpha")
            report = link_skills.link_skills(repo, target)
            self.assertEqual(report.skipped, ["alpha"])
            self.assertEqual(report.created, 1)
            self.assertEqual((target / "alpha").resolve(), other.resolve())

    def test_relative_link_to_right_target_counts_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            target = Path(tmp) / "skills"
            target.mkdir()
            os.symlink(os.path.relpath(repo / "alpha", target), target / "alpha")
            report = link_skills.link_skills(repo, target)
            self.assertEqual(report.unchanged, 1)
            self.assertEqual(report.skipped, [])

    def test_real_directory_at_skill_name_is_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            target = Path(tmp) / "skills"
            (target / "alpha").mkdir(parents=True)
            (target / "alpha" / "user-file.txt").write_text("keep me")
            report = link_skills.link_skills(repo, target)
            self.assertEqual(report.skipped, ["alpha"])
            self.assertFalse((target / "alpha").is_symlink())
            self.assertTrue((target / "alpha" / "user-file.txt").exists())


class ResolveSkillsLocationTest(unittest.TestCase):
    def test_flag_wins_and_is_saved(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            (repo / ".skills-location").write_text(str(Path(tmp) / "old") + "\n")
            new = Path(tmp) / "new"
            result = link_skills.resolve_skills_location(str(new), repo, prompt=self.fail)
            self.assertEqual(result, new.resolve())
            self.assertEqual((repo / ".skills-location").read_text(), str(new.resolve()) + "\n")

    def test_saved_location_used_when_no_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            saved = Path(tmp) / "saved"
            (repo / ".skills-location").write_text(str(saved) + "\n")
            result = link_skills.resolve_skills_location(None, repo, prompt=self.fail)
            self.assertEqual(result, saved.resolve())

    def test_saved_location_expands_tilde(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            (repo / ".skills-location").write_text("~/asked-skills\n")
            result = link_skills.resolve_skills_location(None, repo, prompt=self.fail)
            self.assertEqual(result, (Path.home() / "asked-skills").resolve())

    def test_prompts_when_nothing_saved_and_persists(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            asked = Path(tmp) / "asked"
            result = link_skills.resolve_skills_location(None, repo, prompt=lambda q: str(asked))
            self.assertEqual(result, asked.resolve())
            self.assertEqual((repo / ".skills-location").read_text(), str(asked.resolve()) + "\n")

    def test_whitespace_only_saved_file_falls_through_to_prompt(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            (repo / ".skills-location").write_text("   \n")
            asked = Path(tmp) / "asked"
            result = link_skills.resolve_skills_location(None, repo, prompt=lambda q: str(asked))
            self.assertEqual(result, asked.resolve())

    def test_blank_answers_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            with self.assertRaises(SystemExit):
                link_skills.resolve_skills_location(None, repo, prompt=lambda q: "   ")
            self.assertFalse((repo / ".skills-location").exists())
            with self.assertRaises(SystemExit):
                link_skills.resolve_skills_location("  ", repo, prompt=self.fail)


class MainTest(unittest.TestCase):
    def test_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_repo(Path(tmp) / "repo")
            target = Path(tmp) / "skills"
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = link_skills.main(["--skills-location", str(target)], repo_root=repo)
            self.assertEqual(code, 0)
            self.assertEqual(out.getvalue(), "2 created, 0 unchanged, 0 skipped\n")
            self.assertTrue((target / "beta").is_symlink())
            self.assertEqual((repo / ".skills-location").read_text(), str(target.resolve()) + "\n")


if __name__ == "__main__":
    unittest.main()
