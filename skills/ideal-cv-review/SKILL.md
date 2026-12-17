---
name: ideal-cv-review
description: "Stage 5: compare your CV with the ideal-candidate template of its archetype and walk the recall checklist so the human remembers forgotten experience. Triggers: 'compare with ideal candidate', 'what did I forget', 'ideal CV review'."
version: 1.0.0
---

# Stage 5: ideal-candidate review (find forgotten experience)

Kit folder: `{{JAK_HOME}}` (curly braces still here = the repository root).

Each of the 21 archetypes has a template `templates/ideal-cv/NN-<slug>.md` with three parts: form rules, a recall checklist of 17-24 questions, and a complete CV of a **fictional** strong candidate. The fictional CV is the market bar and the shape; it is never a source of facts.

## Steps (human plus agent, about 20 minutes per archetype, once)

1. Open the template for the archetype from the shortlist row (`template` field).
2. Agent reads the human's current CV and profile, then goes through the recall checklist **one question at a time** and asks the human. Short answers are fine; the agent writes them to `my/recall/NN-<slug>.md` with the question number.
3. For every answer, mark one of three:
   - **have** (provable: a link, document or person) = move the fact into `my/profile.json`;
   - **partial** (true but no number or no proof yet) = note what proof is missing;
   - **gap** = not true today. Never write it into a CV.
4. Agent compares the human's CV line by line with the ideal CV and lists: sections or bullet shapes the ideal CV has and the human's CV lacks, and lines in the human's CV that the ideal CV would not spend space on.
5. Output a short gap table: question, status, what to add, what proof is missing. Then a "close in 30 days" list: 2-3 gaps that real work (a pilot, a public write-up, a merged PR) could close.
6. Rebuild `my/cv/<archetype>.md` in the ideal CV's shape from the updated profile.

## Rules

- Tags like `[Q5 open]` show which question feeds a line. `open` = name names, dates, links. `nda-ok` = industry, stage and scale are enough. Never copy tags into a real CV.
- One line about confidentiality for the whole CV, not a note on every bullet.
- A gap is closed by work, not by wording.

## Done when

`my/recall/NN-<slug>.md` has an answer for every question, new proven facts are in the profile, and the archetype CV follows the ideal shape.
