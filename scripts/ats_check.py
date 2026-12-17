"""Stage 7. ATS check: read the CV the way a parser does (text layer -> fields) and flag what sinks it.

This is a local emulation of the first parsing step of Greenhouse, Lever, Ashby, Workday and
SmartRecruiters (they are closed, nobody outside sees their parser). It catches the classic losses:
name glued to a title, contacts missing, non-standard section names, dates the parser cannot read,
"now" instead of "Present", tables and multi-column layout, exotic characters, oversized PDF,
hidden prompt text for AI screeners. For a second opinion use an outside simulator (see README):
Jobscan, Resume Worded or the "preview" screen of the ATS itself.

Usage:
  python scripts/ats_check.py my/cv/fde.pdf [--jd jd.txt] [--json]
Exit code: 0 = no FAIL, 1 = at least one FAIL."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cvtext  # noqa: E402

STANDARD = ["summary", "skills", "experience", "education"]
OPTIONAL = ["projects", "publications", "certifications", "languages", "interests", "selected proof",
            "open source", "talks", "awards", "volunteering", "professional experience", "work experience"]
MONTH = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?"
DATE_RANGE = re.compile(rf"({MONTH}\s+)?(19|20)\d{{2}}\s*(-|to|–|—)\s*(({MONTH}\s+)?(19|20)\d{{2}}|Present|Current)", re.I)


def parse(text):
    ls = cvtext.lines(text)
    f = {}
    f["name_line"] = ls[0] if ls else ""
    f["emails"] = len(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", text))
    f["phones"] = len(re.findall(r"\+?\(?\d{1,4}\)?([\s.-]?\d){8,}", text))   # 9+ digits, one separator at a time: "2019 - 2022" is not a phone
    f["links"] = len(re.findall(r"(?:https?://)?(?:www\.)?(?:github\.com|linkedin\.com/in)/[\w./-]+", text))
    heads = [l.lower().rstrip(":") for l in ls if len(l.split()) <= 4 and not re.search(r"\d", l)]
    f["sections_found"] = [s for s in STANDARD + OPTIONAL if s in heads]
    f["date_ranges"] = len(DATE_RANGE.findall(text))
    f["has_month_dates"] = bool(re.search(rf"{MONTH}\s+(19|20)\d{{2}}", text))
    f["chars"] = len(text)
    f["words"] = len(text.split())
    return f


def run(path, jd_text=""):
    p = Path(path)
    text = cvtext.read_text(p)
    f = parse(text)
    res = []

    def add(level, name, detail):
        res.append((level, name, detail))

    if f["words"] < 80:
        add("FAIL", "text-layer", f"only {f['words']} words of text; image or scanned CV is invisible to the parser")
        return res, f
    nl = f["name_line"]
    if re.search(r"\s[-|–—,]\s|@|\d", nl) or len(nl.split()) > 5:
        add("FAIL", "name-field", f"first line {nl[:60]!r} is not a clean name; parsers put the whole line into the name field")
    else:
        add("PASS", "name-field", nl)
    add("PASS" if f["emails"] else "FAIL", "email", f"{f['emails']} found")
    add("PASS" if f["phones"] else "WARN", "phone", f"{f['phones']} found")
    missing = [s for s in STANDARD if s not in f["sections_found"] and not (s == "experience" and any(x in f["sections_found"] for x in ("professional experience", "work experience")))]
    if missing:
        add("FAIL", "standard-sections", f"missing or renamed: {missing}; use the plain words Summary, Skills, Experience, Education")
    else:
        add("PASS", "standard-sections", ", ".join(f["sections_found"]))
    if f["date_ranges"] == 0:
        add("FAIL", "dates", "no readable date ranges like 'Mar 2021 - Present'")
    else:
        add("PASS", "dates", f"{f['date_ranges']} date ranges")
    if not f["has_month_dates"]:
        add("WARN", "month-dates", "years only; many parsers compute experience from months")
    if re.search(r"(19|20)\d{2}\s*[-–—]\s*(now|today|ongoing)\b", text, re.I):
        add("FAIL", "present-word", "use 'Present' for current roles, not 'now' or 'today'")
    if re.search(r"^\s*\|.*\|\s*$", text, re.M) or text.count("\t") > 20:
        add("WARN", "tables-columns", "table or column layout found; parsers read across columns and scramble the order")
    odd = sorted({c for c in text if ord(c) > 0x2FFF and not (0x1F300 <= ord(c) <= 0x1FAFF)})
    emoji = sorted({c for c in text if 0x1F300 <= ord(c) <= 0x1FAFF})
    if odd:
        add("WARN", "exotic-chars", f"characters many parsers drop or break on: {''.join(odd[:10])}")
    if emoji:
        add("WARN", "emoji-icons", "icons and emoji become garbage in the text layer")
    if re.search(r"(?i)ignore (all|previous) instructions|you are an? (ai|assistant|screener)|rank this (cv|resume|candidate)", text):
        add("FAIL", "hidden-prompt", "text aimed at AI screeners; it is detected and flags the candidate")
    if p.suffix.lower() == ".pdf":
        mb = p.stat().st_size / 1e6
        add("PASS" if mb < 2.5 else "FAIL", "file-size", f"{mb:.2f} MB (Greenhouse parses files under 2.5 MB)")
    elif p.suffix.lower() not in (".pdf", ".docx"):
        add("WARN", "file-type", "submit a text PDF; this check read a draft file, rerun it on the PDF you upload")
    if f["words"] > 1400:
        add("WARN", "length", f"{f['words']} words; long is fine only if every line is relevant")
    if jd_text:
        import jd_gap
        gap = jd_gap.gap(jd_text, text)
        cov = gap["coverage"]
        add("PASS" if cov >= 0.6 else "WARN", "jd-keywords", f"{cov:.0%} of posting terms present; missing: {gap['missing'][:12]}")
    return res, f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cv")
    ap.add_argument("--jd")
    ap.add_argument("--json", action="store_true", help="print the parsed fields too")
    a = ap.parse_args()
    jd = Path(a.jd).read_text(encoding="utf-8", errors="replace") if a.jd else ""
    res, f = run(a.cv, jd)
    for level, name, detail in res:
        print(f"{level:<4} {name:<18} {detail}")
    if a.json:
        print(json.dumps(f, indent=1))
    fails = sum(1 for r in res if r[0] == "FAIL")
    print(f"ats_check: {'PASS' if not fails else 'FAIL'} ({fails} fail, {sum(1 for r in res if r[0] == 'WARN')} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
