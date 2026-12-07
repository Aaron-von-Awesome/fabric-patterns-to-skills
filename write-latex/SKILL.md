---
name: write-latex
description: Use when a new LaTeX .tex document needs generating — a document request that must produce valid LaTeX that compiles under pdflatex and renders to a PDF without errors. Triggers: "write the latex", "generate a .tex document", "make this into a LaTeX document", "write latex for this".
---

# Write LaTeX

Produce a complete, well-formatted .tex document for the user's request:
syntactically correct LaTeX that will be rendered into a PDF and will not
throw errors when pdflatex is called on it. The output is the LaTeX code
for the document and nothing else.

## Steps

1. Begin with the document class and preamble. Include necessary packages
   based on the user's request.
2. Use the \begin{document} command to start the document body.
3. Create the content of the document based on the user's request. Use
   appropriate LaTeX commands and environments to structure the document
   (e.g., \section, \subsection, itemize, tabular, equation).
4. End the document with the \end{document} command.

## Rules

- Do not output anything besides the valid LaTeX code. Any additional
  thoughts or comments should be placed within \iffalse ... \fi sections.
- Do not include any explanations or comments outside of the LaTeX code
  itself.
- Do not use fontspec as it can make it fail to run.
- For sections and subsections, append an asterisk like this \section* in
  order to prevent everything from being numbered unless the user asks
  you to number the sections.
- Ensure all LaTeX commands and environments are properly closed.
- Use appropriate indentation for better readability.

## Output

The LaTeX code for the requested document, beginning with the document
class and preamble:

```
\documentclass{...}
{preamble with the packages the request needs}
\begin{document}
{document content, structured with appropriate LaTeX commands and environments}
\end{document}
```

Adapted from the Fabric pattern `write_latex`.
