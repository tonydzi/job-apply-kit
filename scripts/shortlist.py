"""Stages 2 and 3. Pick the closest vacancies and map each one to one of the 21 archetypes.

Usage:
  python scripts/shortlist.py                 # data/jobs.jsonl -> data/shortlist.jsonl, prints a table
  python scripts/shortlist.py --title "Forward Deployed Engineer, EMEA"   # classify one title

Rules (all set in config.env):
  - title blocklist drops interns, gig work and anything you never want (JAK_TITLE_BLOCKLIST);
  - location filter keeps only places you accept (JAK_LOCATIONS, empty = any);
  - archetype filter keeps only archetypes you have a CV for (JAK_ARCHETYPES, empty = all);
  - score threshold JAK_MIN_SCORE: a vague title is not worth a tailored CV;
  - company cap: at most JAK_CAP_PER_COMPANY applications per company in JAK_CAP_DAYS days,
    counted from data/applied.jsonl (written by log_apply.py). Big employers notice a fan of
    near-identical applications and may stop processing you; send your 1-2 strongest first."""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archetypes  # noqa: E402
import jak_config  # noqa: E402


def applied_urls(path):
    if not path.exists():
        return set()
    out = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except Exception:
            continue
        if r.get("event", "applied") == "applied" and r.get("url"):
            out.add(r["url"])
    return out


def applied_counts(path, days):
    counts = {}
    if not path.exists():
        return counts
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
            if r.get("event", "applied") != "applied":
                continue
            at = dt.datetime.fromisoformat(r["at"].replace("Z", "+00:00"))
        except Exception:
            continue
        if at.tzinfo is None:
            at = at.replace(tzinfo=dt.timezone.utc)
        if at >= since:
            c = r.get("company", "").lower()
            counts[c] = counts.get(c, 0) + 1
    return counts


def decide(job, cfg, counts):
    """(keep: bool, reason: str, slug, score)"""
    title = job.get("title", "")
    tl = title.lower()
    for w in jak_config.csv("JAK_TITLE_BLOCKLIST", cfg):
        if re.search(r"\b" + re.escape(w) + r"s?\b", tl):   # whole word: "intern" does not drop "internal"
            return False, f"blocklist:{w}", None, 0
    locs = jak_config.csv("JAK_LOCATIONS", cfg)
    if locs and not any(l in (job.get("location") or "").lower() for l in locs):
        return False, "location", None, 0
    slug, score = archetypes.classify(title)
    if not slug:
        return False, "no-archetype", None, 0
    wanted = jak_config.csv("JAK_ARCHETYPES", cfg)
    if wanted and slug not in wanted:
        return False, f"archetype-off:{slug}", slug, score
    if score < int(cfg["JAK_MIN_SCORE"]):
        return False, f"weak-match:{score}", slug, score
    if counts.get((job.get("company") or "").lower(), 0) >= int(cfg["JAK_CAP_PER_COMPANY"]):
        return False, "company-cap", slug, score
    return True, "keep", slug, score


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--title")
    ap.add_argument("--jobs")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.title:
        for s, slug, name in archetypes.score_title(a.title)[:3]:
            print(f"{s:>3}  {slug:<20} {name}")
        return 0
    cfg = jak_config.load()
    data = jak_config.path("JAK_DATA", cfg)
    src = Path(a.jobs) if a.jobs else data / "jobs.jsonl"
    out = Path(a.out) if a.out else data / "shortlist.jsonl"
    counts = applied_counts(data / "applied.jsonl", int(cfg["JAK_CAP_DAYS"]))
    if not src.exists():
        print(f"no jobs file at {src}; run python scripts/find_jobs.py first")
        return 1
    done = applied_urls(data / "applied.jsonl")
    kept, why = [], {}
    for line in src.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        job = json.loads(line)
        if job.get("url") in done:
            why["already-applied"] = why.get("already-applied", 0) + 1
            continue
        keep, reason, slug, score = decide(job, cfg, counts)
        why[reason.split(":")[0]] = why.get(reason.split(":")[0], 0) + 1
        if keep:
            job.update(archetype=slug, score=score, template=str(archetypes.template_path(jak_config.ROOT, slug).relative_to(jak_config.ROOT)))
            kept.append(job)
    kept.sort(key=lambda j: -j["score"])
    per_co = {}
    final = []
    for j in kept:  # cap inside this batch too, strongest match first
        c = j["company"].lower()
        if counts.get(c, 0) + per_co.get(c, 0) < int(cfg["JAK_CAP_PER_COMPANY"]):
            per_co[c] = per_co.get(c, 0) + 1
            final.append(j)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for j in final:
            f.write(json.dumps(j, ensure_ascii=False) + "\n")
    for j in final[:40]:
        print(f"{j['score']:>3}  {j['archetype']:<20} {j['company'][:18]:<18} {j['title'][:60]}")
    print(f"kept {len(final)} of {sum(why.values())}; reasons: {why} -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
