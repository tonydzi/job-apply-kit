"""Config loader: config.env (or config.example.env) in the kit root, overridden by environment variables.
Paths are resolved relative to the kit root, so the kit works from any folder on any OS."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DEFAULTS = {
    "JAK_PROFILE": "my/profile.json",
    "JAK_ANSWERS": "my/answers.json",
    "JAK_CV_DIR": "my/cv",
    "JAK_DATA": "data",
    "JAK_BOARDS": "config/boards.txt",
    "JAK_ARCHETYPES": "",
    "JAK_TITLE_BLOCKLIST": "intern,new grad,campus,tutor,annotator,rater",
    "JAK_LOCATIONS": "",
    "JAK_MIN_SCORE": "8",
    "JAK_CAP_PER_COMPANY": "4",
    "JAK_CAP_DAYS": "180",
}


# list settings where an empty value means "no filter"; an empty env var clears the file value
CLEARABLE = {"JAK_ARCHETYPES", "JAK_TITLE_BLOCKLIST", "JAK_LOCATIONS"}


def _read_env_file(path):
    out = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def load():
    cfg = dict(DEFAULTS)
    f = ROOT / "config.env"
    src = f if f.exists() else ROOT / "config.example.env"
    cfg.update({k: v for k, v in _read_env_file(src).items() if v != "" or k in CLEARABLE})
    cfg.update({k: v for k, v in os.environ.items() if k.startswith("JAK_") and (v != "" or k in CLEARABLE)})
    return cfg


def path(key, cfg=None):
    cfg = cfg or load()
    p = Path(os.path.expanduser(cfg[key]))
    return p if p.is_absolute() else ROOT / p


def csv(key, cfg=None):
    cfg = cfg or load()
    return [x.strip().lower() for x in cfg.get(key, "").split(",") if x.strip()]
