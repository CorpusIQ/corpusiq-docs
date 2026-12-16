---
title: "Webflow Agent Skills - Designer API and Components Setup"
description: "224-industries/webflow-skills: 0.5K combined installs across 10 listings; Webflow Designer API, components, webhooks and schema skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/224-industries-webflow-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "webflow", "designer api", "webhooks", "json-ld"]
---

# Webflow Skills - Setup Guide

**Source:** [224-industries/webflow-skills](https://www.skills.sh/224-industries/webflow-skills) via skills.sh - 0.5K combined installs across 10 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 11 stars, MIT license, `main` branch, last pushed 2026-10-19, skill directories under `skills/<name>/SKILL.md` with per-topic `references/` folders.
**Category:** Webflow agent skills (Designer API, webhooks, schema, llms.txt)
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 24 Pass, 5 Warn, 1 Fail.

`224-industries/webflow-skills` is an open-source suite of Webflow agent skills by 224 Industries. They give Claude and other agents the know-how to work on Webflow sites, from llms.txt and JSON-LD schema to the Designer API, webhooks, and Enterprise endpoints.

Eight of the ten indexed listings have a matching directory in the current tree (webflow-designer-api, webflow-code-components, webflow-webhooks, webflow-browser-api, webflow-enterprise-api, webflow-schema, webflow-llms-txt, webflow-insights). Two more (webflow-designer-extension and memberstack-cli) are indexed by skills.sh but have no counterpart in the repo tree.

## Installation

The README documents a whole-repo install through the skills CLI:

```bash
npx skills add 224-industries/webflow-skills
```

Or download a `.skill` file from the README's Available Skills table and upload it in Claude under Customize > Skills. In Claude Code:

```bash
/plugin add 224-industries/webflow-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| webflow-designer-api | 186 | Work with the Webflow Designer API: build Designer Extensions (iframes inside the Designer) or generate code for the Designer API Playground. |
| webflow-code-components | 81 | Build, define, and import React code components into Webflow via DevLink. |
| webflow-webhooks | 76 | Receive and verify Webflow webhooks such as form_submission, site_publish, ecomm_new_order, and collection changes. |
| webflow-browser-api | 73 | Control Webflow Analyze and Optimize from JavaScript via the Browser API. |
| webflow-enterprise-api | 70 | Enterprise API endpoints for workspace management, audit logs, site activity, 301 redirects, robots.txt, and well-known files. |
| webflow-schema | 8 | Build, fix, and audit JSON-LD structured data on Webflow sites. |
| webflow-llms-txt | 8 | Generate, audit, and maintain an llms.txt file for a Webflow site. |
| webflow-insights | 7 | Answer site-performance questions from Webflow's own data via the Webflow MCP server. |
| webflow-designer-extension | 6 | No counterpart in the current skills/ tree; indexed by skills.sh only. |
| memberstack-cli | 6 | No counterpart in the current skills/ tree; indexed by skills.sh only. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Webflow work spans several distinct surfaces: a Designer API, an Enterprise API, webhooks, JSON-LD schema, llms.txt, and a JavaScript Browser API for Analyze and Optimize. Encoding each as a discrete skill means an agent loads only the reference material a given task needs instead of one giant Webflow knowledge dump.

The per-skill `references/` folders carry deep topic docs (prop types, event types, API endpoints, error handling), so an agent can stay grounded in the vendor's own material. For builders, the suite is a clean example of a multi-skill repo where each directory is self-contained and downloadable as a `.skill` file.

## Usage

| You say | What happens |
|---|---|
| "Build a Designer Extension for my Webflow site" | webflow-designer-api covers extension structure, element manipulation, styles, and Marketplace guidelines. |
| "How is my site performing?" | webflow-insights answers from Webflow MCP data; run with no question for a 28-day snapshot. |
| "Add JSON-LD to this Collection template" | webflow-schema binds schema to CMS fields and audits the live JSON-LD. |
| "Create an llms.txt for my site" | webflow-llms-txt generates the file, with or without a Webflow API token. |
| "Set up a webhook for form submissions" | webflow-webhooks handles handler setup and signature verification. |
| "Import a React code component" | webflow-code-components covers DevLink, prop types, and bundling. |
| "Check robots.txt and 301 redirects" | webflow-enterprise-api targets the Enterprise-only endpoints. |

## Verification

Probe the skills before installing. Both SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/224-industries/webflow-skills/main/skills/webflow-designer-api/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/224-industries/webflow-skills/main/skills/webflow-code-components/SKILL.md | head -12
```

Skills live under `skills/<name>/SKILL.md` with a `references/` folder and a `scripts/search_references.py` helper each. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| webflow-designer-api | Pass | Pass | Pass |
| webflow-code-components | Pass | Pass | Pass |
| webflow-webhooks | Pass | Pass | Warn |
| webflow-browser-api | Pass | Pass | Pass |
| webflow-enterprise-api | Pass | Pass | Pass |
| webflow-schema | Pass | Pass | Warn |
| webflow-llms-txt | Pass | Pass | Warn |
| webflow-insights | Pass | Pass | Pass |
| webflow-designer-extension | Fail | Pass | Warn |
| memberstack-cli | Warn | Pass | Pass |

The sample covers 10 of 10 indexed listings. webflow-designer-extension carries a Gen Agent Trust Hub Fail and a Snyk Warn; memberstack-cli carries a Trust Hub Warn; webflow-webhooks, webflow-schema, and webflow-llms-txt each carry a Snyk Warn.

## Limitations

- Snapshot data, verified 2026-12-16: 521 combined installs across 10 indexed listings; 11 GitHub stars; MIT license; last pushed 2026-10-19. Counts drift over time.
- webflow-designer-extension and memberstack-cli are indexed by skills.sh but have no matching directory in the current tree, so they cannot be verified from the repo.
- The webflow-designer-extension verdict is the only Fail in the suite, so review it before use.
- The Enterprise API skill targets Enterprise workspace endpoints and needs an Enterprise plan to be useful.
- Install is whole-repo by default; the README documents no per-skill `--skill` install command.

## Related

- [Webflow Skills - Site Building for Agents Setup](/hermes/skills/catalog/webflow-skills-setup)
- [AI Design Skills - Landing Pages and Figma](/hermes/skills/catalog/elayadesign-ai-design-skills-setup)
- [Web Dev Agent Skills - Semantic HTML and Security Setup](/hermes/skills/catalog/schalkneethling-webdev-agent-skills-setup)
- [Payload Skills - Headless CMS and Next.js Setup](/hermes/skills/catalog/payloadcms-payload-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the suite with one `npx skills add` command, then load only the references your current task needs.
- Grab `.skill` files from the README table to upload in Claude under Customize > Skills when the CLI is not available.
- Run webflow-insights with no question for a 28-day snapshot plus suggested follow-ups.
- Use webflow-schema's scripts (audit_jsonld.py, check_bindable_text.py) before publishing rich results.
- Confirm webflow-designer-extension and memberstack-cli exist before relying on them; they are absent from the current tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
