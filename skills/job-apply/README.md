# job-apply (the orchestrator)

**What it does.** Runs all 8 stages in order for a batch of vacancies and gives you one report table.

**When to use.** "Apply to this week's jobs", or any time you want the full pipeline rather than one step.

**Input.** `config.env`, `my/profile.json`, `my/answers.json`, your CVs in `my/cv/`, the boards list in `config/boards.txt`.

**Output.** Tailored CVs, `data/shortlist.jsonl`, `data/applied.jsonl`, and a report: what was sent, what was skipped and why, which personal facts are missing.

**Human in the loop.** Only for: facts the profile does not have, legal signatures, money, CAPTCHA and two-factor codes.

See the master [README](../../README.md) for the flowchart.
