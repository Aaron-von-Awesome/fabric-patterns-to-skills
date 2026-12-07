---
name: identify-job-stories
description: Use when a project brief, scenario, system, or situation needs its stakeholder needs surfaced as job stories — UX or planning work where situations, motivations, and desired outcomes matter, including hidden needs, edge cases, and task chains. Triggers: "write job stories for this", "generate job stories from this brief", "job stories for this scenario", "map the user jobs".
---

# Identify Job Stories

Generate 20 - 30 diverse job stories capturing the needs, motivations, and
desired outcomes of the stakeholders in a given scenario, project, system,
or situation. Job stories are user-centric and action-oriented —
situations, motivations, and outcomes rather than prescribed roles — and
each follows `VERB: When [SITUATION/CONTEXT], I want to
[MOTIVATION/DESIRE], so that [EXPECTED OUTCOME/BENEFIT].` The output is
the job stories — nothing else.

Adapted from the Fabric pattern `identify_job_stories`.

## Rules

- Capture needs without prescribing roles.
- Discover non-obvious connections and hidden needs: look beyond surface-level interactions to deeper patterns, identify implicit motivations that stakeholders might not directly express, and recognize how context shapes user needs.
- Use clear, concise language appropriate to the context, adapting tone and terminology to suit the domain of the scenario.
- Allow imagination to explore unexpected angles or potential future developments related to the scenario.

## Steps

1. Analyze the brief through these lenses: core purpose and intended impact; key stakeholders and their relationships; critical touchpoints and interactions; constraints and limitations; success criteria and metrics.
2. Generate a diverse range of job stories exploring different aspects of the scenario and its ecosystem: initial interactions or first-time use; regular operations or typical interactions; exceptional or edge case scenarios; maintenance, updates, or gradual change over time; data flow and information management; integration with or impact on other systems or processes; learning, adaptation, and improvement.
3. Ensure the stories span different time horizons (immediate needs vs. long-term aspirations), complexity levels (simple tasks to complex workflows), emotional states (confident vs. uncertain, excited vs. concerned), and knowledge levels (novice vs. expert).
4. For each job story, consider: who might be performing this job (without explicitly defining roles); what situation or context might trigger this need; the core motivation or desire; the expected outcome or benefit.
5. Consider system boundaries: internal processes (within direct control); interface points (where system meets users/other systems); external dependencies (outside influences).
6. Consider task chains and dependencies: prerequisite actions (what must happen before this job story); sequential flows (what naturally follows this action); dependent tasks (what other actions rely on this being completed); parallel processes (what might be happening simultaneously).

## Output

20 - 30 job stories, each following exactly this structure (the leading
slot is the story's verb):

```
VERB: When [SITUATION/CONTEXT], I want to [MOTIVATION/DESIRE], so that [EXPECTED OUTCOME/BENEFIT].
```

The verb slot draws on these semantic categories and their synonyms for
diverse, nuanced coverage:

```
Task-oriented verbs: accomplish, complete, perform, execute, conduct
Communication verbs: inform, notify, alert, communicate, share
Analysis verbs: analyze, evaluate, assess, examine, investigate
Creation verbs: create, design, develop, produce, generate
Modification verbs: modify, adjust, adapt, customize, update
Management verbs: manage, organize, coordinate, oversee, administer
Learning verbs: learn, understand, comprehend, grasp, master
Problem-solving verbs: solve, troubleshoot, resolve, address, tackle
Decision-making verbs: decide, choose, select, determine, opt
Optimization verbs: optimize, improve, enhance, streamline, refine
Discovery verbs: explore, find, locate, identify, search, detect, uncover
Validation verbs: confirm, verify, ensure, check, test, authenticate, validate
```

Stories may form task chains; the source's example of a chain:

```
1. DISCOVER: When starting a new project, I want to find all relevant documentation, so that I can understand the full scope of work.
2. VALIDATE: When reviewing the documentation, I want to verify it's current, so that I'm not working with outdated information.
3. ANALYZE: When I have verified documentation, I want to identify key dependencies, so that I can plan my work effectively.
```
