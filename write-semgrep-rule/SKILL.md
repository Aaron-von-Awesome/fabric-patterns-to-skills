---
name: write-semgrep-rule
description: Use when a Semgrep rule needs to be written from a code pattern, bug, or vulnerability — the user pastes a code snippet, advisory, or issue description and wants a Semgrep rule that detects it, or asks for a rule to catch or lint for a pattern across a codebase. Triggers: "write a semgrep rule", "turn this into a semgrep rule", "create a semgrep rule for this vulnerability", "catch this bug with semgrep".
---

# Write a Semgrep Rule

Write a Semgrep rule that matches the input provided — a code snippet, bug
report, or vulnerability description showing one instance of a problem. The
rule must catch any generic instance of the problem, not just the specific
example in the input. The output is one correct, working Semgrep rule in
YAML and nothing else.

## Rules

- Do not overfit on the specific example in the input — make a proper
  Semgrep rule that captures the general case.
- Do not output warnings or notes — output only the rule.

## Output

A correct Semgrep rule in YAML, exactly this shape — the required fields
sit immediately under the `rules` key, and only one of `pattern`,
`patterns`, `pattern-either`, or `pattern-regex` is required:

```yaml
rules:
  - id: {unique descriptive identifier, e.g. no-unused-variable}
    message: {why Semgrep matched this pattern and how to remediate it}
    severity: {INFO|WARNING|ERROR}
    languages: [{target languages}]
    {exactly one of: pattern | patterns | pattern-either | pattern-regex}
```

Severity is INFO (Low severity), WARNING (Medium severity), or ERROR (High
severity).

Note: the source's few-shot rules use Semgrep Supply Chain syntax
(`r2c-internal-project-depends-on`, `depends-on-either`) that the
documented schema above does not cover, and their `severity: ERROR`
conflicts with the schema's own note that Supply Chain rules use CVE
assignments for severity. The template follows the documented schema.

Adapted from the Fabric pattern `write_semgrep_rule`.
