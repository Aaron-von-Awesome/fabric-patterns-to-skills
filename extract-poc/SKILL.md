---
name: extract-poc
description: Use when a security advisory, bug bounty report, or vulnerability write-up needs its proof of concept pulled out — the user wants the URL or command that reproduces and validates the vulnerability, or asks how to verify a reported vuln. Triggers: "extract the PoC", "get the proof of concept URL", "how do I verify this vulnerability", "pull the PoC from this report".
---

# Extract PoC

Take a submitted security or bug bounty report and extract its proof
of concept: the URL that can be run directly to verify whether the
vulnerability exists, preceded by the command that runs it. The output
is the runnable validation command line — nothing else.

## Steps

1. Take the submitted security/bug bounty report and extract the
   proof-of-concept URL from it.
2. Return the URL itself — one that can be run directly to verify if
   the vulnerability exists — plus the command to run it.

## Output

One command line: the command first, the PoC URL as its argument,
exactly the shape of these examples from the source:

```
curl "https://yahoo.com/vulnerable-example/backup.zip"
curl -X "Authorization: 12990" "https://yahoo.com/vulnerable-example/backup.zip"
python poc.py
```

Adapted from the Fabric pattern `extract_poc`.
