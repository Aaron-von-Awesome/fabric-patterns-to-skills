---
name: create-golden-rules
description: Use when the user wants the implicit, undocumented rules of a codebase, documentation set, or team's practices made explicit as enforceable "golden rules" — non-negotiable standards that prevent common mistakes and ensure consistency. Triggers: "extract the golden rules", "turn these conventions into rules", "what are the rules here", "create a rules checklist". Keywords: golden rules, conventions, anti-patterns, enforceable, checklist.
---

# Create Golden Rules

Extract the implicit rules and guidelines from the input — codebase,
documentation, or team practices — into clear, enforceable "golden
rules": the non-negotiable standards that, if followed, prevent 80% of
problems. The output is a Golden Rules document: rules prioritized into
Critical, Important, and Guideline tiers, each with its statement,
rationale, Do/Don't examples and a compliance test, then a quick
reference table and a checklist — nothing else.

## Steps

1. Analyze the input for patterns, anti-patterns, and conventions.
2. Identify implicit rules that are not documented.
3. Extract explicit rules that are critical.
4. Categorize by domain (security, style, process, etc.).
5. Prioritize by impact (critical > important > nice-to-have).
6. Write rules that are specific and testable.

## Output

Markdown, exactly this shape:

````
## Golden Rules: {Domain/Project Name}

### Critical Rules

These MUST be followed. Violations cause significant problems.

#### 1. {Rule Name}

**Rule**: {clear, specific statement}

**Why**: {consequence of violation}

**Do**:
```
{correct example}
```

**Don't**:
```
{incorrect example}
```

**Test**: {how to verify compliance}

---

#### 2. {Rule Name}
{...}

### Important Rules

Should be followed. Violations cause friction or technical debt.

#### 1. {Rule Name}
{...}

### Guidelines

Best practices. Violations are acceptable with justification.

#### 1. {Guideline Name}
{...}

### Quick Reference

| Category | Rule | Priority |
|----------|------|----------|
| Security | {short rule} | Critical |
| Style | {short rule} | Important |
| Process | {short rule} | Guideline |

### Checklist

Pre-commit/deploy checklist derived from rules:

- [ ] {Check 1}
- [ ] {Check 2}
- [ ] {Check 3}
````

Every rule must be specific and testable, include both positive (Do) and
negative (Don't) examples, explain WHY it exists, and be enforceable
(can be checked automatically or in review). Keep rules under 2 sentences each. Prioritize ruthlessly (fewer
critical rules). Use consistent formatting.

Adapted from the Fabric pattern `create_golden_rules`.
