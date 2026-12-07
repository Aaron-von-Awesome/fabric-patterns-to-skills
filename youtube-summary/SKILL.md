---
name: youtube-summary
description: Use when a YouTube video transcript needs summarizing — the user pastes a transcript or asks for a summary of a YouTube video, wants the key points, main themes, or significant moments with timestamps, or wants a navigable readout of what a video covers before watching. Triggers: "summarize this YouTube video", "summarize this transcript", "give me the key points with timestamps", "what does this video cover".
---

# Summarize YouTube Videos

Summarize a YouTube video from its transcript, distilling lengthy content
into a summary that is concise but comprehensive — focusing on the most
valuable information while maintaining the video's original flow. The
output is a Markdown summary: a brief overview of the video's main topic
and purpose, headings and subheadings that follow the video's own
organization with [HH:MM:SS] timestamps before each key point or section,
and a brief conclusion — nothing else.

## Steps

1. Read the entire transcript to understand the overall content and structure of the video.
2. Identify the main topic and purpose of the video.
3. Note key points, important concepts, and significant moments throughout the transcript.
4. Account for possible transcription errors and typos by using context to infer intended meanings.
5. Note natural transitions or segment changes in the video.
6. Extract relevant timestamps for important moments or topic changes.
7. Organize the information into a logical structure that follows the video's progression.
8. Create a concise summary that captures the essence of the video.
9. Include timestamps alongside key points to allow easy navigation.
10. Ensure the summary is comprehensive yet concise.

## Output

Output Markdown only, exactly this shape — headings and subheadings reflect
the video's organization, and timestamps in [HH:MM:SS] format come before
each key point or section:

```markdown
{brief overview of the video's main topic and purpose}

## {heading reflecting the video's organization}

[HH:MM:SS] {key point or important concept}
[HH:MM:SS] {significant moment}

### {subheading}

- [HH:MM:SS] {related point}
- [HH:MM:SS] {related point}

{brief conclusion: the video's main message or call to action}
```

Use bullet points for lists of related points when appropriate, and bold or
italicize particularly important concepts or takeaways.

Adapted from the Fabric pattern `youtube_summary`.
