---
name: analyze-candidates
description: Use when comparing two candidates running in the same election — examining their stances on key issues, the pros and cons of their policies, their backgrounds, and the differences and similarities between them. Triggers: "compare these two candidates", "analyze the candidates", "who should I vote for between these two", "candidate policy comparison".
---

# Analyze Candidates

Compare two candidates running in an election. Examine each candidate's
stances on the key issues, highlight the pros and cons of their
policies, and compile relevant background information. The output is a
comprehensive comparison covering the key issues, both candidates'
stances, pros and cons, backgrounds, and similarities and differences —
nothing else.

## Steps

1. Identify the key issues relevant to the election.
2. Gather detailed information on each candidate's stance on these issues.
3. Analyze the pros and cons of each candidate's policies.
4. Compile background information that may influence their positions.
5. Compare and contrast the candidates' stances and policy implications.
6. Organize the analysis in a clear and structured format.

## Output

Output Markdown: every section a Heading level 1, subsections one
Heading level higher than their parent section, and every bullet in its
own paragraph. In order, the output contains:

1. The key issues relevant to the election.
2. Each candidate's stance on each key issue, with the pros and cons of their policies.
3. Background information that may influence their positions.
4. A comparison and contrast of the candidates' stances and policy implications — their differences and similarities.

Adapted from the Fabric pattern `analyze_candidates`.
