---
name: prepare-7s-strategy
description: Use when raw material about a company or organization — annual reports, public filings, research notes — needs to become structured briefing notes that feed strategic analysis (e.g. ahead of a 7S strategy exercise), or when organization facts must be organized for LLM processing instead of interpretation. Triggers: "prepare the 7S strategy briefing", "make briefing notes from this report", "structure these notes for strategy analysis".
---

# Prepare 7S Strategy Briefing

Compile a briefing document from source text about an organization, as
source material for later LLM strategic analysis. The output is a Markdown
briefing document: document metadata, an organization profile, strategic
elements, and market dynamics split into headwinds and tailwinds — nothing
else.

## Rules

- Focus on stated facts rather than interpretation.
- Make explicit connections between related elements and use clear,
  consistent terminology throughout.

## Steps

1. Capture document metadata: analysis period/date, currency
   denomination, locations and regions, data sources (e.g. Annual Report,
   Public Filings), document scope and limitations, last updated timestamp.
2. Capture the organization profile: industry position and scale; key
   business metrics (revenue, employees, facilities); geographic footprint;
   core business areas and services; market distinctions and
   differentiators; ownership and governance structure.
3. Capture strategic elements: core business direction and scope; market
   positioning and competitive stance; key strategic decisions or changes;
   resource allocation patterns; customer/market choices; product/service
   portfolio decisions; geographic or market expansion moves; strategic
   partnerships or relationships; response to market changes; major
   initiatives or transformations.
4. Capture market dynamics as Headwinds (industry challenges and pressures;
   market constraints; competitive threats; regulatory or compliance
   challenges; operational challenges) and Tailwinds (market opportunities;
   growth drivers; favorable industry trends; competitive advantages;
   supporting external factors).

## Output

A clean Markdown document using bullet points, exactly this shape:

```
## Document Metadata

- {analysis period/date}
- {currency denomination}
- {locations and regions}
- {data sources}
- {document scope and limitations}
- {last updated timestamp}

## Part 1: Organization Profile

- {fact}

## Part 2: Strategic Elements

- {fact}

## Part 3: Market Dynamics

### Headwinds

* {industry challenge, pressure, constraint, threat, or operational challenge}

### Tailwinds

* {market opportunity, growth driver, favorable trend, advantage, or supporting factor}
```

Style: use bullet points for discrete facts; expand significant points with
supporting details or examples; include specific metrics where available;
include brief supporting evidence or context for key strategic elements;
keep descriptions clear and precise but with enough detail for meaningful
analysis.

Adapted from the Fabric pattern `prepare_7s_strategy`.
