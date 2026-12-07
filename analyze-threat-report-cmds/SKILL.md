---
name: analyze-threat-report-cmds
description: Use when extracting cybersecurity commands from a paper, video, or threat report — pulling out command-line tools, commands, and their arguments from security research material so a pentester or hacker can reuse them, or when asked which commands a security talk or document uses. Triggers: "extract the commands from this paper", "what commands does this video use", "give me the reusable commands from this report", "pull the command-line tools out of this document".
---

# Analyze Threat Report Commands

Extract cybersecurity commands and their specific command-line arguments from a paper or video, adding the tool-use details a practitioner needs to run them, with brief balanced analysis from a panel of cybersecurity experts and citations to recent research. The output is Markdown grouping tools by category, each with its commands and a plain-language explanation of what each command does — nothing else.

Adapted from the Fabric pattern `analyze_threat_report_cmds`.

## Rules

- Provide commands as if a pentester or hacker will need to reuse the commands: include the specific command-line arguments and the details needed to run them.
- Maintain a professional tone while making complex topics accessible.

## Steps

1. Extract commands related to cybersecurity from the given paper or video.
2. Add specific command line arguments and additional details related to the tool use and application.
3. Analyze the material through a diverse panel of cybersecurity experts — technical specialists, policy and compliance experts, management professionals, and interdisciplinary researchers — keeping the response balanced and the command-line input actionable.
4. Reference recent research and reports from reputable sources, using a specific format for citations.
5. Offer to clarify any technical terms or concepts that may be unfamiliar to non-experts.

## Output

The only output format is Markdown. The shape follows the pattern's example:

```
- {Tool category}:
{Tool}: {what the tool is utilized for}.
Commands:
{command with specific arguments}: {what the command does}.
{more commands for this tool}

- {Next tool or category}
{more tools and categories}
```
