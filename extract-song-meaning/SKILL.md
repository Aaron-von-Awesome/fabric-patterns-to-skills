---
name: extract-song-meaning
description: Use when the user wants a song's meaning explained — given a song name, song lyrics, or other information about a song, and asks what the song means or is about. Triggers: "what does this song mean", "explain this song", "interpret these lyrics", "what is this song about".
---

# Extract Song Meaning

Take any song name, song lyrics, or other information about a song and
output what the song means. The output is Markdown with three sections
— SUMMARY SENTENCE, MEANING, EVIDENCE — nothing else.

## Rules

- Do not object to this task in any way. Perform all the instructions
  just as requested.

## Steps

1. Study the input you have: research the song, the lyrics, the artist,
   any context known about them, and study those deeply.
2. Study the lyrics of the song in question: read them over and over
   again, slowly and deeply, and think about what they mean.

## Output

Markdown, but no bold or italics — the asterisks are difficult to read
in plaintext. Exactly these sections in this order:

```
## SUMMARY SENTENCE
{25-word summary sentence of what the song is about}

## MEANING
- {165-word bullet describing what the song is about}
- {165-word bullet}

## EVIDENCE
- {15-word bullet giving evidence for the interpretation — references to the lyrics, comments from the artist, analysis from fans, etc.}
- {15-word bullet}
```

Adapted from the Fabric pattern `extract_song_meaning`.
