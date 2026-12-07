---
title: "Solo Founder Skills - Bootstrapped SaaS Setup"
description: "whawkinsiv/solo-founder-skills: 3,118 installs across 71 listings; skills for indie makers and bootstrapped solo founders building SaaS with AI tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/whawkinsiv-solo-founder-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "solo founder", "saas", "bootstrapping"]
---

# Solo Founder Skills - Setup Guide

**Source:** [whawkinsiv/solo-founder-skills](https://www.skills.sh/whawkinsiv/solo-founder-skills) via skills.sh - 3.1K combined installs across 71 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills), 275 stars, MIT license, branch main, last pushed 2026-10-16, not archived. Twenty-one SKILL.md files under skills/, plus a .claude-plugin/ marketplace and plugin manifest.

**Category:** Founder and Solo SaaS Skills - idea validation, pricing, building, shipping, security, growth and money operations.

**Quality Tier:** 🟡 Yellow - 54 Pass, 6 Warn and 0 Fail across the 60 sampled cells.

Solo Founder Skills is a Claude Code skill set for a solo, bootstrapped founder who builds a software business alone. The skills follow one order: sell before you build. Get the first 10 paying customers by hand, build the smallest version they need, ship it safely, then grow to 100.

The README orders the skills by stage: Start (journey, focus, about-me), Idea (validate, is-this-an-app, domain-name), Sell (pricing, landing-page, email, first-customers, payments), Build (build, beautify), Ship (secure, go-live), Grow (content, seo, retention, humanize) and Run (finances, legal). That is 21 skills in the current tree, while the install index lists 71 listings; the gap is covered in Limitations.

## Installation

```text
/plugin marketplace add whawkinsiv/solo-founder-skills
/plugin install solo-founder@solo-founder-skills-marketplace
```

Skills load automatically when a request matches one. You can also call a skill directly, for example /solo-founder:validate.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| accounting | 940 | Bookkeeping and accounting for the bootstrapped business (indexed; no counterpart in the current tree). |
| secure | 203 | Find and fix the security holes that AI-built apps most often ship with. |
| build | 69 | Scope the first version from the steps you already do by hand, then build it one tested piece at a time. |
| monitor | 67 | Monitoring for the running SaaS (indexed; no counterpart in the current tree). |
| market-research | 61 | Market research for the founder (indexed; no counterpart in the current tree). |
| finances | 61 | Money math: the quit number, runway, and whether the business survives without outside money. |
| validate | 58 | Test an idea with the cheapest experiment, score the evidence and return a dated verdict. |
| debug | 58 | Debugging for the app (indexed; no counterpart in the current tree). |

The remaining 63 indexed listings range from 1 to 57 installs.

## Why This Matters for Hermes Agents

Most founder-facing skill sets assume a team. This one is written for one person who does everything, and its order of operations is the point: sell before you build. The validate skill forces the cheapest test before any code, and pricing forces a single price before 10 customers, which keeps a solo builder from building something nobody pays for. The build skill scopes the first version from the steps the founder already does by hand, so an agent gets a concrete spec instead of a vague request. The secure and go-live skills cover the two ways a solo launch usually fails: an insecure AI-built app or a launch with no rollback. For a Hermes agent helping an indie founder, these skills provide the process discipline a solo operator lacks, not just the code.

## Usage

| You say | What happens |
|---|---|
| "Should I build this idea?" | validate designs the cheapest test, scores the evidence and returns a dated verdict. |
| "Build my MVP" | build checks that someone has paid first, writes a short spec and builds one tested piece at a time. |
| "Make my app look designed" | beautify fixes visual direction, hierarchy, spacing and UI states, then runs a design review. |
| "Is my app secure?" | secure audits the codebase for exposed keys, broken auth and missing rate limits. |
| "What should I charge?" | pricing sets one simple price before 10 customers, then designs tiers after. |
| "Set up my business email" | email configures a branded address and the SPF, DKIM and DMARC records. |
| "Where do I start?" | journey finds the stage from paying customers and names the next step. |

## Verification

```bash
# Review a skill contract before installing
curl -s https://raw.githubusercontent.com/whawkinsiv/solo-founder-skills/main/skills/secure/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-06) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| accounting | Pass | Pass | Pass |
| secure | Pass | Pass | Pass |
| build | Pass | Pass | Pass |
| monitor | Pass | Pass | Warn |
| market-research | Pass | Pass | Warn |
| finances | Pass | Pass | Pass |
| validate | Pass | Pass | Warn |
| debug | Pass | Pass | Warn |
| landing-page | Pass | Pass | Pass |
| payments | Pass | Pass | Warn |
| legal | Pass | Pass | Pass |
| beautify | Pass | Pass | Pass |
| test | Pass | Pass | Pass |
| optimize | Pass | Pass | Pass |
| seo | Pass | Pass | Warn |
| pricing | Pass | Pass | Pass |
| humanize | Pass | Pass | Pass |
| retention | Pass | Pass | Pass |
| content | Pass | Pass | Pass |
| email | Pass | Pass | Pass |

Of the 60 sampled cells, 54 are Pass, 6 are Warn, and 0 are Fail (no sampled skill carries a Fail cell).

## Limitations

- Snapshot data, verified 2026-12-06: 3,118 combined installs across 71 indexed listings; 275 GitHub stars; MIT license; last pushed 2026-10-16. Counts drift over time.
- The install index outruns the tree: 50 of the 71 indexed listings have no matching skill directory in the current repo tree, including accounting, monitor, market-research and debug among the highest-install listings.
- The four highest-install listings without a tree counterpart (accounting, monitor, market-research, debug) are described at name level only; their behavior is not documented in the README.
- The skills are written for Claude Code and assume a solo founder doing everything by hand first; they are process instructions, not code libraries.
- legal drafts only, for a lawyer to review; it is not a substitute for professional legal or accounting advice.

## Related

- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask "where do I start?" first; journey finds the founder's stage and names the next step, which beats guessing.
- Use validate before build; a dated verdict from a cheap test is cheaper than a discarded MVP.
- Run secure and go-live together before any launch; they cover the two ways a solo launch usually fails.
- Call skills directly when a request does not trigger one, for example /solo-founder:validate.
- Keep the sell-before-you-build order; pricing and landing-page come before build, not after.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
