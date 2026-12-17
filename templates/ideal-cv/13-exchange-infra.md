# Ideal CV template 13: Exchange and Trading Infrastructure

> **Fictional candidate.** Every name, employer, number, email and link below is invented. It shows the market bar and the FORM of a CV that passes ATS parsing and a 7-second recruiter skim for this archetype. Never copy a fact from here into your own CV: your CV gets only facts you can prove with a document, a link or a person.

## How to use this template (15 minutes)

1. Read the **form rules**. They are the reason this CV gets through.
2. Go through the **recall checklist** and write your own answer to every question in `my/recall/13-exchange-infra.md`. The questions are what a strong candidate can answer without thinking; most people discover 3 to 5 forgotten projects here.
3. Put the answers that you can prove into your master profile, then build your CV for this archetype in the **same shape** as the ideal CV below. A gap stays a gap: close it with work, not with wording.
4. Tags like `[Q5 open]` next to a line say which checklist question feeds that line. `open` means name names, dates and links. `nda-ok` means industry, stage and scale are enough. Tags never go into a real CV.

## Form rules for this archetype

1. **One title** in the header, with no slashes: Head of Trading Infrastructure (Head of Exchange Infrastructure is fine for an exchange operator, Head of Trading Technology for an engine vendor). Keep your actual job titles in the experience section.
2. **Contact details on one line:** city, a short phrase on work authorization, email, phone, GitHub, one website. Omit the calendar link.
3. **Summary = 4 lines:** system · asset class · hot-path language · system scale and engineering team size.
4. **Skills in three groups** (Languages / Trading systems / Protocols and platforms), 12-18 terms from the list: matching engine, feed handler, order entry gateway, tick-to-trade, p99 latency, pre-trade risk checks, kill switch, replay validation, custody. List only protocols you used.
5. **First bullet for each role = system and number.** Bullet = action verb · system · constraint · before-and-after metric.
6. **Selected systems, 3 entries:** system, constraint, before-and-after metric, what broke.
7. **Include the month in dates**, and use hyphens in date ranges. Use two pages and keep the second focused on systems. Education: list the degree the job posting would recognize as CS or mathematics first.
8. **One line about NDA restrictions** for the entire CV. Mention nanoseconds only if you used both kernel bypass and FPGA. List only work you did (custody, settlement, margin).

## Recall checklist: what a strong candidate can answer

1. **Where did you use C++ and Python, on the hot path or in supporting tools?**
   - Disclosure: open: name names, dates, links. Verifiable experience with the languages you used.
2. **Did your production trading systems run on Linux?**
   - Disclosure: open: name names, dates, links. Hands-on Linux experience.
3. **Which did you build yourself, and which did you accept as the customer: matching engine, OMS, feed handler, order gateway, risk engine, market-data plant?**
   - Disclosure: open: what you built yourself · nda-ok: the customer's internal architecture. Share verifiable work openly and keep client details under NDA.
   - Never disclose: Client code and diagrams
4. **What matching model did you work with, and for which product?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. High-level description of the matching model.
   - Never disclose: Client code and diagrams
5. **Which product classes did you work with: spot, perpetual, dated future, option? Did you use one order book for multiple products?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. High-level description of product classes.
6. **How many venues did you work with, and which can you name publicly? For the others, can you say "N venues" and share the names under NDA?**
   - Disclosure: open: name venues you can disclose publicly · nda-ok: give the count for the rest and share names only as permitted under the NDA. Share verifiable work openly and keep client details confidential.
   - Never disclose: Contract terms
7. **Which connectivity protocols did you use: FIX, a venue's binary protocol, websocket, or a custom protocol?**
   - Disclosure: open: name names, dates, links. Standard public protocols.
8. **Which latency metrics did you measure: p50, p99 or tick-to-trade? What units did you use, and what were the values before and after one optimization?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Latency ranges and before-and-after figures.
   - Never disclose: Client code and diagrams
9. **What peak throughput did you handle, and what happened to latency at that peak?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Peak throughput as a range.
10. **What uptime did you achieve, or how many incidents did you manage over a specific period? Can you walk through one incident you analyzed?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. High-level uptime and incident figures.
   - Never disclose: Incident details and vulnerabilities
11. **Did your system have pre-trade risk controls such as limits or a kill switch? What happened if the risk service failed?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. High-level description of pre-trade risk controls.
   - Never disclose: Client limits and thresholds
12. **Did you verify that your live feed, historical replay, backtest and production results matched?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. High-level description of how results matched.
13. **Did you use colocation, cross-connects, kernel bypass or FPGA? If you used neither kernel bypass nor FPGA, what can you report at the scale you measured, such as latency in milliseconds across multiple venues?**
   - Disclosure: open: whether you used colocation and what you can substantiate · nda-ok: infrastructure details. Share verifiable work openly and keep client details under NDA.
   - Never disclose: Client network diagrams
14. **How many engineers were in your group, and how many did you hire? Did you have team leads, and did you keep reviewing hot-path code?**
   - Disclosure: open: name names, dates, links. Team size and your hiring record.
15. **Which types of counterparties can you mention: market makers, brokers, hedge funds or exchanges? What technical work did you do with them?**
   - Disclosure: open: counterparty types · nda-ok: names and configurations. Share verifiable work openly and keep client details under NDA.
   - Never disclose: Contract terms
16. **Which features were part of the perpetuals system you shipped: funding, mark price, liquidation, insurance fund, ADL?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. High-level description of perpetuals features.
   - Never disclose: Client code and diagrams
17. **For your on-chain experience, what did you work with: CLOB or AMM, RFQ, solver, MEV or private order flow? Which systems did you build, and which third-party AMM designs did you study?**
   - Disclosure: open: name names, dates, links. Scope of your knowledge and hands-on experience.
18. **Did the system you worked on include clearing, custody, credit or drop-copy alongside the engine?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. High-level system scope.
19. **Who covered your 24/7 on-call rotation, and when could you make production changes during live trading?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. High-level description of on-call coverage.
20. **What license, audit or oversight applied to your work, and what was the regulatory regime called?**
   - Disclosure: nda-ok: industry, stage, scale instead of names. Type of oversight without identifying names.
   - Never disclose: Audit reports
21. **Can you share one public repository for an order book, replay tool or gateway before the call? Keep this slot for trading infrastructure and leave out AI repositories.**
   - Disclosure: open: name names, dates, links. A public repository the interviewer can review before the call.
22. **Did you work on custody, settlement, margin, treasury, or regulated trading? What did you do in each area you covered as COO or CTO?**
   - Disclosure: open: name names, dates, links. Document the scope of your work beyond the title.

## The ideal CV (fictional)

**DANIEL KESSLER**
**Head of Trading Infrastructure**
London, UK · UK and EU work authorization · daniel.kessler@example.com · +44 20 5550 0142 · github.com/dkessler-example · kessler-trading.example.com

### Summary
Trading-infrastructure leader with 11 years in exchange systems: feed handlers, order gateways and market-data plants. **[Q1 open, Q3 open/nda-ok]**
C++ on the hot path, Python for tooling and tests; Linux in production on every trading host. **[Q1 open, Q2 open]**
Led a line of 12 engineers across 6 venues, spot, perpetual and dated-future books. **[Q14 open, Q6 open/nda-ok, Q5 nda-ok]**
Can defend a latency number on a whiteboard, including the cases where it got worse. **[Q8 nda-ok, Q9 nda-ok]**

### Skills
**Languages:** C++ (hot path) · Python (tooling, tests) **[Q1 open]**
**Trading systems:** Order entry gateway · Feed handler · Market data architecture · Order book construction · Tick-to-trade · p99 latency · Pre-trade risk checks · Kill switch · Replay validation · 24/7 operations **[Q3 open/nda-ok, Q8 nda-ok, Q10 nda-ok, Q11 nda-ok, Q12 nda-ok, Q19 nda-ok]**
**Protocols and platforms:** FIX 4.4 · Exchange binary protocol · WebSocket · Linux kernel and network tuning · Colocation and cross-connect · Solarflare kernel bypass **[Q2 open, Q7 open, Q13 open/nda-ok]**

### Experience

**Head of Trading Infrastructure** - Meridian Digital Exchange (crypto spot and derivatives venue), London | Mar 2019 - Present
*Exchange Connectivity, Market Data, Order Entry*
*Selected venues and counterparties anonymized due to confidentiality obligations.*
- Built the feed handler, order gateway and market-data plant in C++; accepted the matching engine from the vendor as customer (price-time priority, spot and perpetuals). **[Q3 open/nda-ok, Q4 nda-ok]**
- Cut p99 order-entry latency from 840 to 310 microseconds by redesigning serialization; measured tick-to-trade in microseconds, never nanoseconds. **[Q8 nda-ok, Q13 open/nda-ok]**
- Sustained a 120K messages-per-second peak; p99 rose to 520 microseconds at the peak and that is stated in the post-mortem. **[Q9 nda-ok]**
- Ran 99.95% uptime over 12 months with 14 incidents; one full post-mortem available on request. **[Q10 nda-ok]**
- Shipped pre-trade risk: per-account limits and a kill switch; on risk-service failure the gateway fails closed to reject-all. **[Q11 nda-ok]**
- Unified live feed, historical replay, backtest and production on one decoder library; replay diffs reconcile to the byte. **[Q12 nda-ok]**
- Ran colocation with cross-connects and Solarflare kernel bypass; no FPGA. **[Q13 open/nda-ok]**
- Connected 6 venues over FIX 4.4, an exchange binary protocol and WebSocket for retail; three venues can be named, the rest are "N venues, names under NDA". **[Q6 open/nda-ok, Q7 open]**
- Installed dedicated gateways and drop-copy for market makers and brokers. **[Q15 open/nda-ok]**
- Delivered funding, mark price and liquidation for perpetuals; insurance fund and auto-deleveraging belonged to a neighbouring team. **[Q16 nda-ok, Q5 nda-ok]**
- Ran drop-copy in my own perimeter; clearing and custody lived in the adjacent one. **[Q18 nda-ok]**
- Staffed 24/7 on-call in shifts; production changes only in the weekend closed-market window. **[Q19 nda-ok]**
- Operated under one exchange licence with an annual external audit. **[Q20 nda-ok]**
- Led 12 engineers, hired 5, promoted 2 team leads; kept hot-path code review. **[Q14 open]**

**Senior Engineer, Market Data and Gateways** - Harbor Securities Technology (broker technology), Frankfurt | Jun 2013 - Feb 2019
- Wrote feed handlers and order gateways in C++ with Python test harnesses; Linux production hosts. **[Q1 open, Q2 open]**
- Integrated 4 broker and market-maker counterparties over FIX 4.4 and WebSocket. **[Q7 open, Q15 open/nda-ok]**

**Software Engineer** - Brightline Brokerage Systems | Aug 2010 - May 2013
- Built order-routing tooling in C++ and Python for a retail brokerage. **[Q1 open]**

### Selected systems
1. **Order gateway rewrite.** Constraint: p99 under 400 microseconds. Result: 840 to 310 microseconds. Broke: a serialization cache poisoned on session restart; fixed within one release. **[Q8 nda-ok, Q10 nda-ok]**
2. **Replay and decoder library.** Constraint: one decoder for live, replay, backtest and production. Result: zero diffs on 30 days of recorded feed. Broke: timestamp rounding in the first version. **[Q12 nda-ok]**
3. **Risk fail-closed path.** Constraint: no order without a risk verdict. Result: gateway rejects all on risk-service outage; tested monthly. **[Q11 nda-ok]**

### Education
MSc Computer Science, Imperial College London · BSc Mathematics, University of Warwick

**Languages:** English (native), German (B2).
**Scope note:** custody, settlement and margin were not in my perimeter; the title does not cover them. **[Q22 open]**
**Public proof:** github.com/dkessler-example/market-data-replay (open-source market-data replay tool) **[Q21 open]**
**On-chain venues:** worked with CLOB-style order books; familiar with third-party AMM design as a reader, not as a builder. **[Q17 open]**
