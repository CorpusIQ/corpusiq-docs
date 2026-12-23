---
title: "Approved Skills - Team-Approved Agent Skills Setup"
description: "fefogarcia/approved-skills: 1.6K combined installs across 64 listings; team-approved, security-scanned agent skills for dev, design and marketing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fefogarcia-approved-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "design systems", "browser automation", "developer tools", "marketing"]
---

# Approved Skills - Setup Guide

**Source:** [fefogarcia/approved-skills](https://www.skills.sh/fefogarcia/approved-skills) via skills.sh - 1.6K combined installs across 64 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-02-10, `skills/<name>/SKILL.md` layout with references/, rules/, agents/ and templates/ dirs across 519 files.
**Category:** Team-approved, security-scanned agent skills (design, dev, marketing)
**Quality Tier:** 🟡 Yellow. 20 of 64 sampled skills, 3 scanners each: 52 Pass, 8 Warn, 0 Fail.

fefogarcia/approved-skills is the DodaTech team's approved skill set, security-scanned by the skill-scanner and ready for remote environments. The repo is organized under `skills/<name>/SKILL.md` with a `push.sh` pipeline that syncs skills from `~/.agents/skills/`, scans them and commits.

The top listings are the three design-system skills (tremor-design-system 199, fluent2-design-system 90, carbon-design-system 74) and playwright-local (74). Below them sits a wide tail of development, documentation and marketing skills.

## Installation

Install all approved skills globally, or pick specific ones:

```bash
skills add dodatech/approved-skills --all -g
skills add dodatech/approved-skills -s vitest -g -y
skills add dodatech/approved-skills --list
```

The README's install commands reference `dodatech/approved-skills`, while skills.sh indexes the repo as `fefogarcia/approved-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tremor-design-system | 199 | Build dashboards and data-rich UIs with the Tremor design system (React, Tailwind, Recharts). |
| fluent2-design-system | 90 | Build Fluent 2 and Microsoft-style interfaces with @fluentui/react-components v9. |
| carbon-design-system | 74 | Build IBM Carbon-styled interfaces and enterprise UIs with design tokens and theming. |
| playwright-local | 74 | Browser automation and scraping with Playwright locally, including stealth mode and authenticated sessions. |
| business-intelligence | 26 | Dashboard design, data visualization, reporting automation and executive insights. |
| design-consistency-auditor | 25 | Audit and maintain design system consistency, UX/UI patterns and color palettes. |
| c4-architecture | 24 | Generate C4 model architecture diagrams as Mermaid. |
| deep-debug | 22 | Multi-agent investigation of stubborn bugs with parallel agents and Chrome evidence gathering. |
| data-storytelling | 22 | Turn data into narratives with visualization, context and persuasive structure. |
| brand-architect | 22 | Develop brand strategy, naming, positioning, voice and identity. |
| openai-responses | 21 | Build agentic AI with the OpenAI Responses API: stateful conversations, built-in tools and MCP. |
| information-architecture | 21 | Organize content, navigation, taxonomies and metadata for digital products. |
| fixing-metadata | 21 | Ship correct, complete metadata. |
| doc-coauthoring | 21 | Structured workflow for co-authoring docs, proposals and technical specs. |
| data-visualization | 21 | Production charts, dashboards and infographics in React/Recharts, PNG/PDF or HTML. |
| business-model-auditor | 21 | Stress test a business model for scale limits, bottlenecks and unit economics. |

The remaining 48 indexed listings range from 17 to 20 installs.

## Why This Matters for Hermes Agents

This set is pre-vetted: every skill passes the team's scanner before it lands, which saves a Hermes agent from triaging raw community code itself. The design-system trio gives a builder three ready component languages (Tremor, Fluent 2, Carbon) without hand-assembling tokens and theming.

The tooling skills matter most for agent work. playwright-local encodes the hard browser-automation lessons (CI timeouts, Ubuntu compatibility, anti-bot stealth) as templates, and deep-debug turns a stuck bug into parallel agents gathering Chrome evidence rather than one agent going in circles.

For content and docs, the marketing and documentation skills (ux-writing, technical-writer, doc-coauthoring, copy-editing) form a coherent publishing toolkit that pairs naturally with a Hermes agent's writing tasks.

## Usage

| You say | What happens |
|---|---|
| "Build a dashboard with charts" | Uses tremor-design-system to create KPI cards, charts and tables in React, Tailwind and Recharts. |
| "Make it look like a Microsoft app" | Applies fluent2-design-system tokens and theming with @fluentui/react-components. |
| "Scrape this page that blocks bots" | Runs playwright-local with stealth mode and an authenticated session. |
| "Document the system architecture" | Generates C4 context, container and component diagrams as Mermaid. |
| "Why won't this bug go away" | Launches deep-debug's parallel agents with Chrome evidence gathering. |
| "Build an agent with OpenAI Responses" | Uses openai-responses for stateful conversations, built-in tools and MCP. |
| "Audit our design system consistency" | Runs design-consistency-auditor across the frontend. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/fefogarcia/approved-skills/main/skills/tremor-design-system/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/fefogarcia/approved-skills/main/skills/playwright-local/SKILL.md | head -12
```

After installing, list what is available with `skills add dodatech/approved-skills --list` and read the chosen skill's SKILL.md before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tremor-design-system | Pass | Pass | Pass |
| fluent2-design-system | Pass | Pass | Pass |
| carbon-design-system | Pass | Pass | Pass |
| playwright-local | Pass | Warn | Warn |
| business-intelligence | Pass | Pass | Pass |
| design-consistency-auditor | Pass | Pass | Pass |
| c4-architecture | Pass | Pass | Pass |
| deep-debug | Pass | Pass | Pass |
| data-storytelling | Pass | Pass | Pass |
| brand-architect | Pass | Pass | Pass |
| openai-responses | Warn | Warn | Warn |
| information-architecture | Pass | Pass | Pass |
| fixing-metadata | Pass | Pass | Pass |
| doc-coauthoring | Pass | Pass | Pass |
| data-visualization | Pass | Pass | Pass |
| business-model-auditor | Pass | Pass | Pass |
| ux-writing | Pass | Pass | Warn |
| technical-writer | Pass | Pass | Pass |
| file-organizer | Pass | Pass | Warn |
| docs-workflow | Warn | Pass | Pass |

The sample covers 20 of 64 indexed listings with 52 Pass, 8 Warn and 0 Fail. openai-responses is Warn on all three scanners, playwright-local is Warn on Socket and Snyk, and the remaining Warns are single hits on ux-writing, file-organizer and docs-workflow.

## Limitations

- Snapshot data, verified 2026-12-22: 1,577 combined installs across 64 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2026-02-10. Counts drift over time.
- The repo has no root LICENSE file and GitHub reports no license, though individual skills ship their own LICENSE or LICENSE.txt (ux-writing, openai-agents, frontend-design).
- The README's install commands reference `dodatech/approved-skills`, while skills.sh indexes the repo as `fefogarcia/approved-skills`.
- The push pipeline requires `skill-scanner` (cisco-ai-skill-scanner), jq and rsync plus GitHub access to the dodatech org, so contributing skills back needs that toolchain.
- The sample carries no Fails, but openai-responses is Warn on all three scanners and playwright-local is Warn on Socket and Snyk; review those before granting write or network access.

## Related

- [AI Business Skills - 147-Skill Marketing Team for Agents](/hermes/skills/catalog/ai-business-skills-setup)
- [Infrasity Dev GTM Skills - SEO, GEO and Marketing Setup](/hermes/skills/catalog/infrasity-dev-gtm-skills-setup)
- [Vercel Agent Eval - Frontend Design and React Skills](/hermes/skills/catalog/vercel-agent-eval-setup)
- [Oakoss Agent Skills - Curated Web Dev Skills Setup](/hermes/skills/catalog/oakoss-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install individual skills with `-s <name> -g -y` to avoid pulling the full 64-skill set.
- Use `--list` to preview available skills before installing.
- The push pipeline scans on commit; add false positives to scanner-whitelist.json rather than skipping the scan.
- Note the org mismatch (dodatech vs fefogarcia) if you script the install from the README.
- For browser work, let playwright-local's stealth and authenticated-session templates do the heavy lifting.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
