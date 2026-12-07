---
name: sync-fabric-patterns
description: Use when the Fabric repo's data/patterns/ has changed and the patterns-to-skills corpus needs to be brought back in sync — new patterns appeared upstream, existing patterns were edited, or the user asks to "sync the skills/patterns" or whether the corpus is up to date. Triggers: "sync the patterns", "Fabric has new patterns", "update the skills from Fabric", "is the skills corpus in sync?".
---

# Sync Fabric Patterns

Bring the patterns-to-skills corpus back in sync with the Fabric checkout's
`data/patterns/`. `SYNC.md` is the record: every Fabric pattern has exactly
one row, and each row is converted (with a skill), excluded by the human, or
awaiting the human's decision. Nothing in the corpus changes except through
this procedure.

Bundled: `conversion-spec.md` (what a converted skill must look like) and
`scripts/validate.py` (the structural gate; run from the corpus root:
`python3 sync-fabric-patterns/scripts/validate.py [skill-names...]`).

## Gate 1 — Superpowers, before any change

Conversion runs the superpowers `writing-skills` skill (its Iron Law:
no skill without a failing test first). Check first that this harness can
load it. If it cannot: **abort now, touch no files**, and reply exactly:

> Sync aborted: Superpowers is not installed. Install it first —
> https://github.com/obra/superpowers#installation — then re-run the sync.

## Procedure

1. Record `FABRIC_HEAD` = `git -C <fabric checkout> rev-parse HEAD` and
   today's date. If the checkout is missing, clone it first:
   `git clone https://github.com/danielmiessler/fabric <fabric checkout>`.
   A pattern whose files are untracked or dirty in the Fabric
   working tree is still synced, and its report line is flagged
   "working-tree state, not in FABRIC_HEAD".
2. Read `SYNC.md` and enumerate the pattern dirs. Classify each pattern:
   **new** (dir with no row), **stale** (row with Convert? ✅ and
   `git log <row hash>..FABRIC_HEAD -- data/patterns/<name>/system.md`
   shows commits), **removed** (row with no dir), **unchanged**.
3. **New patterns — ask before acting.** For each new pattern, ask the
   human one question and wait for the answer; never batch-decide and
   never assume:
   "New Fabric pattern `<name>` appeared. Convert it into a skill
   (`<skill-name>`) — yes or no?"
   - **yes** → add its `SYNC.md` row (Convert? ✅, Skill Name
     `<skill-name>`, Converted ⏳, date and hash of this sync), then
     convert it per `conversion-spec.md` using the superpowers
     `writing-skills` process. The row's Converted becomes ✅ only when
     `python3 sync-fabric-patterns/scripts/validate.py <skill-name>`
     passes AND the
     writing-skills test cycle is complete. If this environment cannot
     run the behavioral tests, leave Converted ⏳ and say so in the report.
   - **no** → add its row with Convert? ❎ and Skill Name / Converted /
     Last Sync Date / git Commit Hash all ❎. Touch nothing else.
4. **Stale skills** — re-run the writing-skills edit process on each stale
   skill (same Iron Law for edits), validate it, then refresh that row's
   Last Sync Date and git Commit Hash. List what changed in the report.
5. **Removed patterns** — never delete a skill silently: list them in the
   report and ask the human before deleting anything.
6. Run `python3 sync-fabric-patterns/scripts/validate.py` over the whole
   corpus; it must pass.
   Refresh every verified row's Last Sync Date and git Commit Hash to this
   sync's values.
7. Delete the Fabric checkout (`rm -rf <fabric checkout>`) and list the
   deletion under "files touched" in the report. The checkout is
   procedure-owned scratch: step 1 ensures it exists, this step removes
   it, the next sync re-clones it with the full history step 2 needs.
   Never keep it "for the next sync" or "in case it's needed" — the
   corpus keeps no permanent upstream copy.

## Sync report

The report is exactly: how many patterns checked; each question asked the
human and its answer; new patterns with their yes/no outcome and skill
names; stale skills with what changed; removed patterns with the human's
decision; the validator result; the files touched. Nothing else.

## Quick reference

| Condition | Action |
|---|---|
| Superpowers not loadable | Abort, zero changes, install URL |
| New pattern | Ask the human one question, wait, then yes=convert / no=skip |
| Pattern changed upstream | Re-edit the skill via writing-skills, refresh the row |
| Pattern removed | Report it, ask before deleting |
| Before finishing | `python3 sync-fabric-patterns/scripts/validate.py` must pass over the corpus |
| Sync finished | Delete the Fabric checkout (`rm -rf <fabric checkout>`); the next sync re-clones it |

Adapted from the conversion process record of 2026-11-29.
