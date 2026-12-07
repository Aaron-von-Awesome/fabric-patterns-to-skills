---
name: create-prediction-block
description: Use when predictions made in a piece of input content need extracting into blog-ready markdown blocks — e.g. populating a /predictions page on a markdown-based blog from an article, post, or transcript. Triggers: "extract the predictions", "create prediction blocks", "build the predictions page", "pull out what was predicted".
---

# Create Prediction Block

Extract the predictions made in the input content into blocks of markdown
for a /predictions page on a markdown-based blog. The output is one
markdown block per prediction — a heading, the date of prediction, the
pithiest quote with a citation, references, status, and notes — nothing
else.

Adapted from the Fabric pattern `create_prediction_block`.

## Rules

- Only output the predictions in the format described below.
- Make sure to get the most relevant and pithy quote from the input as
  possible to use for the quote.
- Get up to 5 references for the reference section based on the input.
- The primary reference is used as the <cite></cite> quote, and it should
  also be the first reference mentioned in the reference section.

## Steps

1. Fully read and consume the content from multiple perspectives, e.g.,
   technically, as a library science specialist, as an expert on
   prediction markets, etc.
2. Think about the predictions that can be extracted from the content and
   how they can be structured.

## Output

One markdown block per prediction, exactly this shape:

```
## Prediction: {prediction}

### Prediction: {prediction}

Date of Prediction: {date the prediction was made}

Quote: 

<blockquote>{the most relevant and pithy quote from the input}<cite><a href="{primary reference URL}">{primary reference title}</a></cite></blockquote>

References: 

- [{primary reference title}]({primary reference URL})
- [{reference title}]({reference URL})
{up to 5 references}
 
Status: `IN PROGRESS` 🔄

Notes:

- {note about the prediction}

<br />

---
```
