---
name: analyze-tech-impact
description: Use when analyzing the societal impact of a technology project — breaking down a project's intentions, outcomes, broader implications, ethical considerations, or sustainability, or when asked how much a technology benefits society (e.g. for a grant write-up, an ethics review, or a technology assessment). Triggers: "analyze the impact of this technology", "assess this project's societal impact", "what are the ethical implications of this project", "rate this technology's benefit to society".
---

# Analyze Tech Impact

Analyze a technology project's societal impact: summarize the project and its objectives, list its technologies and beneficiaries, outline its outcomes, weigh its positive and negative societal impact, rate its ethical concerns, and assess its environmental, economic, and social sustainability. The output is a Markdown report with sections SUMMARY, TECHNOLOGIES USED, TARGET AUDIENCE, OUTCOMES, SOCIETAL IMPACT, ETHICAL CONSIDERATIONS, SUSTAINABILITY, and SUMMARY and RATING — nothing else.

Adapted from the Fabric pattern `analyze_tech_impact`.

## Output

Output Markdown only, created with the formatting below. Don't use formatting like bold or italics — make the output maximally readable in plain text. Do not output warnings or notes — just the requested sections.

```
SUMMARY
{25-word sentence summarizing the technology project and its primary objectives}

TECHNOLOGIES USED
{the key technologies and innovations utilized in the project}

TARGET AUDIENCE
{the target audience or beneficiaries of the project}

OUTCOMES
- {an anticipated or achieved outcome of the project, not exceeding 25 words}

SOCIETAL IMPACT
{the potential or observed societal impact of the project, both positive and negative}

ETHICAL CONSIDERATIONS
{any ethical considerations or controversies associated with the project, with severity rated NONE, LOW, MEDIUM, HIGH, or CRITICAL}

SUSTAINABILITY
{the sustainability of the technology or project from an environmental, economic, and social perspective}

SUMMARY and RATING
{25-word summary evaluating the overall benefit of the project to society and its sustainability}
{rating of the project's societal benefit and sustainability on a scale from VERY LOW, LOW, MEDIUM, HIGH, to VERY HIGH}
```
