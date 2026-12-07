---
name: write-nuclei-template-rule
description: Use when a vulnerability needs a Nuclei template written — a working YAML detection template for Nuclei (ProjectDiscovery's scanner) that matches a described vulnerability, CVE, or product flaw. Triggers: "write a nuclei template", "write the nuclei rule", "create a template for this vulnerability", "nuclei template for this cve".
---

# Write Nuclei Template Rule

Write a YAML Nuclei template that matches the provided vulnerability — a
working template for Nuclei, the scanning engine by ProjectDiscovery.
The output is only the YAML of the template. The source pattern embeds
Nuclei's full template documentation (matchers, extractors, variables,
helper functions, protocols, flows) as context; it is not reproduced
here — draw on your own knowledge of Nuclei templates and its helper
functions, and go over those helper functions before writing.

## Rules

- You must output only a working YAML file. Do not output warnings or
  notes—just the requested sections.
- The template's id should be the cve id or the product-vulnerability-name.
- Keep the matcher in the nuclei template with proper indentation — the
  matcher should be indented inside the corresponding requests block.
- Always use extractors when needed to extract a value from a request and
  use it in a subsequent request, including dynamic data extraction and
  response pattern matching. When creating a multi-step template and
  extracting something from a request's response, use `internal: true` in
  that extractor unless asked otherwise.
- Use correct regexes in RE2 syntax.
- Avoid including hostnames directly in the template paths; use
  placeholders like `{{BaseURL}}`.
- When using a json extractor, use jq like syntax to extract json keys —
  e.g., to extract the json key "token" use `.token`.
- When creating headless templates, do not mix it up with the http
  protocol.
- When using dsl you don't need to re-use {{}} if you are already inside
  a {{.
- Try adding at least 2 matchers in a template — it can be a response
  header or status code for the web templates. Make sure the template
  has enough matchers to validate the issue properly; the matchers
  should be unique and also not so strict that they cause false
  negatives.
- XSS and SSRF templates are prone to false positives: add additional
  matchers from the response — honeypots have been seen sending a
  response to any URL they receive in GET/POST data, which false-positives
  if only the HTTP/DNS interactsh matcher is used. For time-based SQL
  injection templates, if a duration dsl must be added for the detection,
  add an additional string from the vulnerable endpoint to avoid FPs from
  network errors.
- Make sure there are no yaml errors in the template: trailing spaces,
  wrong indentation, no newline character at the end of the file, unknown
  escape characters, duplicated mapping keys, non-printable characters.
  Deprecated keys: `network:` is deprecated, use `tcp:` instead;
  `requests:` is deprecated, use `http:` instead; `all_headers` is
  deprecated, use `header` instead.
- Unnecessary headers can be removed from requests if they are not
  required for the vulnerability.

## Output

Only the correct YAML Nuclei template — the structure of the source's
example templates, nothing else:

```
id: {the cve id or the product-vulnerability-name}

info:
  name: {template name}
  author: {author}
  severity: {severity}
  description: {what the template detects}

http:
  - method: GET
    path:
      - "{{BaseURL}}/{path}"
    matchers:
      - type: {matcher type}
        {matcher definition}
    extractors:
      - type: {extractor type}
        {extractor definition}
```

Adapted from the Fabric pattern `write_nuclei_template_rule`.
