---
title: "IsAgentReady Skills - AI Readiness Fix Suite Setup"
description: "isagentready/isagentready-skills: 1.1K combined installs across 5 listings; fix AI agent readiness issues for websites."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/isagentready-isagentready-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "ai readiness", "llms.txt", "structured data"]
---

# IsAgentReady Skills - Setup Guide

**Source:** [isagentready/isagentready-skills](https://www.skills.sh/isagentready/isagentready-skills) via skills.sh - 1.1K combined installs across 5 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-09, five skills at the repo root each with SKILL.md and `references/` (36 files).
**Category:** AI readiness / web accessibility and agent interfaces
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 10 Pass, 5 Warn, 0 Fail.

isagentready-skills ships agent skills for fixing AI agent readiness issues identified by the IsAgentReady.com scanner. Five skills map one-to-one to the scanner's five weighted categories: content-semantics, structured-data, ai-content-discovery, agent-protocols and security-trust. Each follows the open Agent Skills specification and works with Claude Code, Cursor, Codex, Windsurf, Copilot, Gemini CLI and Amp.

The skills are fix workflows, not scanners: they presume a scan has already told you which checkpoints fail. Every active scanner checkpoint has a fix workflow, an anchor equal to its stable id (for example `ia.llms-txt`) and a read-only verify command, and each checkpoint records its stage (Find, Read, Act) and strength (MUST, SHOULD, MAY) from the agentready.org spec.

## Installation

Quick install for any agent:

```bash
npx skills add isagentready/isagentready-skills
```

Or in Claude Code via the marketplace:

```bash
/plugin marketplace add isagentready/isagentready-skills
/plugin install isagentready@isagentready-skills
```

The companion isagentready-mcp server (added with Claude Code's claude mcp add command and the isagentready-mcp package) provides scan_website, get_scan_results and get_rankings tools so the agent can scan, fix and re-verify without leaving the editor.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| content-semantics | 227 | Semantic HTML fixes: SSR, heading hierarchy, ARIA, alt text, form labels and keyboard access so agents can read and operate a page. |
| structured-data | 223 | JSON-LD with Schema.org types (Organization, WebSite, Product, Article, FAQPage), entity linking and author attribution. |
| ai-content-discovery | 222 | Discovery fixes: robots.txt, AI crawler directives, sitemaps, llms.txt, AGENTS.md, markdown negotiation and soft-404 handling. |
| agent-protocols | 220 | Agent interaction protocols: WebMCP, A2A Agent Cards, MCP server cards, OpenAPI, AI catalogs and agent commerce. |
| security-trust | 217 | Security headers (HTTPS, HSTS, CSP, CORS), WebMCP tool security and OAuth discovery for agent trust. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

AI readiness is a distinct discipline from classic SEO or a11y: it is about whether an AI system can find, read and act on a site. These skills encode that discipline with per-checkpoint fix workflows and copy-paste templates for robots.txt, JSON-LD, semantic HTML, agent protocols and security headers, so an agent is not reconstructing the rules from memory.

The framework-agnostic design is the practical win. The instructions work with any web stack, and the server configurations cover Nginx, Apache, Caddy, Vercel, Netlify and Cloudflare, so the agent can produce a deployable fix rather than generic advice.

The verify loop is worth copying: every checkpoint has a read-only verify command and a re-scan path, which means the agent can confirm a fix landed instead of asserting it did. That is the same discipline a Hermes agent should apply to its own output.

## Usage

| You say | What happens |
|---|---|
| "My site scored 45 on IsAgentReady, fix the AI content discovery issues" | ai-content-discovery works through robots.txt, llms.txt, sitemaps and AGENTS.md. |
| "Add JSON-LD structured data for my SaaS product page" | structured-data adds and validates Schema.org markup with entity linking. |
| "Create a robots.txt that allows all AI crawlers" | ai-content-discovery writes the crawler directives and templates. |
| "Add WebMCP tool annotations to my search form" | agent-protocols annotates the tool and publishes the discovery documents. |
| "Set up all security headers for my Nginx server" | security-trust produces the HSTS, CSP and CORS configuration. |
| "Fix the heading hierarchy on this page" | content-semantics corrects headings, landmarks and ARIA states. |
| "Add an A2A Agent Card for my AI assistant" | agent-protocols generates the Agent Card and related protocol documents. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/isagentready/isagentready-skills/main/content-semantics/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/isagentready/isagentready-skills/main/security-trust/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| content-semantics | Pass | Pass | Warn |
| structured-data | Pass | Pass | Warn |
| ai-content-discovery | Pass | Pass | Warn |
| agent-protocols | Pass | Pass | Warn |
| security-trust | Pass | Pass | Warn |

The sample covers all 5 indexed listings. All five skills are Pass on the Gen Agent Trust Hub and Socket and each carries a Snyk Warn; there are no Fails.

## Limitations

- Snapshot data, verified 2026-12-18: 1,109 combined installs across 5 indexed listings; 1 GitHub star; MIT license; last pushed 2026-12-09. Counts drift over time.
- The skills are fix workflows, not independent scanners; they presuppose an IsAgentReady scan to tell you which checkpoints are failing.
- Each skill matches one IsAgentReady methodology version; the generated checkpoint data can drift from the scanner and is guarded by scripts/sync-checkpoints.mjs.
- All five skills carry a Snyk Warn; read the security pages before production use.
- The repository is young (a single star at snapshot time); treat the skills as community code and review them before relying on them.

## Related

- [Inclusive Design Skills - Accessibility Design Setup](/hermes/skills/catalog/inclusive-design-skills-setup)
- [iOS Accessibility Agent Skill - VoiceOver and Dynamic Type](/hermes/skills/catalog/dadederk-ios-accessibility-agent-skill-setup)
- [uinaf Agent Skills - Per-Repository Setup](/hermes/skills/catalog/uinaf-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Scan first: run IsAgentReady.com or the isagentready-mcp server so the failing checkpoints, not a hunch, drive which skill you load.
- Re-scan after fixing; the skills carry read-only verify commands per checkpoint, so confirm the score moved instead of assuming it.
- Use the copy-paste templates and server configs rather than hand-writing robots.txt or CSP blocks.
- Keep the skills in sync with `node scripts/sync-checkpoints.mjs --check` in CI so the checkpoint tables cannot drift silently.
- Treat the stage (Find, Read, Act) and strength (MUST, SHOULD, MAY) labels as scoping hints when you prioritize a fix backlog.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
