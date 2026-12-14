---
title: "CPAPass MCP: The Uniform CPA Exam as a Reference an Agent"
description: "Keyless, read-only CPA Exam reference: 2027 Blueprints, testing windows, 50-state rules and cited practice MCQs."
category: "Business Operations"
stars: "n/a (hosted; keyless, no account, stateless)"
added: 2026-12-14
source: "mcpservers.org /servers/cpapass-uniform-cpa-exam-mcp read 2026-12-14 at 03:01 MST; POST initialize, tools/list and four tools/call requests on https://www.cpapass.ai/api/mcp read 2026-12-14 between 10:00Z and 10:10Z; every figure quoted from a returned payload"
relevance: "★★☆☆☆"
tags: [mcp, discovery, sweep, night, education, accounting, cpa-exam, blueprints, reference, keyless]
last_updated: "2026-12-14"
---

# CPAPass MCP

**The CPA Exam is a moving target: the AICPA rewrites its Blueprints, the Windows shift on a platform transition, and the eligibility rules are fifty different state statutes.** CPAPass exposes the reference layer an agent needs to answer exam questions without a human opening a PDF: the 2027 Blueprint structure with score weights and pass rates, the 2027 testing windows, the state-by-state requirements, and original practice MCQs with authoritative citations. It is keyless, read-only and stateless.

## The handshake, measured

`initialize` answered **200** with no session header issued and none needed. Server info reads `cpapass-cpa-exam-mcp` **1.0.0**, title *CPAPass Uniform CPA Exam Reference & Practice MCP Server*, `websiteUrl https://www.cpapass.ai`, on protocol version **2025-03-26**. `tools/list` answered **200** with **4** tools, every one a read:

- `get_cpa_blueprint_2027` - section structure, MCQ/TBS score weights, official AICPA pass rates, and study inventory per section or `ALL`
- `get_cpa_testing_windows_2027` - the 2027 testing calendar, the July platform-transition blackout, file-receipt cutoffs and score-release targets
- `get_state_cpa_requirements` - eligibility, board authority and canonical guide for any U.S. state, UK or international
- `get_sample_cpa_question` - one original, source-reviewed MCQ per section with answer and citation

## What it returned, driven

**The section and its weight.** `get_cpa_blueprint_2027` on `FAR` returned `FAR (Financial Accounting and Reporting) [Core, 50% MCQ / 50% TBS]` with a `2026 Q1-Q3 cumulative pass rate 43.54%`, the study inventory (`2,000+ MCQs, 100+ TBS, 100+ videos`), and the scoring rule stated plainly: *"75 passing on a 0-99 IRT scaled score (not curved)."* The canonical links to `cpa-exam-blueprints` and `choosing-a-cpa-discipline` ride with the payload.

**The windows.** `get_cpa_testing_windows_2027` returned the blackout first: **July 1-11, 2027**, an **11-day** AICPA delivery-platform transition with no testing scheduled, and the NASBA booking guidance of a **45-day** lead time (**5-day** minimum). Core H1 runs **Jan 1 - Jun 30, 2027** across eight file-receipt cutoffs (first target **Feb 9**, last H1 target **Jul 13, 2027**); Core H2 splits **Jul 12 - Sep 30** (target **Oct 19**) and **Oct 1 - Dec 15** (target **Dec 28, 2027**); the Discipline sections (BAR, ISC, TCP) run four quarterly windows.

**The state.** `get_state_cpa_requirements` on `Texas` returned the board *Texas State Board of Public Accountancy* with its `tsbpa.texas.gov` URL, a planning note to *"Compare Pathway A and B using the revised exam course count"*, and the full 2027 guide URL plus the 50-state directory.

**A practice question with its authority attached.** `get_sample_cpa_question` on `FAR`, sample 1, returned a revenue-recognition item: a retailer transfers control on **December 28**, invoices **January 2**, collects **January 15**. The correct answer is **A (December 28)**, explained by *"Topic 606 recognizes revenue when the performance obligation is satisfied by transferring the promised good or service"*, cited to **FASB Topic 606** with a **2026-08-12** source date.

## Limits, measured

- **It is a reference, not a question bank.** The free MCP serves **5** sample MCQs per section (`questionIndex 1..5`); the vendored 20,000+ question bank is the paid product behind the `cpapass.ai` trial, not the MCP surface.
- **Read-only and stateless.** There is no account, no progress tracking and no personalization through the server; a caller gets the same reference data every time.
- **One section per blueprint call.** `get_cpa_blueprint_2027` returns a single section unless `ALL` is requested, so a six-section overview is one call with `section: "ALL"` rather than six.
- **2027-scoped.** The blueprint and windows tools are named for 2027; a 2026 or 2028 question is out of scope until the vendor versions those tools.

## Where this earns its place

For a business operator, the exam itself is the domain of accounting staff and candidates, which is why this sits at **★★☆☆☆** on the business-ops shelf. The value is precision where a generic model hallucinates: the current pass rate, the platform-transition blackout, and the per-state board are the exact facts an assistant gets confidently wrong. CPAPass answers them with a citation. Beside it on the education shelf, [MiloPrep Exam Reference](/hermes/mcp/servers/external/miloprep-exam-reference-mcp/) covers the wider eight-exam family (CPA, CFA, FRM, CMA, CIA, CAIA, EA, CFP); CPAPass goes deeper on the Uniform CPA Exam alone, including the 2027 windows and the 50-state rules MiloPrep does not carry.

## Frequently asked

### Do I need an API key?

No. `initialize` and `tools/list` answered **200** keyless, and no `Mcp-Session-Id` was issued.

### Which sections does it cover?

The six Uniform CPA Exam sections: **FAR, AUD, REG** (Core) and **BAR, ISC, TCP** (Discipline).

### Does it give the current pass rate?

Yes. `get_cpa_blueprint_2027` on `FAR` returned the **2026 Q1-Q3 cumulative** pass rate of **43.54%** read from an AICPA source.

### Can it tell me if I qualify in my state?

It returns the state board, the eligibility overview and a canonical guide URL, not a personal eligibility verdict. Use it as the authoritative starting point, not a ruling.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MiloPrep Exam Reference MCP](/hermes/mcp/servers/external/miloprep-exam-reference-mcp/)
