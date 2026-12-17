# ats-check (stage 7)

**What it does.** Reads your final CV file the way an applicant tracking system does (text layer to fields) and flags anything that makes it sink: broken name field, missing sections, unreadable dates, tables, icons, hidden prompt text, file too big.

**Run.**
```
pip install pdfminer.six        # once, to read PDFs
python scripts/ats_check.py my/cv/acme-fde.pdf --jd data/jd/acme-fde.txt --json
```

**Outside check.** Recruiters and candidates both use resume-scan services such as Jobscan and Resume Worded to see the "parsed" view. Use one for top targets, only if you agree that the service keeps a copy, and upload a copy without your phone, email and address. Treat its score as a hint: nobody outside the employer sees the real parser.

**Limits.** This is an emulation. Greenhouse, Lever, Ashby and Workday parsers are closed; the check catches the common, documented failure causes.
