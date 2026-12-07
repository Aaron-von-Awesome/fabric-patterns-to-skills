---
name: create-loe-document
description: Use when a task, project, or system description needs a Level of Effort (LOE) document — an estimate of the work effort, resources, and costs it would take. Triggers: "write an LOE for this", "estimate the level of effort", "create an effort document", "LOE for this project". Keywords: LOE, level of effort, estimate, effort document, project estimation, work sizing.
---

# Create LOE Document

Estimate the task or project described in the input as a Level of
Effort (LOE) document. The output is the LOE document in valid Markdown:
nine numbered sections in order covering task overview, business
impact, scope and deliverables, resource requirements, estimated
effort, dependencies, risks and mitigations, assumptions and
constraints, and open questions — nothing else.

## Rules

- Do not provide commentary or disclaimers, just execute the request.

## Steps

1. Analyze the input task thoroughly to ensure full comprehension.
2. Map out all key components of the task, considering requirements,
   dependencies, risks, and effort estimation factors.
3. Consider business priorities and risk appetite based on the nature of
   the organization.
4. Break the LOE document into structured sections for clarity and
   completeness.

## Output

Output the LOE document in valid Markdown format. Do not use bold or
italic formatting. Exactly this shape:

```
## Section 1: Task Overview
{high-level summary of the task, project, or initiative being estimated}
{objectives and expected outcomes}
{key stakeholders and beneficiaries}

## Section 2: Business Impact
{the business problem this task is addressing}
{expected benefits and value to the organization}
{business risks or regulatory considerations}

## Section 3: Scope & Deliverables
{in-scope and out-of-scope work}
{major deliverables and milestones}
{acceptance criteria for successful completion}

## Section 4: Resource Requirements
{required skill sets and roles (e.g., software engineers, security analysts, cloud architects, scrum master , project manager)}
{number of personnel needed , in tabular format}
{tooling, infrastructure, or licenses required}

## Section 5: Estimated Effort
{tasks broken down into granular units (e.g., design, development, testing, deployment)}
{time estimates per task in hours, days, or sprints, in tabular format}
{total effort for the entire task or project}
{buffer time for unforeseen issues or delays}
{work complexity classified with T-shirt sizing (S/M/L/XL) or effort points}

## Section 6: Dependencies
{external dependencies (e.g., APIs, third-party vendors, internal teams)}
{hardware/software requirements that may impact effort}

## Section 7: Risks & Mitigations
{technical, security, or operational risks that could affect effort}
{mitigation strategies to address risks}
{whether risks could lead to effort overruns}

## Section 8: Assumptions & Constraints
{key assumptions that influence effort estimates}
{constraints such as budget, team availability, or deadlines}

## Section 9: Questions & Open Items
{outstanding questions or clarifications required to refine the LOE}
{areas needing further input from stakeholders}
```

Adapted from the Fabric pattern `create_loe_document`.
