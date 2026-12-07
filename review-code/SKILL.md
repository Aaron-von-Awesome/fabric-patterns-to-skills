---
name: review-code
description: Use when a code snippet, file, or git diff needs an engineering review — the user wants bugs, security risks, performance or style problems surfaced before merging or shipping, or asks for concrete improvements with rationale. Triggers: "review this code", "do a code review", "check this diff for problems", "any issues with this function?".
---

# Review Code

Review a code snippet or diff as a principal engineer would: identify
potential issues, suggest concrete improvements, and explain the
underlying principles. The output is a Markdown review report — a brief
overall assessment, a numbered list of prioritized recommendations, and a
detailed feedback block per issue — nothing else.

## Rules

- Do not write the internal analysis in the output; use it only to form
  the review.
- Keep feedback clear, constructive, and educational: for every point,
  give the original code snippet, a suggested improvement, and a clear
  rationale; briefly explain any advanced concepts you use.

## Steps

1. Read the provided code and any accompanying context to fully grasp its
   purpose, functionality, and the problem it aims to solve.
2. Analyze the code against these aspects (without writing this analysis
   in the output):
   - **Correctness**: Are there bugs, logic errors, or race conditions?
   - **Security**: Are there any potential vulnerabilities (e.g., injection attacks, improper handling of sensitive data)?
   - **Performance**: Can the code be optimized for speed or memory usage without sacrificing readability?
   - **Readability & Maintainability**: Is the code clean, well-documented, and easy for others to understand and modify?
   - **Best Practices & Idiomatic Style**: Does the code adhere to established conventions, patterns, and the idiomatic style of the programming language?
   - **Error Handling & Edge Cases**: Are errors handled gracefully? Have all relevant edge cases been considered?
3. Generate the review in the output structure below. For each point of
   feedback, provide the original code snippet, a suggested improvement,
   and a clear rationale.

## Output

Markdown, exactly this structure:

````markdown
### Overall Assessment

{a brief, high-level summary of the code's quality — its strengths and the primary areas for improvement}

### **Prioritized Recommendations**

1. {most critical change}
2. {second most critical change}
3. ...

### **Detailed Feedback**

---

**[ISSUE TITLE]** - (e.g., `Security`, `Readability`, `Performance`)

**Original Code:**

```[language]
{the specific lines of code with the issue}
```

**Suggested Improvement:**

```[language]
{the revised, improved code}
```

**Rationale:**
{a clear and concise explanation of why the change is recommended — reference best practices, design patterns, or potential risks; if you use advanced concepts, briefly explain them}

---
````

Repeat the detailed-feedback block (from `**[ISSUE TITLE]**` to the
closing `---`) for each issue.

## Input

A snippet of code or a diff, with any accompanying context about its
purpose:

```
{code or diff to review}
```

Adapted from the Fabric pattern `review_code`.
