# For AI agents (Codex, Gemini CLI, Cursor, Aider, Claude Code, any other)

This repository is a job-application kit. Work from the repository root; wherever a skill says `{{JAK_HOME}}`, use the repository root.

1. The pipeline and its rules: `skills/job-apply/SKILL.md`. Read it first.
2. Each stage has its own instructions: `skills/<stage>/SKILL.md`.
3. Order for each new archetype: stage 5 (`ideal-cv-review`) builds the base CV `my/cv/<archetype>.md` once, then stage 4 (`tailor-cv`) makes one copy per vacancy.
4. Commands say `python`; on Windows run them as `py -3`, on macOS and Linux as `python3` if `python` is not found.
5. Tools are plain Python 3 scripts in `scripts/` (standard library only; `pdfminer.six` optional for PDFs). Run `python scripts/selftest.py` to confirm the setup.
6. The candidate's private data lives only in `my/` and `data/` (both git-ignored). Never commit them, never send them anywhere except the employer's own application form. Optional outside checks (a second model, a resume scanner) get a copy without phone, email and address, and only if the human agreed.
7. Never invent facts about the candidate. Missing fact = ask the human one direct question.


**Stop if the profile is still the example.** If `my/profile.json` has the name `Alex Morgan` or any email ending in `@example.com`, stop and ask the person for their real facts. Never build a CV or submit an application from the example profile.
