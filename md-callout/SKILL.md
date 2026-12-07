---
name: md-callout
description: Use when text needs to become a markdown callout block (GitHub/Obsidian-style) — e.g. a passage for documentation, a README, or a caveat that should render as one of note, tip, important, warning, or caution. Triggers: "make this a callout", "turn this into a markdown callout", "wrap this as a note", "format as a callout".
---

# Markdown Callout

Determine which callout type is going to best identify the content you are
working with, then place the given text in the appropriate callout format.
The output is the chosen markdown callout and nothing else.

## Steps

1. Determine which callout type best identifies the content — select one that applies best:

```
> [!NOTE]
> This is a note callout for general information.

> [!TIP]
> Here's a helpful tip for users.

> [!IMPORTANT]
> This information is crucial for success.

> [!WARNING]
> Be cautious! This action has potential risks.

> [!CAUTION]
> This action may have negative consequences.

END OF CALLOUT OPTIONS
```

2. Take the given text and place it in the appropriate callout format.

## Output

Only the markdown callout itself — not a ```md container, just the
markdown, in exactly this shape:

```
> [!CHOSEN CALLOUT]
> The text I gave you goes here.
```

Adapted from the Fabric pattern `md_callout`.
