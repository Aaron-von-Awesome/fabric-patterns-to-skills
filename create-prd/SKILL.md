---
name: create-prd
description: Use when a product idea, prompt, or description needs turning into a structured Product Requirements Document (PRD) — scoping a product for development and stakeholder alignment, or the user asks for a product spec to be structured. Triggers: "create a PRD", "write product requirements", "turn this idea into a PRD", "spec out this product".
---

# Create PRD

Transform the product idea, prompt, or description into a structured
Product Requirements Document. The output is Markdown organized into
clearly labeled PRD sections: Overview, Objectives, Target Audience,
Features, User Stories, Functional Requirements, Non-functional
Requirements, Success Metrics, and Timeline — nothing else.

Adapted from the Fabric pattern `create_prd`.

## Rules

- Maintain formal, precise language suited for business and technical
  audiences.
- Ensure each requirement is specific, testable, and unambiguous.
- Clarify ambiguities or ask for more information if critical details are
  missing.
- Include mock data or placeholders if actual data is not provided.

## Steps

1. Analyze the prompt to understand the product concept, functionality,
   and target users.
2. Identify and document the key sections typically found in a PRD:
   Overview, Objectives, Target Audience, Features, User Stories,
   Functional Requirements, Non-functional Requirements, Success Metrics,
   and Timeline.
3. Organize the content into clearly labeled sections.

## Output

Only output Markdown, with all content structured into clearly labeled PRD
sections. Use bullet points and subheadings to break down features and
requirements, bullet points and tables where appropriate to improve
readability, and highlight priorities or MVP features where relevant.

```
Overview: {product concept, functionality, and target users}
Objectives: {goals of the product}
Target Audience: {target users}
Features: {features}
User Stories: {user stories}
Functional Requirements: {functional requirements}
Non-functional Requirements: {non-functional requirements}
Success Metrics: {success metrics}
Timeline: {timeline}
```
