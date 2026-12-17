---
name: submit-application
description: "Stage 8: fill the application form from answers.json, attach the checked CV, submit, and log proof. Triggers: 'submit application', 'apply now', 'fill the form'."
version: 1.0.0
---

# Stage 8: submit and log proof

Kit folder: `{{JAK_HOME}}` (curly braces still here = the repository root). Run commands from the kit folder.


**Stop if the profile is still the example.** If `my/profile.json` has the name `Alex Morgan` or any email ending in `@example.com`, stop and ask the person for their real facts. Never build a CV or submit an application from the example profile.

## Before the form

- The CV for this vacancy passed stage 6 (`skim7.py` exit 0) and stage 7 (`ats_check.py` exit 0).
- The company is under the cap (`shortlist.py` already checked; recheck if you applied elsewhere today).
- If a top target: did you look for a referral first? A real person inside beats any form.

## Filling the form (browser automation or by hand)

1. Answer every question from `my/answers.json`. Read each question literally: "authorized to work in the US" and "will you need sponsorship" are two different questions; an EU passport does not answer a UK question.
2. A required question with no proven answer (missing, or `null` in `my/answers.json`): **stop this application**, add the question to `my/open-questions.md`, move on. Never guess Yes or No to get through.
3. Free-text questions ("Why us?"): 2-4 sentences, specific to the company, written from the candidate's facts. No generic AI filler.
4. Attach the PDF checked in stage 7, this exact file. Not a generic CV.
5. Never auto-fill: date of birth, legal signatures, anything that commits money. CAPTCHA and two-factor codes are for the human.
6. Submit.

## Proof and log

- Proof = the confirmation email from the ATS (or your own sent email for email applications). The form's "thank you" screen is not proof.
- Log it as soon as the form shows it was accepted (no error, no missing field), even before the email comes (so the company cap and the already-applied filter see it): `python scripts/log_apply.py --company <slug> --title "<title>" --url <posting url> --cv <pdf>`. When the confirmation email arrives: `python scripts/log_apply.py --outcome <posting url> confirmed`.
- If the email is already there, log both at once: `python scripts/log_apply.py --company <slug> --title "<title>" --url <posting url> --cv <pdf> --proof "<email subject and date>"`
- No confirmation email within a day: check spam; some companies send none. Do not resubmit on Ashby-type forms; a duplicate application is worse than none. Write to a person instead.

## Done when

The application is submitted, the confirmation exists (or is noted as "company sends none"), and the line is in `data/applied.jsonl`.
