# Ideal CV template 05: AI Agent Security / Red Team

> **Fictional candidate.** Every name, employer, number, email and link below is invented. It shows the market bar and the FORM of a CV that passes ATS parsing and a 7-second recruiter skim for this archetype. Never copy a fact from here into your own CV: your CV gets only facts you can prove with a document, a link or a person.

## How to use this template (15 minutes)

1. Read the **form rules**. They are the reason this CV gets through.
2. Go through the **recall checklist** and write your own answer to every question in `my/recall/05-agent-security.md`. The questions are what a strong candidate can answer without thinking; most people discover 3 to 5 forgotten projects here.
3. Put the answers that you can prove into your master profile, then build your CV for this archetype in the **same shape** as the ideal CV below. A gap stays a gap: close it with work, not with wording.
4. Tags like `[Q5 open]` next to a line say which checklist question feeds that line. `open` means name names, dates and links. `nda-ok` means industry, stage and scale are enough. Tags never go into a real CV.

## Form rules for this archetype

1. **Use a one-line title from the JD:** AI Security Engineer, Agent Red Team. Keep your past job titles accurate.
2. **Header:** name, city, email, phone, full GitHub URL, one website, and a one-line clearance statement.
3. **Summary 4 sentences:** years and areas of security experience · attack class · artifact to review · clearance.
4. **Skills by group:** Attacks, Controls, Frameworks, Tools, Languages. Cite a specific item or identifier for each framework (OWASP, MITRE ATLAS, NIST AI RMF).
5. **Experience: engineering bullets** «system · attack or control · measurement · link». For each metric, include the number of vectors, denominator, model, and date.
6. **Selected artifacts 3-6 links**, each labeled with the class as named by OWASP or the JD.
7. **Format:** Experience, Skills, Education, Projects. Make the text selectable. Include Talks and disclosures only if they have a public page.
8. **One NDA line** for the entire CV. Measure refusal and over-refusal separately.

## Recall checklist: what a strong candidate can answer

1. **Do you have a CVE, a coordinated disclosure, or a valid report on a bounty platform? What were the identifier, date, vulnerability class, and fix?**
   - Disclosure: open: name names, dates, links. Public CVEs and reports are verifiable.
   - Never disclose: unpublished vulnerabilities
2. **Do you have a public writeup on a jailbreak or indirect prompt injection? What were the target, date, and vector, and what showed a tool action or data leak beyond the model's reply?**
   - Disclosure: open: name names, dates, links. The public writeup is verifiable by link.
3. **Did you chain multiple techniques to achieve a specific objective?**
   - Disclosure: open: published findings on how techniques were combined · nda-ok: client work in general terms. Share the published findings and keep client details confidential.
   - Never disclose: unpublished client vulnerabilities
4. **Did you test an agent workflow for non-obvious prompt injection? Where did the untrusted text come from (RAG, a ticket, an email, a tool, or memory)?**
   - Disclosure: open: tests you can share publicly · nda-ok: describe the client's workflow by industry. Share public tests and describe client work in general terms.
   - Never disclose: client vulnerabilities
5. **Do you have a threat model for one system that shows its trust boundaries, five risks, and a control for each?**
   - Disclosure: open: threat model for your own system · nda-ok: client threat model without details. You can share your own threat model. Client threat models stay confidential.
   - Never disclose: client diagrams
6. **Which OWASP LLM Top 10 item did you address in a live system, and which version of the list did you use?**
   - Disclosure: open: name names, dates, links. Addressing an OWASP item shows hands-on skill.
7. **Which risk from the agentic list did you analyze? Can you give its exact name from the document?**
   - Disclosure: open: name names, dates, links. Your knowledge of the list can be checked live.
8. **Did you map a finding to a MITRE ATLAS technique? What was its identifier?**
   - Disclosure: open: ATLAS technique for public findings · nda-ok: client report without details. You can share ATLAS mappings for your public findings.
   - Never disclose: unpublished vulnerabilities
9. **Which NIST AI RMF functions did you apply, Govern, Map, Measure or Manage, and on which system?**
   - Disclosure: open: applications of the NIST AI RMF you can discuss publicly · nda-ok: use on a client system without details. Describe how you applied the framework.
   - Never disclose: client data
10. **How did you isolate network access, files, and secrets during tool execution?**
   - Disclosure: open: name names, dates, links. Share how you isolated tool execution in a setting you can discuss publicly.
11. **How did you enforce least privilege and require human approval? What was the bypass rate, and how many attempts did you make?**
   - Disclosure: open: approval test results you can share publicly · nda-ok: describe client results by industry. Keep client metrics confidential.
   - Never disclose: client metrics
12. **Did you measure refusal and over-refusal separately?**
   - Disclosure: open: name names, dates, links. You can share refusal metrics from your own harness.
13. **For an evaluation harness you used, what dataset, scorer, number of runs, model, date, and link can you provide? What framework did the code use, if any?**
   - Disclosure: open: name names, dates, links. Your own harness is public.
14. **Which tools did you use for attacks or measurements: Burp, PyRIT, garak, promptfoo, or your own framework?**
   - Disclosure: open: name names, dates, links. This shows which tools you used firsthand.
15. **In an incident you handled, what failed, how did you detect it, how long did containment take, and what control did you add?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. You can describe the client incident without naming the client.
   - Never disclose: unpublished vulnerabilities, client name
16. **Did you find a way around authorization, business logic, a rate limit, or an API key requirement?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Client bypass details stay confidential until patched.
   - Never disclose: unpublished vulnerabilities
17. **Did you audit a contract? What class of bug did you find, and did you write a report?**
   - Disclosure: open: published contract audits · nda-ok: private client audits without details. You can share published audits. Private client audits stay confidential.
   - Never disclose: unpublished vulnerabilities
18. **Did you publish a writeup for a CTF or on another challenge platform?**
   - Disclosure: open: name names, dates, links. Public CTF writeups are verifiable.
19. **Did you give a talk presenting a technique of your own?**
   - Disclosure: open: name names, dates, links. Your talk has a public record.
20. **What Python or C++ code did you write to find bugs or run an eval? Can you link to it?**
   - Disclosure: open: name names, dates, links. Your own code is public.
21. **If you contributed to an open-source project, what was the project and what is the PR number?**
   - Disclosure: open: name names, dates, links. A public PR is verifiable by number.
22. **Did you work with AWS IAM, Kubernetes, or secrets management? Which cloud skills can you back up with hands-on experience?**
   - Disclosure: open: cloud setup you can discuss publicly · nda-ok: describe the client's cloud work by industry. Share public details about the stack and describe client work in general terms.
   - Never disclose: client secrets
23. **Does the role require security vetting? What clearance do you currently hold, and can you meet the role's stated requirements?**
   - Disclosure: open: name names, dates, links. This clarifies your clearance status.
24. **Can you turn a failure mode into a rubric, a regression suite, and instructions for what to fix? Can you point to at least three examples? If you have fewer than three, add another public example before using this work to support a senior red team application.**
   - Disclosure: open: failure modes you can discuss publicly · nda-ok: client examples without names. Share public examples and keep client identities confidential.
   - Never disclose: client vulnerabilities

## The ideal CV (fictional)

**SAM KOWALCZYK**
**AI Security Engineer, Agent Red Team**
London, UK · UK work authorization; security clearance not currently held, ready for vetting **[Q23 open]** · sam.kowalczyk@example.com · +44 20 7946 0155 · github.com/samkowalczyk-example · agentsec.example.com

### Summary
Security engineer with 8 years in application and AI security, focused on prompt injection and tool-misuse chains against agents. **[Q1 open]****[Q3 open]**
Published CVE (SSRF through a tool URL in an agent routing library, 2025) and a public indirect-injection writeup (March 2026). **[Q1 open]****[Q2 open]**
Open harness of 480 cases, two models, scored by rubric, public on GitHub. **[Q13 open]**
Merged PR to an MCP SDK; talk on "memory as a delivery channel". **[Q19 open]****[Q21 open]**

### Skills
**Attacks:** Prompt injection · Indirect prompt injection · Agent hijacking · Tool misuse · Excessive agency · RAG poisoning · Privilege escalation · Jailbreak · Memory poisoning
**Controls:** Least privilege · Sandboxing · Human-in-the-loop · Guardrails · Deny-by-default egress
**Frameworks:** OWASP LLM Top 10 (2025) · MITRE ATLAS · NIST AI RMF
**Tools:** Burp · garak · promptfoo · custom agent-chain framework
**Languages:** Python · C++ (parser fuzzing) **[each claim is backed by a bullet below]**

### Experience

**Senior Security Engineer, AI** - Tessellate Labs, London | Sep 2021 - Present
*AI red teaming and agent security*
*Selected client engagements anonymized due to confidentiality obligations.*
- Reported an SSRF via tool URL in an agent routing library (CVE, 2025) and a valid bounty report for tool-authorization bypass. **[Q1 open]**
- Published an indirect prompt injection via an HTML comment in a RAG corpus (March 2026); impact was an internal API call that deleted data, not a bad reply. **[Q2 open]**
- Chained injection in a document, privilege escalation through a memory cache, and secret exfiltration to an outbound webhook. **[Q3 open]**
- Tested one agent workflow through three separate doors: RAG, tickets and email. **[Q4 open]**
- Drew the threat model for one system: trust boundaries, five risks, a control and a test for each. **[Q5 open]**
- Closed LLM01 (prompt injection) and LLM06 (sensitive data disclosure) live, OWASP LLM list 2025. **[Q6 open]**
- Analyzed excessive tool autonomy using the names from the agentic list. **[Q7 open]**
- Mapped a finding to a MITRE ATLAS technique and cited the ID in the report. **[Q8 open]**
- Applied NIST AI RMF Measure and Manage to one ticket-classification system. **[Q9 open]**
- Isolated execution: deny-by-default network, ephemeral container for files, secrets only through a broker with short TTL. **[Q10 open]**
- Held least privilege with a human gate: 3 bypasses in 210 attempts. **[Q11 open]**
- Measured refusal and over-refusal separately: 2% misses against 11% false refusals. **[Q12 open]**
- Built a 480-case dataset with a rubric scorer, 6 runs, 2 models (April 2026). **[Q13 open]**
- Attacked with Burp, garak, promptfoo and an in-house agent-chain framework. **[Q14 open]**
- Handled an incident where an agent went to a foreign domain after injection; found in egress logs, stopped in 25 minutes, domain allow-list added. **[Q15 nda-ok]**
- Bypassed an API rate limit by changing the session header; fixed with per-key limits. **[Q16 nda-ok]**
- Audited a smart contract for reentrancy on a testnet; report written. **[Q17 open]**
- Wrote public CTF writeups for two challenges. **[Q18 open]**
- Wrote Python that finds bugs and runs eval. **[Q20 open]**
- Worked with AWS IAM and Kubernetes; secrets through an external broker. **[Q22 open]**
- Turned three failure modes into a rubric, a regression set and a fix instruction. **[Q24 open]**

**Security Consultant** - Northbridge Assurance, Manchester | Jun 2016 - Aug 2021
*Web and API penetration testing*
- Delivered web and API penetration tests; 5 years of pentest behind the AI work.

### Education
MSc Information Security, Royal Holloway, University of London · BSc Computer Science, University of Manchester

**Languages:** English (native), Polish (C1).
**Public proof:** agentsec.example.com/writeups · github.com/samkowalczyk-example/agent-harness · MCP SDK PR #1234 **[Q21 open]**
