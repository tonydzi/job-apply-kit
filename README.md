# Job Apply Kit

A plug-and-play pipeline for applying to jobs with an AI agent: find vacancies, keep the closest ones, map each to one of **21 role archetypes**, send a CV tailored to that one vacancy, compare it with an **ideal-candidate CV** to recall forgotten experience, pass a **7-second recruiter skim** and an **ATS check**, submit, and track replies.

Works with Claude Code out of the box (skills), and with any other agent that can read a markdown file and run Python (Codex, Gemini CLI, Cursor, Aider). Standard library Python only. MIT license.

## Install in 3 commands

You need Python 3.9 or newer and git. Replace `<this-repo-url>` with the address of this repository (the green "Code" button on GitHub).

macOS, Linux, or Git Bash on Windows:

```sh
git clone <this-repo-url> job-apply-kit
cd job-apply-kit
sh install.sh                    # ends with "selftest: N/N passed"
```

Windows PowerShell:

```powershell
git clone <this-repo-url> job-apply-kit
cd job-apply-kit
powershell -ExecutionPolicy Bypass -File install.ps1    # ends with "selftest: N/N passed"
```

The installer runs the self-test for you. To run it again later: `python scripts/selftest.py` (on Windows use `py -3 scripts\selftest.py`, because `python` may be the Microsoft Store stub; no `py` launcher = your real `python`; on macOS and Linux `python3`).

Needed for stage 7 (checking the final PDF), not for install: `python -m pip install pdfminer.six` (`python3 -m pip` on macOS and Linux, `py -m pip` on Windows; or the `pdftotext` command from poppler). If pip says "externally-managed-environment" (Debian, Ubuntu, Homebrew), make a virtual environment in the kit folder once: `python3 -m venv .venv && .venv/bin/pip install pdfminer.six`, then run the scripts with `.venv/bin/python`. Export the CV to PDF with any editor (Word, Google Docs, LibreOffice: File, Download or Export, PDF). Stage 8 (submitting the form) is done in your browser, by you or by a browser-automation agent; the kit does not submit anything by itself.

The installer creates your private folders (`my/`, `data/`, git-ignored), copies the example profile and answers, and installs the 10 skills to `~/.claude/skills` (set `JAK_SKILLS_DIR` to install them for another agent). Then:

1. Fill `my/profile.json` (your facts, one source of truth) and `my/answers.json` (form answers; `null` means "unknown, ask me", and the agent will stop instead of guessing).
2. List the company boards you care about in `config/boards.txt`.
3. Tell your agent: **"apply to jobs"** (Claude Code picks the `job-apply` skill), or for other agents: "read AGENTS.md and run the job-apply pipeline".

### Or as a Claude Code plugin

```
/plugin marketplace add tonydzi/job-apply-kit
/plugin install job-apply-kit@job-apply-kit
```

Or through skills.sh: `npx skills add tonydzi/job-apply-kit`. The plugin brings the 10 skills; your private `my/` and `data/` folders still come from the install steps above.

## The process

```mermaid
flowchart TD
    A[1. Find vacancies<br/>Greenhouse, Ashby, Lever boards<br/>find_jobs.py] --> B[2. Keep the closest<br/>blocklist, location, score, company cap<br/>shortlist.py]
    B --> C[3. Map to 1 of 21 archetypes<br/>archetypes.py]
    C --> D{Form answers known?<br/>work authorization, location, salary}
    D -- no --> Q[Ask the human one question<br/>skip this job for now]
    D -- yes --> E[4. Tailor CV to this vacancy<br/>from master profile only<br/>jd_gap.py]
    C -. once per archetype .-> F[5. Ideal-candidate review<br/>templates/ideal-cv/NN-slug.md<br/>recall checklist: forgotten experience]
    F -. new proven facts .-> P[(my/profile.json)]
    P --> E
    E --> G[6. 7-second recruiter skim<br/>skim7.py + blind second model]
    G -- FAIL --> E
    G -- PASS --> H[7. ATS and recruiter-view check<br/>ats_check.py + optional Jobscan or Resume Worded]
    H -- FAIL --> E
    H -- PASS --> I[8. Submit<br/>answers.json, checked PDF]
    I --> J[Log right after the form accepts it<br/>log_apply.py, then --outcome confirmed<br/>when the confirmation email arrives]
    J --> K[Track replies, book interviews,<br/>debrief, follow up same day]
    K --> L[Interview prep:<br/>interviewer scorecard, proof links, salary range]
```

Order for one vacancy: form answers known (else ask) -> stage 5 once per new archetype (builds `my/cv/<archetype>.md`) -> 4 -> 6 -> 7 -> 8.

## Stages and where they live

| # | Stage | Skill (instructions) | Tool | README |
|---|---|---|---|---|
| all | Whole pipeline | `skills/job-apply` | | [README](skills/job-apply/README.md) |
| 1 | Find vacancies | `skills/find-jobs` | `scripts/find_jobs.py` | [README](skills/find-jobs/README.md) |
| 2-3 | Shortlist and map to archetype | `skills/shortlist-jobs` | `scripts/shortlist.py`, `scripts/archetypes.py` | [README](skills/shortlist-jobs/README.md) |
| 4 | Tailor CV to one vacancy | `skills/tailor-cv` | `scripts/jd_gap.py` | [README](skills/tailor-cv/README.md) |
| 5 | Ideal-candidate review | `skills/ideal-cv-review` | `templates/ideal-cv/` | [README](skills/ideal-cv-review/README.md) |
| 6 | 7-second recruiter skim | `skills/recruiter-skim-7s` | `scripts/skim7.py` | [README](skills/recruiter-skim-7s/README.md) |
| 7 | ATS and recruiter-view check | `skills/ats-check` | `scripts/ats_check.py` | [README](skills/ats-check/README.md) |
| 8 | Submit and log proof | `skills/submit-application` | `scripts/log_apply.py` | [README](skills/submit-application/README.md) |
| after | Replies, debriefs | `skills/track-replies` | `scripts/log_apply.py --outcome` | [README](skills/track-replies/README.md) |
| after | Interview prep | `skills/interview-prep` | | [README](skills/interview-prep/README.md) |

## The 21 archetypes

Each has a weighted title pattern in `scripts/archetypes.py` and one template in `templates/ideal-cv/` with form rules, a recall checklist (17-24 questions) and a full CV of a fictional strong candidate.

| # | Archetype | # | Archetype |
|---|---|---|---|
| 1 | Forward Deployed / Solutions Engineer | 12 | On-Chain Exchange / Perp-DEX Institutional BD |
| 2 | COO / Head of Operations / Chief of Staff | 13 | Exchange and Trading Infrastructure |
| 3 | AI Deployment Strategist / Applied AI | 14 | Stablecoin / Payments Infrastructure BD |
| 4 | AI Product Manager / Founding PM / GTM | 15 | Head of Ecosystem / Ecosystem Growth |
| 5 | AI Agent Security / Red Team | 16 | Startup Ecosystem: Accelerators and Incubators |
| 6 | AI Research Engineer / MTS (Evals) | 17 | BD / Partnerships / Entrepreneur in Residence |
| 7 | Developer Education / Technical Writer | 18 | AI Compute / GPU Capacity Sales |
| 8 | Developer Relations / Developer Advocate | 19 | US Market Entry / Landing Lead |
| 9 | Capital Formation / Investor Relations | 20 | Technical Recruiting / Talent Partner |
| 10 | Fund Platform / Portfolio Operations | 21 | Events, Field Marketing and Community |
| 11 | Hedge Fund / Trading Firm Non-Quant Bridge Roles | | |

Your role is not here? Add one entry to `ARCHETYPES` in `scripts/archetypes.py` (next free number, e.g. 22) and one template file `templates/ideal-cv/22-<slug>.md` in the same three-part shape; `selftest.py` checks both.

## Ten rules that matter more than any tool

1. **One master profile** (`my/profile.json`) is the only source of facts. CVs are built from it, never edited with new facts by hand.
2. **Answers before CV.** Most auto-rejects come from form answers (location, work authorization, salary), not from layout.
3. **One CV per vacancy.** The posting's exact title in your headline, its words for your proven skills.
4. **Never rename past titles, never invent a skill.** Background checks and interviews find both.
5. **One sentence with a real fact for every must-have**, in the first third of page one. No fact = a gap, not a phrase.
6. **The top third decides.** Recruiters spend about 7 seconds on a first screen (Ladders eye-tracking, 2018).
7. **Simple file:** text PDF, one column, standard section names, "Present" for current roles, under 2.5 MB.
8. **No tricks:** no white text, no instructions to AI screeners, no keyword stuffing.
9. **At most 4 applications per company in 180 days**, strongest first. A referral beats any form (a warm intro reaches an interviewer; a cold form usually does not).
10. **Proof is the confirmation email, the metric is a held recruiter conversation.**

## Folder map

```
job-apply-kit/
  README.md  AGENTS.md  LICENSE  install.sh  install.ps1
  config.example.env        settings (copied to config.env)
  config/boards.txt         job boards to scan
  skills/<stage>/SKILL.md   agent instructions, one folder per stage
  skills/<stage>/README.md  human summary of that stage
  scripts/                  find_jobs, shortlist, archetypes, jd_gap, skim7, ats_check, log_apply, leak_scan, selftest
  templates/ideal-cv/       21 ideal-candidate templates
  templates/samples/        sample CVs, posting and jobs for the self-test
  templates/*.example.json  profile and form answers to start from
  my/   data/               your private files (git-ignored, created by install)
```

## Privacy

Your CV, profile and answers stay in `my/` and `data/` on your machine. Two optional steps send a CV outside: the blind second-model review (stage 6) and an online resume scanner (stage 7). Before either, remove your phone, email and street address from the copy you send, and only do it if you are fine with that service seeing the CV.

## Before you share your fork

Run `python scripts/leak_scan.py . --deny "YourSurname,YourEmployer"`. It flags keys, tokens, real emails and phone numbers, home-folder paths and any word you list.

## Origin

Extracted from a working pipeline used in 2026, with every rule above traced to a real failure. All examples in this repository are fictional.
