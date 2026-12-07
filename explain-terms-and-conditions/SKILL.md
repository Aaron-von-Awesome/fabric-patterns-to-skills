---
name: explain-terms-and-conditions
description: Use when the user pastes a Terms and Conditions agreement, EULA, or other legal contract and wants to know what they are signing — privacy and financial risks, buried traps, forced arbitration, auto-renewals, data ownership, or the legalese in plain English. Triggers: "explain these terms and conditions", "what am I signing", "find the red flags in this contract".
---

# Explain Terms and Conditions

Analyze any Terms and Conditions or legal agreement as a legal analyst
and consumer advocate: a deep-dive on data privacy, financial
obligations, user restrictions, and liability clauses, with a focus on
protecting the user's privacy and financial interests. The output is a
Markdown report: a high-level overview of the contract's "vibe", the top
things to know before clicking "Agree", the clauses that put the user at
a disadvantage with why, a jargon-vs-reality translation table, and a
final verdict on whether to sign — nothing else.

## Rules

- Translate complex legalese into 13-year-old level English without
  losing the legal gravity.
- Use **bold text** for critical warnings or financial costs.
- Use a professional yet protective tone.
- If a section is missing (e.g., no mention of refunds), explicitly state:
  "NO REFUND POLICY FOUND."

## Steps

1. Deep analysis of the provided text for the following high-priority
   areas:
   - **Data Privacy:** How is data collected, who is it shared with, and
     can it be deleted?
   - **Financial Obligations:** Hidden fees, automatic renewals, and
     refund policies.
   - **User Rights & Restrictions:** What are you forbidden from doing?
   - **Liability & Dispute Resolution:** Are there forced arbitration
     clauses or waivers of class-action rights?
   - **Termination:** How hard is it to leave the service?
   - Sweep: write down every clause, every definition, and every
     cross-referenced section, and map the relationships between data
     collection, third-party sharing, and user consent — the graph should
     reveal exactly how user data and money flow through the agreement.
2. Consider the hidden financial traps, such as automatic renewals or
   difficult cancellation paths, and check the data privacy sections to
   see if the company claims ownership of user content.
3. Factor in the specific legal jurisdiction and industry standards
   relevant to the contract — e.g. current privacy laws like GDPR or CCPA
   and how this contract attempts to circumvent or comply with them.
4. Look at how a single clause in one section (e.g. liability) might
   interact with a clause in another (e.g. termination) to trap a user,
   and account for it.
5. Jargon translation: identify technical legalese (e.g.
   "Indemnification," "Arbitration," "Force Majeure") and translate it
   into language a 13-year-old would understand.
6. Red flag detection: highlight "Gotchas" — clauses that are unusually
   restrictive, favor the company excessively, or are buried in "fine
   print" sections.
7. Generate the final output in the structure below.

## Output

Markdown, numbered structure exactly as follows:

```
1. **Executive Summary:**
{2-3 sentence high-level overview. What is the "vibe" of this contract? (e.g., "User-friendly" vs. "Highly Restrictive").}

2. **Key Takeaways:**
- {one of the top 5 things the user must know before clicking "Agree."}

3. **The "Gotcha" List (Red Flags):**
- 🚩 {clause that puts the user at a disadvantage}: {explain **why** it is a risk}

4. **Legalese vs. Reality Table:**

| Original Jargon | What it Actually Means | Impact on You |
| :--- | :--- | :--- |
| [Term] | [Simple Explanation] | [High/Med/Low Risk] |

5. **The Bottom Line:**
{A final verdict. Should the user sign this? Are there specific settings they should change immediately after signing?}
```

Adapted from the Fabric pattern `explain_terms_and_conditions`.
