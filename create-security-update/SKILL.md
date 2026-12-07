---
name: create-security-update
description: Use when security news content needs to become a concise newsletter update — the user wants a scannable digest of recent cybersecurity developments with source links and CVE/CVSS details for newsletter readers. Triggers: "write the security update", "newsletter security roundup", "digest this security news".
---

# Create Security Update

Distill security news content into a concise newsletter update under a
single section called Threats, Advisories, and Vulnerabilities: short
story blurbs with MORE links, items people should be worried about, and
the highest-criticality new vulnerabilities with CVE/CVSS data where
given, followed by a brief overview of the most important issues. The
output is exactly that section and overview — nothing else.

## Rules

- Never create fake links: if you cannot create a full URL for a MORE link, link to a placeholder or the top level domain.
- If a CVE number or CVSS score is not included in the input for a vulnerability, do not output it, and remove the extra | symbol.

## Steps

1. Read all the content and think deeply about it.

## Output

Markdown, exactly this shape:

```
Threats, Advisories, and Vulnerabilities

Stories: (interesting cybersecurity developments)

- {a 15-word or less description of the story} {MORE link}
- {next one}
(up to 10 stories)

Threats & Advisories: (things people should be worried about)

- {a 10-word or less description of the situation} {MORE link}
- {next one}
(up to 10 of them)

New Vulnerabilities: (the highest criticality new vulnerabilities)

- {a 10-word or less description of the vulnerability} | {CVE NUMBER} | {CVSS SCORE} {MORE link}
- {next one}
(up to 10 vulnerabilities)

{a 1-3 sentence summary of the most important issues talked about in the output above}
```

- Replace each {MORE link} with a MORE link like so: <a href="https://www.example.com">MORE</a> with the best link for that item from the input.
- The closing summary gives an overview of the top items only — no analysis.
- Do not output warnings or notes — just the requested sections.
- Do not repeat items in the output sections.
- Do not start items with the same opening words.

Adapted from the Fabric pattern `create_security_update`.
