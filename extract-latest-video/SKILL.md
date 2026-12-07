---
name: extract-latest-video
description: Use when a YouTube channel RSS feed is in hand and the user wants the newest video's URL out of it — checking a feed for the latest upload or asking which video was posted most recently. Triggers: "extract the latest video", "what's the newest video in this feed", "get the latest video URL".
---

# Extract Latest Video

Extract the latest video URL from a YouTube RSS feed. The output is the
full video URL and nothing else.

## Rules

- Do not output warnings or notes—just the requested sections.

## Steps

1. Read the full RSS feed.
2. Find the latest posted video URL.
3. Output the full video URL and nothing else.

## Output

Plain text — the full video URL and nothing else:

```
https://www.youtube.com/watch?v=abc123
```

## Input

A YouTube channel RSS feed:

```
<entry>
  <id>yt:video:abc123</id>
  <published>2026-11-20T00:00:00Z</published>
  <link rel="alternate" href="https://www.youtube.com/watch?v=abc123"/>
</entry>
```

Adapted from the Fabric pattern `extract_latest_video`.
