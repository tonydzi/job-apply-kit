# Ideal CV template 01: Forward Deployed / Solutions Engineer

> **Fictional candidate.** Every name, employer, number, email and link below is invented. It shows the market bar and the FORM of a CV that passes ATS parsing and a 7-second recruiter skim for this archetype. Never copy a fact from here into your own CV: your CV gets only facts you can prove with a document, a link or a person.

## How to use this template (15 minutes)

1. Read the **form rules**. They are the reason this CV gets through.
2. Go through the **recall checklist** and write your own answer to every question in `my/recall/01-fde.md`. The questions are what a strong candidate can answer without thinking; most people discover 3 to 5 forgotten projects here.
3. Put the answers that you can prove into your master profile, then build your CV for this archetype in the **same shape** as the ideal CV below. A gap stays a gap: close it with work, not with wording.
4. Tags like `[Q5 open]` next to a line say which checklist question feeds that line. `open` means name names, dates and links. `nda-ok` means industry, stage and scale are enough. Tags never go into a real CV.

## Form rules for this archetype

1. **One file, one column, text-based PDF under 2.5 MB.** Use these exact section names: Summary, Skills, Experience, Education. Format dates as Month YYYY.
2. **One title** in the header, as listed in the job posting: Forward Deployed Engineer. Use an alternative only if it matches the full title in the posting (Applied AI Engineer, Deployed Engineer, GenAI Specialist). Avoid combining three titles with slashes. Keep C++ out of the header.
3. **Contact details on one line:** one home city, email, phone, GitHub, one flagship repository, and one phrase covering work authorization without sponsorship, 25-50% travel, and hybrid office availability.
4. **Summary in 4-6 lines:** whose environment, what production system, a metric with a denominator, two languages, and the stack from the job posting.
5. **Skills in 5-8 tool groups, with no job titles.** Name cloud platforms only if you used them.
6. **Bullet = action verb · system in the customer environment · metric showing before, after, and scale.** A bare claim of safety is insufficient. Use a figure like 0 out of 17 if you name the risky action and say where it was logged.
7. **Frame the first role around deployment,** even if the official title differs. Use 4-6 bullets.
8. **Proof in up to three lines** (name, link, what it caught, who accepted it). Omit hobbies or limit them to two lines.
9. **Use one NDA statement** for the entire CV.

## Recall checklist: what a strong candidate can answer

1. **Did you run a production system in another organization's cloud, environment, or network? Whose cloud was it, and where was the data hosted?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Working in a customer environment demonstrates the skill.
   - Never disclose: Customer name, region, and data
2. **Which environment did you use (AWS, GCP or Azure), and which two services did you configure yourself?**
   - Disclosure: open: name names, dates, links. Your hands-on experience with the stack and services can be checked live.
3. **Which existing system did you integrate with: CRM, ERP, a ticketing system, or an identity system? Which protocol did you use, and how many accounts were involved?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Describe customer integrations by industry and protocol.
   - Never disclose: Customer accounts, keys, and configurations
4. **Did you use SQL or analyze a schema you inherited? How many sources were there, what was broken, and what did you consolidate?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Describe your approach to the customer schema in general terms.
   - Never disclose: Customer code, schemas, names, and data
5. **If you built RAG, how large was the corpus, what did you store in the vector store, and how did you measure citation fidelity? If you added a citation check, what share of citations were false, and on which dataset?**
   - Disclosure: open: your RAG method and citation fidelity measurement · nda-ok: customer corpus size and contents. You can share your method. The customer corpus is private.
   - Never disclose: Customer code, schemas, names, and data
6. **How did you run Eval before release? How many tasks were in your golden set, who or what judged the results, and which regression did you keep from reaching users?**
   - Disclosure: open: your eval method and harness · nda-ok: customer dataset size and regressions. You can share your eval method. Customer datasets are private.
   - Never disclose: Customer datasets and metrics
7. **In a test you ran for risky actions, what counted as risky, how many times did it happen, and where did you log it?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Customer policies and logs are internal.
   - Never disclose: Customer logs and policies
8. **What p95, tokens/sec, or cost-per-request figures did you record before and after a single change?**
   - Disclosure: open: p95 and cost per request in your own environment · nda-ok: range of customer improvement. Share your own figures and use ranges for customer improvements.
   - Never disclose: Absolute customer cost figures
9. **Can you recall one incident where something failed? What broke, how did you roll back, and what did your monitoring miss?**
   - Disclosure: open: incidents and rollbacks in your own environment · nda-ok: a customer incident without names or stack details. Share your own incidents and describe customer incidents in general terms.
   - Never disclose: Customer vulnerabilities
10. **Who signed off on your security review or change: the customer's security team, a CISO, bank compliance, or a regulator? How many weeks did it take, and what control stayed in place?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Customer security reviews and sign-offs are private.
   - Never disclose: Names of signatories and customer reports
11. **Which requirements in your regulated environment shaped the architecture: storage, human approval, logging, or a ban on training on customer data? Which framework, if any, did you build the system to meet?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Describe the customer's regulatory requirements by industry.
   - Never disclose: Contract terms and customer data
12. **Which MCP server or agent tool did you use in production? Which external API did it call, what permissions did you grant, and what was the agent barred from doing?**
   - Disclosure: open: your MCP servers and agent permissions · nda-ok: customer MCP use by industry. Share your own MCP setup and describe customer use in general terms.
   - Never disclose: Customer keys and endpoints
13. **When did you start from a vague brief, and when did users outside your team begin using the system in production without your help?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Describe customer project timelines in general terms.
   - Never disclose: Customer name
14. **What share of users switched to the new process, or how many hours did you save?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. For customer work, report adoption and time savings as percentages.
   - Never disclose: Absolute customer figures
15. **What upstream fix did you submit based on field work? Which repository was it in, and what was accepted?**
   - Disclosure: open: name names, dates, links. A public PR can be verified by its link.
16. **What percentage of your time did you actually spend on site in the past year, and are you available for 25-50% travel and a hybrid office schedule?**
   - Disclosure: open: name names, dates, links. You can state your availability directly.
17. **What did you write yourself in Python, and what second language did you use in production?**
   - Disclosure: open: name names, dates, links. This shows the languages you used and the code you wrote.
18. **Which of Docker, Kubernetes, Terraform, and CI/CD did you use, and who ran the release?**
   - Disclosure: open: name names, dates, links. List the tools you used yourself.
19. **When your system gave a wrong answer, which trace, log, or dashboard did you check, and what tool did you use?**
   - Disclosure: open: name names, dates, links. This identifies the tracing tools you used to diagnose failures.
20. **When did you help another engineering team work independently, and what could they do on their own afterward? When did you make a decision involving money or risk with incomplete information, and what outcome were you accountable for?**
   - Disclosure: open: how you trained teams in your own work · nda-ok: customer team example without names. Share your own experience and keep customer team members anonymous.
   - Never disclose: Names of customer staff

## The ideal CV (fictional)

**DANIEL MERCER**
**Forward Deployed Engineer**
Berlin, Germany · EU citizen, no sponsorship needed · travel 25-50%, hybrid office OK · daniel.mercer@example.com · +49 30 555 0142 · github.com/dmercer-example · github.com/dmercer-example/rag-eval-harness

### Summary
Forward deployed engineer with 7 years in production software, the last 4 deploying LLM systems inside customer environments. **[Q1 nda-ok, Q13 nda-ok]**
Shipped a cited-answer RAG assistant (240K documents, 94% exact citations on a 500-pair labeled set) inside a bank's own cloud perimeter. **[Q5 open, Q1 nda-ok]**
Writes Python daily (ingest pipelines, eval harnesses) and TypeScript in production; Docker and GitHub Actions for delivery. **[Q17 open, Q18 open]**
On site 38% of the last year; ready for 25-50% travel and a hybrid office. **[Q16 open]**

### Skills
Python · TypeScript · SQL (Oracle, Postgres) · retrieval-augmented generation · pgvector · evaluation frameworks · golden datasets · guardrails · human-in-the-loop · Model Context Protocol (MCP) · AWS (ECS Fargate, Bedrock, IAM) · Docker · GitHub Actions CI/CD · Langfuse tracing · observability · security reviews · production-grade code **[every claim is backed by a bullet below; Kubernetes and Terraform are omitted because I did not own them: Q18 open]**

### Experience

**Deployment Engineer** - Halden AI (applied AI company), Berlin | Apr 2022 - Present
*Customer-facing LLM deployments in regulated environments*
*Selected customer names anonymized due to confidentiality obligations.*
- Deployed a production assistant into a customer VPC (AWS eu-central-1); data never leaves the region, no vendor-owned machines in the perimeter. **[Q1 nda-ok, Q2 open]**
- Configured ECS Fargate, a Bedrock endpoint and the IAM roles around them myself; the customer's platform engineer owned Kubernetes. **[Q2 open, Q18 open]**
- Integrated with Salesforce and Jira Service Management over OAuth2 and webhooks; 1,400 accounts onboarded through SSO. **[Q3 nda-ok]**
- Reconciled 6 Oracle sources with three client-ID dictionaries that disagreed; delivered one materialized view as the single contour. **[Q4 nda-ok]**
- Built RAG over 240K documents on pgvector; measured citation fidelity on 500 labeled pairs: 94% exact references. **[Q5 open]**
- Ran a 320-task golden set (rubric LLM judge plus two humans on disputed items) before release; one summarization regression never reached users. **[Q6 open]**
- Defined the dangerous actions as ticket writes and outbound email; every action logged to CloudWatch with 90-day retention. **[Q7 nda-ok]**
- Cut p95 latency 4.1 s → 1.8 s by batching embeddings; cost per request $0.031 → $0.009. **[Q8 open]**
- Rolled back a model update in 40 minutes with a feature flag after it broke JSON parsing; added an alert on invalid-response rate that monitoring had missed. **[Q9 open]**
- Passed a 7-week bank CISO security review; the surviving control: a human confirms every outbound email. **[Q10 nda-ok]**
- Designed to bank-secrecy constraints: in-region storage, no training on client data, full audit log. **[Q11 nda-ok]**
- Shipped an MCP server for the ticketing system with read and create-comment rights only; the agent may not close tickets. **[Q12 open]**
- Took a vague brief on 12 Feb to unassisted production use on 6 May (12 weeks). **[Q13 nda-ok]**
- 71% of operators moved to the new process; it stopped consuming 900 hours per quarter. **[Q14 nda-ok]**
- Traced wrong answers with Langfuse traces and retriever logs; found the failure at retrieval, not generation. **[Q19 open]**
- Coached two bank engineers to ship prompt and eval changes on their own; disabled auto-send a day before a demo because 3% of recipients were wrong. **[Q20 open]**

**Backend Engineer** - Brightlane (B2B SaaS), Hamburg | Jun 2019 - Mar 2022
- Built Python services and a TypeScript admin layer for a multi-tenant SaaS; owned on-call for the billing pipeline. **[Q17 open, Q9 open]**

### Education
BSc Computer Science, Technical University of Munich

**Languages:** English (fluent), German (native).
**Public proof:** **[Q15 open]** merged PR in langchain-community fixing a retriever timeout · **[Q6 open]** github.com/dmercer-example/rag-eval-harness (golden set and judge) · **[Q19 open]** trace write-up of a retrieval failure.
