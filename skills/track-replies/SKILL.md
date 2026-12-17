---
name: track-replies
description: "After submit: read hiring email, classify replies (receipt, rejection, invitation), book interviews fast, debrief calls and send the same-day follow-up. Triggers: 'check job replies', 'who invited me', 'interview debrief'."
version: 1.0.0
---

# After stage 8: replies, invitations, debriefs

Kit folder: `{{JAK_HOME}}` (curly braces still here = the repository root).

## Daily inbox pass

1. Search the inbox for each company in `data/applied.jsonl` (and for "application", "interview", "next steps", "unfortunately").
2. Classify each email and log it with `python scripts/log_apply.py --outcome <url> <status>`:
   - `confirmed` (confirmation email), `rejected`, `screen` (invitation to a call), `interview`, `offer`, `no-reply` after 28 days, `withdrawn`.
   - Only an email (or a real conversation) changes a status. A calendar slot is not a held conversation.
3. **Invitation = yes, same day.** Book the earliest good slot, write the time in the recruiter's time zone and yours, add it to the calendar.
4. A company writes "you applied to many roles": stop new applications there; reply once to name your 1-2 strongest roles.

## After each call (debrief, same day)

1. Facts only from a recording or notes: who, role, stage, what they asked, what you promised, next step and date.
2. Follow-up email in the same thread within hours: thank, one specific point from the call, the promised material, the next step.
3. Lessons: which question went badly, which proof was missing. Add the missing proof to the profile work list; update the recall answers if a forgotten fact came up.

## Metric

Count **held recruiter conversations** per week, with the number of submissions as the denominator. Show absolute numbers; small samples prove nothing.
