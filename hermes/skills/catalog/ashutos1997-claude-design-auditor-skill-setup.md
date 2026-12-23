---
title: "Design Auditor - 19-Rule Design Audit Skill Setup"
description: "ashutos1997/claude-design-auditor-skill: 0.4K combined installs across 1 indexed listing; audits designs against 19 professional design rules."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ashutos1997-claude-design-auditor-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "design audit", "ui ux", "accessibility"]
---

# Design Auditor - Setup Guide

**Source:** [ashutos1997/claude-design-auditor-skill](https://www.skills.sh/ashutos1997/claude-design-auditor-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 112 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-05-17, `SKILL.md` at the repo root with a 16-file `references/` directory, 18 files.
**Category:** UI/UX design / design review (19-rule design audit)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

design-auditor is a Claude skill that audits designs against 19 professional design categories, from typography and color contrast to dark patterns, accessibility and Nielsen's usability heuristics. It accepts Figma files, code, screenshots, wireframes and written descriptions, and supports English and Korean.

The audit returns a score out of 100 with per-category breakdowns, separate accessibility, ethics and usability scores, severity-ranked issues and before/after diffs. It can also fix issues directly in a Figma file via Figma MCP and export reports for stakeholders.

## Installation

The README does not use the skills.sh CLI; it distributes the skill as a downloadable file. The skills.sh listing command is:

```bash
npx skills add ashutos1997/claude-design-auditor-skill
```

The README's own install path is: download `design-auditor.skill` from the releases page, then in Claude.ai go to Customize, Skills, Upload skill and select the file.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| design-auditor | 440 | Audit a design against 19 professional design rules with scored, severity-ranked findings across a11y, ethics and usability. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Design review is a natural fit for agents because it is rule-heavy and tedious, but a useful review needs a fixed rubric and a scored output, not a free-form opinion. This skill supplies both: 19 categories, a deterministic scoring formula and a mandatory output template, so the result is comparable across runs and handoff-ready. The severity model separates legal and compliance blockers from cosmetic polish, which keeps an agent from burying a WCAG failure in a long list of tips. The multi-input support, Figma, code, screenshots, wireframes and descriptions, means the same audit works no matter what artifact an agent has in front of it.

## Usage

| You say | What happens |
|---|---|
| "Check my design" | Runs a full or scoped audit with a score out of 100 and a per-category breakdown. |
| "Is this accessible?" | Runs an accessibility-focused audit with WCAG contrast and a11y checks. |
| "Review my form" | Audits only the relevant categories for a partial review. |
| "Any dark patterns here?" | Runs the ethics audit over manipulative design patterns. |
| "Check my Figma file" | Audits the file via Figma MCP and can apply fixes directly. |
| "Turn this wireframe into a spec" | Produces an annotated dev-ready spec instead of a scored audit. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/ashutos1997/claude-design-auditor-skill/main/SKILL.md | head -20
```

After installing, confirm SKILL.md sits at the repo root alongside the `references/` directory, and read the frontmatter description to confirm the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| design-auditor | Pass | Pass | Fail |

The single sampled skill passes Gen Agent Trust Hub and Socket but carries a Snyk Fail. The skill is prompt-and-reference files with no installable dependencies, so the flagged risk is low, but re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 440 combined installs across 1 indexed listing; 112 GitHub stars; no LICENSE file; last pushed 2026-05-17. Counts drift over time.
- The repo has no LICENSE file even though the README states MIT; treat the repository root as unlicensed.
- The scoring and compliance checks are UI signal layers, not a legal audit; the README caveats that regulatory findings are not legal advice.
- The install path is a manual Claude.ai upload rather than a skills.sh command, so other agent runtimes need a different install route.

## Related

- [NestJS Skills - Seven Agent Skills for NestJS Setup](/hermes/skills/catalog/amirtaherkhani-nestjs-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Huashu Skills - 22-Skill Content Production Pack](/hermes/skills/catalog/huashu-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with a full audit, then re-run with a scope (quick or custom) to focus on the highest-severity findings.
- Use the Figma MCP route when you want fixes applied directly to the file, not just a report.
- Treat the compliance baseline as a UI signal, not a legal review, and confirm with counsel before shipping.
- Export the report as Markdown when handing off to developers, and to Canva when sharing with stakeholders.
- Use "Teach Me" mode to learn the principles behind the top three issues, not just the fixes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
