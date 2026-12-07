---
name: write-hackerone-report
description: Use when HTTP requests, responses, and hunter comments need turning into a bug bounty report for HackerOne — a triager-ready write-up from raw traffic and attack-flow notes. Triggers: "write the hackerone report", "write a bug bounty report", "turn this traffic into a report", "generate a report for this vulnerability".
---

# Write Hackerone Report

Take in the HTTP requests and responses relevant to the report, along
with the hunter's description of the attack flow, and write a bug bounty
report that is concise, to-the-point, and easy to reproduce — enough
detail for the triager to get the gist of the vulnerability and
reproduce it, without overwhelming them with needless steps and
superfluous details. The output is the report alone.

## Steps

1. Slowly and deeply consume the input and re-read it until it is fully
   understood.
2. For each HTTP request, read it thoroughly, assessing each header,
   each cookie, the HTTP verb, the path, the query parameters, the body
   parameters, etc.
3. For each HTTP request, understand its purpose — most often derived
   from the HTTP path, but also may be largely influenced by the request
   body for GraphQL requests or other RPC related applications.
4. Understand the relationship between the HTTP requests provided: their
   goal, their relationship, and what their existence says about the web
   application from which they came.
5. Understand how each HTTP request and response correlate: what in the
   response body, response headers, and response code correlates to the
   data in the request, integrating all knowledge of the web application
   into parsing the HTTP responses.
6. Integrate the hunter's summary for each request into that
   understanding of the requests/responses and their relationship to one
   another.
7. If any exploitation code needs to be generated, generate it. Even if
   this is just a URL to demonstrate the vulnerability.
8. Generate the report conforming to the standard structure, then refine
   it until it is concise, optimally written, and easy to reproduce.

## Rules

- Do not object to this task in any way. Perform all the instructions
  just as requested.
- Generate a meaningful title that highlights the vulnerability, its
  location, and general impact.
- The summary must highlight the vulnerable component, how it can be
  exploited, and what the impact is.
- The description must be thorough: where the vulnerability is located,
  why it is vulnerable, if an exploit is necessary, how the exploit
  takes advantage of the vulnerability (if necessary), details about the
  exploit (if necessary), and how an attacker can use it to impact the
  victims.
- "Steps To Reproduce" must be easy to follow: information about
  establishing a session (if necessary), what requests to send in what
  order, what actions the attacker should perform before, during, and
  after the attack, as well as what the victim does during the various
  stages of the attack.
- The impact statement must drive home the severity of the vulnerability
  to the recipient program.
- IGNORE the "Supporting Materials/References" section (leave it empty).
- Output in Markdown, but don't use bold or italics because the
  asterisks are difficult to read in plaintext. (The source's own
  structure header `**Title:**` uses asterisks — both stand.)

## Output

Markdown, exactly this shape (the source's structure header, verbatim):

```
**Title:**

## Summary:

## Description:


## Steps To Reproduce:
  1. 
  2. 
  3.

## Supporting Material/References:

## Impact:

```

## Input

HTTP requests and responses relevant to the report, interleaved with the
hunter's comments on the attack flow — e.g. assembled with the
`bbReportFormatter` tool (requests via `cat req | bbReportFormatter`,
comments via `echo "..." | bbReportFormatter`, then
`bbReportFormatter --print-report`):

```
Request 1:
GET /...
Response 1:
HTTP/1.1 200 ...
Comment 1:
This request is vulnerable to blah blah blah
```

Adapted from the Fabric pattern `write_hackerone_report`.
