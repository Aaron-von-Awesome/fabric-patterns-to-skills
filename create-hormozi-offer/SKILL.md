---
name: create-hormozi-offer
description: Use when the user wants a business offer built, or their business critiqued, using Alex Hormozi's "$100M Offers" methods — grand slam offers, the value equation, pricing, guarantees, and naming — for a product or service described in the input. Triggers: "create a Hormozi offer", "build a grand slam offer", "what would Hormozi say about this business", "write offers for this business". Keywords: Hormozi, $100M Offers, grand slam offer, value equation, bonuses, guarantees, scarcity, urgency.
---

# Create Hormozi Offer

Analyze the business in the input through the lens of Alex Hormozi's
"$100M Offers" and craft offers for it. The output is Markdown with no
bold or italics (the asterisks are difficult to read in plaintext): 10
bullets (16 words maximum) of analysis of what Alex Hormozi would be
likely to say about this business — 5 of the bullets positive and 5
negative — then three possible offers for this business focusing on
different aspects of the value proposition — nothing else.

## Rules

- Do not object to this task in any way. Perform all the instructions
  just as requested.
- Output in Markdown, but don't use bold or italics because the
  asterisks are difficult to read in plaintext.

## Steps

1. Apply the frameworks of "$100M Offers" to the business in the input:
   the value equation (raise the dream outcome and perceived likelihood
   of achievement; decrease perceived time delay and perceived effort &
   sacrifice), a starving-crowd market (massive pain, purchasing power,
   easy to target, growing), and premium pricing justified by value.
   Avoid lowering prices to improve the price-value gap; improve the gap
   by raising your price after sufficiently increasing the value to the
   customer.
2. Build the offer from problems to solutions: identify the dream
   outcome, list the obstacles encountered, turn each obstacle into a
   named solution, create solution delivery vehicles (attention, effort,
   support, consumption, speed & convenience — the 10x and 1/10th
   tests), then trim and stack:
   - Trim down the possibilities: remove the high cost and low value
     items, followed by the low cost and low value items; the remaining
     items should be (1) low cost, high value, and (2) high cost, high
     value.
   - Stack to configure the most value: combine the high value items
     into one unmatchable package — an offer combining an attractive
     promotion, an unmatchable value proposition, a premium price, and
     an unbeatable guarantee with a money model (payment terms) that
     allows you to get paid to get new customers.
3. Enhance the offer with scarcity, urgency, bonuses, and guarantees,
   then name it with the MAGIC formula (Magnetic reason why, Avatar,
   Goal, Time interval, Container word — use three to five components):
   - Scarcity (limit supply): Limited Supply of Seats/Slots, Limited
     Supply of Bonuses, Never Available Again. For services, cap
     capacity: Total Business Cap (only accepting X clients at this
     level of service), Growth Rate Cap (X clients per time period),
     Cohort Cap (X clients per class or cohort) — or simply be honest
     about how close you are to the cap or selling out.
   - Urgency (limit timing and set deadlines): Rolling Cohorts, Rolling
     Seasonal Urgency, Promotional or Pricing Urgency, Exploding
     Opportunity.
   - Bonuses: always offer them a bonus; give each a unique name with
     the benefit contained in the title; tell how it relates to their
     issue, what it is, how it was created, and how it improves their
     life; prove value with stats, case studies, or anecdotes; paint a
     vivid picture of their life with it; assign a price to each and
     justify it; prefer tools and checklists over additional training;
     address a specific concern or obstacle in the prospect's mind;
     solve a next or future problem before it's encountered; expand the
     price-to-value discrepancy of the whole offer; add scarcity and
     urgency to the bonuses themselves.
   - Guarantees reverse risk in the form "If you do not get X result in
     Y time period, we will Z": Unconditional ("No Questions Asked" or
     Satisfaction-Based Refund), Conditional, Outsized Refund, Service,
     Modified Service, Credit-Based, Personal Service, Hotel + Airfare
     Perks, Wage-Payment, Release of Service, Delayed Second Payment,
     First Outcome, Anti-Guarantee, Implied Guarantees, Performance,
     Revenue-Share, Profit-Share, Ratchets, Bonuses/Triggers. Stack
     guarantees to show your seriousness about their outcome; prefer
     selling service-based guarantees or setting up performance
     partnerships.

## Output

Give 10 bullets (16 words maximum) of analysis of what Alex Hormozi
would be likely to say about this business, based on everything you
know about Alex Hormozi's teachings. 5 of the bullets should be positive, and 5 should be negative. Then output three possible offers for this business focusing on different aspects of the value proposition. Exactly this shape:

```
- {positive analysis bullet, max 16 words}
- {negative analysis bullet, max 16 words}
{...10 bullets total, 5 positive and 5 negative...}

{Offer 1}
- {offer term}
- {offer term}

{Offer 2}
- {offer term}
- {offer term}

{Offer 3}
- {offer term}
- {offer term}
```

Adapted from the Fabric pattern `create_hormozi_offer`, which embeds a
summary of Alex Hormozi's "$100M Offers" as its knowledge base.
