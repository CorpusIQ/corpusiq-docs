---
title: "Andy Spike Skills - Recharts and MercadoPago Setup"
description: "andy-spike/skills: 1.3K combined installs across 2 listings; React charting with Recharts and MercadoPago payment integration guides."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/andy-spike-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "react", "charts", "payments", "mercadopago"]
---

# Andy Spike Skills - Setup Guide

**Source:** [andy-spike/skills](https://www.skills.sh/andy-spike/skills) via skills.sh - 1.3K combined installs across 2 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `master` branch, last pushed 2026-03-21, skills under `skills/<name>/SKILL.md` (25 files).
**Category:** Frontend / payments
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

Andy Spike Skills is a small personal repository of two domain-specific agent skills: recharts for building React charts, and mercadopago for integrating MercadoPago payments. Each skill is a structured SKILL.md with an API reference and best-practices guide, built for the Vercel Skills CLI.

The recharts listing dominates the install count at 1,260 installs; the mercadopago skill covers Checkout Pro, Checkout Bricks and the Checkout API for Latin American payment flows. The README documents a global-versus-project install workflow but ships no install commands.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add andy-spike/skills
```

The README describes the Vercel Skills CLI for fine-grained control over where skills land and which agents get them. For skills used across most projects, the author installs into the global directory (normally `~/.agents/`); project-specific skills go in the project root.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| recharts | 1,260 | Build composable, responsive React charts: line, area, bar, pie and scatter with tooltips, legends and accessibility. |
| mercadopago | 27 | Integrate MercadoPago payments: Checkout Pro, Checkout Bricks, Checkout API, subscriptions, webhooks and refunds. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

These two skills show the reference-driven pattern done right. The recharts skill pairs its SKILL.md with an API reference and a best-practices guide, so the agent answers from the library's actual API instead of a half-remembered version of it.

The mercadopago skill carries twenty reference files covering authentication, payment flow, refunds, subscriptions, webhooks and country-specific notes for Latin America, which is exactly the detail a payment integration needs and a generic model gets wrong.

For builders, the value is the structure: a compact SKILL.md plus a references directory the agent loads on demand, keeping the main file short while the detail stays one read away.

## Usage

| You say | What happens |
|---|---|
| "Add a responsive line chart to this React page" | Loads the recharts skill and wires the chart with axis and tooltip configuration. |
| "Make this bar chart accessible" | Applies the recharts accessibility and performance best practices. |
| "Integrate MercadoPago checkout in Argentina" | Uses the Checkout Pro or Bricks flow with Argentina-specific configuration. |
| "Handle MercadoPago webhooks" | Walks the webhook setup and verification flow from the references. |
| "Process a refund through MercadoPago" | Loads the refunds reference and the payment-status checks. |

## Verification

Confirm the recharts skill exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/andy-spike/skills/master/skills/recharts/SKILL.md | head -12
```

The mercadopago skill lives alongside it at `skills/mercadopago/SKILL.md` with a `references/` directory. Note the default branch is `master`, not `main`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| recharts | Pass | Pass | Pass |
| mercadopago | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. Both pass the Gen Agent Trust Hub and Socket; mercadopago carries a Snyk Warn. These are documentation-only skills with no executable runtime, so the risk surface is the guidance they feed an agent on payment code.

## Limitations

- Snapshot data, verified 2026-12-20: 1,287 combined installs across 2 indexed listings; 1 GitHub star; MIT license; last pushed 2026-03-21. Counts drift over time.
- The repository is a personal collection with a single star and no active maintenance signal; treat it as a small, low-traffic source.
- The README documents the Vercel Skills CLI workflow but ships no concrete install command, so the skills.sh listing command is the only scripted path.
- The mercadopago skill is tailored to Latin American markets; coverage for other regions is not claimed.
- The default branch is `master`; future editors should not "fix" it to `main`.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install recharts globally (under `~/.agents/`) since charting recurs across projects; keep mercadopago project-local.
- Point the agent at `references/` only when a specific integration detail is needed, keeping the main SKILL.md short.
- Verify MercadoPago API behavior against the `references/api-reference.md` file rather than trusting model memory.
- Treat the mercadopago skill's `security.md` reference as required reading before writing payment code.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
