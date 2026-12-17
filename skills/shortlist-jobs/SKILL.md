---
name: shortlist-jobs
description: "Stages 2-3: pick the vacancies closest to you and map each one to one of 21 archetypes (and its ideal-CV template). Triggers: 'shortlist jobs', 'which jobs fit me', 'map job to archetype'."
version: 1.0.0
---

# Stages 2 and 3: pick the closest vacancies, map to an archetype

Kit folder: `{{JAK_HOME}}` (curly braces still here = the repository root). Run commands from the kit folder.

## Steps

1. Run `python scripts/shortlist.py`. It reads `data/jobs.jsonl` and keeps a job only if:
   - the title has no blocklist word (`JAK_TITLE_BLOCKLIST`: interns, gig annotation work and so on);
   - the location matches `JAK_LOCATIONS` (empty = any);
   - the title maps to an archetype you apply to (`JAK_ARCHETYPES`, empty = all 21) with score at least `JAK_MIN_SCORE`;
   - the company is under the cap: `JAK_CAP_PER_COMPANY` applications in `JAK_CAP_DAYS` days, counted from `data/applied.jsonl` and inside this batch.
2. Check one title by hand: `python scripts/shortlist.py --title "Developer Advocate, Agents"` prints the top 3 archetypes with scores.
3. Read the top of the table. For each kept job, open the description and confirm three things before spending time on a CV:
   - **hard requirements** you cannot meet (citizenship, clearance, a degree, years) = skip, do not argue with a filter;
   - **the money:** base salary range if posted; base and OTE are different numbers;
   - **the company's own signals:** search your inbox for the company name plus "limited number of applications". Found = only the 1-2 strongest roles, park the rest.
4. A title that maps to the wrong archetype: fix the weights in `scripts/archetypes.py` (one source of truth), rerun `python scripts/selftest.py`.

## The 21 archetypes

See the table in the master README or `scripts/archetypes.py`. Each archetype has one ideal-CV template in `templates/ideal-cv/`, and the shortlist row carries its path in the `template` field.

## Done when

`data/shortlist.jsonl` lists the jobs to work on, strongest match first, each with `archetype`, `score` and `template`.
