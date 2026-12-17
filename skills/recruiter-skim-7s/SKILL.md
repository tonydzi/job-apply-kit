---
name: recruiter-skim-7s
description: "Stage 6: the 7-second recruiter skim of the top third of the CV, plus a blind second-recruiter score by another model. Triggers: '7 second test', 'recruiter skim', 'how will a recruiter see my CV'."
version: 1.0.0
---

# Stage 6: the 7-second recruiter skim

Kit folder: `{{JAK_HOME}}` (curly braces still here = the repository root). Run commands from the kit folder.

Why 7 seconds: recruiter eye-tracking (Ladders, 2018) measured about 7.4 seconds on the first screen of a CV, with the eye staying in the top third. What is not there is not seen.

## Steps

1. **Machine skim** (on the draft now, and once more on the final PDF): `python scripts/skim7.py my/cv/<stem>.md --target "<exact posting title>" --jd data/jd/<stem>.txt`
   - FAIL lines must be fixed: name alone on line 1, target title on line 2, at least 2 numbers in the top block.
   - WARN lines are judgment calls: three titles with slashes, a 70+ word paragraph, filler adjectives, posting words missing up top.
2. **Human-eye skim (agent role-play, 1 minute):** read only the first 130 words and answer as a busy recruiter: Who is this? Is it the role I hire for? What level? What one number do I remember? Any red flag (two "Present" jobs without explanation, unexplained gap, title soup)? If any answer is "unclear", rewrite the top block.
3. **Scorecard (for priority roles):** from the posting only, write 4-6 competencies with weights 1-3. Score the CV on each: 1 no evidence · 2 indirect · 3 direct without scale · 4 direct, checkable, with scale. Weighted total in percent: 70+ likely passes the screen, 55-69 depends on the recruiter, under 55 likely out.
4. **Blind second recruiter (optional, with the human's OK):** give the same posting, rubric and CV to a different model (any second LLM you have), without your scores. Remove phone, email and address from that copy first. A difference over 15 points: say it out loud and look at the competency where you disagree.
5. Fix the CV with facts only (stage 4 rules), rerun step 1.

## Done when

`skim7.py` exits 0 and, for priority roles, the scorecard is 70 or higher or the gaps are written down as known.
