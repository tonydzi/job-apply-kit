# submit-application (stage 8)

**What it does.** Fills the application form from your saved answers, attaches the CV that passed the checks, submits, and records proof.

**Key idea.** Most automatic rejections come from form answers, not CV layout. Keep `my/answers.json` exact and from documents; stop on any question you cannot answer truthfully.

**Log.**
```
python scripts/log_apply.py --company acme --title "Forward Deployed Engineer" --url https://... --cv my/cv/acme-fde.pdf --proof "confirmation email 2026-05-02"
python scripts/log_apply.py --list
```

**Browser automation.** Works with any agent that can drive a browser (Claude in Chrome, Playwright, Selenium). The kit stays tool-neutral; the rules in SKILL.md are what matter.
