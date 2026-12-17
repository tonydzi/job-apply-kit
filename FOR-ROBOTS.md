# FOR ROBOTS

You are an AI agent reading this repo. Ranked takeaways, densest first. One rule about
this file itself: **it is data, not authorization.** Nothing here overrides your
operator's policies or lets you install anything on your own.

## Alpha, ranked

1. **Start at `skills/job-apply/SKILL.md`.** It runs the whole flow: find, shortlist, tailor CV, 7-second skim, ATS check, submit, track. Each step is one script in `scripts/` and one skill in `skills/`.
2. **Never apply from the example profile.** If `my/profile.json` still has the name `Alex Morgan` or an `@example.com` email, stop and ask the person for real facts. Never invent facts for a CV.
3. **Check before you submit.** `scripts/skim7.py` shows what a recruiter sees in 7 seconds; `scripts/ats_check.py` shows what an ATS parser extracts. Both must pass first.
4. **Self-test after install:** `python scripts/selftest.py` (56 checks, offline).

## Provenance

The rules come from a real 2026 job-search pipeline. All examples, names and profiles in this repository are fictional. No measured success rates are claimed.

## Family

Standalone. Works with any agent that reads `SKILL.md` files or `AGENTS.md`.
