"""Stage 6. The 7-second recruiter skim.

Eye-tracking of recruiters (Ladders, 2018) measured about 7.4 seconds on a first screen, and the eye
stays in the top third: name, current title, current employer and dates, the first lines of the summary.
This check reads only that top block, the way a tired recruiter does, and answers one question:
in 7 seconds, does a stranger see the target role, proof of level and a number?

Usage:
  python scripts/skim7.py my/cv/fde.md --target "Forward Deployed Engineer" [--jd jd.txt]
Exit code: 0 = no FAIL, 1 = at least one FAIL. WARN lines are advice, not blockers."""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cvtext  # noqa: E402

TOP_WORDS = 130          # roughly what fits in the top third of page one
STOP = {"and", "the", "of", "for", "to", "a", "an", "in", "on", "with", "senior", "staff", "lead", "principal", "sr", "ii", "iii"}


# a known technology name followed by a version number: "PostgreSQL 16", "Node.js 22.4", "OAuth 2" are versions, not results
VERSION = (r"\b(?:\w+\.(?:js|NET)|Python|Java|JavaScript|TypeScript|React|Go|Rust|Ruby|Swift|Kotlin|Scala|C\+\+|PHP|Perl|Elixir"
           r"|PostgreSQL|Postgres|MySQL|MongoDB|Redis|Kafka|Spark|Django|Rails|Vue|Angular|Node|Ubuntu|Windows|macOS|iOS|Android"
           r"|OAuth|HTTP|TLS|SSL|IPv|SOC|ISO|GraphQL|Kubernetes|Terraform|CUDA|GPT|Llama)\s*v?\d+(?:\.\d+)*\b(?!\s?[%$]|[kmbxKMBX]\b)")

def words(s):
    return re.findall(r"[a-z0-9+#.]+", s.lower())


def top_block(ls):
    out, n = [], 0
    for l in ls:
        out.append(l)
        n += len(l.split())
        if n >= TOP_WORDS:
            break
    return out


def run(text, target, jd_text=""):
    ls = cvtext.lines(text)
    res = []

    def add(level, name, detail):
        res.append((level, name, detail))

    if not ls:
        add("FAIL", "text-layer", "no text found: a scanned or image CV is invisible to ATS and search")
        return res
    top = top_block(ls)
    top_txt = " ".join(top)
    name = ls[0]
    if len(name.split()) > 5 or re.search(r"[|/@]|\d", name) or " - " in name or "," in name:
        add("FAIL", "name-line", f"first line should be your name alone, got: {name[:60]!r}")
    else:
        add("PASS", "name-line", name)
    headline = ls[1] if len(ls) > 1 else ""
    tw = [w for w in words(target) if w not in STOP]
    hw = set(words(headline))
    hit = [w for w in tw if w in hw]
    if tw and len(hit) >= max(1, (len(tw) + 1) // 2):
        add("PASS", "headline-matches-target", f"{headline[:70]!r} carries {hit}")
    else:
        add("FAIL", "headline-matches-target", f"second line {headline[:60]!r} does not name the target role {target!r}")
    if headline.count("/") >= 2 or headline.count("|") >= 2:
        add("WARN", "one-title", "three titles joined by slashes read as 'not sure who I am'; pick the posting's title")
    if re.search(r"\b(19|20)\d{2}\b", top_txt) and re.search(r"(?i)\b(present|current)\b|\b(19|20)\d{2}\s*[-to]+\s*(19|20)\d{2}", top_txt):
        add("PASS", "current-role-visible", "a role with dates is visible in the top block")
    else:
        add("WARN", "current-role-visible", "no dated role in the top third; a recruiter checks 'what are you doing now' first")
    # contact lines (email, phone, links) are not evidence: a phone number is not a result
    facts_txt = " ".join(l for l in top if not re.search(r"@|https?://|linkedin|github\.com|\+?\(?\d{1,4}\)?([\s.-]?\d){8,}", l, re.I))
    facts_txt = re.sub(VERSION, " ", facts_txt)   # "PostgreSQL 16", "Node.js 22.4", "OAuth 2" are versions, not results
    nums = re.findall(r"(?<![\w.])(\$?\d[\d,.]*\s?(%|k|m|bn|x|ms|s)?)(?![\w])", facts_txt, re.I)
    nums = [n[0] for n in nums if not re.fullmatch(r"(19|20)\d{2}", n[0].strip().rstrip(",."))]
    # a bare small number is a version or a count of nothing ("Python 3.11", "OAuth 2"), not a result:
    # count it only with a unit (%, k, m, x, $) or when it is 10 or more
    nums = [n for n in nums if re.search(r"[%$kmbx]|s$", n.strip(), re.I) or int(re.sub(r"\D", "", n.split(".")[0]) or 0) >= 10]
    if len(nums) >= 2:
        add("PASS", "numbers-up-top", f"{len(nums)} numbers in the top block, e.g. {nums[:3]}")
    else:
        add("FAIL", "numbers-up-top", "fewer than 2 numbers in the top third: no scale, no result, nothing to remember")
    summary_lines = [l for l in top[2:] if len(l.split()) > 6]
    longest = max((len(l.split()) for l in summary_lines), default=0)
    if longest > 70:
        add("WARN", "summary-wall", f"a {longest}-word paragraph up top; nobody reads it in 7 seconds, split into 3-4 short lines")
    if re.search(r"(?i)\b(passionate|results-driven|dynamic|synergy|go-getter|hard-working|team player)\b", top_txt):
        add("WARN", "buzzwords", "filler adjectives up top replace a fact; swap each for a number")
    if jd_text:
        jw = [w for w in set(words(jd_text)) if len(w) > 3 and w not in STOP]
        must = [w for w in tw if w in jw]
        if must and not all(m in set(words(top_txt)) for m in must):
            add("WARN", "jd-words-up-top", f"role words from the posting missing in the top block: {[m for m in must if m not in set(words(top_txt))]}")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cv")
    ap.add_argument("--target", required=True, help="the job title you apply for, as written in the posting")
    ap.add_argument("--jd", help="job description text file (optional)")
    a = ap.parse_args()
    text = cvtext.read_text(a.cv)
    jd = Path(a.jd).read_text(encoding="utf-8", errors="replace") if a.jd else ""
    res = run(text, a.target, jd)
    for level, name, detail in res:
        print(f"{level:<4} {name:<24} {detail}")
    fails = sum(1 for r in res if r[0] == "FAIL")
    print(f"skim7: {'PASS' if not fails else 'FAIL'} ({fails} fail, {sum(1 for r in res if r[0] == 'WARN')} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
