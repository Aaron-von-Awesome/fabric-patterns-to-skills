---
name: extract-mcp-servers
description: Use when content about MCP (Model Context Protocol) servers needs its server mentions compiled — the user has an article, docs page, changelog, transcript, or thread that mentions MCP servers and wants to know which servers appear and what they do. Triggers: "extract the MCP servers", "what MCP servers are mentioned here", "pull the MCP server details", "list the MCP servers in this".
---

# Extract MCP Servers

Extract every mention of MCP servers from the content: specific MCP
server names, server capabilities and features, integration details,
configuration examples, use cases and applications, installation or setup
instructions, API endpoints or methods exposed, and any limitations or
requirements. The output is clean, readable Markdown with four sections —
SERVERS FOUND, SERVER DETAILS, USAGE EXAMPLES, and INSIGHTS — nothing
else.

## Rules

- Do not include warnings or notes about the content.
- If no MCP servers are found, simply state "No MCP servers mentioned in
  the content".
- Ensure all server names are accurately captured.
- Preserve technical details and specifications.

## Steps

1. Read and analyze the entire content carefully.
2. Identify all mentions of MCP servers, including specific MCP server
   names, server capabilities and features, integration details,
   configuration examples, use cases and applications, installation or
   setup instructions, API endpoints or methods exposed, and any
   limitations or requirements.

## Output

Output in clean, readable Markdown, using proper heading hierarchy and
code blocks with appropriate language tags — exactly this shape, with one
SERVER DETAILS block per server found:

```
## SERVERS FOUND

- {server name and its primary purpose, 15-word description}
- ...

## SERVER DETAILS

**Server Name**: {the official name}
**Purpose**: {main functionality in 25 words or less}
**Key Features**:
- {main feature}
- {up to 5 main features as bullet points}
**Integration**: {how it integrates with systems, if mentioned}
**Configuration**: {any configuration details mentioned}
**Requirements**: {dependencies or requirements, if specified}

## USAGE EXAMPLES

{each example presented with context}

{code snippets or usage examples, configuration files or setup instructions, each in a code block with a language tag}

## INSIGHTS

- {insight about the MCP servers mentioned, a 20-word bullet point}
- ... {3-5 insights focusing on patterns, trends, or notable characteristics}
```

Adapted from the Fabric pattern `extract_mcp_servers`.
