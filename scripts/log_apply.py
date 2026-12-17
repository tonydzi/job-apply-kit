"""Stage 8 helper. Record an application you actually submitted, so the company cap and the outcome
tracking work. One JSON line per application in data/applied.jsonl.

Usage:
  python scripts/log_apply.py --company openai --title "Forward Deployed Engineer" --url <posting url> \
      --cv my/cv/fde.pdf --proof "confirmation email 2026-05-02"
  python scripts/log_apply.py --list
  python scripts/log_apply.py --outcome <posting url> rejected|screen|interview|offer|no-reply|withdrawn|confirmed

Proof rule: the success screen of a form is NOT proof. Proof is the confirmation email from the ATS,
or your own sent email for an email application."""
import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import jak_config  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--company")
    ap.add_argument("--title")
    ap.add_argument("--url")
    ap.add_argument("--cv")
    ap.add_argument("--proof", default="")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--outcome", nargs=2, metavar=("URL", "STATUS"))
    statuses = ("rejected", "screen", "interview", "offer", "no-reply", "withdrawn", "confirmed")
    a = ap.parse_args()
    path = jak_config.path("JAK_DATA") / "applied.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    if a.list:
        if path.exists():
            print(path.read_text(encoding="utf-8"), end="")
        return 0
    if a.outcome:
        if a.outcome[1] not in statuses:
            ap.error(f"STATUS must be one of: {', '.join(statuses)}")
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"event": "outcome", "url": a.outcome[0], "status": a.outcome[1], "at": now}) + "\n")
        return 0
    if not (a.company and a.title and a.url):
        ap.error("--company, --title and --url are required")
    if a.cv and not Path(a.cv).exists():
        ap.error(f"--cv {a.cv} not found; log the exact file you uploaded")
    cv_hash = hashlib.sha256(Path(a.cv).read_bytes()).hexdigest()[:12] if a.cv and Path(a.cv).exists() else ""
    rec = {"event": "applied", "company": a.company, "title": a.title, "url": a.url, "cv": a.cv or "",
           "cv_sha": cv_hash, "proof": a.proof or "pending: no confirmation email yet", "at": now}
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"logged -> {path}" + ("" if a.proof else "  (proof pending: when the email comes, run --outcome <url> confirmed)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
