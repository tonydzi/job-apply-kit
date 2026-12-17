"""Scan a folder for things that must not go public: keys, tokens, real emails, phone numbers,
absolute home paths, and any words you list (your surname, employer, client names).

Usage:
  python scripts/leak_scan.py [folder] [--deny "word1,word2"]
Allowed on purpose: @example.com emails and 555 phone numbers in the fictional templates.
Exit code: 0 = clean, 1 = findings."""
import argparse
import re
import sys
from pathlib import Path

PATTERNS = {
    "private-key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "api-key": r"\b(sk-[A-Za-z0-9_-]{20,}|AK[I]A[0-9A-Z]{16}|A[I]za[0-9A-Za-z_-]{35}|gh[pousr]_[A-Za-z0-9]{30,}|xox[baprs]-[A-Za-z0-9-]{10,}|hf_[A-Za-z0-9]{30,})\b",
    "bearer": r"(?i)\bbearer\s+[A-Za-z0-9_\-.=+/]{16,}|\b(token|secret|password|passwd|api[_-]?key)['\"]?\s*[:=]\s*['\"][^'\"\s]{8,}['\"]|\b(token|secret|password|passwd|api[_-]?key)\s*[:=]\s*[A-Za-z0-9_\-./+]{12,}",
    "email": r"[\w.+-]+@[\w-]+(\.[\w-]+)+",
    "phone": r"(?<![\w.])\+\d[\d\s().-]{8,}\d|(?<![\w.+-])\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?![\w-])",
    "home-path": r"(?i)\b[A-Z]:[\\/](Users|Documents and Settings)[\\/]|/home/[a-z0-9_-]+/|/Users/[A-Za-z0-9_-]+/",
    "telegram-chat-id": r"(?<!\d)-100\d{9,}(?!\d)",
}
ALLOW_EMAIL = re.compile(r"@example\.(com|org)$|^noreply@|^git@github\.com$", re.I)
ALLOW_PHONE = re.compile(r"\b5550?[\s.-]?01\d\d\b|\(?\b555\)?[\s.-]\d{3}[\s.-]\d{4}|7946 0")
SECRET_KINDS = {"private-key", "api-key", "bearer"}   # never print the secret itself
TEXT_EXT = {".md", ".py", ".sh", ".ps1", ".txt", ".json", ".jsonl", ".csv", ".env", ".yml", ".yaml", ".toml", ".cfg", ".ini", ".conf", ".properties", ".xml", ".example", ""}


def scan(root, deny):
    hits, skipped = [], []
    for p in Path(root).rglob("*"):
        if not p.is_file() or ".git" in p.parts or "__pycache__" in p.parts:
            continue
        if p.suffix.lower() not in TEXT_EXT and not p.name.endswith(".env"):
            continue
        try:
            t = p.read_text(encoding="utf-8")
        except Exception:
            skipped.append(str(p.relative_to(root)))
            continue
        if p.name == "leak_scan.py":
            t = t.split("PATTERNS = {", 1)[0] + t.split("TEXT_EXT", 1)[-1]   # do not flag our own regexes
        for i, line in enumerate(t.splitlines(), 1):
            for kind, rx in PATTERNS.items():
                for m in re.finditer(rx, line):
                    s = m.group(0)
                    if kind == "email" and ALLOW_EMAIL.search(s):
                        continue
                    if kind == "phone" and ALLOW_PHONE.search(s):
                        continue
                    shown = s[:6] + "...(redacted)" if kind in SECRET_KINDS else s[:60]
                    hits.append((str(p.relative_to(root)), i, kind, shown))
            for w in deny:
                if w and re.search(r"(?i)\b" + re.escape(w) + r"\b", line):
                    hits.append((str(p.relative_to(root)), i, "deny-word", w))
    for s in skipped:
        hits.append((s, 0, "unreadable", "not UTF-8 text, check it by hand"))
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--deny", default="", help="comma-separated words that must not appear (your surname, clients)")
    a = ap.parse_args()
    if not Path(a.folder).is_dir():
        print(f"leak_scan: folder not found: {a.folder}")
        return 2
    hits = scan(a.folder, [w.strip() for w in a.deny.split(",") if w.strip()])
    for h in hits:
        print(f"{h[0]}:{h[1]}  {h[2]}  {h[3]}")
    print(f"leak_scan: {'CLEAN' if not hits else str(len(hits)) + ' finding(s)'}")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
