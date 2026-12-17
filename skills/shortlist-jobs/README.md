# shortlist-jobs (stages 2 and 3)

**What it does.** Filters the raw job list down to the jobs worth a tailored CV, and tags each job with one of the 21 archetypes and its ideal-CV template.

**Run.**
```
python scripts/shortlist.py
python scripts/shortlist.py --title "Head of Ecosystem"   # test one title
```

**How the mapping works.** `scripts/archetypes.py` holds weighted title patterns per archetype. Exact role names score high (10-14), generic words low (3-6). Highest total wins. Easy to read, easy to fix.

**Why a company cap.** Large employers notice many near-identical applications from one person and may stop processing them. Send the strongest 1-2 first, wait for a reaction.
