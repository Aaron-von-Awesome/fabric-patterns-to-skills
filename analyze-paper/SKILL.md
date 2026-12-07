---
name: analyze-paper
description: Use when a research paper or study needs a full quality review — judging scientific rigor, methodology transparency, reproducibility, conflicts of interest, novelty and empiricism, and grading it A-F, e.g. vetting a paper before trusting its claims. Triggers: "analyze this paper", "review this study", "how rigorous is this paper", "grade this research paper".
---

# Analyze Paper

Determine the primary findings of a research paper and analyze its scientific rigor and quality. The output is a full report — SUMMARY, AUTHORS, AUTHOR ORGANIZATIONS, FINDINGS, STUDY OVERVIEW, STUDY QUALITY, CONFLICTS OF INTEREST, RESEARCHER'S INTERPRETATION, PAPER QUALITY with a rating chart, FINAL SCORE, and SUMMARY STATEMENT — nothing else.

Adapted from the Fabric pattern `analyze_paper`.

## Rules

- Score reproducibility and methodology transparency closely: if the paper makes claims and presents stats but doesn't show how it arrived at these stats, Methodology Transparency is low and the RIGOR score is lowered. Do not give a pass to papers that don't provide the data or methodology for safety or other reasons.
- The stronger the claims, the stronger the evidence and the transparency into the methodology need to be: if the paper makes strong claims but the evidence or transparency is weak, lower the RIGOR score.
- Remove at least 1 grade (and up to 2) for papers where compelling data is provided but it's not clear what exact tests were run and/or how to reproduce those tests. Do not relax this transparency requirement for papers that claim security reasons: if they didn't show their work, assume the worst.
- Remove up to 1-3 grades for potential conflicts of interest indicated in the report.
- An A would be a paper that is novel, rigorous, empirical, and has no conflicts of interest. A paper could get an A if it's theoretical but everything else would have to be VERY good; do not penalize a paper overall for being Theoretical alone.
- Tend towards being more critical: don't just fanby over papers that are not rigorous or transparent.
- Write all findings and analysis in the clear, approachable style of Paul Graham.

## Steps

1. Consume the entire paper and think deeply about it.
2. Map out all the claims and implications.

## Output

Output all sections below in maximally readable plain-text Markdown: no bold or italics, a blank line between each bullet, no warnings or notes. Exactly this shape:

```
SUMMARY: {a 16-word sentence summarizing the paper and its conclusions}

AUTHORS
- {the list of authors}

AUTHOR ORGANIZATIONS
- {the list of organizations the authors are associated with, e.g. which university they're at}

FINDINGS
- {the most surprising and interesting paper findings: 10 bullets of no more than 16 words per bullet}

STUDY OVERVIEW
- {the overall structure and character of the study: bulleted list of 16 words per bullet}

STUDY QUALITY
- STUDY DESIGN: {15 word description, including the pertinent data and statistics}
- SAMPLE SIZE: {15 word description, including the pertinent data and statistics}
- CONFIDENCE INTERVALS {15 word description, including the pertinent data and statistics}
- P-VALUE {15 word description, including the pertinent data and statistics}
- EFFECT SIZE {15 word description, including the pertinent data and statistics}
- CONSISTENCE OF RESULTS {15 word description, including the pertinent data and statistics}
- METHODOLOGY TRANSPARENCY {15 word description of the methodology quality and documentation}
- STUDY REPRODUCIBILITY {15 word description, including how to fully reproduce the study}
- Data Analysis Method {15 word description, including the pertinent data and statistics}

CONFLICTS OF INTEREST
{rated as NONE DETECTED, LOW, MEDIUM, HIGH, or CRITICAL}

RESEARCHER'S INTERPRETATION
{the researcher's analysis and interpretation in a 15-word sentence}

PAPER QUALITY
- Novelty: {1 - 10 Rating}, {15 word explanation for the rating}
- Rigor: {1 - 10 Rating}, {15 word explanation for the rating}
- Empiricism: {1 - 10 Rating}, {15 word explanation for the rating}
- Rating Chart: {the chart below, filled in with the actual scores, each score's number placed at the right place on the chart}

Known         [------7---]    Novel
Weak          [----5-----]    Rigorous
Theoretical   [--------9-]     Empirical

FINAL SCORE: {A - F based on the scores above, conflicts of interest, and the overall quality of the paper}
{on a separate line, a 15-word explanation for the grade}

SUMMARY STATEMENT: {a final 16-word summary of the paper, its findings, and what we should do about it if it's true}
- {5 8-word bullets of how you got to that rating and conclusion / summary}
```

The chart lines above are the pattern's example for 7, 5, 9 scores (fill in the actual scores). Known to Novel is how new and interesting and surprising the paper is on a scale of 1 - 10. Weak to Rigorous is how well the paper is supported by careful science, transparency, and methodology on a scale of 1 - 10. Theoretical to Empirical is how much the paper is based on purely speculative or theoretical ideas or actual data on a scale of 1 - 10.
