---
title: "Cal.diy Skills - Scheduling API and Web Craft Suite Setup"
description: "calcom/cal.diy: 0.7K combined installs across 3 listings; scheduling API, React performance and web design skills from the Cal.diy monorepo."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/calcom-cal-diy-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "scheduling", "react", "web design"]
---

# Cal.diy Skills - Setup Guide

**Source:** [calcom/cal.diy](https://www.skills.sh/calcom/cal.diy) via skills.sh - 0.7K combined installs across 3 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 51,205 stars, MIT license, `main` branch, last pushed 2026-12-25, skills under `agents/skills/` (plus `.opencode/skill/` copies) inside the full Cal.diy monorepo, 7,715 files.
**Category:** Scheduling, React performance and web design
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

calcom/cal.diy is the community-driven, fully open-source scheduling platform, a fork of Cal.com with enterprise and commercial code removed. It is 100% MIT-licensed and intended for individuals and self-hosters who want full control over their scheduling infrastructure. The repository carries three agent skills: a Cal.diy API v2 skill and two frontend craft skills from Vercel Engineering.

Cal.diy is self-hosted only and strictly recommended for personal, non-production use; commercial and enterprise scheduling should use Cal.com instead. The three skills are a small slice of a large monorepo, but each is directly reusable by an agent working on scheduling or web frontends.

## Installation

The README documents building the full Cal.diy application, not a skills install. The skills live under `agents/skills/` in the monorepo:

```bash
git clone https://github.com/calcom/cal.diy.git
cd cal.diy
yarn
```

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add calcom/cal.diy`. Running the full app also needs a `.env` file with `NEXTAUTH_SECRET` and `CALENDSO_ENCRYPTION_KEY`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| calcom-api | 295 | Interact with the Cal.diy API v2 to manage scheduling, bookings, event types, availability and calendars. |
| vercel-react-best-practices | 219 | React and Next.js performance patterns from Vercel Engineering when writing, reviewing or refactoring. |
| web-design-guidelines | 213 | Review UI code for Web Interface Guidelines compliance, accessibility and UX. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Scheduling is an integration-shaped problem, and the calcom-api skill gives an agent a clean path to create and manage bookings, check availability and sync calendars against the API v2, so it builds real scheduling instead of a placeholder. The two frontend skills come from Vercel Engineering and carry concrete performance rules and accessibility checks.

For builders, the value is leverage with a boundary: the API skill is production-grade guidance, while the React and web design skills double as review checklists that catch bundle bloat, hydration flicker and accessibility gaps before they ship.

## Usage

| You say | What happens |
|---|---|
| "Create a booking via the API" | Loads calcom-api and manages bookings, event types and availability. |
| "Check availability for a calendar" | Loads calcom-api and queries slots and schedules. |
| "Review my React component for performance" | Loads vercel-react-best-practices and applies the performance rules. |
| "Check my UI for accessibility" | Loads web-design-guidelines and audits against the guidelines. |
| "Audit my site against best practices" | Loads web-design-guidelines and reports findings. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/calcom/cal.diy/main/agents/skills/calcom-api/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/calcom/cal.diy/main/agents/skills/web-design-guidelines/SKILL.md | head -8
```

After cloning, the skills are reachable under `agents/skills/` without a separate install step.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| calcom-api | Pass | Pass | Pass |
| vercel-react-best-practices | Pass | Pass | Pass |
| web-design-guidelines | Pass | Pass | Pass |

The sample covers all 3 indexed listings with 9 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2027-01-01: 727 combined installs across 3 indexed listings; 51,205 GitHub stars; MIT; last pushed 2026-12-25. Counts drift over time.
- Cal.diy is for self-hosting and personal, non-production use; commercial use should go to Cal.com.
- Only 3 of the monorepo's many agent artifacts are indexed; the skills are a small slice of a 7,715-file codebase.
- Self-hosting requires server administration, database management and securing sensitive data.
- The README carries no `npx skills add` install line; the skills are reached by cloning the monorepo.

## Related

- [apple-calendar - Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/apple-calendar-setup)
- [Spark CLI Skills - Email, Calendar and Meetings for Agents](/hermes/skills/catalog/spark-cli-skills-setup)
- [COSS Skills - One API for Email, SMS and Inboxes](/hermes/skills/catalog/coss-skills-setup)
- [Postiz Agent Skill - Social Media Scheduling CLI Setup](/hermes/skills/catalog/gitroomhq-postiz-agent-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use calcom-api for integrations that manage bookings, availability and event types.
- Treat vercel-react-best-practices and web-design-guidelines as review skills, not runtime dependencies.
- For commercial scheduling, use Cal.com rather than self-hosting Cal.diy.
- Run `yarn dx` to start a local Postgres with seeded test users.
- Generate `NEXTAUTH_SECRET` and `CALENDSO_ENCRYPTION_KEY` with `openssl rand` before the first run.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
