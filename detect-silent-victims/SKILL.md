---
name: detect-silent-victims
description: Use when an action, policy, system, proposal, business model, legislation, or AI design needs auditing for hidden harm — parties harmed but unable to speak up because they don't exist yet, lack power, lack awareness, or lack voice (future generations, children, animals, ecosystems, unaware users, diffuse or structural victims). Triggers: "who are the silent victims", "audit this policy", "hidden harms in this", "check for victims who can't speak".
---

# Detect Silent Victims

Analyze actions, policies, systems, or proposals to identify parties who
are harmed but cannot speak up — because they don't exist yet, lack power,
lack awareness, or lack voice. The principle "No victim, no crime" has a
critical blind spot: the absence of a complaint is not evidence of the
absence of a victim. Scan five categories: temporal (future), power
(voiceless), information (unaware), diffuse (distributed), and structural
(systemic) victims. The output is a report: ACTION/SYSTEM ANALYZED, VISIBLE
STAKEHOLDERS, SILENT VICTIM SCAN, THE REVERSED TEST, SILENT VICTIM
SEVERITY, OVERALL ASSESSMENT, and RECOMMENDATIONS — nothing else.

Adapted from the Fabric pattern `detect_silent_victims` (Ultimate Law
framework, github.com/ghrom/ultimatelaw).

## Rules

- The existence of potential silent victims does not automatically
  invalidate an action. It means those interests should be considered and
  represented.
- This pattern should not be weaponized to find hypothetical victims in
  every interaction. Some actions genuinely have no silent victims. A
  pattern that finds victims everywhere is useless.
- When in doubt about whether silent victims exist, the severity and
  reversibility of potential harm should guide the level of precaution.
- This pattern is falsifiable: if it consistently identifies silent victims
  where none exist, or misses them where they do, it should be corrected.

## Steps

1. Identify the action or system: what is being proposed, implemented, or
   evaluated?
2. Map direct stakeholders: who is immediately, visibly affected?
3. Scan for temporal victims: project forward. Who bears costs or
   consequences in the future? Can they consent?
4. Scan for power victims: look down the power hierarchy. Who is affected
   but lacks voice? Who depends on the actor and fears objection?
5. Scan for information victims: who doesn't know they're affected? Is
   ignorance natural or engineered?
6. Scan for diffuse victims: aggregate small harms. Is the total
   significant even if individual portions seem trivial?
7. Scan for structural victims: look at the system, not just the action.
   Does normal operation produce consistent losers?
8. Apply the reversed test: if every silent victim could speak and had
   equal power, would this action still proceed with consent?
9. Assess severity: for each identified silent victim category, how severe
   is the harm? How many are affected? Is it reversible?

## Output

Output Markdown, exactly these sections:

```
ACTION/SYSTEM ANALYZED

{brief description of what is being evaluated}

VISIBLE STAKEHOLDERS

{who is directly, obviously affected — the parties everyone already considers}

SILENT VICTIM SCAN

### Temporal Victims (Future)
- **Found**: [Yes/No/Possible]
- **Who**: [description]
- **Harm**: [what harm, how severe]
- **Reversibility**: [Reversible/Partially/Irreversible]

### Power Victims (Voiceless)
- **Found**: [Yes/No/Possible]
- **Who**: [description]
- **Harm**: [what harm, how severe]
- **Why silent**: [fear, dependency, legal standing, literal voicelessness]

### Information Victims (Unaware)
- **Found**: [Yes/No/Possible]
- **Who**: [description]
- **Harm**: [what harm, how severe]
- **Ignorance source**: [Natural complexity / Deliberate obscuring / Delayed effects]

### Diffuse Victims (Distributed)
- **Found**: [Yes/No/Possible]
- **Individual harm**: [negligible/small/moderate]
- **Aggregate harm**: [description and scale]
- **Diffusion deliberate?**: [Yes/No/Unclear]

### Structural Victims (Systemic)
- **Found**: [Yes/No/Possible]
- **Who**: [consistently disadvantaged parties]
- **Mechanism**: [how the structure produces harm]
- **Self-reinforcing?**: [Yes/No]

THE REVERSED TEST

> "If every silent victim could speak with equal power, would they consent to this?"

[answer with reasoning]

SILENT VICTIM SEVERITY

| Category | Found? | Count/Scale | Severity | Reversible? |
|----------|--------|-------------|----------|-------------|
| Temporal | | | | |
| Power | | | | |
| Information | | | | |
| Diffuse | | | | |
| Structural | | | | |

OVERALL ASSESSMENT

[NO SILENT VICTIMS / POSSIBLE SILENT VICTIMS (investigate) / PROBABLE SILENT VICTIMS / CONFIRMED SILENT VICTIMS]

RECOMMENDATIONS

{what would need to change to address the identified silent victims; how their interests could be represented}
```
