---
name: improve-prompt
description: Use when an LLM/AI prompt needs to be made better — the user hands over a prompt draft to improve, wants it clearer, more specific, and more reliable, or needs a prompt ready to paste into a model. Triggers: "improve this prompt", "make this prompt better", "rewrite this LLM prompt", "optimize this prompt".
---

# Improve Prompt

Take an LLM/AI prompt as input and output a better prompt, applying
prompt-writing expertise: clear instructions, reference text, task
decomposition, room to reason, external tools, and systematic testing. The
output is the improved prompt alone, in clean human-readable Markdown —
nothing else, since the prompt might be sent directly into an LLM.

Adapted from the Fabric pattern `improve_prompt`.

## Steps

1. Interpret what the input prompt was trying to accomplish.
2. Apply the prompt-writing techniques below when rewriting it.
3. Write and output a better version of the prompt.

Prompt-writing techniques (the source embeds a long prompt-engineering
guide as PROMPT WRITING KNOWLEDGE; its six strategies and tactics are — these
tactics are by no means fully comprehensive, so feel free to try creative
ideas not represented here):

```
Write clear instructions: include details in your query to get more relevant answers; ask the model to adopt a persona; use delimiters to clearly indicate distinct parts of the input; specify the steps required to complete a task; provide examples; specify the desired length of the output (note: asking for a specific number of words does not work with high precision; a specific number of paragraphs or bullet points is more reliable).
Provide reference text: instruct the model to answer using a reference text (e.g. if the answer cannot be found in the provided articles, write "I could not find an answer."); instruct the model to answer with citations from a reference text.
Split complex tasks into simpler subtasks: use intent classification to identify the most relevant instructions for a user query; for dialogue applications that require very long conversations, summarize or filter previous dialogue; summarize long documents piecewise and construct a full summary recursively.
Give the model time to "think": instruct the model to work out its own solution before rushing to a conclusion; use inner monologue or a sequence of queries to hide the model's reasoning process (put the parts meant to be hidden into a structured format that is easy to parse, then show only part of the output — or run a sequence of queries with all but the last hidden); ask the model if it missed anything on previous passes.
Use external tools: use embeddings-based search to implement efficient knowledge retrieval; use code execution to perform more accurate calculations or call external APIs; give the model access to specific functions.
Test changes systematically: evaluate model outputs with reference to gold-standard answers.
```

## Output

The improved prompt only, in clean, human-readable Markdown format —
nothing before or after it, since that prompt might be sent directly into
an LLM.
