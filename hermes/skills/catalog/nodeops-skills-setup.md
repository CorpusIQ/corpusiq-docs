---
title: "NodeOps Skills - CreateOS Cloud Deployment Setup"
description: "nodeops-app/skills: 2.7K combined installs. Nine NodeOps skills for deploying agents and services to CreateOS cloud, plus migrations and payments."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nodeops-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "deployment", "cloud", "createos"]
---

# NodeOps Skills - Setup Guide

**Source:** [nodeops-app/skills](https://www.skills.sh/nodeops-app/skills) via skills.sh - 2.7K combined installs across 9 indexed listings; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [nodeops-app/skills](https://github.com/nodeops-app/skills) - 3 stars, no LICENSE file, branch main, last pushed 2026-09-23; fourteen skill folders under skills/ (nine indexed on skills.sh), each with a SKILL.md and several with references/, scripts/, config/ or agents/ subfolders, plus MIGRATIONS.md and package.json at the root.

**Category:** Deployment - a NodeOps skill suite for shipping agents, APIs, bots and MCP servers to production on CreateOS cloud, with platform migration and stablecoin payment skills

**Quality Tier:** 🟠 Orange - one Fail (Snyk flags railway-to-createos) and several Warn cells across the nine sampled listings.

The skills.sh index lists nine skills from nodeops-app/skills at 2,699 combined installs. The headline skill, createos, deploys anything to production on the CreateOS cloud platform: AI agents and multi-agent systems, backend APIs, MCP servers, bots, cron workers, frontends, webhooks and RAG pipelines, from Node.js, Python, Go, Rust, Bun, static sites or Docker images. Around it sit a migration family (Vercel, Railway and Daytona to CreateOS), a NodeOps PKCE OAuth skill for Next.js, an InFlow stablecoin payments skill, and an asdf skill for pinning runtime and CLI tool versions.

The tree is wider than the index: skills/ holds fourteen skill folders, but only nine carry an indexed listing. createos-fs (a contract-heavy folder) is in-tree without a listing, and the README names netlify-to-createos, heroku-to-createos, render-to-createos and flyio-to-createos as reserved stubs that route users to a concierge migration path. railway-to-createos is described the same way in the README yet does carry an indexed listing at 6 installs. No LICENSE file appears in the tree and GitHub reports no license.

## Installation

The README installs individual skills by name through the skills CLI:

```bash
npx skills add https://github.com/NodeOps-app/skills --skill createos
```

To target a specific agent, add the -a flag:

```bash
npx skills add https://github.com/NodeOps-app/skills --skill createos -a claude-code
```

List every available skill:

```bash
npx skills add https://github.com/NodeOps-app/skills --list
```

The createos skill runs in two modes: MCP mode (preferred when available, no API key needed) or REST/script mode, which requires `CREATEOS_API_KEY` exported in the shell. The README warns never to commit API keys to git.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| createos | 1,685 | Deploy anything to production on CreateOS cloud: AI agents, backend APIs and microservices, MCP servers, bots, cron jobs, frontends, webhooks and RAG pipelines, via GitHub auto-deploy, Docker images or direct file upload. |
| nodeops-auth | 565 | Add NodeOps PKCE OAuth authentication to a Next.js app and connect it to NodeOps identity/SSO. |

The remaining 7 indexed listings range from 1 to 298 installs.

## Why This Matters for Hermes Agents

This suite is a working map of the deploy-to-production step that most agent builds skip. createos is trigger-happy by design: it activates on "deploy", "ship", "go live", "make it accessible", "put it online" and similar intent, and it is built to accept the artifacts an agent already produces, whether that is a repo, a Docker image or a file upload. The migration skills are the most reusable pattern here: vercel-to-createos and railway-to-createos parse the source platform's config (vercel.json, railway.json/railway.toml), map environment variables per service and redeploy through the CreateOS MCP server, a recipe a Hermes agent can replay for any platform move. inflow-payments is worth study for autonomous-agent economics, because it models spending policies and 0-click headless payment flows, the exact mechanics an agent needs before it can spend on a user's behalf. asdf earns its place as the reproducibility floor: one .tool-versions file that pins runtimes and CLI tools across dev machines and CI.

## Usage

| You say | What happens |
|---|---|
| "Deploy my agent to production" | createos deploys it to CreateOS cloud via GitHub auto-deploy, Docker or file upload. |
| "Migrate my Vercel app" | vercel-to-createos parses vercel.json, maps environment variables, and redeploys through the CreateOS MCP server. |
| "Accept stablecoin payments" | inflow-payments builds USDC/USDT checkout flows and spending policies for autonomous agents. |
| "Pin tool versions for CI" | asdf manages runtimes and CLI tools through a single .tool-versions file. |

## Verification

Fetch the createos skill to review its instructions and triggers before installing:

```bash
curl -sL https://raw.githubusercontent.com/nodeops-app/skills/main/skills/createos/SKILL.md
```

Fetch the nodeops-auth skill the same way:

```bash
curl -sL https://raw.githubusercontent.com/nodeops-app/skills/main/skills/nodeops-auth/SKILL.md
```

To confirm the full layout, list the tree:

```bash
curl -sL "https://api.github.com/repos/nodeops-app/skills/git/trees/main?recursive=1"
```

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| createos | Pass | Warn | Warn |
| nodeops-auth | Pass | Pass | Pass |
| createos-deploy | Pass | Pass | Warn |
| inflow-payments | Pass | Pass | Warn |
| vercel-to-createos | Warn | Pass | Pass |
| claude-code-to-codex | Warn | Pass | Pass |
| railway-to-createos | Pass | Pass | Fail |
| asdf | Pass | Pass | Pass |
| daytona-to-createos-sandbox | Pass | Pass | Warn |

One Fail cell: Snyk flags railway-to-createos. Warn cells are spread across the rest: Socket warns on createos; Snyk warns on createos, createos-deploy, inflow-payments and daytona-to-createos-sandbox; Gen Agent Trust Hub warns on vercel-to-createos and claude-code-to-codex. Only nodeops-auth and asdf clear all three auditors.

## Limitations

- Snapshot data, verified 2026-11-29: 2,699 combined installs across 9 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-09-23. Counts drift over time.
- The tree holds fourteen skill folders but only nine are indexed; createos-fs is in-tree with no listing, and netlify-to-createos, heroku-to-createos, render-to-createos and flyio-to-createos are reserved stubs without listings.
- railway-to-createos carries an indexed listing (6 installs) while the README describes it as a stub that routes to the concierge migration path.
- No LICENSE file appears in the tree and GitHub reports no license, so reuse terms are undefined.
- With 3 stars this is an early-stage single-org repo; the install counts concentrate in createos (1,685) and nodeops-auth (565), with the rest well under 500.

## Related

- [Dockerize and Deploy](/hermes/skills/catalog/dockerize-and-deploy-setup)
- [Infra Deploy (Cal.com)](/hermes/skills/catalog/infra-deploy-calcom-setup)
- [Docker Agent Skills - Container Workflow Suite](/hermes/skills/catalog/docker-agent-skills-setup)
- [Vercel Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/vercel-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the createos skill first and read its SKILL.md; it is the most-installed and anchors the suite.
- Prefer MCP mode for createos so no API key lives in your shell; only export CREATEOS_API_KEY for REST/script use.
- Treat the migration skills as reference recipes for any platform move, not just Vercel/Railway/Daytona.
- Verify before production deploys with the raw SKILL.md curl above rather than trusting the summary here.
- Watch the security page for railway-to-createos; its Snyk Fail is the only hard red flag in the set.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
