---
title: "Web Dev Agent Skills - Semantic HTML and Security Setup"
description: "schalkneethling/webdev-agent-skills: 1.2K combined installs across 7 listings; web standards, semantic HTML, and frontend security skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/schalkneethling-webdev-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "web development", "semantic html", "frontend security"]
---

# Web Dev Agent Skills - Setup Guide

**Source:** [schalkneethling/webdev-agent-skills](https://www.skills.sh/schalkneethling/webdev-agent-skills) via skills.sh - 1.2K combined installs across 7 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 7 stars, MIT license, `main` branch, last pushed 2026-04-24, archived. The README states these skills have moved to schalkneethling/claude-toolkit. Skill directories at the repo root with `references/` folders, plus `scripts/install-skills.sh` and `scripts/sync-skills-for-cursor.sh`.
**Category:** Web development / web standards and frontend security skills
**Quality Tier:** 🟢 Green. 7 of 7 sampled skills, 3 scanners each: 21 Pass, 0 Warn, 0 Fail.

`schalkneethling/webdev-agent-skills` is a curated set of agent skills for web development focused on web standards, semantic HTML, accessibility, security and modern CSS. The repository is archived and its README notes the skills have moved to schalkneethling/claude-toolkit, so this is a frozen snapshot of a suite that still carries durable, standards-focused guidance.

The standout is `frontend-security`, a full audit skill grounded in OWASP with nine reference documents, alongside `semantic-html` for markup that prefers native elements over ARIA and CSS skills for authoring and design tokens. Two skills target Drupal/Twig component libraries specifically.

## Installation

The README documents a script-based install. First copy the install script into your project and make it executable, then run it with the skills you want:

```bash
cp install-skills.sh scripts/install-skills.sh
chmod +x scripts/install-skills.sh
bash scripts/install-skills.sh "css-coder,semantic-html,frontend-security,frontend-testing"
```

Skills install to `.claude/skills/` by default, or to a directory you pass as the second argument. The script is idempotent, so run it again to update or add skills. There is no skills CLI command in the README.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-security | 502 | Audit frontend codebases for XSS, CSRF and DOM vulnerabilities, CSP misconfigurations, input validation and Node.js dependency issues, based on OWASP guidelines. |
| semantic-html | 371 | Write well-considered semantic HTML that favors native elements over ARIA, with proper document structure and accessibility foundations. |
| css-coder | 98 | Author CSS emphasizing web standards, accessibility and performance, with patterns for modern syntax, logical properties and responsive design. |
| css-tokens | 65 | Provide foundational CSS design tokens (custom properties) for typography, spacing, colors, borders, z-index and transitions. |
| frontend-testing | 57 | Write tests starting from acceptance criteria, covering Vitest unit tests, Playwright end-to-end tests, visual regression and accessibility testing. |
| component-scaffolding | 45 | Generate Drupal/Twig component skeletons with web components and Miyagi validation, including JSON schema and mock data patterns. |
| component-usage-analysis | 43 | Analyze component dependencies and usage patterns in a Drupal/Twig component library, checking removal safety and refactor impact. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Web standards skills age well. Semantic HTML, accessibility and security are stable domains, so even an archived skill set can carry durable guidance that stays correct as frameworks churn.

The frontend-security skill is the heaviest in the set, with nine reference documents covering XSS, CSRF, CSP, input validation, file uploads and Node.js dependencies, all grounded in OWASP. That is exactly the kind of material an agent should consult rather than improvise during a security review.

The semantic-html skill enforces a useful default: prefer native HTML elements over ARIA. For agents that generate markup, that default tends to produce more accessible output than hand-rolled ARIA.

The suite is opinionated about web standards over frameworks, which pairs well with the CSS skills (css-coder for authoring and css-tokens for design tokens). Two skills are Drupal/Twig specific, so the suite is broadest for web platform, React, Astro and Node.js work.

One caveat builders should note: the repository is archived and its skills have moved to schalkneethling/claude-toolkit, so treat this repo as a frozen snapshot.

## Usage

| You say | What happens |
|---|---|
| "Audit this codebase for XSS" | frontend-security reviews for XSS, CSRF, DOM vulnerabilities, CSP misconfigurations and dependency issues. |
| "Write semantic HTML for this component" | semantic-html produces markup that favors native elements over ARIA. |
| "Set up design tokens" | css-tokens provides CSS custom properties for typography, spacing, colors and layout. |
| "Write tests for this feature" | frontend-testing starts from acceptance criteria and adds unit, end-to-end, visual regression and accessibility tests. |
| "Scaffold a Drupal component" | component-scaffolding generates a Twig skeleton with web components and Miyagi validation. |
| "Is this component safe to remove?" | component-usage-analysis finds usage and checks removal safety and refactor impact. |

## Verification

Probe the skills before installing. The README, two SKILL.md files and the install script all return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/schalkneethling/webdev-agent-skills/main/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/schalkneethling/webdev-agent-skills/main/frontend-security/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/schalkneethling/webdev-agent-skills/main/scripts/install-skills.sh | head -20
```

Skills live at the repo root as one directory per skill with `references/` folders. Note the repository is archived and the README points to schalkneethling/claude-toolkit as the current home.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-security | Pass | Pass | Pass |
| semantic-html | Pass | Pass | Pass |
| css-coder | Pass | Pass | Pass |
| css-tokens | Pass | Pass | Pass |
| frontend-testing | Pass | Pass | Pass |
| component-scaffolding | Pass | Pass | Pass |
| component-usage-analysis | Pass | Pass | Pass |

The sample covers 7 of 7 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,181 combined installs across 7 indexed listings; 7 GitHub stars; MIT; last pushed 2026-04-24. Counts drift over time.
- The repository is archived and its skills have moved to schalkneethling/claude-toolkit, so treat this repo as frozen and prefer the new home for fresh work.
- The repo has not been pushed since 2026-04-24.
- Installation is by copying `scripts/install-skills.sh` into your project; there is no skills CLI command.
- Two of the seven skills (component-scaffolding, component-usage-analysis) target Drupal/Twig component libraries specifically.

## Related

- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Oakoss Agent Skills - Curated Web Dev Skills Setup](/hermes/skills/catalog/oakoss-agent-skills-setup)
- [OpenReview Next.js Skills - Vercel Engineering Suite](/hermes/skills/catalog/openreview-next-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install to `.claude/skills/` (the default) or pass another directory as the second argument to `install-skills.sh`.
- Keep `.claude/skills/` in version control so the team gets the skills on clone, or gitignore it for per-developer installs.
- For Cursor, run `scripts/sync-skills-for-cursor.sh` after updating skills to keep `.cursor/rules` in sync.
- Since the repo is archived, prefer schalkneethling/claude-toolkit for new work and use this repo only as a reference.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
