---
title: "Hostinger MCP - Web Hosting and VPS Operations Setup"
description: "Setup guide for hostinger/mcp: 1.4K combined installs across 14 listings; an MCP server for the Hostinger API plus hosting, domains and VPS skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hostinger-mcp/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "web hosting", "vps", "domains"]
---

# Hostinger MCP - Setup Guide

**Source:** [hostinger/mcp](https://www.skills.sh/hostinger/mcp) via skills.sh - 1.4K combined installs across 14 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 182 stars, MIT license, `main` branch, last pushed 2026-12-11. A TypeScript MCP server for the Hostinger API plus 14 skills under `skills/` (one `<name>/SKILL.md` each), with a hosted server at https://mcp.hostinger.com.

**Category:** Web hosting and VPS operations (websites, domains, WordPress, DNS, VPS) via the Hostinger MCP

**Quality Tier:** 🟠 Orange. 14 sampled skills, 3 scanners each: 27 Pass, 6 Warn, 9 Fail.

hostinger/mcp is a Model Context Protocol server for the Hostinger API, published as @hostinger/mcp. It offers two ways in: the hosted remote server at https://mcp.hostinger.com (Streamable HTTP, OAuth sign-in, nothing to install) or a local install that takes an API token for CI and scripts. On top of the server sit 14 skills under `skills/` that drive it to build, deploy, audit, migrate and secure websites, WordPress installs, domains and VPS.

The web-hosting skills cover deploy-to-hosting, connect-domain, audit-hosting, troubleshoot-website, maintain-wordpress and migrate-to-hosting; the VPS set covers provision-vps, deploy-to-vps, secure-vps, troubleshoot-vps and audit-vps; make-website-agent-ready scores a site for AI agents and fixes failed checks locally without deploying; and two entry skills, hostinger-headless and hostinger-connect, orchestrate a whole build or set up the connection.

## Installation

Hosted server (recommended, OAuth sign-in):

```bash
claude mcp add --transport http hostinger https://mcp.hostinger.com
```

Local install for CI or an API token (Node.js 24 or higher):

```bash
npm install -g @hostinger/mcp
```

Set `HOSTINGER_API_TOKEN` in the environment to bypass OAuth, or run `npx -y @hostinger/mcp --login` for the interactive OAuth sign-in flow.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hostinger-headless | 213 | Orchestrator for the Hostinger Headless build flow: build and deploy a real website from one prompt naming a domain, driving each stage in sequence. |
| deploy-to-hosting | 173 | Deploy an existing project to Hostinger web hosting: pick the right deploy for static sites, Node.js, PHP and WordPress, and set up auto-deploy from GitHub or GitLab. |
| connect-domain | 151 | Connect a custom domain to a Hostinger website end to end: attach the domain, point DNS, install SSL, enable the HTTPS redirect and verify it resolves. |
| troubleshoot-website | 147 | Diagnose and fix a website that is down, slow, erroring, insecure or failing to build, naming the cause with evidence before applying a fix. |
| maintain-wordpress | 141 | Keep WordPress sites updated and secure: check core, plugin and theme versions and vulnerabilities, apply updates in a safe order, and confirm each site still loads. |
| audit-hosting | 140 | Audit a Hostinger web hosting account and report what needs attention, producing a read-only prioritized to-do list that names the fix for each item. |
| migrate-to-hosting | 137 | Move an existing website from another host to Hostinger without downtime: create the site on the real domain, import files and database, test, then switch the domain and SSL. |

The remaining 7 indexed listings range from 30 to 48 installs.

## Why This Matters for Hermes Agents

An agent pointed at a Hostinger account has no safe way to guess its way through domains, DNS, SSL and VPS without the exact operations these skills encode. The read-only skills (audit-hosting, audit-vps) produce a prioritized to-do list that names the specific skill or hPanel page that fixes each finding, so an agent audits first and changes second. Write-side skills confirm before they act: troubleshoot-website and troubleshoot-vps name the cause with evidence and apply a fix only after the user agrees, and provision-vps buys only after explicit agreement on plan, price, renewal price and location. The server underneath enforces risk tiers too - read < write < destructive - so a client can approve reads once and still be prompted before destructive calls.

## Usage

| You say | What happens |
|---|---|
| "Deploy this project to Hostinger" | deploy-to-hosting picks the right deploy for the project type and sets up auto-deploy from GitHub or GitLab. |
| "Connect my domain to my site" | connect-domain attaches the domain, points DNS, installs SSL and verifies it resolves without breaking existing email. |
| "Audit my hosting" | audit-hosting reports every plan and website that needs attention as a read-only prioritized to-do list. |
| "My site is down" | troubleshoot-website checks the site from outside, reads logs and settings, names the cause, and applies a fix once you agree. |
| "Migrate my WordPress site to Hostinger" | migrate-to-hosting imports files and database, tests the copy, then switches the domain and SSL. |
| "Make my site ready for AI agents" | make-website-agent-ready runs the agent readiness scan and fixes failed checks in the local codebase without deploying. |
| "Connect my agent to Hostinger" | hostinger-connect adds the hosted MCP server to Claude Code, Codex, Cursor or VS Code with OAuth sign-in. |

## Verification

After a local install, confirm the binary is present, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
npm install -g @hostinger/mcp
hostinger-api-mcp --help
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/hostinger/mcp/main/skills/audit-hosting/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

Socket passes on all 14 sampled skills; deploy-to-hosting fails the Gen Agent Trust Hub; Snyk fails on 8 skills and warns on 6.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hostinger-headless | Pass | Pass | Fail |
| deploy-to-hosting | Fail | Pass | Fail |
| connect-domain | Pass | Pass | Warn |
| troubleshoot-website | Pass | Pass | Warn |
| maintain-wordpress | Pass | Pass | Fail |
| audit-hosting | Pass | Pass | Warn |
| migrate-to-hosting | Pass | Pass | Fail |
| deploy-to-vps | Pass | Pass | Fail |
| secure-vps | Pass | Pass | Warn |
| troubleshoot-vps | Pass | Pass | Fail |
| provision-vps | Pass | Pass | Fail |
| audit-vps | Pass | Pass | Warn |
| make-website-agent-ready | Pass | Pass | Warn |
| hostinger-connect | Pass | Pass | Fail |

The sample covers all 14 indexed listings.

## Limitations

- Snapshot data, verified December 12, 2026: 1,399 combined installs across 14 indexed listings; 182 GitHub stars; MIT; last pushed 2026-12-11. Counts drift over time.
- The hosted server accepts only OAuth sign-in, not API tokens; run the package locally for CI, scripts or an API token.
- OAuth sign-in is not supported in --http mode; set HOSTINGER_API_TOKEN before using --http.
- The seven MCP tools are risk-tiered (read < write < destructive) and refuse operations above their tier, naming the tool to use instead.
- Write-side skills confirm before acting: provision-vps buys a server only after the user explicitly agrees to the plan, price, renewal price and location.

## Related

- [Railway Agent Skills Setup Guide](/hermes/skills/catalog/railway-agent-skills-setup)
- [Vercel Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/vercel-agent-skills-setup)
- [PinMe Skills - One-Command Frontend Deploy Setup](/hermes/skills/catalog/glitternetwork-pinme-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the hosted server (https://mcp.hostinger.com): nothing to install and it stays current.
- In the JSON config, register Node and the server script by absolute path, never npx or a bare name, so a cloned repo cannot run its own code with your credentials.
- Run audit-hosting or audit-vps first; they are read-only and hand back a prioritized to-do list before anything changes.
- For CI or scripts, set HOSTINGER_API_TOKEN; the hosted server accepts only OAuth.
- Confirm destructive calls when prompted; execute-destructive is the only tool that runs the riskiest operations.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
