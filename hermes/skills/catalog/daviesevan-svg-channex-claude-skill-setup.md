---
title: "Channex Skills - PMS Channel Manager Integration Setup"
description: "daviesevan-svg/channex-claude-skill: 0.4K combined installs across 1 listing; integrate any PMS with the Channex channel manager."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/daviesevan-svg-channex-claude-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "channel manager", "hospitality", "integration"]
---

# Channex Skills - Setup Guide

**Source:** [daviesevan-svg/channex-claude-skill](https://www.skills.sh/daviesevan-svg/channex-claude-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 12 stars, MIT license, `main` branch, last pushed 2026-06-13, one skill at `plugins/channex-pms-integration/skills/channex-pms-integration/SKILL.md` with an `api.md` reference (6 files).
**Category:** Hospitality / channel-manager integration
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Channex skills is a Claude Code plugin marketplace with a single skill, channex-pms-integration, that teaches Claude to integrate any property management system (PMS) codebase with the Channex channel manager (channex.io), whatever the language or framework. Availability, rates, and restrictions flow out to OTAs (Booking.com, Airbnb, Expedia, VRBO), and OTA bookings flow back in.

The skill encodes an architecture and operating discipline proven against a real open-source PMS (CorePMS), verified end-to-end against Channex staging. A benchmark in the README ran identical PMS-integration tasks with and without the skill, graded on 16 assertions: 16/16 with the skill versus 12/16 without.

## Installation

```
/plugin marketplace add daviesevan-svg/channex-claude-skill
/plugin install channex-pms-integration@channex-skills
```

Or copy `plugins/channex-pms-integration/skills/channex-pms-integration/` into your project's `.claude/skills/` directory; it is a plain skill folder with no plugin machinery required. The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add daviesevan-svg/channex-claude-skill
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| channex-pms-integration | 375 | Integrate a PMS with Channex so availability, rates and restrictions flow to OTAs and bookings flow back. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Channel-manager integrations are easy to get subtly wrong: a first sync with no update path, blind auto-apply of OTA modifications, missing foreign-property guards, or trusting a 200 without a readback. This skill encodes the fixes as a discipline: discovery before code, four components in testable order (API client, ID mapping and idempotent sync, outbound ARI push, inbound booking feed), delta-scoped and run-length-compressed pushes, revisions-feed ingestion with ack-after-apply, and readback verification. For a Hermes agent doing hospitality integration work, it is a checklist that survives across sessions. The benchmark (16/16 with the skill versus 12/16 without) is the author's own measurement, but the specific failure modes it calls out are exactly the traps that cost real debugging time.

## Usage

| You say | What happens |
|---|---|
| "Connect my PMS to Booking.com through Channex" | Maps the PMS room model and pushes ARI to the OTAs. |
| "Push availability and rates with deltas only" | Applies delta scoping and run-length compression to the ARI push. |
| "Ingest OTA bookings safely" | Uses the revisions feed with ack-after-apply and dedupe. |
| "Handle an OTA modification of a booking" | Applies cautious handling so no booking is ever dropped. |
| "Verify my integration before go-live" | Runs readback comparisons and the health-check workflow. |
| "Debug an existing Channex integration" | Walks the discovery and verification steps to find the break. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/daviesevan-svg/channex-claude-skill/main/plugins/channex-pms-integration/skills/channex-pms-integration/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| channex-pms-integration | Pass | Pass | Warn |

The single listing carries a Snyk Warn with Pass on the Gen Agent Trust Hub and Socket. There are no Fails. The skill is documentation plus a reference file, so the main exposure is the Channex API credentials the integration will use.

## Limitations

- Snapshot data, verified 2026-12-18: 375 combined installs across 1 indexed listing; 12 GitHub stars; MIT license; last pushed 2026-06-13. Counts drift over time.
- It is a single-skill marketplace framed for Claude Code plugin installs; other agents can copy the skill folder directly.
- Real verification requires Channex staging access and API credentials, which the skill assumes you have.
- The 16/16 benchmark is the author's own evaluation against a fixed assertion set, not an independent audit.
- The skill is PMS-agnostic but Channex-specific; it does not cover other channel managers.

## Related

- [AIBlueprint Skills - Claude Code Configuration Setup](/hermes/skills/catalog/melvynx-aiblueprint-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run discovery first: map the PMS room model, rate source, and change signals before writing code.
- Build the four components in order: API client, ID mapping and sync, outbound ARI push, inbound booking feed.
- Never trust a 200: use readback comparisons to confirm what the API actually stored.
- Treat the account-wide bookings feed as shared state and guard against foreign-property rows.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
