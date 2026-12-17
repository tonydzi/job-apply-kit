# tailor-cv (stage 4)

**What it does.** Turns your archetype CV into a CV for one specific posting, using only facts from your master profile.

**Run the helper.**
```
python scripts/jd_gap.py data/jd/acme-fde.txt my/cv/fde.md
```
It lists posting terms your CV already covers and the ones it misses. Missing does not mean "add the word". It means "do I have a real fact for this?"

**Why one CV per vacancy.** ATS search and AI review match the words of the posting. A recruiter compares the top third of your CV with the posting in seconds. A generic CV loses both.

**Why one master profile.** Several CVs with different facts about the same job get noticed when one recruiter sees two of your applications.
