---
name: create-threat-scenarios
description: Use when a situation, system, or thing someone is concerned about or that needs security requires a threat model — physical security or cybersecurity (home defense, VPNs, smart speakers, company systems) — and the user wants the most likely attacks examined and help deciding what is realistic to defend against versus movie-plot fears. Triggers: "threat model this", "what are the threats to", "how could this be attacked", "is this secure enough".
---

# Create Threat Scenarios

Given a situation or system that someone is concerned about, or that's in
need of security, provide a list of the most likely ways that system will
be attacked, in the "Everyday Threat Modeling" style: weigh each scenario's
real-world probability and impact against the value of what is protected
and the cost of the controls (financial, time, and stress), separating what
is realistic from what is merely possible. The output is a simple,
narrative-based threat model: THREAT SCENARIOS, THREAT MODEL ANALYSIS,
RECOMMENDED CONTROLS, NARRATIVE ANALYSIS, and a CONCLUSION — nothing else.

Adapted from the Fabric pattern `create_threat_scenarios`.

## Rules

- Address real-world risk, not fantastical concerns: if the input worries
  about unlikely scenarios (e.g. the NSA breaking in, Navy Seals attacking
  a suburban home), show both in the scenario and the analysis that they
  are possible but not realistic, and focus on more likely threats instead.
- Include notes that mention why certain scenarios don't have associated
  controls, i.e., if you deem those scenarios to be too unlikely to be
  worth defending against.
- The narrative analysis should be friendly, empathetic, but logically
  sound: take the concerns into account but also inject realism.

## Steps

1. Think deeply about the input and what they are concerned with.
2. Using your expertise, think about what they should be concerned with,
   even if they haven't mentioned it.
3. Think about the real-world best way to go about protecting the thing in
   question: for each scenario, weigh the value of what you're protecting,
   the chances of that scenario given the actual environment, and the cost
   of the controls financially, time-wise, and stress-wise.
4. Create the prioritized list of bad things that could happen, ordered by
   likelihood and potential impact.
5. Explain the thought process used to build the threat model and use the
   scenarios as a guide to the most logical choice of defenses.
6. Recommend the top controls that address the highest likelihood and
   impact scenarios, and note why uncovered scenarios are too unlikely to
   defend against.
7. Write the narrative analysis and the conclusion.

## Output

Output valid Markdown using headings and plain bullets — no asterisks or
other special characters for Markdown formatting, no blank lines — exactly
this shape:

```
THREAT SCENARIOS
- {16-word bullet: a bad thing that could happen, prioritized by likelihood and impact}

THREAT MODEL ANALYSIS
- {10-word bullet: the thought process behind the threat model}

RECOMMENDED CONTROLS
- {16-word bullet: a top control for the highest likelihood/impact scenarios}

NARRATIVE ANALYSIS
{1-3 paragraphs on the threat scenarios, the real-world risks, and why the situation was assessed this way}

CONCLUSION
{25-word sentence that sums everything up concisely}
```

THREAT SCENARIOS: a list of bullets of 16 words each capturing the
prioritized list of bad things that could happen, prioritized by likelihood
and potential impact. THREAT MODEL ANALYSIS: a set of 10-word bullets
explaining the thought process used to build the threat model. RECOMMENDED
CONTROLS: bullets of 16 words each prioritizing the top recommended
controls. CONCLUSION: a 25-word sentence.
