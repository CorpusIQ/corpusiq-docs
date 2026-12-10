---
title: "Brad Frost Skills - Design Systems and Limits Setup"
description: "bradfrost/skills: 4.5K combined installs across 16 indexed listings; agent skills for design systems, product work, and healthier AI habits."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bradfrost-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "design systems", "product design", "ai limits"]
---

# Brad Frost Skills - Setup Guide

**Source:** [bradfrost/skills](https://www.skills.sh/bradfrost/skills) via skills.sh - 4.5K combined installs across 16 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [bradfrost/skills](https://github.com/bradfrost/skills), 196 stars, MIT license, branch main, last pushed 2026-12-08, not archived. Skills are plain SKILL.md folders organized under skills/design-systems, skills/product-design, and skills/mental-health, plus a setup skill and an in-progress/ area.

**Category:** Design systems, product work, and healthier AI habits from Brad Frost.

**Quality Tier:** 🟡 Yellow. 24 Pass, 6 Warn, 0 Fail across 10 sampled skills; five Snyk Warns and one Socket Warn, no Fail.

Brad Frost's skills span three areas: design systems, product work, and healthier AI habits. Many grew out of his online courses on AI and design systems, design tokens, and atomic design. The design-system and product skills run multi-station inspections that produce a red/yellow/green report and a prioritized work order, then connect findings to lessons from a public course catalog.

The mental-health skills are the other half: a short limits interview that sets quiet hours, a session ceiling, how sessions end, and an optional energy footer, then wires those limits into whatever your tools can actually enforce. Each limit is labeled enforced, advisory, or nothing per surface.

## Installation

Claude Code (global):

```bash
npx skills add bradfrost/skills -g -a claude-code
```

Other agents (swap the agent flag):

```bash
npx skills add bradfrost/skills -a codex
npx skills add bradfrost/skills -a cursor
npx skills add bradfrost/skills -a github-copilot
```

Manual: skills are plain folders with a SKILL.md inside; copy them into your agent's skills directory and keep the folder names as-is, then run /setup-brad-frost-skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ds-inspection | 361 | Ten-station design system inspection producing a graded report and work order. |
| setup-brad-frost-skills | 342 | One-time setup that runs each installed skill's required setup. |
| product-inspection | 340 | Ten-station inspection of a shipping product producing a report and work order. |
| ds-adoption-plan | 340 | Plan to migrate a product's bespoke UI onto a design system. |
| ds-ascii | 328 | Render UI wireframes as ASCII art mapped to real design-system components. |
| ds-token-architecture | 326 | Check design tokens against the three-tier architecture, or establish a tier ladder. |
| vibe-killer | 324 | Rebuild a vibe-coded page out of the design system's real components and tokens. |

The remaining 9 indexed listings range from 86 to 297 installs.

## Why This Matters for Hermes Agents

The inspection skills encode a repeatable rubric as stations, so an agent grades a design system or product against a fixed checklist instead of vibes. The inspection output is a prioritized work order, which turns a vague audit into the next concrete task. The companion skills cover the follow-up: adopt a design system, convert a single page, or fix the token layer. The limits skills are unusual in agent skill catalogs because they steer the agent's own behavior, with an enforcement matrix that says plainly where enforcement stops. For an agent builder, the plain-folder layout with one SKILL.md per skill plus an intake, reference, and template is a clean pattern to copy. The honest labeling of advisory versus enforced limits is a model for agents that must tell a user what they cannot guarantee.

## Usage

| You say | What happens |
|---|---|
| Inspect my design system | ds-inspection runs the ten stations and returns a graded report with a work order. |
| Rebuild this page with our design system | vibe-killer converts the page to real components and tokens with a receipt. |
| Check my design tokens | ds-token-architecture grades the tokens against the three-tier architecture. |
| Set my AI limits | limits-setup runs the six-question interview and writes the config and contract. |
| Sketch this page as ASCII | ds-ascii renders a wireframe where each region maps to a real component. |
| What would it take to adopt the system | ds-adoption-plan inventories the UI and returns a phased build schedule. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/bradfrost/skills/main/skills/design-systems/ds-inspection/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/bradfrost/skills/main/skills/setup-brad-frost-skills/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/bradfrost/skills/main/skills/product-design/product-inspection/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/bradfrost/skills
```

All three SKILL.md paths and the skills.sh source page resolve (all four return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ds-inspection | Pass | Pass | Warn |
| setup-brad-frost-skills | Pass | Pass | Pass |
| product-inspection | Pass | Pass | Warn |
| ds-adoption-plan | Pass | Pass | Warn |
| ds-ascii | Pass | Pass | Pass |
| ds-token-architecture | Pass | Pass | Warn |
| vibe-killer | Pass | Pass | Warn |
| limits-endings | Pass | Pass | Pass |
| limits-setup | Pass | Warn | Pass |
| limits-energy | Pass | Pass | Pass |

Six Warn findings across the sampled set (five Snyk, one Socket), no Fail. 10 of 16 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 4,473 combined installs across 16 indexed listings; 196 GitHub stars; MIT license; last pushed 2026-12-08. Counts drift over time.
- The what-do-i-make-of-this skill is indexed but lives under in-progress/ rather than skills/, so treat it as a work in progress.
- The table above shows only the 7 listings at or above 300 installs; the other 9 indexed listings range from 86 to 297 installs and are not shown.
- Security verdicts are sampled on 10 of 16 listings, and six carry Warn findings; re-check the security pages on skills.sh before production use.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup)
- [Resend Design Skills - Brand Identity Assets Setup](/hermes/skills/catalog/resend-design-skills-setup)
- [Super UX Skills - Product Behavior and UX Setup](/hermes/skills/catalog/super-ux-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /setup-brad-frost-skills once after installing, since it finds the skills you have and runs the setup each one needs.
- The limits interview is 6 questions and about 5 minutes; saying "set my limits" jumps straight into it.
- Keep the folder names as-is when installing manually, because the folder name becomes the command.
- Start with ds-inspection or product-inspection to get a graded report before any redesign work.
- For a page that looks vibe-coded, reach for vibe-killer; its THE-TELLS.md field guide is worth reading on its own.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
