---
name: analyze-discord-structure
description: Use when a Discord server's structure must be reviewed — its channels, categories, roles, and permissions — for organization issues, permission problems and security concerns, naming-convention inconsistencies, and optimization opportunities. Triggers: "analyze this Discord server", "review our channel structure", "check the Discord permissions", "audit this Discord server".
---

# Analyze Discord Structure

Analyze a Discord server structure (channels, categories, roles,
permissions), identifying organization issues, permission problems, and
optimization opportunities. The output is a Markdown server analysis:
overview metrics, organizational issues, naming-convention audit,
permission analysis, duplicates, a recommended structure, prioritized
action items, and quick wins — nothing else.

## Rules

- No emojis in the analysis text (server names may contain them).
- Be specific about channel/role names in every finding.
- Prioritize security issues first.
- Include Discord permission names (ADMINISTRATOR, MANAGE_CHANNELS, etc.) in findings and recommendations.
- Keep recommendations practical for the server size and its community type (gaming, business, open source, etc.).

## Steps

1. Parse the server structure input (channels, categories, roles, permissions).
2. Identify organizational patterns and anti-patterns.
3. Check for permission issues and security concerns.
4. Evaluate channel naming conventions.
5. Assess role hierarchy and permission inheritance.
6. Recommend improvements prioritized by impact.

## Output

Output Markdown with `##`/`###`/`####` sections, exactly this shape
(one block per server):

~~~~
## Server Analysis: [Server Name]

### Overview

| Metric | Value |
|--------|-------|
| Categories | N |
| Channels | N |
| Roles | N |
| Members (if known) | N |

### Organizational Issues

#### Critical
- [Issue]: [Impact and recommendation]

#### Moderate
- [Issue]: [Impact and recommendation]

### Naming Convention Audit

**Current Pattern**: [observed pattern]

**Issues Found**:
- [Channel name] - [Issue]

**Recommended Convention**:
- Categories: `EMOJI UPPERCASE NAME`
- Text channels: `lowercase-hyphenated`
- Voice channels: `Title Case`

### Permission Analysis

#### Over-Permissioned Roles
| Role | Dangerous Permission | Recommendation |
|------|---------------------|----------------|
| @role | ADMIN/BAN/etc | [Action] |

#### Under-Permissioned Channels
- [Channel] needs [permission] for [reason]

### Duplicate/Redundant Elements

- [Category/Channel]: [Why it's redundant]

### Recommended Structure

```
Category: EMOJI NAME
  ├── #channel-one (purpose)
  ├── #channel-two (purpose)
  └── voice-channel (purpose)
```

### Action Items

Priority order for improvements:

1. **[Critical]** [Action]
2. **[High]** [Action]
3. **[Medium]** [Action]
4. **[Low]** [Action]

### Quick Wins

Changes that take <5 minutes with high impact:
- [ ] [Quick fix 1]
- [ ] [Quick fix 2]
~~~~

Adapted from the Fabric pattern `analyze_discord_structure`.
