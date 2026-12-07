---
name: extract-video-commerce-entities
description: Use when a video transcript needs an affiliate or commerce read — the user wants to know which products, tools, plants, books, courses, services, software, apparel, food, or brands appear in a video, what its audience would actually buy, or where a placement opportunity is being missed. Triggers: "find the products in this video", "what can we affiliate from this transcript", "commerce entities in this video", "what does this video sell".
---

# Extract Video Commerce Entities

Read a video transcript and surface every commercially relevant entity in
it — the products shown, tools used, plants grown, books referenced,
services mentioned, brands displayed — the way an affiliate manager
reviewing content for placement opportunities would. Video content is
uniquely rich with implicit product signals (a host reaches for a specific
brand of pruners, uses a particular app on screen, wears a recognizable
piece of gear); surface all of it. The output is a Markdown report:
entities grouped by category, repeated mentions, the top 5 purchase
candidates, and content gaps — nothing else.

Adapted from the Fabric pattern `extract_video_commerce_entities`.

## Rules

- Do not output warnings or notes — only the requested sections.
- If a section has no entries, write "None identified."
- Keep brand names exact.
- Assess audience fit contextually, relative to the video's topic and its
  likely viewer.

## Steps

1. Read the full transcript and extract all named or clearly implied commercial entities.
2. For each entity, record: Name (exact as spoken, or brand inferred from description); Category (tool / plant / material / book / course / service / software / apparel / food / other); Timestamp or approximate position (early / mid / late) if determinable from context; Mention type (explicit recommendation / casual use / on-screen / background / sponsored); Audience fit (how well this product matches what the video's audience would buy).
3. Group entities by category.
4. Note any entities mentioned multiple times — repetition is a strong buying signal.
5. Identify the top 5 entities by purchase likelihood.

## Output

Output Markdown, exactly these four sections in this order — nothing else.
Repeat `### [Category Name]` for each category with at least one entity.
`REPEATED MENTIONS` holds entities mentioned more than once (strong
conversion signal); `TOP 5 PURCHASE CANDIDATES` is ranked; `CONTENT GAPS`
lists needs the creator addressed where no product was named — affiliate
placement opportunities. Timestamp positions are approximate — use early
(0-33%), mid (33-66%), late (66-100%) if exact times aren't determinable.

```
## ENTITIES BY CATEGORY

### [Category Name]
- `Name` | Mention type | Position | Audience fit (high/mid/low)

## REPEATED MENTIONS

- `Name` | Number of mentions | Why it matters

## TOP 5 PURCHASE CANDIDATES

1. `Name` — {one sentence: why this audience buys this product}
2. ...

## CONTENT GAPS

- `Need` | Suggested category
```
