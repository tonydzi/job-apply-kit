---
name: job-apply
description: "Run the whole job-application pipeline: find vacancies, shortlist, map to one of 21 archetypes, tailor the CV, review against the ideal-candidate template, 7-second recruiter skim, ATS check, submit, track. Triggers: 'apply to jobs', 'run the job pipeline', 'job apply batch'."
version: 1.0.0
---

# Job apply: the whole pipeline

Kit folder: `{{JAK_HOME}}` (if you still see curly braces here, the kit folder is the repository root that contains this `skills/` folder). All commands below run from the kit folder (`python` here means Python 3: on Windows use `py -3`, on macOS and Linux `python3` if `python` is not found). Settings live in `config.env` (copy of `config.example.env`); if it moves `JAK_DATA`, `JAK_CV_DIR`, `JAK_PROFILE` or `JAK_ANSWERS`, read the `data/`, `my/cv/`, `my/profile.json` and `my/answers.json` paths below as those locations.


**Stop if the profile is still the example.** If `my/profile.json` has the name `Alex Morgan` or any email ending in `@example.com`, stop and ask the person for their real facts. Never build a CV or submit an application from the example profile.

## The 8 stages

Order for one vacancy: form answers known (else ask the human) -> stage 5 once per new archetype (builds `my/cv/<archetype>.md`) -> 4 -> 6 -> 7 -> 8. The table lists the stages by number, not by run order.

| # | Stage | Skill | Tool | Done when |
|---|---|---|---|---|
| 1 | Find vacancies on boards | `find-jobs` | `scripts/find_jobs.py` | `data/jobs.jsonl` has fresh jobs |
| 2-3 | Pick the closest, map to an archetype | `shortlist-jobs` | `scripts/shortlist.py` | `data/shortlist.jsonl`, each job has `archetype` and `template` |
| 4 | Tailor the CV to this one vacancy | `tailor-cv` | `scripts/jd_gap.py` | one CV file per vacancy, every must-have answered by a real fact or left as a gap |
| 5 | Compare with the ideal candidate, recall forgotten experience | `ideal-cv-review` | `templates/ideal-cv/NN-<slug>.md` | recall answers saved in `my/recall/`, new proven facts moved into the profile |
| 6 | 7-second recruiter skim | `recruiter-skim-7s` | `scripts/skim7.py` | exit code 0 |
| 7 | ATS / recruiter-view check | `ats-check` | `scripts/ats_check.py` (+ optional outside simulator) | exit code 0 |
| 8 | Submit and log proof | `submit-application` | `scripts/log_apply.py` | line in `data/applied.jsonl` right after the form accepts it; `--outcome <url> confirmed` once the confirmation email arrives |
| after | Replies, interviews | `track-replies`, `interview-prep` | `scripts/log_apply.py --outcome` | every reply has a status |

## Hard rules (each one was paid for by a real failure)

1. **Facts come only from `my/profile.json`.** Never invent a skill, a number or a title. A gap stays a gap.
2. **Answers before CV.** Most automatic rejections come from form answers (location, work authorization, salary), not from the CV text. Fill them from `my/answers.json`; an unknown answer stops that application and goes to the human.
3. **One CV per vacancy.** Not one CV for all roles, and never a generic file as a fallback.
4. **Do not rename past job titles.** Put the target title in the headline line; the history stays true (background checks find it).
5. **Company cap.** At most `JAK_CAP_PER_COMPANY` (default 4) applications per company in `JAK_CAP_DAYS` (default 180). Strongest match first. If a company emails "we received multiple applications from you", stop that company.
6. **Referral beats everything.** Ashby's own data: about 40% of referred applications reach an interview versus about 3% of cold inbound. Before applying to a top target, look for a real person inside.
7. **Proof is an email, not a screen.** A "thank you" screen is not proof the application arrived.
8. **The metric is a held conversation with a recruiter**, not the number of submissions.
9. **No tricks:** no white text, no instructions to AI screeners, no keyword stuffing. They are detected and flag the candidate.

## How to run a batch

```
python scripts/find_jobs.py
python scripts/shortlist.py
```
Then for each row of `data/shortlist.jsonl`, strongest first, run stages 4 to 8 using the stage skills. First time you meet an archetype (no `my/cv/<archetype>.md` yet): run stage 5 first, it builds that base CV; stage 4 then copies and tailors it. A `null` in `my/answers.json` means unknown: ask the human, do not submit. Stop and ask the human only for: a missing personal fact, a legal signature, a payment, a CAPTCHA or two-factor code.

## Report at the end

One table: company, title, archetype, CV file, skim7 result, ats_check result, submitted yes/no, proof. Plus the list of questions for the human (missing facts), one line each.
