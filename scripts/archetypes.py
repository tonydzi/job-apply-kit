"""The 21 vacancy archetypes and the title rules that map a job title to one of them.
One source of truth: shortlist.py, selftest.py and the templates folder all read this file.
Weights: an exact role title scores high (10-14), a generic word scores low (3-6).
The highest total wins; ties go to the archetype listed first."""
import re

ARCHETYPES = [
    # (number, slug, display name, [(regex, weight), ...])
    (1, "fde", "Forward Deployed / Solutions Engineer", [
        (r"forward.?deployed", 10), (r"applied ai", 8), (r"solutions? (architect|engineer)", 8),
        (r"customer (engineer|success engineer)", 7), (r"partner engineer", 6), (r"sales engineer", 6),
        (r"field engineer", 6), (r"implementation", 4)]),
    (2, "coo", "COO / Head of Operations / Chief of Staff", [
        (r"head of (business )?operations", 10), (r"\bbiz.?ops\b|business operations", 9),
        (r"chief of staff", 9), (r"chief operating officer|\bCOO\b", 9), (r"(vp|director|head) of ops\b", 8),
        (r"general manager", 8), (r"strategy (and|&) operations", 7), (r"operations (lead|manager|director)", 6),
        (r"founding operator", 6), (r"special projects", 5)]),
    (3, "strategist", "AI Deployment Strategist / Applied AI", [
        (r"deployment strategist", 12), (r"ai strategist", 9), (r"head of ai\b", 9),
        (r"(ai|enterprise) transformation", 11), (r"adoption (lead|manager|strategist)", 6)]),
    (4, "ai-pm", "AI Product Manager / Founding PM / GTM", [
        (r"product manager", 9), (r"product lead", 7), (r"go.?to.?market|\bgtm\b", 7),
        (r"product marketing", 6), (r"product operations", 5), (r"growth", 4)]),
    (5, "agent-security", "AI Agent Security / Red Team", [
        (r"agent security", 10), (r"security labs", 10), (r"red.?team", 9), (r"trusted computing", 9),
        (r"security (engineer|researcher|architect)", 8), (r"trust (and|&) safety", 7), (r"\bappsec\b", 7),
        (r"\bthreat\b", 6), (r"safety (engineer|analyst)", 6)]),
    (6, "research-engineer", "AI Research Engineer / Member of Technical Staff (Evals)", [
        (r"research engineer", 12), (r"member of technical staff|\bMTS\b", 11),
        (r"research (program|programme) manager", 11), (r"applied research", 10),
        (r"\bevals?\b|evaluations? (engineer|scientist|lead)", 10), (r"interpretability", 10),
        (r"model evaluation", 9), (r"RL environments", 9), (r"training infrastructure", 8),
        (r"research (scientist|operations|ops)", 7), (r"\balignment\b", 7)]),
    (7, "dev-education", "Developer Education / Technical Writer / AI Educator", [
        (r"technical writer", 10), (r"technical (training|instructor)", 10), (r"documentation|\bdocs\b", 8),
        (r"curriculum", 7), (r"technical (content|educator)", 7), (r"\btrainer\b", 6), (r"academy", 6),
        (r"content (engineer|lead)", 5), (r"editor", 4)]),
    (8, "devrel", "Developer Relations / Developer Advocate", [
        (r"developer relations|\bdevrel\b", 10), (r"developer community", 9), (r"developer advocate|\badvocate\b", 8),
        (r"\bevangelist\b", 8), (r"developer experience", 7), (r"developer education|educator", 7),
        (r"\bcommunity\b", 6), (r"developer program", 6), (r"\becosystem\b", 4)]),
    (9, "capital-ir", "Capital Formation / Investor Relations", [
        (r"capital formation", 12), (r"investor relations", 10), (r"capital markets", 9), (r"fundrais", 8),
        (r"\b(ir|lp) (manager|lead|director|relations)\b", 7)]),
    (10, "fund-platform", "Fund Platform / Portfolio Operations / Venture Partner", [
        (r"portfolio operations|portfolio ops", 11),
        (r"investment (associate|principal|partner|analyst|director|manager)", 11),
        (r"value creation", 10), (r"head of platform|platform (director|lead)", 10),
        (r"venture partner|technical partner|operating partner", 10), (r"head of ventures", 10),
        (r"chief of staff to (the )?(partner|ceo|founder|gp)", 10), (r"fund operations|fund ops", 9),
        (r"platform partner", 9), (r"technical due diligence", 8), (r"middle office", 7), (r"\bfund\b", 3)]),
    (11, "hedge-bridge", "Hedge Fund / Trading Firm Non-Quant Bridge Roles", [
        (r"systematic coo|coo office", 12), (r"\bai (strategy|enablement|adoption|transformation)\b", 10),
        (r"\bstrategy (and|&) product\b", 10), (r"business manage(r|ment)", 9),
        (r"platform (project|program|product) manager", 9),
        (r"(investment|trading|research) (technology|platform|product)", 9),
        (r"(data|alternative data) strateg(y|ist)", 8), (r"front.?office", 7), (r"multi.?manager", 6)]),
    (12, "onchain-exchange-bd", "On-Chain Exchange / Perp-DEX Institutional BD", [
        (r"hyperliquid|\bhyperevm\b", 12), (r"institutional (onboarding|bd|sales|partnerships)", 8),
        (r"defi (bd|growth|institutional|partnerships)", 7)]),
    (13, "exchange-infra", "Exchange and Trading Infrastructure", [
        (r"\bperps?\b|perpetual", 9), (r"market.?mak", 9), (r"\bHFT\b|high.frequency", 9), (r"matching engine", 9),
        (r"trading (infrastructure|systems|platform)", 8), (r"hedge fund", 7), (r"\bderivatives\b", 6),
        (r"\bexchange\b", 5), (r"\bliquidity\b", 5), (r"\bOTC\b", 5), (r"\bbrokerage\b", 5)]),
    (14, "stablecoin", "Stablecoin / Payments Infrastructure BD", [
        (r"stablecoin", 10), (r"\bCBDC\b", 9), (r"digital currenc", 7), (r"tokeni[sz]ation", 6),
        (r"\bissuer\b", 6), (r"payments? (lead|strategy|partnerships)", 6), (r"\btreasury\b", 4)]),
    (15, "ecosystem", "Head of Ecosystem / Ecosystem Growth", [
        (r"head of ecosystem", 12), (r"ecosystem (growth|lead|manager|development|partnerships)", 10),
        (r"grants? (program|lead|manager)", 7), (r"ecosystem\b", 6)]),
    (16, "accelerators", "Startup Ecosystem: Accelerators and Incubators", [
        (r"\baccelerator\b", 10), (r"\bincubator\b", 10), (r"startup program", 9),
        (r"(head|director|manager) of (startups?|programs?)", 8), (r"founder (coach|success|experience)", 8),
        (r"\bcohort\b", 7), (r"\bdemo day\b", 7), (r"startups? team", 7), (r"venture (studio|builder)", 7),
        (r"\bgrants?\b", 6), (r"\bfoundation\b", 5)]),
    (17, "bd-partnerships", "BD / Partnerships / Entrepreneur in Residence", [
        (r"entrepreneur in residence|\beir\b", 10), (r"business development", 9), (r"\bpartnerships?\b", 8),
        (r"\balliances\b", 7), (r"strategic (partner|initiatives)", 7), (r"startup (program|lead)", 7),
        (r"corporate development", 6), (r"\bventure\b", 5)]),
    (18, "gpu-sales", "AI Compute / GPU Capacity Sales", [
        (r"infrastructure sales", 10), (r"ai compute|compute (platform|infrastructure|capacity)", 10),
        (r"account executive", 9), (r"enterprise sales", 9), (r"hardware sales|semiconductor", 9),
        (r"\bGPU\b|\bHPC\b", 8), (r"technical account manager", 8), (r"data ?cent(er|re)", 7),
        (r"sales (director|manager|lead)", 7), (r"capacity (planning|sales)", 6),
        (r"\bchannel\b|distribution partner", 5)]),
    (19, "market-entry", "US Market Entry / Landing Lead for International AI Companies", [
        (r"venture ecosystem lead", 14), (r"landing (lead|manager)", 12),
        (r"(us|north america|americas) (ecosystem|market[- ]entry|expansion) (lead|head|director|manager)", 12),
        (r"(silicon|developer|partner) ecosystem (partnerships )?(director|lead)", 11)]),
    (20, "talent", "Technical Recruiting / Talent Partner", [
        (r"technical (recruit(er|ing)|sourcer)", 12), (r"head of (talent|recruiting|people)", 11),
        (r"recruit(er|ing|ment) (lead|manager|partner|director)", 10),
        (r"talent (partner|acquisition|lead|sourcer|scout)", 10),
        (r"\bsourcer\b", 9), (r"talent (brand|operations|programs?)", 8),
        (r"recruit(ing|ment) (operations|programs?|coordinator)", 7), (r"\brecruit", 6)]),
    (21, "events-community", "Events, Field Marketing and Community Programs", [
        (r"field marketing", 12), (r"(head|director|vp) of events", 12), (r"head of community", 11),
        (r"events? (lead|manager|marketing|producer|programs?|strategist|operations)", 10),
        (r"event marketing|experiential marketing", 10), (r"community (manager|lead|programs?|engagement)", 7),
        (r"\bconference\b|\bsummit\b|\bmeetups?\b", 7)]),
]

COMPILED = [(n, slug, name, [(re.compile(p, re.I), w) for p, w in rules]) for n, slug, name, rules in ARCHETYPES]
SLUGS = [a[1] for a in ARCHETYPES]
NAMES = {a[1]: a[2] for a in ARCHETYPES}
NUMBERS = {a[1]: a[0] for a in ARCHETYPES}


def score_title(title):
    """[(score, slug, name), ...] best first; empty list if nothing matches."""
    res = []
    for n, slug, name, rules in COMPILED:
        s = sum(w for rx, w in rules if rx.search(title or ""))
        if s:
            res.append((s, -n, slug, name))
    res.sort(reverse=True)
    return [(s, slug, name) for s, _, slug, name in res]


def classify(title):
    """(slug, score) of the best archetype, or (None, 0)."""
    r = score_title(title)
    return (r[0][1], r[0][0]) if r else (None, 0)


def template_path(root, slug):
    return root / "templates" / "ideal-cv" / f"{NUMBERS[slug]:02d}-{slug}.md"
