# patterns-to-skills

262/267 Agent Skills converted 1:1 from the Fabric repo's `data/patterns/`
([danielmiessler/fabric](https://github.com/danielmiessler/fabric)), one
pattern → one skill, flat `<skill-name>/SKILL.md`. Converted 2026-11-29.
Licensed under Fabric's MIT License — see `LICENSE`.

## Install

Clone this repo into your `skills/` folder — your agent discovers each
`<skill-name>/SKILL.md` from there:

```bash
cd path/to/your/skills
git clone <repo-url> fabric-patterns-to-skills
```

Or keep this repo anywhere and symlink all 262 skills into an existing
skills directory (safe to re-run: it only adds links — anything already at a skill name is warned about and skipped, never touched):

```bash
uv run link_skills.py --skills-location path/to/your/skills
```

Leave off `--skills-location` to be asked; the answer is saved in
`.skills-location` (gitignored) so later runs need no input.

## Use

Ask your agent for the task in plain words ("summarize this article",
"grade the quiz", "write a nuclei template"); the skill whose description
matches runs. The 16 `t-*` skills need a TELOS file — a personal-context
document such as `TELOS.md` or `USER.md`; resolution rules in `AGENTS.md`.

## Repo contents

- Working in this repo (conversion rules, sync, known limits): `AGENTS.md`
- Per-pattern sync ledger: `SYNC.md`
- Sync procedure, conversion spec, and validator: `sync-fabric-patterns/`
