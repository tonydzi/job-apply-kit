"""Get the plain text layer of a CV, the same text an ATS parser and a recruiter search see.
.txt / .md are read directly (markdown marks stripped). .pdf needs `pip install pdfminer.six`
or the `pdftotext` command (poppler). A PDF with no text layer (scanned image) is a fail by itself."""
import re
import shutil
import subprocess
from pathlib import Path


def strip_md(t):
    t = re.sub(r"\*\*\[[^\]]*\]\*\*", "", t)          # template tags like **[Q3 open]**
    t = re.sub(r"^#{1,6}\s*", "", t, flags=re.M)
    t = t.replace("**", "").replace("__", "")
    t = re.sub(r"(?<!\w)[*_](\S[^*_\n]*?)[*_](?!\w)", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return t


def read_text(path):
    p = Path(path)
    if p.suffix.lower() == ".pdf":
        try:
            from pdfminer.high_level import extract_text  # type: ignore
            return extract_text(str(p))
        except ImportError:
            pass
        exe = shutil.which("pdftotext")
        if exe:
            return subprocess.run([exe, "-layout", str(p), "-"], capture_output=True, text=True, encoding="utf-8").stdout
        raise SystemExit("PDF needs a text extractor: pip install pdfminer.six  (or install poppler pdftotext)")
    if p.suffix.lower() in (".docx", ".doc", ".odt", ".rtf", ".pages"):
        raise SystemExit(f"{p.name}: export it to PDF (or save as .txt) and run the check on that file")
    t = p.read_text(encoding="utf-8", errors="replace")
    return strip_md(t) if p.suffix.lower() in (".md", ".markdown") else t


def lines(text):
    return [l.strip() for l in text.splitlines() if l.strip()]
