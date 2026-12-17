# recruiter-skim-7s (stage 6)

**What it does.** Checks what a recruiter sees in the first 7 seconds: the top third of page one.

**Run.**
```
python scripts/skim7.py my/cv/acme-fde.md --target "Forward Deployed Engineer" --jd data/jd/acme-fde.txt
```
Exit code 0 = no blocking problem.

**What it checks.** Name alone on the first line, the posting's title right under it, a dated current role visible, at least two numbers up top, no wall of text, no filler adjectives, posting words present in the top block.

**Second opinion.** For roles you really want, ask a second model to score the CV blind with the same rubric (see SKILL.md step 4).
