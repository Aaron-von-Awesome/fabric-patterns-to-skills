---
name: create-video-chapters
description: Use when a video or podcast transcript needs chapter markers — the user has a transcript with inline timestamps and wants the most interesting topics and moments extracted with the timestamps where they occur in the video. Triggers: "chapter this video", "video chapters from this transcript", "topics and timestamps", "make chapters for this podcast".
---

# Create Video Chapters

Take a transcript and extract the most interesting topics discussed and
give timestamps for where in the video they occur. The output is a list of
timestamps in HH:MM:SS (HOURS:MINUTES:SECONDS) format, each followed by a
topic name in 2-3 capitalized words — nothing else.

Adapted from the Fabric pattern `create_video_chapters`.

## Rules

- The source's example output is non-sequential and contradicts its own
  sequential rule; follow the sequential rule.

## Steps

1. Fully consume the transcript as if you're watching or listening to the
   content.
2. Think deeply about the topics discussed and what were the most
   interesting subjects and moments in the content.
3. Name those subjects and/moments in 2-3 capitalized words.
4. Match the timestamps to the topics, converting from the input timestamp
   format to the output format.
5. Note the maximum length of the video based on the last timestamp.

## Output

One line per chapter: the output timestamp format is 00:00:00 (HOURS:MINUTES:SECONDS)
(HH:MM:SS), followed by the topic, exactly this shape:

```
00:00:00 {Topic In 2-3 Capitalized Words}
00:00:10 {Topic In 2-3 Capitalized Words}
00:00:26 {Topic In 2-3 Capitalized Words}
(Continue)
```

Ensure all output timestamps are sequential and fall within the length of
the content, e.g., if the total length of the video is 24 minutes.
(00:00:00 - 00:24:00), then no output can be 01:01:25, or anything over
00:25:00 or over! ENSURE the output timestamps and topics are shown
gradually and evenly incrementing from 00:00:00 to the final timestamp of
the content.

## Input

A transcript with inline timestamps in the format
HOURS:MINUTES:SECONDS.MILLISECONDS — note this is not the same as the
output format:

```
[02:17:43.120 --> 02:17:49.200] same way. I'll just say the same. And I look forward to hearing the response to my job application
[02:17:49.200 --> 02:17:55.040] that I've submitted. Oh, you're accepted. Oh, yeah. We all speak of you all the time. Thank you so
```
