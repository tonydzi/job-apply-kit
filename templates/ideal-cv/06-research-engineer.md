# Ideal CV template 06: AI Research Engineer / Member of Technical Staff (Evals)

> **Fictional candidate.** Every name, employer, number, email and link below is invented. It shows the market bar and the FORM of a CV that passes ATS parsing and a 7-second recruiter skim for this archetype. Never copy a fact from here into your own CV: your CV gets only facts you can prove with a document, a link or a person.

## How to use this template (15 minutes)

1. Read the **form rules**. They are the reason this CV gets through.
2. Go through the **recall checklist** and write your own answer to every question in `my/recall/06-research-engineer.md`. The questions are what a strong candidate can answer without thinking; most people discover 3 to 5 forgotten projects here.
3. Put the answers that you can prove into your master profile, then build your CV for this archetype in the **same shape** as the ideal CV below. A gap stays a gap: close it with work, not with wording.
4. Tags like `[Q5 open]` next to a line say which checklist question feeds that line. `open` means name names, dates and links. `nda-ok` means industry, stage and scale are enough. Tags never go into a real CV.

## Form rules for this archetype

1. **One title:** Research Engineer (or Member of Technical Staff, Evals), as listed in the posting. In the CV header, include your city, office availability, email, GitHub, and one website.
2. **Use three separate summary lines.** Skip commentary on the company's hiring process.
3. **Selected systems: 3-5 public systems.** For each, include a link, one metric, and one sentence on what would have broken without your work.
4. **Bullet = task · what you did hands-on · denominator · link.** Define what each ratio measures and provide a URL.
5. **Experience:** Put work relevant to the target title first. Give older roles two lines each.
6. **Skills: Include only what a bullet supports.** State your actual level of experience with C++ and PyTorch.
7. **Education:** Lead with the degree most relevant to your technical work. Keep activities outside work to one line.
8. **Use one NDA line** for the entire CV. Be candid: "limited experience", "not used daily".

## Recall checklist: what a strong candidate can answer

1. **Can you share the full URL of a merged PR you contributed to in an evaluation project and explain in one sentence what changed in the run?**
   - Disclosure: open: name names, dates, links. The link lets reviewers verify the public PR.
2. **Have you completed a project where you designed an experiment, ran it on a strong model, analyzed the results, and produced a working engineering artifact beyond the write-up?**
   - Disclosure: open: name names, dates, links. A research project you owned.
3. **Did you write PyTorch code, build Python infrastructure, or do both? Which can you back up with an example? For a DeepMind RE role, how much hands-on ML experience can you honestly claim?**
   - Disclosure: open: name names, dates, links. Hands-on PyTorch experience.
4. **How did you isolate untrusted agent code, and what happened when it tried to cross that boundary?**
   - Disclosure: open: name names, dates, links. Isolation you implemented.
5. **What did you log at each agent step, and how could a person or judge read those logs?**
   - Disclosure: open: name names, dates, links. Logging you implemented.
6. **Did you use an automated judge, and how did you check its accuracy?**
   - Disclosure: open: name names, dates, links. Judge you built or validated.
7. **Did you maintain a golden set and version the dataset? Can you replay an evaluation?**
   - Disclosure: open: name names, dates, links. Golden sets you maintained.
8. **Have you built an evaluation that can block a release before deployment?**
   - Disclosure: open: name names, dates, links. Release gate you built.
9. **In one evaluation campaign you ran, how many runs, environments, and models did you use, and over what period?**
   - Disclosure: open: name names, dates, links. Scale of evaluation campaigns you ran.
10. **What bug did you find by reading a transcript, and how did you turn it into a test?**
   - Disclosure: open: name names, dates, links. A bug you found yourself.
11. **Which production incident did you trace to its root cause using logs? When did it happen, and what was the impact?**
   - Disclosure: open: an incident you can discuss publicly · nda-ok: a client incident without names. Share public incident details and anonymize client incidents.
   - Never disclose: client data
12. **Do you use C++ daily? What have you done with Linux, threads, memory, or networking, and can you give one latency or throughput figure?**
   - Disclosure: open: name names, dates, links. Hands-on C++ skills.
13. **Have you been on-call, and what alert woke you up at night?**
   - Disclosure: open: on-call work you can discuss publicly · nda-ok: client on-call work, industry only. Show on-call experience while protecting client details.
   - Never disclose: client data
14. **Which library did you work on that other engineers extend beyond calling its API?**
   - Disclosure: open: name names, dates, links. A library you contributed to that others build on.
15. **How many hours per week do you currently spend coding, excluding management?**
   - Disclosure: open: name names, dates, links. Your current hands-on workload.
16. **Where did you publish your two strongest pieces, and can you link directly to each one?**
   - Disclosure: open: name names, dates, links. Your publications.
17. **How many days per week can you work from an office in the Bay Area or London?**
   - Disclosure: open: name names, dates, links. Your office availability.
18. **Are you a US citizen? If a NIST posting lists US citizenship as required, do you meet that requirement?**
   - Disclosure: open: name names, dates, links. Citizenship eligibility.
19. **Which two people have reviewed your code and would agree to serve as a reference?**
   - Disclosure: open: name names, dates, links. References need to agree first.
20. **Have you published a short write-up about an evaluation of yours that failed?**
   - Disclosure: open: name names, dates, links. Your public write-up.
21. **What technical decision did you make, what measurement system did you build, and what artifact shows the result you owned?**
   - Disclosure: open: name names, dates, links. A technical decision and outcome you owned.

## The ideal CV (fictional)

**NIKHIL VERMA**
**Research Engineer, Evals**
San Francisco, CA · open to 3 days a week in the Bay Area office · nikhil.verma@example.com · github.com/nikhilverma-example · nikhilverma.example.com · US work authorization via visa; not a US citizen **[Q17 open]****[Q18 open]**

### Summary
Research engineer building evaluation harnesses and agent infrastructure; about 30 hours a week of code, 5 of management. **[Q15 open]**
Merged contributor to inspect_ai; shipped one open harness across 1,200 runs, 6 environments and 4 models. **[Q1 open]****[Q9 open]**
Gates releases on evals, with a 200-example judge audit at 0.81 agreement. **[Q6 open]****[Q8 open]**

### Selected systems
- **evalharness**: open harness, 4 models, deterministic replay by dataset hash; without it results could not be reproduced. **[Q2 open]****[Q7 open]**
- **agent-sandbox-runner**: untrusted agent code in a no-network container, write attempts to mounted volumes caught at the boundary. **[Q4 open]**
- **steptrace**: logs input, tool, arguments, output and cost per agent step, read through a timeline. **[Q5 open]**

### Skills
Python · C++ (Linux, threads, network; not a daily language) · Model evaluation · Evaluation harness · Inspect · Failure modes · Deterministic repro · Regression test · Reproducibility · Sandboxed runtime · Experiment orchestration · Traces · LLM-as-judge · Open source · Production on-call · Experimental design · CI/CD · PyTorch (shallow, mostly Python infrastructure around runs) **[each claim is backed by a bullet below]**

### Experience

**Research Engineer** - Aperture AI Evals, San Francisco | Feb 2023 - Present
*Evaluation and agent infrastructure*
*Selected internal projects anonymized due to confidentiality obligations.*
- Merged a PR to inspect_ai adding a retry on tool timeout; long trajectories stopped failing: github.com/UKGovernmentBEIS/inspect_ai/pull/0000 **[Q1 open]**
- Completed one experiment end to end: design, 4 models, analysis, and an open harness as the engineering artifact. **[Q2 open]**
- Wrote PyTorch code only at shallow depth; main work is Python infrastructure around runs. **[Q3 open]**
- Ran untrusted agent code in a container without network. **[Q4 open]**
- Logged input, tool, arguments, output and cost on every agent step. **[Q5 open]**
- Validated the automatic judge on 200 human-labeled examples, agreement 0.81. **[Q6 open]**
- Versioned the dataset and kept a golden set; any evaluation can be replayed by hash. **[Q7 open]**
- Made the evaluation block the release, not report after it. **[Q8 open]**
- Ran one campaign of 1,200 runs, 6 environments, 4 models over three weeks. **[Q9 open]**
- Found by eye a transcript bug where the model cited the wrong document; it became a test. **[Q10 open]**
- Traced a production incident to a cache race that lost 40 minutes of runs. **[Q11 open]**
- Carried on-call; the run-queue overflow woke me at night. **[Q13 open]**
- Extended the scorer library that other engineers extend, not only call. **[Q14 open]**
- Replaced an LLM judge on a binary metric with a rubric and owned the artifact. **[Q21 open]**
- Wrote a short public post analyzing my own evaluation failure. **[Q20 open]**

**Software Engineer** - Pacific Systems, Seattle | Jul 2018 - Jan 2023
- Worked in Linux with threads and networking; C++ was not a daily language, stated plainly. **[Q12 open]**

### Education
MS Computer Science, University of Washington · BTech Computer Science, IIT Bombay

**Languages:** English (fluent), Hindi (native).
**Public proof:** preprint and technical report at nikhilverma.example.com/papers **[Q16 open]** · references: two engineers who read the code, names available **[Q19 open]**
