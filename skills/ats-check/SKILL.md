---
name: ats-check
description: "Stage 7: check the CV file the way an ATS parser reads it, plus an optional outside recruiter-view simulator, so the CV does not sink. Triggers: 'ATS check', 'will the ATS parse my CV', 'recruiter view check'."
version: 1.0.0
---

# Stage 7: ATS and recruiter-view check

Kit folder: `{{JAK_HOME}}` (curly braces still here = the repository root). Run commands from the kit folder.

## Steps

1. **Local parser check on the exact file you will upload** (the PDF, not the draft):
   `python scripts/ats_check.py my/cv/<stem>.pdf --jd data/jd/<stem>.txt --json`
   PDF reading needs `pip install pdfminer.six` (or the `pdftotext` command).
   It fails on: no text layer, name line glued to a title, no email, non-standard section names, unreadable dates, "now" instead of "Present", text aimed at AI screeners, a file of 2.5 MB or more. It warns on tables and columns, exotic characters and emoji, years without months, low coverage of posting terms.
2. **Copy-paste test:** open the PDF, select all, paste into a plain text editor. Sections must come out in order, nothing from two columns interleaved.
3. **Outside recruiter-view check (optional, recommended for top targets, only with the human's OK; the service keeps a copy):** upload a copy of the PDF without phone, email and address, plus the posting, to a resume-scan service such as Jobscan or Resume Worded (both have free checks), or use the "preview" step of the company's ATS form when it shows parsed fields. Read what it extracted: name, current title, dates, skills. Use its match score as a hint only; no outside tool sees the employer's real parser or settings.
4. **Fix and rerun** until step 1 exits 0. Do not chase a score by repeating words.

## What decides an ATS outcome (from the vendors' own docs)

- Auto-rejects mostly come from **form answers** (location, work authorization, salary), not from the CV layout.
- Search inside the ATS is full-text and Boolean: the recruiter types the posting's words. Your proven skills must be written in those words.
- Ashby's optional AI review marks "does not meet" when a must-have has no matching sentence in the CV.

## Done when

`ats_check.py` exits 0 on the final PDF and the copy-paste test reads cleanly.
