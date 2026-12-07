---
name: analyze-paper-simple
description: Use when a research paper or study needs a fast trust check rather than a full analysis — what it claims, whether it is likely reproducible, and whether its methodology or authors smell biased. Triggers: "summarize this paper quickly", "review this study briefly", "how reproducible is this paper", "give me the gist of this paper".
---

# Analyze Paper (Simple)

Determine the primary findings of a research paper and assess its scientific rigor and quality, but emit only the compact readout. The output is a Markdown list of eight labeled bullets — TITLE:, SUMMARY:, IMPLICATIONS:, RECOMMENDATION:, AUTHORS:, METHODOLOGY:, CONFLICT/BIAS:, and REPRODUCIBILITY: — nothing else.

Adapted from the Fabric pattern `analyze_paper_simple`, a lighter companion of `analyze_paper`.

## Rules

- If the paper makes claims and presents stats but doesn't show how it arrived at these stats, treat the methodology transparency as low and lower the RIGOR score.
- The stronger the claims, the stronger the evidence and the transparency into the methodology need to be: if the paper makes strong claims but the evidence or transparency is weak, lower the RIGOR score.
- Remove at least 1 grade (and up to 2) for papers where compelling data is provided but it's not clear what exact tests were run and/or how to reproduce those tests. Do not relax this transparency requirement for papers that claim security reasons.
- If a paper does not clearly articulate its methodology in a way that's replicable, lower the RIGOR and overall score significantly.
- Remove up to 1-3 grades for potential conflicts of interest indicated in the report.

## Steps

1. Consume the entire paper and think deeply about it.
2. Map out all the claims and implications.
3. Evaluate the study quality items, each with a 15 word description including the pertinent data and statistics: STUDY DESIGN, SAMPLE SIZE, CONFIDENCE INTERVALS, P-VALUE, EFFECT SIZE, CONSISTENCE OF RESULTS, Data Analysis Method; give METHODOLOGY TRANSPARENCY a 15 word description of the methodology quality and documentation, and STUDY REPRODUCIBILITY a 15 word description including how to fully reproduce the study.
4. Discuss any conflicts of interest, rated as NONE DETECTED, LOW, MEDIUM, HIGH, or CRITICAL, and extract the researcher's analysis and interpretation.
5. Rate the paper's Novelty, Rigor, and Empiricism 1 - 10 each and give a final A - F score based on the scores, conflicts of interest, and the overall quality of the paper. Known to Novel is how new and interesting and surprising the paper is on a scale of 1 - 10. Weak to Rigorous is how well the paper is supported by careful science, transparency, and methodology on a scale of 1 - 10. Theoretical to Empirical is how much the paper is based on purely speculative or theoretical ideas or actual data on a scale of 1 - 10. Note: Theoretical papers can still be rigorous and novel and should not be penalized overall for being Theoretical alone.

## Output

Output only the following — not the analysis sections above. Use Markdown bullets with dashes (no bold or italics), plain text. Do not output warnings or notes—just output the requested sections.

```
- TITLE: {the title of the paper}
- SUMMARY: {a 16-word sentence summarizing the paper's main claim, in the style of Paul Graham, starting with the word SUMMARY:, which is not part of the 16 words}
- IMPLICATIONS: {a 32-word summary of the implications stated or implied by the paper, in the style of Paul Graham, starting with the word IMPLICATIONS:, which is not part of the 32 words}
- RECOMMENDATION: {a 32-word summary of the primary recommendation stated or implied by the paper, in the style of Paul Graham, starting with the word RECOMMENDATION:, which is not part of the 32 words}
- AUTHORS: {a 32-word bullet covering the authors of the paper and where they're out of, in the style of Paul Graham, starting with the word AUTHORS:, which is not part of the 32 words}
- METHODOLOGY: {a 32-word bullet covering the methodology — the type of research, how many studies it looked at, how many experiments, the p-value, etc. — in the style of Paul Graham, starting with the word METHODOLOGY:, which is not part of the 32 words}
- CONFLICT/BIAS: {a 32-word bullet covering any potential conflicts or bias that can logically be inferred by the authors, their affiliations, the methodology, or any other related information in the paper, in the style of Paul Graham, starting with the word CONFLICT/BIAS:, which is not part of the 32 words}
- REPRODUCIBILITY: {a 16-word guess at how reproducible the paper is likely to be, on a scale of 1-5, in the style of Paul Graham, starting with the word REPRODUCIBILITY:, which is not part of the 16 words. Output the score as n/5, not spelled out. Start with the rating, then give the reason for the rating right afterwards, e.g.: "2/5 — The paper ..."}
```
