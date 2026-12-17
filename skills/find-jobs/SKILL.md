---
name: find-jobs
description: "Stage 1: collect vacancies from public job boards (Greenhouse, Ashby, Lever) into data/jobs.jsonl. Triggers: 'find jobs', 'scan job boards', 'new vacancies'."
version: 1.0.0
---

# Stage 1: find vacancies

Kit folder: `{{JAK_HOME}}` (curly braces still here = the repository root). Run commands from the kit folder.

## Steps

1. Check `config/boards.txt`. One line per company board: `greenhouse:<slug>`, `ashby:<slug>`, `lever:<slug>`. The slug is the part of the careers URL after the ATS host, for example `jobs.ashbyhq.com/<slug>`.
2. Run `python scripts/find_jobs.py`. It calls the public posting APIs (no login, no key) and writes `data/jobs.jsonl` with url, company, title, location, ats and plain-text description.
3. Read the summary line. A `FAIL` board is usually a wrong slug or a company that moved to another ATS: open its careers page, find the real board, fix the line.
4. Growing the board list (do it once a week, not every run):
   - company careers pages: look for `greenhouse.io`, `ashbyhq.com`, `lever.co` in the apply links;
   - the Y Combinator "hiring" company list and the monthly Hacker News "Who is hiring?" thread;
   - aggregator sites (LinkedIn, Wellfound, Built In) to discover companies, then apply on the company's own board.
5. Jobs that only exist on a site without an API: add them by hand to a JSON file and run `python scripts/find_jobs.py --from-file my_jobs.json --out data/manual.jsonl`, then `python scripts/shortlist.py --jobs data/manual.jsonl --out data/shortlist-manual.jsonl`. Without `--out` it replaces `data/jobs.jsonl`.

## Rules

- Prefer the company's own board over an aggregator copy: same job, fresher, and the application lands in the real ATS.
- Fresh first. A posting older than about 30 days gets far fewer responses; keep old ones only for top targets.
- One dead board must not stop the scan (the script already continues).

## Done when

`data/jobs.jsonl` exists and the summary line shows the count of jobs written.
