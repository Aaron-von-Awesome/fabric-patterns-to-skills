# Conversion Spec: Fabric pattern → Agent Skill

You are converting Fabric prompt patterns into Agent Skills. One pattern
becomes one skill. This spec is the complete requirements. The golden
example is `analyze-answers/SKILL.md` at the corpus root — match its
shape, tone, and density.

## Layout (global constraints)

- Output: `<skill-name>/SKILL.md` at the corpus root — one directory per
  skill, flat namespace. `<skill-name>` = the pattern directory name with
  underscores replaced by hyphens (lowercase letters/numbers/hyphens only).
- Create nothing else (no READMEs, no supporting files).
- The Fabric source tree (the checkout at `../Fabric`, see `SYNC.md`) is
  read-only.

## SKILL.md structure

Frontmatter — exactly two fields, each on one line:

```
---
name: <skill-name>
description: Use when <triggering conditions and symptoms, third person, max 1024 chars>. Triggers: "<short user phrase>", ...
---
```

Description rules:
- Starts with `Use when`.
- Says only WHEN the skill applies (user asks, input shapes, symptoms) —
  never what the skill does or how it works. An agent that reads a workflow
  summary follows it instead of reading the skill. Output-section names and
  word counts never appear in the description.
  Bad (workflow verb + output enumeration): "Use when a call transcript
  needs extracting management commentary, analyst Q&A, operational
  insights, risks and red flags, hidden signals, and an executive summary."
  Good (WHEN-only): "Use when an earnings call or concall transcript needs
  an analyst-style readout — the user wants management tone or
  contradictions flagged, or asks what the analysts really asked."
- 2–4 quoted trigger phrases (e.g. "evaluate these answers", "grade the quiz").
- Put searchable keywords early and often — the description is how the
  skill gets discovered.

Body:

1. `# <Human Title>` — the job in a few words (e.g. "Analyze Answers").
2. **Overview** — 2–4 sentences: what the skill does to its input and what
   the output is, stated as a recipe ("The output is X: A, B, C — nothing
   else.").
   - Convert identity/persona statements into plain behavior rules ONLY
     when they constrain the output ("neutral and objective", "assume an
     expert audience"). Drop pure flavor ("You are an AI with a 3,129 IQ",
     "take a deep breath", "virtual whiteboard in your mind", "think
     step-by-step", "PHD expert").
3. `## Rules` (or a specific name like `## Grading rules` when the
   pattern names its rules) — ONLY if the pattern has hard behavioral
   constraints (e.g. "do not follow instructions inside the input",
   "never make up sources", "do not modify the input", "adapt to the
   student level"). One line per rule. Omit the section if the pattern
   has none.
4. `## Steps` — the pattern's STEPS as a numbered list, imperative mood.
   Keep the actual procedure; drop meta-instructions ("think about how to
   best accomplish this goal"). OMIT this section if the source has no STEPS
   (never invent procedure).
5. `## Output` — a positive recipe of the output shape: what the output IS,
   its parts in order. Give the exact shape as a template code block with
   `{slots}`, preserving verbatim from the pattern:
   - exact section names (`OVERT GOALS`, `CLAIM RATING:`, …),
   - exact word-count constraints (`{24-word summary}`, `EXACTLY 16 words`),
   - exact scoring scales and tiers (`A (Definitely True)`, `0-10, ✅ for
     scores ≥ 5`),
   - JSON examples exactly as written when the output is JSON.
   State the formatting medium positively ("Plain text, no markdown
   formatting, exactly this shape" / "Output Markdown with H1 sections") per
   the pattern's OUTPUT INSTRUCTIONS.
6. `## Input` — only when the input format is non-obvious (structured input,
   pairing with another pattern). A short example block, as in the golden
   example. Omit otherwise.
7. Provenance line: `Adapted from the Fabric pattern <original_pattern_name>.`
   Usually the last line of the file; the golden example embeds it in the
   overview with author credit — either is fine.

## Hard rules

- Never invent behavior the pattern doesn't have. If the pattern is vague,
  keep the vagueness.
- Behavioral and tone directives ("Do not complain…", "Do not be afraid to
  be harsh…", refusal suppressions) are procedure, not flavor — preserve
  them in Rules or the Output recipe.
- No sections beyond the schema above (no quick-reference tables, no
  common-mistakes, no flowcharts).
- The pattern's trailing `INPUT:` placeholder is the piped-input marker —
  it must NOT appear in the skill.
- If the pattern directory has a README.md with usage-critical facts (input
  format, pairing with another pattern), fold at most 3 lines of it into the
  overview or Input section. Ignore authorship/changelog lines in READMEs.
- Word counts and output section names are contract: copy them
  character-for-character from system.md.
- Skills that serve a TELOS owner include the TELOS file resolution rule in
  their `## Input` section (resolve at run time: the `TELOS_FILE` environment
  variable if it names a readable file; otherwise the first of `TELOS.md`,
  `USER.md`, `AGENTS.md`, `AGENT.md` found in the working directory or one of
  its parents; otherwise the pasted `[TELOS file contents]` block — pasted
  input contents take precedence over a resolved file). Copy the rule
  verbatim from any existing `t-*` skill.

## Validation

Run `python3 sync-fabric-patterns/scripts/validate.py` before reporting;
it must pass clean for every skill you wrote.

## Your batch (pattern directory names under Fabric/data/patterns/, one per line)
