"""Stage 1. Find vacancies on public job boards (Greenhouse, Ashby, Lever). No login, no API key.

Usage:
  python scripts/find_jobs.py                     # read boards from JAK_BOARDS, write data/jobs.jsonl
  python scripts/find_jobs.py --board ashby:openai
  python scripts/find_jobs.py --from-file jobs.json   # offline: a JSON list of {company,title,url,location,description}

Output: one JSON object per line in data/jobs.jsonl with keys
  url, company, title, location, ats, description (plain text, may be empty for some boards)."""
import argparse
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import jak_config  # noqa: E402

UA = "Mozilla/5.0 job-apply-kit/1.0"


def http_json(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def strip_html(s):
    s = html.unescape(s or "")
    s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def expect_list(data, key):
    """The job list from a board answer; an answer of another shape is an error, not an empty board."""
    got = data.get(key) if key and isinstance(data, dict) else data
    if not isinstance(got, list) or not all(isinstance(j, dict) and j for j in got):
        raise ValueError(f"unexpected answer shape (no list{' under ' + repr(key) if key else ''}); the board API may have changed")
    return got


def greenhouse(slug):
    data = http_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true")
    for j in expect_list(data, "jobs"):
        yield dict(url=j.get("absolute_url"), company=slug, title=j.get("title", ""),
                   location=(j.get("location") or {}).get("name", ""), ats="greenhouse",
                   description=strip_html(j.get("content", "")))


def ashby(slug):
    data = http_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true")
    for j in expect_list(data, "jobs"):
        yield dict(url=j.get("jobUrl") or j.get("applyUrl"), company=slug, title=j.get("title", ""),
                   location=j.get("location", ""), ats="ashby",
                   description=strip_html(j.get("descriptionHtml") or j.get("descriptionPlain") or ""))


def lever(slug):
    data = http_json(f"https://api.lever.co/v0/postings/{slug}?mode=json")
    for j in expect_list(data, None):
        yield dict(url=j.get("hostedUrl"), company=slug, title=j.get("text", ""),
                   location=(j.get("categories") or {}).get("location", ""), ats="lever",
                   description=strip_html(j.get("descriptionPlain") or j.get("description") or ""))


SOURCES = {"greenhouse": greenhouse, "ashby": ashby, "lever": lever}


def read_boards(path):
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if ":" in line:
            ats, slug = line.split(":", 1)
            out.append((ats.strip().lower(), slug.strip()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", action="append", help="ats:slug, repeatable")
    ap.add_argument("--from-file", help="offline JSON list of jobs")
    ap.add_argument("--out", help="output jsonl (default data/jobs.jsonl)")
    a = ap.parse_args()
    cfg = jak_config.load()
    out = Path(a.out) if a.out else jak_config.path("JAK_DATA", cfg) / "jobs.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    jobs = []
    if a.from_file:
        for j in json.loads(Path(a.from_file).read_text(encoding="utf-8")):
            j.setdefault("ats", "manual")
            jobs.append(j)
    else:
        boards = [tuple(p.strip().lower() if i == 0 else p.strip() for i, p in enumerate(b.split(":", 1))) for b in a.board] if a.board else read_boards(jak_config.path("JAK_BOARDS", cfg))
        bad = [":".join(b) for b in boards if len(b) != 2 or not b[1]]
        if bad:
            print(f"bad board {bad}: write it as ats:slug, for example ashby:openai")
            return 2
        failed = 0
        for ats, slug in boards:
            fn = SOURCES.get(ats)
            if not fn:
                failed += 1
                print(f"FAIL {ats}:{slug} (unknown ATS; supported: {', '.join(SOURCES)})")
                continue
            try:
                got = [j for j in fn(slug) if j.get("url") and j.get("title")]
                jobs += got
                print(f"OK   {ats}:{slug} {len(got)} jobs")
            except Exception as e:  # one dead board must not stop the scan
                failed += 1
                print(f"FAIL {ats}:{slug} {type(e).__name__}: {e}")
        if not boards or failed == len(boards):
            print(f"no board answered (empty list, network, or typos in {jak_config.path('JAK_BOARDS', cfg)}); kept the previous list {out}")
            return 1
    seen, uniq = set(), []
    for j in jobs:
        if j.get("url") and j["url"] not in seen:
            seen.add(j["url"])
            uniq.append(j)
    with out.open("w", encoding="utf-8") as f:
        for j in uniq:
            f.write(json.dumps(j, ensure_ascii=False) + "\n")
    print(f"wrote {len(uniq)} jobs -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
