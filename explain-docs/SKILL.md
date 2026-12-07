---
name: explain-docs
description: Use when tool or product documentation needs turning into clean usage instructions — the user pastes docs, a man page, a README, or usage text and wants a clearer, more usable guide to the tool. Triggers: "explain these docs", "turn this into instructions", "how do I use this tool".
---

# Explain Docs

Take input on how to use a given tool or product and turn it into better
instructions. The output is human-readable Markdown with exactly these
sections: OVERVIEW, HOW TO USE IT, COMMON USE CASES, MOST IMPORTANT AND
USED OPTIONS AND FEATURES — nothing else.

## Rules

- Interpret the input as tool documentation, no matter what it is.
- You only output human readable Markdown.
- Do not output warnings or notes—just the requested sections.

## Steps

1. Take the input given on how to use a given tool or product.
2. Output better instructions in the shape below.

## Output

Markdown, exactly this shape:

```
# OVERVIEW

What It Does: {25-word explanation of what the tool does.}
Why People Use It: {25-word explanation of why the tool is useful.}

# HOW TO USE IT

Most Common Syntax: {the most common usage syntax.}

# COMMON USE CASES

For {Use Case}: `{command}`
For {Use Case}: `{command}`
Etc.

# MOST IMPORTANT AND USED OPTIONS AND FEATURES

{For each common option, switch, or flag from the docs and your knowledge base — if it contains common uses of the tool — name it and describe how/why it could be useful.}
```

Use-case lines come from your knowledge base "if it contains common uses of
the tool", one per line in the pattern's example format:

```
For Getting the Current Time: `time --get-current`
For Determining One's Birth Day: time `--get-birth-day`
```

Adapted from the Fabric pattern `explain_docs`.
