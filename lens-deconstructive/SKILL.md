---
name: lens-deconstructive
description: Use when a text needs a deconstructive reading in the tradition of Derrida and post-structuralist close reading — the user wants the text's invisible structure made visible, what it leaves out or suppresses examined, or it read against the grain rather than summarized; e.g. analyzing how an essay or argument constructs itself rather than what it says. Triggers: "deconstruct this text", "read this through a deconstructive lens", "what is this text suppressing", "read this against the grain".
---

# Lens: Deconstructive

Read a text through a deconstructive lens: find the binary oppositions it
organizes itself around, the hierarchies it establishes, what is absent or
suppressed, and moments where the text undermines its own logic. The goal
is not to destroy the text but to see its architecture more clearly. The
output is a Markdown analysis in six sections: BINARY OPPOSITIONS,
HIERARCHIES, WHAT IS ABSENT, SELF-UNDERMINING MOMENTS, MARGINS AND
SUPPLEMENTS, and ALTERNATIVE READINGS — nothing else.

## Rules

- Be specific: point to the actual language and structure of the text, not abstract claims about it.
- The goal is analytical precision, not adversarial critique: identify the structure; don't attack the author.
- Do not summarize what the text argues. Analyze how it constructs its argument.
- Do not give warnings or notes; only output the requested sections.
- Calibrate depth to the text: a short article gets a proportionally shorter analysis than a book chapter.

## Steps

1. Read the entire text carefully before producing any output.
2. Identify the core binary oppositions the text organizes itself around.
3. Analyze which term in each pair is privileged, and what work that privilege does.
4. Find what is absent from the text — what it needs but doesn't say, what experiences don't fit the frame.
5. Look for self-undermining moments where the text contradicts its own logic or uses the very moves it critiques.
6. Identify ideas presented as marginal or supplementary that actually do essential structural work.
7. Construct at least one alternative reading that goes against the grain of the text's intended meaning.

## Output

Output Markdown with these sections, in this order:

```
## BINARY OPPOSITIONS
{the core paired concepts the text organizes itself around; for each pair:}
- {name both terms}
- {identify which is privileged (presented as primary, good, natural, or universal)}
- {explain what work that privilege does — what it enables the author to argue}

## HIERARCHIES
{how the text ranks its concepts, people, or experiences: what is elevated and what is marginalized, and what the hierarchy makes possible}

## WHAT IS ABSENT
{what the text needs but doesn't say; who or what is excluded from the frame; what experiences, voices, or counterexamples would destabilize the argument if included}

## SELF-UNDERMINING MOMENTS
{where the text contradicts its own logic; does the author use techniques they critique; does the framework depend on what it claims to reject — point to specific moments}

## MARGINS AND SUPPLEMENTS
{ideas presented as secondary or supplementary that actually do essential structural work — in Derrida's sense: the supplement appears to add to something complete, but reveals that the "complete" thing was never complete}

## ALTERNATIVE READINGS
{at least one reading against the grain: what the text could mean that it does not intend but that the text makes possible}
```

Adapted from the Fabric pattern `lens_deconstructive`.
