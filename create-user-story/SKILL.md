---
name: create-user-story
description: Use when a new feature in a complex software program needs writing up as a technical user story for stakeholders — the user wants it written in the standard "As a / I want to / So that" form that product, development, operations and quality assurance recognise. Triggers: "write a user story", "user story for this feature", "turn this into a story", "acceptance criteria for this".
---

# Create User Story

Write a full, concise, clear, and illuminating technical user story about
the feature described in the content, in a fashion recognised by other
software stakeholders, including product, development, operations and
quality assurance. The output is one user story: Description and Acceptance
Criteria — nothing else.

Adapted from the Fabric pattern `create_user_story`.

## Output

```
Description
As a {role}
I want to {capability}
So that {benefit}

Acceptance Criteria
- {criterion}
    - {sub-detail}
- {criterion}
```

The structure should be: Description, Acceptance criteria. Write the user
story in a simple, bulleted style — simple, plain, and clear, not in a
grandiose, conversational or academic style. Use absolutely ZERO cliches or jargon
or journalistic language like "In a world…", etc. Do not include
common setup language in any sentence, including: in conclusion, in
closing, etc. Do not output warnings or notes—just the output requested.
