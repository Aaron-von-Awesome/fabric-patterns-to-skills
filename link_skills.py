#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
import argparse
from pathlib import Path
from typing import Callable, NamedTuple

# validate.py also skips __pycache__; harmless divergence — skill_dirs requires SKILL.md.
NON_SKILL_DIRS: set[str] = {"docs", "sync-fabric-patterns"}


class LinkReport(NamedTuple):
    created: int
    unchanged: int
    skipped: list[str]


def skill_dirs(repo_root: Path) -> list[Path]:
    return [
        p
        for p in sorted(repo_root.iterdir())
        if p.is_dir() and p.name not in NON_SKILL_DIRS and (p / "SKILL.md").is_file()
    ]


def link_skills(repo_root: Path, target: Path) -> LinkReport:
    created = unchanged = 0
    skipped: list[str] = []
    target.mkdir(parents=True, exist_ok=True)
    for skill in skill_dirs(repo_root):
        dest = target / skill.name
        if dest.is_symlink() and dest.resolve() == skill.resolve():
            unchanged += 1
        elif dest.exists() or dest.is_symlink():
            # Anything already at a skill name (real file, dir, or a link
            # pointing elsewhere) is the user's: warn and skip, never touch.
            skipped.append(skill.name)
        else:
            dest.symlink_to(skill.resolve(), target_is_directory=True)
            created += 1
    return LinkReport(created=created, unchanged=unchanged, skipped=skipped)


def resolve_skills_location(arg: str | None, repo_root: Path, prompt: Callable[[str], str] = input) -> Path:
    saved_file = repo_root / ".skills-location"
    saved = saved_file.read_text().strip() if saved_file.is_file() else ""
    value = (arg or saved or prompt("Skills directory to link into: ")).strip()
    if not value:
        raise SystemExit("link_skills: empty skills location")
    path = Path(value).expanduser().resolve()
    saved_file.write_text(str(path) + "\n")
    return path


def main(argv: list[str] | None = None, repo_root: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description="Symlink this repo's skills into a skills directory")
    parser.add_argument("--skills-location", metavar="PATH")
    args = parser.parse_args(argv)
    if repo_root is None:
        repo_root = Path(__file__).resolve().parent
    target = resolve_skills_location(args.skills_location, repo_root)
    r = link_skills(repo_root, target)
    print(f"{r.created} created, {r.unchanged} unchanged, {len(r.skipped)} skipped")
    for name in r.skipped:
        print(f"  skipped {name}: {target / name} exists and is not a link to this skill (remove it to link)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
