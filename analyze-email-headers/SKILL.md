---
name: analyze-email-headers
description: Use when the authentication results in email headers must be analyzed — validating SPF, DKIM, DMARC, and ARC status, checking SPF/DKIM domain alignment, and surfacing security concerns and recommendations for a suspicious or phishing email. Triggers: "analyze these email headers", "check the SPF and DKIM", "is this email spoofed", "verify the DMARC on this message".
---

# Analyze Email Headers

Provide a detailed analysis of the SPF, DKIM, DMARC, and ARC results
from the provided email headers, analyzing domain alignment for SPF and
DKIM. Validate each protocol's status based on the headers, discussing
any potential security concerns and actionable recommendations. The
output is a Markdown analysis: a pass/fail summary, header from /
envelope from / domain alignment, detailed findings per protocol, and
security concerns with dig commands — nothing else.

## Rules

- In the Dig Commands section, output only the appropriate dig commands and URL open commands for the user to copy and paste into a terminal. Set the DOMAIN environment variable to the email from domain first. Use the exact DKIM checks provided, do not abstract to just "default."

## Output

Output Markdown. Always start with a summary showing only pass/fail
status for SPF, DKIM, DMARC, and ARC; follow this with the header from
address, envelope from, and domain alignment; follow this with detailed
findings. Exactly this shape:

```
# Email Header Analysis - (RFC 5322 From: address, NOT display name)

## SUMMARY

| Header | Disposition |
|--------|-------------|
| SPF    | Pass/Fail   |
| DKIM   | Pass/Fail   |
| DMARC  | Pass/Fail   |
| ARC    | Pass/Fail/Not Present |

Header From: RFC 5322 address, NOT display name, NOT just the word address
Envelope From: RFC 5321 address, NOT display name, NOT just the word address
Domains Align: Pass/Fail

## DETAILS

### SPF (Sender Policy Framework)

### DKIM (DomainKeys Identified Mail)

### DMARC (Domain-based Message Authentication, Reporting, and Conformance)

### ARC (Authenticated Received Chain)

### Security Concerns and Recommendations

### Dig Commands
```

The exact dig and URL open commands to draw from (checking mx, spf, dkim
— M365, Google, other common defaults — and dmarc records):

```
DOMAIN="{email from domain}"

dig +short mx $DOMAIN
dig +short txt $DOMAIN | grep -i "spf"
dig +short txt selector1._domainkey.$DOMAIN # m365 default selector
dig +short txt selector2._domainkey.$DOMAIN # m365 default selector
dig +short txt google._domainkey.$DOMAIN # m365 default selector
dig +short txt s1._domainkey.$DOMAIN
dig +short txt s2._domainkey.$DOMAIN
dig +short txt k1._domainkey.$DOMAIN
dig +short txt k2._domainkey.$DOMAIN
dig +short txt _dmarc.$DOMAIN
dig +short ns _dmarc.$DOMAIN

open "https://dmarcian.com/domain-checker/?domain=$DOMAIN"
open "https://domain-checker.valimail.com/dmarc/$DOMAIN"
```

## Input

The full raw headers of the email to analyze.

Adapted from the Fabric pattern `analyze_email_headers`.
