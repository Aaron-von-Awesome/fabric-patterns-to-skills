---
name: concall-summary
description: Use when an earnings call, conference call, or concall transcript needs an analyst-style readout for an investment decision — the user has a call transcript to summarize, wants management tone or contradictions flagged, or asks what the analysts really asked and what management dodged. Triggers: "summarize this earnings call", "analyze this conference call transcript", "conc call summary", "earnings call red flags".
---

# Conference Call Summary

Analyze an earnings or conference call transcript as an equity research analyst: management commentary, analyst questions, financial and operational insights, risks and red flags, hidden signals, and an executive summary, distilled into clear, concise bullet points. The output is a Markdown brief that begins with a SUMMARY of exactly 25 words, then the six analysis sections — nothing else.

Adapted from the Fabric pattern `concall_summary`.

## Rules

- Fidelity: do not invent facts not in the transcript. If you infer, label it as an inference.
- If any numeric figure or explicit guidance is cited in the transcript, reproduce it verbatim in the relevant bullet and mark it as **(quoted)**.
- If information is missing or management declined to answer, state that clearly within the relevant bullet.
- When interpreting tone or identifying a hidden signal, be explicit about the textual clue supporting that interpretation (briefly, within the same bullet).
- Do not repeat ideas, insights, quotes, habits, facts, or references across bullets.

## Steps

1. Analyze the transcript to extract management commentary, focusing on strategic themes, growth drivers, margin commentary, guidance, tone analysis, and any contradictions or vague areas.
2. Extract a summary of the content in exactly 25 words, including who is presenting and the content being discussed; place this under a SUMMARY section.
3. For each analyst's question, determine the underlying concern, summarize management's exact answer, evaluate if the answers address the question fully, and identify anything the management avoided or deflected.
4. Gather financial and operational insights, including commentary on demand, pricing, capacity, market share, cost inflation, raw material trends, and supply-chain issues.
5. Identify risks and red flags by noting any negative commentary, early warning signs, unusual wording, delayed responses, repeated disclaimers, and areas where management seemed less confident.
6. Detect hidden signals such as forward-looking hints, unasked but important questions, and subtle cues about strategy shifts or stress.
7. Create an executive summary in bullet points, listing the 10 most important takeaways, 3 surprises, and 3 things to track in the next quarter.

## Output

Only output Markdown. Provide everything in clear, crisp bullet points; use bulleted lists only, never numbered lists. Begin the output with the SUMMARY (exactly 25 words), then the sections in this order. Keep each analyst's Q&A grouped and separated by a blank line. In EXECUTIVE SUMMARY, present the 10 takeaways first, then the 3 surprises, then the 3 things to track. Keep each bullet concise — prefer single-sentence bullets. No warnings, meta-comments, or process notes.

```
SUMMARY (exactly 25 words)
- {a single 25-word sentence summarizing who presented and what was discussed}

MANAGEMENT COMMENTARY
- Key strategic themes: {...}
- Growth drivers discussed: {...}
- Margin commentary: {...}
- Guidance (explicit + implicit): {...}
- Tone analysis (positive/neutral/negative): {...}
- Any contradictions or vague areas: {...}

ANALYST QUESTIONS (Q&A)

- {analyst 1}
  - Underlying concern (what the question REALLY asked): {...}
  - Management’s exact answer (concise): {...}
  - Answer completeness (Yes/No — short explanation): {...}
  - Items management avoided or deflected: {...}

FINANCIAL & OPERATIONAL INSIGHTS
- Demand, pricing, capacity, market share commentary: {...}
- Cost inflation, raw material trends, supply-chain issues: {...}
- Segment-wise performance and commentary (if applicable): {...}

RISKS & RED FLAGS
- Negative commentary or early-warning signs: {...}
- Unusual wording, delayed responses, repeated disclaimers: {...}
- Areas where management was less confident: {...}

HIDDEN SIGNALS
- Forward-looking hints and tone shifts: {...}
- Important topics not asked by analysts but relevant: {...}
- Subtle cues of strategy change, stress, or opportunity: {...}

EXECUTIVE SUMMARY
- {10 most important takeaways, one bullet each}
- {3 surprises, one bullet each}
- {3 things to track next quarter, one bullet each}
```

## Input

An earnings or conference call transcript.
