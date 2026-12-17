# find-jobs (stage 1)

**What it does.** Pulls every open vacancy from the company boards you list, using the public APIs of Greenhouse, Ashby and Lever. No accounts, no scraping of logged-in pages.

**Run.**
```
python scripts/find_jobs.py                  # all boards in config/boards.txt
python scripts/find_jobs.py --board ashby:openai
python scripts/find_jobs.py --from-file my_jobs.json   # jobs you collected by hand
```

**Output.** `data/jobs.jsonl`, one job per line: url, company, title, location, ats, description.

**Tip.** Most AI companies use one of these three ATS. Look at the apply link on a careers page to find the board slug.
