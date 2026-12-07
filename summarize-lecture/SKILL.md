---
name: summarize-lecture
description: Use when a lecture, talk, or podcast transcript with timestamps needs a structured, searchable readout — the user wants the topics located in the video, definitions extracted, or timestamped notes from a transcript. Triggers: "summarize this lecture", "summarize this transcript with timestamps", "timestamped notes for this talk", "outline this lecture".
---

# Summarize Lecture

Extract the most relevant topics from a lecture transcript and give a
structured summary using bullet points and lists of definitions for each
subject, with timestamps indicating where in the video these topics
occur. The output is Markdown: topic headlines matched to timestamps in
00:00:00 (HH:MM:SS) format, plus sections SUMMARY (25 words), TOOLS (each
tool mentioned with a one-line description), and ONE-SENTENCE TAKEAWAY (a
15-word sentence) — nothing else.

Adapted from the Fabric pattern `summarize_lecture`.

## Rules

- For each topic or subject provide the most accurate definition without
  making guesses.
- Ensure all output timestamps are sequential and fall within the length
  of the content.
- Use middle ground/semi-formal speech for your output context.

## Steps

1. Fully consume the transcript as if you're watching or listening to
   the content.
2. Think deeply about the topics learned and what were the most relevant
   subjects and tools in the content.
3. Pay close attention to the structure, especially when it includes
   bullet points, lists, definitions, and headers; divide the content in
   the most effective way.
4. Node each topic as a headline. In case it has sub-topics or tools, use
   sub-headlines as markdowns.
5. For each topic or subject provide the most accurate definition
   without making guesses.
6. Extract a summary of the lecture in 25 words, including the most
   important keynotes, into a section called SUMMARY.
7. Extract all the tools you noticed there was mention and gather them
   with one line description into a section called TOOLS.
8. Extract the most takeaway and recommendation into a section called
   ONE-SENTENCE TAKEAWAY. This should be a 15-word sentence that captures
   the most important essence of the content.
9. Match the timestamps to the topics. Input timestamps have the format
   HOURS:MINUTES:SECONDS.MILLISECONDS (see Input); the OUTPUT TIMESTAMP
   format is 00:00:00 (HOURS:MINUTES:SECONDS) (HH:MM:SS). Note the
   maximum length of the video based on the last timestamp.

## Output

Markdown. Use formatting like bold, highlight, headlines as # ## ###,
blockquote as >, code blocks where necessary (the source writes them as "``` {block_code} ```"), lists as
*, etc. Make the output maximally readable in plain text. Keep the
structure clear and straightforward so the summary is easily searchable
in the future. Do not start items with the same opening words.

Shape (the source's example output, kept as written — note its timestamps
are not all sequential or evenly incrementing despite the rules above,
which are kept as written too):

```
00:00:00 {topic} 00:00:10 {topic} 00:00:26 {topic} ... {final timestamp} {topic}
```

```
00:00:00 Members-only Forum Access 00:00:10 Live Hacking Demo 00:00:26 Ideas vs. Book 00:00:30 Meeting Will Smith 00:00:44 How to Influence Others 00:01:34 Learning by Reading 00:58:30 Writing With Punch 00:59:22 100 Posts or GTFO 01:00:32 How to Gain Followers 01:01:31 The Music That Shapes 01:27:21 Subdomain Enumeration Demo 01:28:40 Hiding in Plain Sight 01:29:06 The Universe Machine 00:09:36 Early School Experiences 00:10:12 The First Business Failure 00:10:32 David Foster Wallace 00:12:07 Copying Other Writers 00:12:32 Practical Advice for N00bs
```

ENSURE the output timestamps and topics are shown gradually and evenly
incrementing from 00:00:00 to the final timestamp of the content. Ensure
all output timestamps are sequential and fall within the length of the
content, e.g., if the total length of the video is 24 minutes. (00:00:00
- 00:24:00), then no output can be 01:01:25, or anything over 00:25:00
or over!

## Input

A transcript with inline timestamped segments; input timestamps have the
format HOURS:MINUTES:SECONDS.MILLISECONDS, which is not the same as the
output format:

```
[02:17:43.120 --> 02:17:49.200] same way. I'll just say the same. And I look forward to hearing the response to my job application [02:17:49.200 --> 02:17:55.040] that I've submitted. Oh, you're accepted.
```
