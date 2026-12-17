"""Stage 4 helper. Posting terms vs your CV: what is covered, what is missing.

The point is recall, not stuffing. A missing term means one of two things:
  - you have the experience but forgot to write it (add ONE sentence with a real fact, in the posting's words);
  - you do not have it (leave the gap; never invent a skill, it is checked in the interview).

Usage:
  python scripts/jd_gap.py jd.txt my/cv/fde.md
Prints covered and missing terms. Always exit code 0 (advisory, never blocks)."""
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cvtext  # noqa: E402

STOP = set("""a about above across after all also an and any are as at be because been benefits both but by
can candidate candidates company compensation culture day do equal equity etc every experience for from
full fully have help how if in including into is it its job join just like looking make many may more most
must new not of on one or our out over own part people plus please preferred program provide quality
re required requirements responsibilities role salary should skills so some strong such team teams than
that the their them then there these they this those through time to together up us use using very want
we well what when where which while who will with within work working world would year years you your
ability able benefit hybrid remote office onsite location based across apply opportunity employer
""".split())
SHORT_OK = {"ai", "ml", "go", "c", "r", "ui", "ux", "qa", "bd", "ir", "lp", "gpu", "hpc", "sql", "aws", "gcp", "api", "sdk", "mcp", "rag", "llm", "otc", "kyc", "aml", "fix"}
PHRASES = re.compile(r"\b(?:[A-Z][a-zA-Z0-9+#.]*(?:\s+[A-Z][a-zA-Z0-9+#.]*){0,2}|[a-z]+(?:-[a-z]+)+)\b")


def terms(jd_text, top=40):
    words = re.findall(r"[A-Za-z][A-Za-z0-9+#.\-]{1,}", jd_text)
    c = Counter()
    for w in words:
        lw = w.lower().strip(".-")
        if lw in STOP or (len(lw) < 4 and lw not in SHORT_OK):
            continue
        c[lw] += 1
    for p in PHRASES.findall(jd_text):
        lp = p.lower()
        if " " in lp and not any(s in STOP for s in lp.split()):
            c[lp] += 2
    return [t for t, _ in c.most_common(top)]


def gap(jd_text, cv_text, top=40):
    cv = cv_text.lower()
    ts = terms(jd_text, top)
    covered = [t for t in ts if re.search(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", cv)]
    missing = [t for t in ts if t not in covered]
    return {"covered": covered, "missing": missing, "coverage": (len(covered) / len(ts)) if ts else 1.0}


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    jd = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
    cv = cvtext.read_text(sys.argv[2])
    g = gap(jd, cv)
    print(f"coverage {g['coverage']:.0%}")
    print("covered:", ", ".join(g["covered"]))
    print("missing:", ", ".join(g["missing"]))
    print("For each missing term: do you have a real fact for it? Yes -> one sentence in the posting's words. No -> leave it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
