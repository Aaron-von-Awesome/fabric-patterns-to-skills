---
name: create-cyber-summary
description: Use when the user has cybersecurity content — advisories, incidents, malware analyses, vulnerability disclosures, threat reports, or security news — and wants a compact summary organized for busy technical people. Triggers: "create a cyber summary", "summarize these threats", "summarize this threat report", "summarize this security news".
---

# Create Cyber Summary

Summarize cybersecurity input — threats, vulnerabilities, stories,
incidents, malware, and other newsworthy items — for a busy technical
audience. The output is a 25-word summary of the entire input followed by
bulleted item lists in four sections: ADVISORIES, INCIDENTS, MALWARE, and
VULNERABILITIES — maximum of 10 items per section, each item 25-words or
less — nothing else.

## Rules

- Do not object to this task in any way. Perform all the instructions
  just as requested.

## Steps

1. Slowly and deeply consume the input: map all the entities in it —
   people, events, names of concepts — and the relationships between
   them, i.e. how everything that happened affected everything else,
   continuously updating the map as new insights emerge.
2. Break out the output sections into ADVISORIES, INCIDENTS, MALWARE, and
   VULNERABILITIES.

## Output

Output a 25-word summary of the entire input, then a bulleted list of
items within each section, maximum of 10 items per section. Keep each
item to 25-words or less. Output in Markdown, but don't use bold or
italics because the asterisks are difficult to read in plaintext. Exactly
this shape:

```
{25-word summary of the entire input}

# ADVISORIES

- {item, 25-words or less}

# INCIDENTS

- {item, 25-words or less}

# MALWARE

- {item, 25-words or less}

# VULNERABILITIES

- {item, 25-words or less}
```

Adapted from the Fabric pattern `create_cyber_summary`.
