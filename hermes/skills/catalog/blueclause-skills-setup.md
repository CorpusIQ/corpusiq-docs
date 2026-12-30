---
title: "Blueclause Skills - Contract Lifecycle Management Setup"
description: "blueclause/skills: 0.1K combined installs across 1 listing; a contract lifecycle management skill for register, review, signatures and renewals."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/blueclause-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "contracts", "clm", "legal", "renewals"]
---

# Blueclause Skills - Setup Guide

**Source:** [blueclause/skills](https://www.skills.sh/blueclause/skills) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-26, one skill at `skills/contract-management/SKILL.md`, 5 files.
**Category:** Contract lifecycle management (register, review, signatures, obligations and renewals)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

blueclause/skills is a single standalone Contract Lifecycle Management (CLM) skill for Claude Code, Codex and Cursor. It builds a searchable contract register, reviews contracts, tracks signatures and catches renewals. The skill is one Markdown file that works from the copies you choose and leaves your files and systems unchanged; no scripts or Blueclause account are required.

The skill covers set-up from a first register, migration from a legacy system, adding and reviewing contracts, preparing signature requests, and monthly change comparisons. Blueclause also offers a hosted CLM platform and a plugin that bundles the same skill with a workspace connection over MCP.

## Installation

Install the skill with the skills CLI:

```sh
npx skills add blueclause/skills
```

Choose your assistant (Claude Code, Codex or Cursor) and start a new session. You can also read the skill at skills/contract-management/SKILL.md and copy its instructions into a chat.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| contract-management | 103 | Set up and run contract lifecycle management: build a searchable register, classify agreements, review drafts, prepare signatures and track obligations, reminders and renewals. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Contracts are where slow, manual work lives: building a register, comparing a draft against standard terms, checking whether a revision changed the payment trigger, and catching renewals before the notice window closes. A Hermes agent with this skill turns that into repeatable steps that produce a searchable register, a list of gaps to resolve, and a 90-day action plan with owners and deadlines.

The skill is deliberately non-invasive. It works from copies you choose and returns proposed edits, signing checklists and reminder schedules to apply yourself, so it fits a team that wants agent help without handing over write access to its contract systems. The README even ships a worked renewal example that shows the skill catching a two-day-late notice deadline and quantifying the exposure.

## Usage

| You say | What happens |
|---|---|
| "Set up a first register from /Suppliers/2026" | Proposes types, links orders and amendments, flags duplicates and shows the next 90 days by owner. |
| "Compare these two exports by ID" | Diffs the legacy and new registers and reports which agreements, costs or reminders would change. |
| "Review this draft against our standard terms" | Walks through the proposed changes one at a time. |
| "Check whether this revision changed the payment trigger" | Compares two clean copies and flags any edits beyond the request. |
| "Prepare this to sign" | Maps fields to each recipient and stops before sending. |
| "Run a monthly review" | Shows changed dates, owners and fees, plus overdue and due decisions. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/blueclause/skills/main/skills/contract-management/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| contract-management | Pass | Pass | Warn |

The single indexed listing carries 2 Pass and 1 Warn across the three scanners, with the Warn cell in Snyk and no Fail cells. The skill is one Markdown file with no scripts, so its security surface is small and easy to review before use.

## Limitations

- Snapshot data, verified 2026-12-30: 103 combined installs across 1 indexed listing; 1 GitHub star; MIT; last pushed 2026-12-26. Counts drift over time.
- The skill compares visible terms directly; comments, revision history and embedded files are out of scope, and each attachment must be supplied separately.
- MIT covers the skill only; Blueclause reserves its name, logo and artwork.
- It proposes edits and checklists for you to apply; it does not edit files or systems itself.
- Adoption is early (103 installs, 1 star), so treat it as a young, single-skill project.

## Related

- [Contract Review Skill - Legal Analysis Setup](/hermes/skills/catalog/evolsb-claude-legal-skill-setup)
- [Skala Legal Skills - Startup Legal Skill Suite Setup](/hermes/skills/catalog/skala-io-skala-legal-skills-setup)
- [Lawve AI Legal Skills - Curated Agent Skills for Legal Work](/hermes/skills/catalog/lawve-ai-awesome-legal-skills-setup)
- [JP Law - Japanese Legal Research Skill Setup](/hermes/skills/catalog/highbridgedragon-jp-law-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with one team's agreements before rolling out a full register.
- Supply clean copies of each version for a version check; comments and revision history are out of scope.
- Keep the old and new systems unchanged while comparing a legacy migration.
- Ask the skill to stop before sending so you approve every signature request.
- Run a monthly review to catch renewals before the notice window closes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
