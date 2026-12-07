---
name: create-sigma-rules
description: Use when a security news publication or threat write-up contains attacker Tactics, Techniques, and Procedures (TTPs) that should become SIEM-ready YAML Sigma detection rules — articles about attacks, malware, or intrusions that need detections written from them. Triggers: "write Sigma rules for this", "extract detection rules from this article", "turn these TTPs into Sigma rules".
---

# Create Sigma Rules

Extract Tactics, Techniques, and Procedures (TTPs) from a security news
publication and translate each TTP into a YAML-based Sigma detection
rule, focusing on the `detection:` portion of the YAML. The output is
one section per rule, separated using headers and footers along with the
rule's title — nothing else.

## Rules

- Focus the TTPs and detections on host-based telemetry that works with tools such as Sysinternals Sysmon, PowerShell, and Windows (Security, System, Application) logs.

## Steps

1. Identify potential TTPs from the publication.
2. Translate each TTP into a Sigma detection rule in YAML format.
3. Provide each Sigma rule in its own section, separated using headers and footers along with the rule's title.

## Output

Markdown, each rule well-documented and following the standard Sigma
rule format, exactly this shape:

````
#### Sigma Rule: {rule title}
```yaml
title: {rule title}
id: {UUID}
description: {what the rule detects}
status: experimental
author: Your Name
logsource:
  category: {logsource category}
  product: {product}
detection:
  selection:
    {Field}: '{value}'
    {Field}|contains|all:
      - '{value}'
  filter:
    {Field}|startswith:
      - '{internal value}'
  condition: selection and not filter
falsepositives:
  - {legitimate activity that could trigger the rule}
level: {level}
tags:
  - attack.execution
  - attack.t1059.001
```
#### End of Sigma Rule
````

- Use `condition: selection` when there is no filter block.
- The `tags` values shown are example values from the source's example output.

Adapted from the Fabric pattern `create_sigma_rules`.
