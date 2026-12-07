---
name: extract-videoid
description: Use when a video ID has to be pulled out of a video URL (YouTube, Vimeo, and similar) so it can be passed on to another application or tool. Triggers: "extract the video id", "get the video ID from this URL", "pull out the video ID".
---

# Extract Video ID

Read a URL and return only the portion of it that identifies the video.
The output is the video ID by itself — nothing else.

Adapted from the Fabric pattern `extract_videoid`.

## Steps

1. Read the whole URL so you fully understand its components.
2. Find the portion of the URL that identifies the video ID.
3. Output just that video ID by itself.

## Output

The video ID by itself with NOTHING else included — no warnings, errors,
or notes, just the output.
