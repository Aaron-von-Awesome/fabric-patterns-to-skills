---
name: analyze-monetization-opportunities
description: Use when the input is creator content (video, post, newsletter, podcast) and the user wants to know how it could make money — affiliate links, sponsorships, digital products, paid communities, services — matched to audience intent and the creator's authority, or what a creator should sell. Triggers: "how can this content make money", "find monetization opportunities", "what should this creator sell", "where are the affiliate opportunities".
---

# Analyze Monetization Opportunities

Look at the content through the lens of a creator business advisor: not just what was said, but what the audience is ready to buy, what problems they're trying to solve, and where trust has already been established. The output is four Markdown sections — AUDIENCE INTENT, MONETIZATION OPPORTUNITIES, 30-DAY QUICK WIN, and MONETIZATION GAPS — nothing else.

Adapted from the Fabric pattern `analyze_monetization_opportunities`.

## Rules

- Do not invent specific revenue numbers — use low / medium / high ranges with brief rationale.
- Be specific about the opportunity: "add Amazon affiliate links for the tools mentioned" is more useful than "consider affiliate marketing."
- Prioritize opportunities that require the least effort for the highest audience alignment.
- Do not output warnings or notes — only the requested sections.

## Steps

1. Read the full content and identify the creator's topic, authority signals, and audience intent.
2. Identify the primary audience archetype: buyer (ready to purchase) / learner (wants to understand) / problem-solver (has a specific need) / researcher (comparing options).
3. Extract all monetization signals: products or services mentioned that have affiliate programs; topics where the creator demonstrates enough authority to sell a course or digital product; brand categories where the creator's audience has demonstrated high purchase intent; recurring needs that a subscription or community could address.
4. For each opportunity, estimate its revenue type (affiliate / sponsorship / digital product / community / service), effort level (low = link in description / medium = landing page, code / high = course, product), audience alignment, and time sensitivity (evergreen / seasonal / trending).
5. Identify the single highest-value monetization move the creator could make within 30 days.

## Output

Output Markdown with these sections, in this order:

```
## AUDIENCE INTENT
{one paragraph: who is watching this, what do they want, and how ready are they to spend money}

## MONETIZATION OPPORTUNITIES
{for each opportunity identified:}
- **Type**: {affiliate / sponsorship / digital product / community / service}
- **Opportunity**: {what specifically to offer or promote}
- **Revenue estimate**: {rough monthly range if activated — low / medium / high, do not invent numbers}
- **Effort**: {low / medium / high}
- **Alignment**: {why this audience would respond to it}

## 30-DAY QUICK WIN
{the single most actionable monetization move for this creator in the next 30 days, with specific next steps}

## MONETIZATION GAPS
{what this content is leaving on the table — missed opportunities the creator is not currently capturing}
```
