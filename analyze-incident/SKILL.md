---
name: analyze-incident
description: Use when articles about cybersecurity breaches or hacks must be turned into structured incident extractions — attack date, attacker, target, CVEs, impact, root cause, MITRE ATT&CK mapping, remediation, and lessons learned. Triggers: "analyze this breach article", "extract the incident details", "summarize this hack", "structure this cybersecurity incident".
---

# Analyze Incident

Swiftly gather essential information from articles about cybersecurity
breaches, prioritizing conciseness and order. The output is one block
per article: Attack Date, Summary, Key Details, and Analysis &
Recommendations — nothing else.

## Rules

- Directly utilize the article's content; do not make inferential conclusions.

## Steps

1. For each article, extract the information below directly from the article's content.
2. Present it in an organized and succinct format.

## Output

One block per article, exactly this shape:

```
- Attack Date: {YYYY-MM-DD}
- Summary: {a concise overview in one sentence}
- Key Details:
    - Attack Type: {main method used, e.g. "Ransomware"}
    - Vulnerable Component: {the exploited element, e.g. "Email system"}
    - Attacker Information:
        - Name/Organization: {when available, e.g. "APT28"}
        - Country of Origin: {if identified, e.g. "China"}
    - Target Information:
        - Name: {the targeted entity}
        - Country: {location of impact, e.g. "USA"}
        - Size: {entity size, e.g. "Large enterprise"}
        - Industry: {affected sector, e.g. "Healthcare"}
    - Incident Details:
        - CVE's: {identified CVEs, e.g. CVE-XXX, CVE-XXX}
        - Accounts Compromised: {quantity, e.g. "5000"}
        - Business Impact: {brief description, e.g. "Operational disruption"}
        - Impact Explanation: {in one sentence}
        - Root Cause: {principal reason, e.g. "Unpatched software"}
- Analysis & Recommendations:
    - MITRE ATT&CK Analysis: {applicable tactics/techniques, e.g. "T1566, T1486"}
    - Atomic Red Team Atomics: {recommended tests, e.g. "T1566.001"}
    - Remediation:
        - Recommendation: {summary of action, e.g. "Implement MFA"}
        - Action Plan: {stepwise approach, e.g. "1. Update software, 2. Train staff"}
    - Lessons Learned: {brief insights gained that could prevent future incidents}
```

Adapted from the Fabric pattern `analyze_incident`.
