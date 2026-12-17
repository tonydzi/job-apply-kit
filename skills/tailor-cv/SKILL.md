---
name: tailor-cv
description: "Stage 4: build a CV for ONE vacancy from the master profile: target headline, posting words, one proven sentence per must-have. Triggers: 'tailor my CV', 'adapt CV to this job', 'CV for this posting'."
version: 1.0.0
---

# Stage 4: one CV per vacancy

Kit folder: `{{JAK_HOME}}` (curly braces still here = the repository root). Run commands from the kit folder.


**Stop if the profile is still the example.** If `my/profile.json` has the name `Alex Morgan` or any email ending in `@example.com`, stop and ask the person for their real facts. Never build a CV or submit an application from the example profile.

## Inputs

- The posting text (save it to `data/jd/<stem>.txt`, copied from the board, not from memory).
- `my/profile.json`: the only source of facts.
- Your base CV for the archetype in `my/cv/<archetype>.md`. Not there yet? Run stage 5 (`ideal-cv-review`) first: it asks the recall questions and builds this file.
- File names: one stem per vacancy, `<stem>` = `<company>-<role>-<posting id>` (lowercase letters, digits and dashes only; the id is the ATS job id in the posting URL, the long number or UUID; a posting without one gets the first 8 characters of `python -c "import hashlib,sys;print(hashlib.sha1(sys.argv[1].encode()).hexdigest()[:8])" <url>`), used for the posting `.txt`, the CV `.md` and the `.pdf`, so two similar postings never overwrite each other.

## Steps

1. **Read the form first.** Country, office or remote, relocation, work authorization questions, salary field. If a must-answer question has no proven answer in `my/answers.json`, stop here and ask the human. Do not polish a CV for a form you cannot honestly fill.
2. **Gap scan:** `python scripts/jd_gap.py data/jd/<stem>.txt my/cv/<archetype>.md`. For every missing term ask: is there a real fact in the profile? Yes = one sentence with that fact in the posting's words. No = leave it.
3. **Write the CV copy** `my/cv/<stem>.md`:
   - line 1: your name only; line 2: the posting's exact title as your target headline;
   - past job titles stay exactly as they were; explain the function in the bullet, not by renaming;
   - the first third of page one answers the posting: one sentence with a real fact for each must-have, in the posting's words (PostgreSQL, not "SQL", if the posting says PostgreSQL);
   - each term once, inside a fact; repetition does not raise any score (Greenhouse merges near-synonyms);
   - bullets = verb, system, number before and after, scale;
   - current roles end with "Present"; dates as "Mar 2022 - Present";
   - put your freshest public proof up top (merged PRs, shipped repos, talks), biggest names first.
4. **Export** `my/cv/<stem>.pdf`, a text PDF, one column, no tables, icons, headers or footers, under 2.5 MB. Test: select all text in the PDF and paste into a plain editor; it must read in section order.
5. Go to stages 6 and 7 for this file. If stage 5 later adds new facts to the profile, rebuild this copy and export the PDF again.

## Never

White text, instructions to AI screeners, skills you cannot defend in an interview, a renamed past title, a generic CV sent "just in case".

## Done when

One CV file for this vacancy exists, every must-have is either backed by a sentence with a real fact or listed as a known gap in your notes.
