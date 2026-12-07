---
name: summarize-newsletter
description: Use when an incoming newsletter issue needs a structured digest — the user pastes a newsletter and wants its meaningful content distilled and the coolest follow-up candidates called out, with links gathered. Triggers: "summarize this newsletter", "digest this newsletter issue", "what's worth following up in here".
---

# Summarize Newsletter

Extract the most meaningful, interesting, and useful content from an
incoming newsletter. The output is seven sections — NEWSLETTER:,
SUMMARY:, CONTENT:, OPINIONS & IDEAS:, TOOLS:, COMPANIES:, FOLLOW-UP: —
nothing else.

## Output

Clear, human-readable Markdown using only these headers, with bulleted
lists for all lists, exactly this shape:

```
NEWSLETTER: {newsletter name, issue number, and episode description}

SUMMARY: {20 word summary of the whole newsletter}
- {content summary bullet, 16 words or less}
- ...  (10 bullets)

CONTENT:
- {content summary bullet, 16 words or less}
- ...  (10 bullets)

OPINIONS & IDEAS:
- {opinion or idea expressed by the newsletter author}
- ...

TOOLS:
- {tool mentioned, with a link to its website and X (twitter)}
- ...

COMPANIES:
- {company mentioned, with a link to its website and X (twitter)}
- ...

FOLLOW-UP:
- {the coolest thing to follow up on based on the newsletter content, e.g. "Definitely check out that new project CrewAI because it's a new AI agent framework: $$LINK$$."}
- ...
```

Note: the source puts both the 20 word summary and 10 bullets in
SUMMARY:, and repeats 10 bullets in CONTENT: — both kept as written.

Adapted from the Fabric pattern `summarize_newsletter`.
