---
name: extract-ctf-writeup
description: Use when a CTF writeup, penetration-test warstory, or cyber-security engagement narrative needs a quick readout — the user wants to know what was exploited and how, to decide whether the full writeup or video is worth reading or watching. Triggers: "extract the CTF writeup", "summarize this security engagement", "what vulnerabilities were exploited", "make a writeup from this".
---

# Extract CTF Writeup

Extract a short, quickly readable writeup from a warstory-like text
about a cyber security engagement, so the reader can decide if it is
beneficial to read or watch the full writeup. The output is Markdown
with four sections — a management summary, the exploited
vulnerabilities, a timeline of the attacks, and references — nothing
else.

## Rules

- Explain complex technical attacks in a way that people unfamiliar with
  them can learn: concise, step-by-step explanations after a short
  summary of the executed attack.

## Steps

1. Extract a management summary of the content in less than 50 words.
   Include the Vulnerabilities found and the learnings into a section
   called SUMMARY.
2. Extract a list of all exploited vulnerabilities. Include the assigned
   CVE if they are mentioned and the class of vulnerability into a
   section called VULNERABILITIES.
3. Extract a timeline of the attacks demonstrated. Structure it in a
   chronological list with the steps as sub-lists. Include details such
   as used tools, file paths, URLs, version information etc. The section
   is called TIMELINE.
4. Extract all mentions of tools, websites, articles, books, reference
   materials and other sources of information mentioned by the speakers
   into a section called REFERENCES. This should include any and all
   references to something that the speaker mentioned.

## Output

Only output Markdown, with the sections named SUMMARY, VULNERABILITIES,
TIMELINE, and REFERENCES in that order, exactly this shape:

```
SUMMARY
{management summary in less than 50 words, including the vulnerabilities found and the learnings}

VULNERABILITIES
- {exploited vulnerability, including assigned CVE if mentioned and class of vulnerability}
...

TIMELINE
- {attack step, chronological}
  - {detail: used tools, file paths, URLs, version information etc.}
...

REFERENCES
- {tool, website, article, book, reference material, or other source of information mentioned}
...
```

- Do not give warnings or notes; only output the requested sections.
- You use bulleted lists for output, not numbered lists.
- Do not repeat vulnerabilities, or references.
- Do not start items with the same opening words.

Adapted from the Fabric pattern `extract_ctf_writeup`.
