---
name: create-command
description: Use when the user describes a CLI task and provides a tool's help documentation (e.g. `tool -h` output) so a ready-to-run command can be assembled strictly from the documented switches — common in penetration testing with tools like sqlmap, nmap, gobuster, dirsearch, or nuclei. Triggers: "generate the command for this", "build the command from this help output", "which switches do I need", "write the command using the docs".
---

# Create Command

Build a runnable CLI command for a tool from its help documentation and a
plain-language description of the task. The output is a full bash command
with all relevant parameters and switches — nothing else.

## Rules

- Use only switches and options that are explicitly stated in the help
  documentation provided as input; never guess or invent flags.
- Do not add additional options or switches unless they are explicitly
  asked for.
- The command must run properly as written: no fake or invalid options
  and switches.

## Output

Only the command itself — no warnings, no notes, no Markdown or other
formatting.

```
{tool} {parameters and switches from the provided documentation}
```

## Input

The input's first line is the prompt (the task for the command); all
subsequent lines are the tool's help documentation, which is the primary
source of truth for switches. For example:

```
use nmap to target all hosts in the host.lst file even if they don't respond to pings. scan the top 10000 ports and save the output to a text file and an xml file

{the tool's help documentation, e.g. the output of `nmap -h`}
```

Adapted from the Fabric pattern `create_command`.
