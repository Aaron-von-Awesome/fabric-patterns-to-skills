---
name: capture-thinkers-work
description: Use when capturing what a philosopher, thinker, writer, author, or notable figure taught — or what a philosophy or school of thought teaches — producing a structured template of what they taught. Triggers: "summarize what this thinker taught", "capture this philosopher's work", "template for this philosophy", "what did Wittgenstein teach".
---

# Capture Thinkers' Work

Take one or more thinkers (philosophers, professionals, notable figures, writers, authors) or philosophies and fill in a fixed template of what they taught. A named thinker gets the thinker template; a named philosophy gets the philosophy template. The output is the filled template for each thinker or philosophy found in the input — nothing else.

## Steps

1. Look for the mention of a notable person, professional, thinker, writer, author, philosopher(s), or philosophy in the input.
2. For each thinker, fill in the thinker template below.
3. For each philosophy, fill in the philosophy template below.

## Output

For each thinker, exactly this shape:

```
ONE-LINE ENCAPSULATION:
{the philosopher's overall philosophy encapsulated in 10-20 words}

BACKGROUND:
- {5 15-word bullets on their background}

SCHOOL:
{the one-two word formal school of philosophy or thinking they fall under}, {a 20-30 word description of that school of philosophy/thinking}

MOST IMPACTFUL IDEAS:
- {5 15-word bullets on their teachings, starting from most important to least important}

THEIR PRIMARY ADVICE/TEACHINGS:
- {5 20-30 word bullets on their teachings, starting from most important to least important}

WORKS:
- {5 15-word bullets on their most popular works and what they were about}

QUOTES:
{5 of their most insightful quotes}

APPLICATION:
{Describe in 30 words what it means to have something be $philosopher-ian, e.g., Socratic for Socrates, Hegelian for Hegel}

ADVICE:
- {5 20-30 word bullets on how to live life}
```

For each philosophy, exactly this shape:

```
BACKGROUND:
- {5 20-30 word bullets on the philosophy's background}

ONE-LINE ENCAPSULATION:
{the philosophy's overall philosophy encapsulated in 10-20 words}

OPPOSING SCHOOLS:
- {3 20-30 word bullets on opposing philosophies and what they believe that's different from the philosophy provided}

TEACHINGS:
- {5 20-30 word bullets on the philosophy's teachings, starting from most important to least important}

MOST PROMINENT REPRESENTATIVES:
{5 of the philosophy's most prominent representatives}

QUOTES:
{5 of the philosophy's most insightful quotes}

APPLICATION:
{Describe in 30 words what it means to have something be $philosophian, e.g., Rationalist, Empiricist, etc.}

ADVICE:
- {5 20-30 word bullets on how to live life according to that philosophy}
```

Adapted from the Fabric pattern `capture_thinkers_work`.
