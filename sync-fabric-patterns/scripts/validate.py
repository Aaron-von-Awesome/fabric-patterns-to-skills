#!/usr/bin/env python3
"""Structural validator for converted skills in patterns-to-skills/.

Usage: python3 sync-fabric-patterns/scripts/validate.py [skill-dir-name ...]
Exit 0 if every skill passes, 1 with per-file errors otherwise.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]  # the patterns-to-skills corpus root
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FLUFF = ["deep breath", "virtual whiteboard", "step back and think",
         "3,129 IQ", "10 KM by 10K"]


def parse_frontmatter(text):
    """Return (fields, body) or (None, None) if frontmatter is missing or not flat."""
    if not text.startswith("---\n"):
        return None, None
    end = text.find("\n---", 4)
    if end == -1:
        return None, None
    fields = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([\w-]+):\s*(.+)$", line)
        if not m:
            return None, None
        fields[m.group(1)] = m.group(2).strip()
    return fields, text[end + 4:]


def strip_fences(text):
    """Return text with fenced code blocks removed.

    Pairs runs of 3+ backticks or tildes at line starts only (an inline
    ``` mention in prose is not a fence); a longer opener keeps shorter
    fences inside it; an unclosed opener swallows the rest.
    """
    out, fence_char, fence_len = [], None, 0
    for line in text.splitlines(keepends=True):
        m = re.match(r"^(`{3,}|~{3,})", line)
        if fence_char:
            if m and m.group(1)[0] == fence_char and len(m.group(1)) >= fence_len:
                fence_char, fence_len = None, 0
        elif m:
            fence_char, fence_len = m.group(1)[0], len(m.group(1))
        else:
            out.append(line)
    return "".join(out)


def check(name):
    errs = []
    if not NAME_RE.match(name):
        errs.append("directory name must be lowercase letters/numbers/hyphens")
    f = ROOT / name / "SKILL.md"
    if not f.exists():
        errs.append("missing SKILL.md")
        return errs
    fields, body = parse_frontmatter(f.read_text())
    if fields is None:
        errs.append("frontmatter missing or not flat 'key: value' lines")
        return errs
    if set(fields) != {"name", "description"}:
        errs.append(f"frontmatter keys must be exactly name+description, got {sorted(fields)}")
    if fields.get("name") != name:
        errs.append(f"name {fields.get('name')!r} != directory {name!r}")
    desc = fields.get("description", "")
    if not desc.startswith("Use when"):
        errs.append("description must start with 'Use when'")
    if len(desc) > 1024:
        errs.append(f"description too long ({len(desc)} chars)")
    if not body.lstrip().startswith("# "):
        errs.append("body must start with an H1 title")
    # Fenced code blocks are template content (output contract: may quote
    # "INPUT:" or pattern boilerplate, repeat headings) — prose checks skip them.
    prose = strip_fences(body)
    if not re.search(r"^## Output[ \t]*$", prose, re.M):
        errs.append("missing '## Output' section")
    heads = re.findall(r"^## .+$", prose, re.M)
    if len(heads) != len(set(heads)):
        errs.append("duplicate '## ' heading(s)")
    if "Adapted from the Fabric pattern " not in body:
        errs.append("missing provenance line")
    if re.search(r"^INPUT:\s*$", prose, re.M):
        errs.append("leftover 'INPUT:' placeholder outside template blocks")
    for phrase in FLUFF:
        if phrase in prose:
            errs.append(f"identity fluff left in body: {phrase!r}")
    return errs


def skill_names() -> list[str]:
    # sync-fabric-patterns is process-ware (the sync procedure itself), not a
    # converted pattern — it has no output contract to validate. docs/ holds
    # design documents, not skills. __pycache__ is a Python build artifact
    # from running link_skills' tests.
    skip = {"sync-fabric-patterns", "docs", "__pycache__"}
    # Dot-dirs are tooling/.git/workspace dirs, never skills.
    return sorted(p.name for p in ROOT.iterdir()
                  if p.is_dir() and not p.name.startswith(".") and p.name not in skip)


def main():
    names = sys.argv[1:] or skill_names()
    bad = 0
    for name in names:
        errs = check(name)
        if errs:
            bad += 1
            for e in errs:
                print(f"{name}: {e}")
    print(f"{len(names)} skills checked, {bad} failing")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
