---
title: "Frontend Design Audit - Usability Audit Skill Setup"
description: "mistyhx/frontend-design-audit: 0.2K combined installs across 1 listing; a Claude Code skill auditing frontend usability against 15 design principles."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mistyhx-frontend-design-audit-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "frontend", "usability", "accessibility", "design audit"]
---

# Frontend Design Audit - Setup Guide

**Source:** [mistyhx/frontend-design-audit](https://www.skills.sh/mistyhx/frontend-design-audit) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 111 stars, MIT license, `main` branch, last pushed 2026-03-11, one skill at `.claude/skills/frontend-design-audit/SKILL.md` with references and example before/after reports, 22 files.
**Category:** Frontend usability audit and improvement (Claude Code)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

mistyhx/frontend-design-audit is a Claude Code skill that audits and improves the usability of existing frontend interfaces. It evaluates UI code (HTML, CSS, JavaScript, React, Vue, Svelte) or live websites against 15 established usability principles, rates each finding on a 0 to 4 severity scale, links issues to usability research, and then implements concrete fixes.

The skill behaves like a senior UX engineer: it produces a structured audit report with severity ratings, principle references and code-level fixes, and then applies accessibility attributes, semantic HTML, visual hierarchy improvements and design system extraction. Example before/after pairs (a coffee shop page, a SaaS pricing page and a task dashboard) ship in the examples directory.

## Installation

The README installs through the Claude Code plugin marketplace:

```
/plugin marketplace add mistyhx/frontend-design-audit
/plugin menu
```

Select and install `frontend-design-audit` from the plugin menu, then restart Claude Code. Alternatively, clone the repository and start Claude Code with a relative or absolute plugin directory: `claude --plugin-dir ~/plugins/frontend-design-audit`. The README carries no `npx skills add` line, so `npx skills add mistyhx/frontend-design-audit` is the skills.sh listing command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-design-audit | 178 | Evaluate and improve frontend usability against 15 design principles, then implement the fixes. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Usability problems are the hardest kind of frontend defect to name: a page can be bug-free and still be confusing, which is why a general review often returns vague opinions. This skill binds the audit to 15 established principles, so a Hermes agent produces findings that cite a principle and a severity rather than a hunch.

The fix side is what separates it from a linter: after the report, the skill extracts a design system (CSS tokens for color, spacing and type), applies fixes through that system, and runs a coherence pass to catch issues the fixes introduced. That closes the loop from diagnosis to a changed, re-verified interface.

For builders who already have working products, the live-website mode (report only, no code changes) gives a quick, safe read of where users struggle before touching the codebase.

## Usage

| You say | What happens |
|---|---|
| "Audit my UI" | Runs the full audit, presents the report, then discusses and implements fixes. |
| "Review this website" | Passes the URL for a report-only audit with no code changes. |
| "Evaluate this page without changing it" | Runs the evaluate mode and returns findings only. |
| "Improve this from the last evaluation" | Runs the improve mode and applies the fixes, discussing each change. |
| "Quick audit of this component" | Runs quick mode and auto-evaluates and fixes without discussion. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mistyhx/frontend-design-audit/main/.claude/skills/frontend-design-audit/SKILL.md | head -8
```

After installing, check the skill is present in the plugin menu and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-design-audit | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass and 1 Warn across the three scanners. The single Warn cell lands on Snyk, so review that page before production use.

## Limitations

- Snapshot data, verified 2026-12-24: 178 combined installs across 1 indexed listing; 111 GitHub stars; MIT; last pushed 2026-03-11. Counts drift over time.
- The skill audits and improves existing interfaces only; it does not build new interfaces from scratch, optimize performance or touch backend logic.
- The live-website mode is report only, so fixes to a live site still go through your own change process.
- The fix step rewrites markup and styles, so run it under version control and review the diff.
- The repository's last push (2026-03-11) predates the snapshot by months, so the skill has not changed recently.

## Related

- [Design Auditor - 19-Rule Design Audit Skill Setup](/hermes/skills/catalog/ashutos1997-claude-design-auditor-skill-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Genjutsu - Front-End Craft Skills for Agents](/hermes/skills/catalog/genjutsu-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with evaluate mode so you can read the report before any code changes land.
- Use live-website mode to audit a URL without touching the codebase at all.
- Review the examples directory before your first run to calibrate what the fixes look like.
- Pair the audit with version control so the implement step can be reviewed and reverted cleanly.
- Ask for the report only when you want the diagnosis without the design system extraction and fixes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
