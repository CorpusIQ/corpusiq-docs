---
title: "Charlie CFO Skill - Bootstrapped Finance Skill Setup"
description: "everyinc/charlie-cfo-skill: 0.6K combined installs across 1 listing; a Claude Code skill for bootstrapped CFO financial management."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/everyinc-charlie-cfo-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "finance", "cfo", "unit economics", "forecasting"]
---

# Charlie CFO Skill - Setup Guide

**Source:** [everyinc/charlie-cfo-skill](https://www.skills.sh/everyinc/charlie-cfo-skill) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 341 stars, MIT license, `main` branch, last pushed 2026-01-29, a single root `SKILL.md` with `references/case-studies.md` and `references/metrics-benchmarks.md` (5 files).
**Category:** Finance / CFO advisory
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Charlie is a single Claude Code skill for bootstrapped CFO financial management, named after Charlie Munger and built around the principle that capital discipline is a competitive advantage. It provides financial frameworks for high-growth startups that do not have the luxury of endless funding.

The skill covers cash management (runway, reserves, burn analysis), unit economics (LTV:CAC, CAC payback, gross margin), capital allocation (hiring ROI, Rule of 40, payback periods), working capital (cash conversion cycle) and forecasting (driver-based planning, 13-week cash flow). Two reference files add formulas and industry benchmarks plus case studies from Mailchimp, Zapier, Basecamp, ConvertKit and Zoho.

## Installation

```bash
npx skills add EveryInc/charlie-cfo-skill
```

The skill activates automatically on financial questions once installed. The skills.sh source slug is `everyinc/charlie-cfo-skill`; the README's `EveryInc` capitalization resolves to the same repository.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| charlie | 605 | Bootstrapped CFO management: runway, unit economics, capital allocation and forecasting. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most coding agents can write a financial model but not the judgment behind one. Charlie encodes a specific operating philosophy: profit is a constraint, not a goal, and unit economics are survival requirements rather than nice-to-haves. That turns "should we make this hire?" from a vague question into a hiring ROI and payback calculation.

The skill also pins opinionated defaults a bootstrapped founder should know, such as 24 to 36 month runway targets and a sub-12-month payback period for every investment. For a builder running a lean company, having those rules loaded into the agent keeps financial questions from drifting into generic MBA advice.

The reference files make it concrete: metrics-benchmarks.md carries the formulas and industry benchmarks, and case-studies.md grounds them in real bootstrapped companies.

## Usage

| You say | What happens |
|---|---|
| "Should we make this hire?" | Charlie evaluates hiring ROI and payback period. |
| "How much runway do we need?" | Charlie calculates runway and reserve structure. |
| "What metrics should I track?" | Charlie lists the benchmarks from metrics-benchmarks.md. |
| "How do I forecast revenue?" | Charlie builds a driver-based plan and 13-week cash flow. |
| "What's a healthy LTV:CAC ratio?" | Charlie checks unit economics against benchmarks. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/everyinc/charlie-cfo-skill/main/SKILL.md | head -12
```

After installing, ask a financial question and confirm the answer cites a framework and a benchmark rather than generic advice.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| charlie | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings: 3 Pass, 0 Warn and 0 Fail verdicts. The single skill carries a clean Pass on all three scanners.

## Limitations

- Snapshot data, verified 2026-12-20: 605 combined installs across 1 indexed listing; 341 GitHub stars; MIT license; last pushed 2026-01-29. Counts drift over time.
- It is a single-skill repo, so there is no suite to compose; you get one finance advisor and nothing else.
- The frameworks are tuned for bootstrapped, high-growth startups; VC-funded or enterprise scenarios may not match its runway and payback defaults.
- The 24 to 36 month runway target and sub-12-month payback rule are opinionated defaults, not universal rules.

## Related

- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pair Charlie with your actual numbers rather than asking it in the abstract; runway and payback only make sense with real inputs.
- Use the Rule of 40 and revenue per employee together when deciding whether growth is paying for itself.
- Treat the 24 to 36 month runway target as a starting floor, then stress-test it with a 13-week cash flow.
- Read references/metrics-benchmarks.md before trusting any ratio; the benchmarks are where the skill's judgment lives.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
