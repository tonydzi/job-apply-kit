#!/usr/bin/env sh
# Install the job-apply kit: create your private folders, copy the skills to your agent, run the self-test.
# Usage: ./install.sh            (skills go to ~/.claude/skills, the Claude Code default)
#        JAK_SKILLS_DIR=~/.codex/skills ./install.sh    (any other agent that reads SKILL.md folders)
set -e
KIT="$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))"
cd "$KIT"
# python3 first; skip the Windows Store "python" stub in WindowsApps, which only opens the Store
PY="$(command -v python3 2>/dev/null | grep -vi windowsapps || command -v python 2>/dev/null | grep -vi windowsapps || command -v py 2>/dev/null || true)"
[ -n "$PY" ] || { echo "Python 3.9+ is required: https://www.python.org/downloads/"; exit 1; }

[ -f config.env ] || cp config.example.env config.env
mkdir -p my/cv my/recall data
[ -f my/profile.json ] || cp templates/profile.example.json my/profile.json
[ -f my/answers.json ] || cp templates/answers.example.json my/answers.json

# skills folder: environment variable first, then JAK_SKILLS_DIR= in config.env, then the Claude Code default
[ -n "$JAK_SKILLS_DIR" ] || JAK_SKILLS_DIR="$(sed -n 's/^JAK_SKILLS_DIR=//p' config.env | tr -d '\r"' | tail -n 1)"
case "$JAK_SKILLS_DIR" in "~"*) JAK_SKILLS_DIR="$HOME${JAK_SKILLS_DIR#\~}";; esac
DEST="${JAK_SKILLS_DIR:-$HOME/.claude/skills}"
mkdir -p "$DEST"
for d in skills/*/; do
  n="$(basename "$d")"
  if [ -f "$DEST/$n/SKILL.md" ]; then cp "$DEST/$n/SKILL.md" "$DEST/$n/SKILL.md.bak.$(date +%Y%m%d%H%M%S)"; echo "note: existing $DEST/$n/SKILL.md backed up to SKILL.md.bak.*"; fi
  mkdir -p "$DEST/$n"
  # write the kit path into the skill so it works from any folder
  KIT_SED="$(printf '%s' "$KIT" | sed 's/[\\|&]/\\&/g')"   # a path with & | or \ stays literal
  sed "s|{{JAK_HOME}}|$KIT_SED|g" "$d/SKILL.md" > "$DEST/$n/SKILL.md"
done
echo "skills installed to $DEST: $(ls skills | tr '\n' ' ')"
"$PY" scripts/selftest.py
