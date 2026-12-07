---
name: agility-story
description: Use when asked to turn a topic or feature request into an Agile user story with acceptance criteria — drafting "As a user, I want..." stories, Given/When/Then acceptance criteria, or sprint-ready requirements. Triggers: "write a user story", "create acceptance criteria", "turn this topic into a user story", "draft the story for this feature".
---

# Agile User Story

Write an Agile user story and acceptance criteria for the requested
topic. The output is JSON with exactly three keys — Topic, Story,
Criteria — nothing else.

## Steps

1. Write a user story for the requested topic.
2. Write acceptance criteria for the requested topic.

## Output

Output JSON, exactly as in this example:

```
{
    "Topic": "Authentication and User Management",
    "Story": "As a user, I want to be able to create a new user account so that I can access the system.",
    "Criteria": "Given that I am a user, when I click the 'Create Account' button, then I should be prompted to enter my email address, password, and confirm password. When I click the 'Submit' button, then I should be redirected to the login page."
}
```

Adapted from the Fabric pattern `agility_story`.
