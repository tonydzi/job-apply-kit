"""Tiny self-test: proves the kit works on this machine, offline, with only the Python standard library.
Each check must also FAIL on a broken input (the bad sample CV), otherwise the check is fake.

Usage:  python scripts/selftest.py
Exit code: 0 = all good, 1 = something is broken (the failing line says what)."""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import archetypes  # noqa: E402
import ats_check  # noqa: E402
import jd_gap  # noqa: E402
import skim7  # noqa: E402
import cvtext  # noqa: E402
import jak_config  # noqa: E402

S = ROOT / "templates" / "samples"
results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(f"{'ok  ' if ok else 'FAIL'} {name}{(': ' + detail) if detail else ''}")


# 1. 21 archetypes, each with a template that has the three parts
check("at least 21 archetypes, unique slugs", len(archetypes.ARCHETYPES) >= 21 and len(set(archetypes.SLUGS)) == len(archetypes.SLUGS), str(len(archetypes.ARCHETYPES)))
for slug in archetypes.SLUGS:
    p = archetypes.template_path(ROOT, slug)
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    parts = all(h in t for h in ("## Form rules", "## Recall checklist", "## The ideal CV"))
    nq = len(re.findall(r"^\d+\. \*\*", t.split("## Recall checklist")[-1].split("## The ideal CV")[0], re.M)) if parts else 0
    check(f"template {p.name}", parts and nq >= 10 and "Fictional candidate" in t, f"{nq} recall questions")

# 2. title -> archetype mapping
cases = {
    "Forward Deployed Engineer, EMEA": "fde", "Research Engineer, Evals": "research-engineer",
    "Developer Community Manager": "devrel", "Head of Ecosystem": "ecosystem",
    "Director, Stablecoin Partnerships": "stablecoin", "Account Executive, GPU Cloud": "gpu-sales",
    "Technical Recruiter": "talent", "Field Marketing Manager": "events-community",
    "Chief of Staff": "coo", "Business Manager, Technology": "hedge-bridge",
    "AI Transformation Lead": "strategist",
}
for title, want in cases.items():
    got = archetypes.classify(title)[0]
    check(f"classify {title!r}", got == want, f"got {got}, want {want}")
check("classify junk title -> none", archetypes.classify("Office Coordinator")[0] is None)

# 3. 7-second skim: good passes, bad fails
good, bad = cvtext.read_text(S / "cv-good.md"), cvtext.read_text(S / "cv-bad.md")
r_good = skim7.run(good, "Forward Deployed Engineer")
r_bad = skim7.run(bad, "Forward Deployed Engineer")
check("skim7 passes the good CV", not any(r[0] == "FAIL" for r in r_good), str([r[1] for r in r_good if r[0] == "FAIL"]))
_v = "Jane Doe\nForward Deployed Engineer\njane@example.com | +1 415 555 0101\nPython 3.11, OAuth 2, PostgreSQL 16 and Node.js 22.4.\nExperience\nAcme, Engineer, Mar 2022 - Present"
check("skim7 does not count versions or phones as results", any(r[0] == "FAIL" and r[1] == "numbers-up-top" for r in skim7.run(_v, "Forward Deployed Engineer")))
check("skim7 fails the bad CV", sum(r[0] == "FAIL" for r in r_bad) >= 2, str([r[1] for r in r_bad if r[0] == "FAIL"]))

# 4. ATS check: good passes, bad fails on the right reasons
a_good, _ = ats_check.run(S / "cv-good.md")
a_bad, _ = ats_check.run(S / "cv-bad.md") if len(bad.split()) >= 80 else ([("FAIL", "text-layer", "")], {})
bad_names = {r[1] for r in a_bad if r[0] == "FAIL"}
check("ats_check passes the good CV", not any(r[0] == "FAIL" for r in a_good), str([r[1] for r in a_good if r[0] == "FAIL"]))
check("ats_check fails the bad CV", {"name-field", "standard-sections"} <= bad_names or "text-layer" in bad_names, str(sorted(bad_names)))

# 5. posting gap: finds covered and missing terms
g = jd_gap.gap((S / "jd-sample.txt").read_text(encoding="utf-8"), good)
check("jd_gap finds covered terms", "python" in g["covered"], str(g["covered"][:6]))
check("jd_gap finds missing terms", any(t in g["missing"] for t in ("kubernetes", "salesforce", "servicenow")), str(g["missing"][:6]))

# 6. end to end offline: find -> shortlist with config and company cap, in a temp data folder
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, JAK_DATA=d, JAK_LOCATIONS="", JAK_ARCHETYPES="", JAK_TITLE_BLOCKLIST=jak_config.DEFAULTS["JAK_TITLE_BLOCKLIST"], JAK_MIN_SCORE="8", JAK_CAP_PER_COMPANY="1")
    py = sys.executable
    r1 = subprocess.run([py, str(HERE / "find_jobs.py"), "--from-file", str(S / "jobs-sample.json")], env=env, capture_output=True, text=True)
    r2 = subprocess.run([py, str(HERE / "shortlist.py")], env=env, capture_output=True, text=True)
    rows = [json.loads(l) for l in (Path(d) / "shortlist.jsonl").read_text(encoding="utf-8").splitlines()] if (Path(d) / "shortlist.jsonl").exists() else []
    cos = [r["company"] for r in rows]
    check("find_jobs offline run", r1.returncode == 0, r1.stdout.strip().splitlines()[-1] if r1.stdout else r1.stderr[-200:])
    check("shortlist drops intern and junk, keeps archetype roles", r2.returncode == 0 and len(rows) == 3 and "examplelab" in cos, f"{[(r['company'], r['archetype']) for r in rows]}")
    check("shortlist respects company cap", len(cos) == len(set(cos)), str(cos))
    check("shortlist points each job to its template", all((ROOT / r["template"]).exists() for r in rows))

# 6b. blocklist matches whole words: "intern" drops an intern role, not "Internal Tools"
import shortlist  # noqa: E402
_cfg = dict(jak_config.DEFAULTS, JAK_LOCATIONS="")
check("blocklist is whole-word", shortlist.decide({"title": "Internal Tools Engineer, Forward Deployed", "company": "x"}, _cfg, {})[0]
      and not shortlist.decide({"title": "Forward Deployed Intern", "company": "x"}, _cfg, {})[0])

# 7. skills are portable: no absolute paths, every skill has SKILL.md with name and description
for sk in sorted((ROOT / "skills").iterdir()):
    if not sk.is_dir():
        continue
    t = (sk / "SKILL.md").read_text(encoding="utf-8") if (sk / "SKILL.md").exists() else ""
    head_ok = t.startswith("---") and re.search(r"^name: ", t, re.M) and re.search(r"^description: ", t, re.M)
    abs_path = re.search(r"(?i)\b[A-Z]:[\\/]|/home/\w|/Users/\w", t)
    check(f"skill {sk.name}", bool(head_ok) and not abs_path and (sk / "README.md").exists())

bad_count = results.count(False)
print(f"\nselftest: {len(results) - bad_count}/{len(results)} passed")
sys.exit(1 if bad_count else 0)
