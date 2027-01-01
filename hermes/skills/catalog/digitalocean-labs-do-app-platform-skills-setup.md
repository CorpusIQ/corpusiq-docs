---
title: "DigitalOcean App Platform Skills - Deployment and Ops"
description: "digitalocean-labs/do-app-platform-skills: 1.3K combined installs across 12 listings; deployment, migration and networking skills for App Platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/digitalocean-labs-do-app-platform-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "digitalocean", "app platform", "deployment"]
---

# DigitalOcean App Platform Skills - Setup Guide

**Source:** [digitalocean-labs/do-app-platform-skills](https://www.skills.sh/digitalocean-labs/do-app-platform-skills) via skills.sh - 1.3K combined installs across 12 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 38 stars, MIT license, `main` branch, last pushed 2026-12-27, one skill per folder under `skills/` (`<skill>/SKILL.md` with reference material) plus `shared/` for cross-cutting config, 225 files.
**Category:** Cloud deployment and operations on DigitalOcean App Platform
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 23 Pass, 11 Warn, 2 Fail.

digitalocean-labs/do-app-platform-skills is an open-source, production-focused skills repository for AI coding assistants. It helps engineers design, migrate, deploy and operate applications on DigitalOcean App Platform using structured skill playbooks. Each skill combines routing guidance in a SKILL.md, deeper reference material, templates and optional scripts for a specific App Platform domain.

The repository spans design, migration, deployment, networking, database and troubleshooting, with opinionated secure defaults and a validation and test suite. skills.sh indexes 12 listings, all of which carry a sampled security verdict.

## Installation

The README documents a git clone and symlink install rather than a skills CLI command. Set up a local environment and link the repository into your assistant:

```bash
git clone https://github.com/digitalocean-labs/do-app-platform-skills.git
cd do-app-platform-skills
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/do-app-platform-skills
```

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add digitalocean-labs/do-app-platform-skills`. Authenticated platform workflows also need `doctl auth init`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deployment | 121 | Deploy apps to App Platform via GitHub Actions with environment and secrets handling. |
| app-platform-networking | 119 | Configure networking, domains, CORS and VPC for App Platform. |
| app-platform-troubleshooting | 116 | Production diagnosis and incident response. |
| app-platform-designer | 115 | Design an app and produce the first App Spec. |
| spaces | 114 | Configure DigitalOcean Spaces (S3-compatible object storage) with per-app credentials. |
| postgres | 111 | Configure DigitalOcean Managed Postgres with bindable variables or schema isolation. |
| planner | 108 | Generate staged project plans from design through deployment. |
| devcontainers | 106 | Set up local development environments with production parity. |
| app-platform-sandbox | 104 | App Platform sandbox environments (cold sandbox and hot pool). |
| managed-db-services | 103 | Configure Managed MySQL, MongoDB, Valkey, Kafka and OpenSearch. |
| app-platform-migration | 102 | Migrate apps from Heroku and other platforms with App Spec generation. |
| ai-services | 99 | Configure Gradient AI serverless inference and the Agent Development Kit. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Cloud deployment is full of quiet failure modes: a secrets leak, a CORS misconfiguration, a database with no trusted source, a Heroku app that will not map cleanly onto App Platform. These skills package each domain as a playbook with opinionated, secure defaults, so a Hermes agent produces a repeatable App Spec instead of a one-off guess.

The chained-skill model matters for builders: designer to deployment to troubleshooting for greenfield, migration to designer to deployment for lift-and-shift, and postgres to designer to deployment for database-centric work. Validation scripts and a pytest suite let the agent confirm the repository and its own output before anything ships.

## Usage

| You say | What happens |
|---|---|
| "Migrate my Heroku app to DigitalOcean" | Loads app-platform-migration and generates a checklist and App Spec. |
| "Create a production-ready App Spec" | Loads app-platform-designer and outputs `.do/app.yaml` with secure defaults. |
| "Set up a CI/CD pipeline" | Loads deployment and wires GitHub Actions with secrets handling. |
| "Configure Postgres with schema isolation" | Loads postgres and creates users, permissions and connection strings. |
| "Diagnose my production incident" | Loads app-platform-troubleshooting and works the diagnostic scripts. |
| "Add file uploads and a CDN" | Loads spaces and configures a bucket with per-app credentials. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/digitalocean-labs/do-app-platform-skills/main/skills/deployment/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/digitalocean-labs/do-app-platform-skills/main/skills/postgres/SKILL.md | head -8
```

After cloning, run `python scripts/validate_skills.py` and `pytest -q` to confirm the repository is sound.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deployment | Pass | Pass | Warn |
| app-platform-networking | Pass | Pass | Pass |
| app-platform-troubleshooting | Warn | Warn | Warn |
| app-platform-designer | Pass | Pass | Pass |
| spaces | Pass | Pass | Warn |
| postgres | Pass | Warn | Pass |
| planner | Pass | Pass | Pass |
| devcontainers | Fail | Warn | Warn |
| app-platform-sandbox | Pass | Fail | Warn |
| managed-db-services | Pass | Pass | Pass |
| app-platform-migration | Pass | Pass | Warn |
| ai-services | Pass | Pass | Warn |

The sample covers all 12 indexed listings with 23 Pass, 11 Warn and 2 Fail across the three scanners. Fail cells land on devcontainers (Gen Agent Trust Hub) and app-platform-sandbox (Socket).

## Limitations

- Snapshot data, verified 2027-01-01: 1,318 combined installs across 12 indexed listings; 38 GitHub stars; MIT; last pushed 2026-12-27. Counts drift over time.
- All 12 listings carry sampled verdicts, but the 2 Fail and 11 Warn cells mean the devcontainers and sandbox skills need review before production.
- Platform-integrated workflows require `doctl` 1.82+ and a DigitalOcean API token.
- The README carries no `npx skills add` install line; installation is a git clone plus symlink.
- The sandbox skill is not described in the README body; its reference folder covers cold sandboxes and hot pools.

## Related

- [Render Agent Skills - Official Render Collection Setup](/hermes/skills/catalog/render-skills-setup)
- [NodeOps Skills - CreateOS Cloud Deployment Setup](/hermes/skills/catalog/nodeops-skills-setup)
- [Base44 Skills - AI App Builder Platform Suite Setup](/hermes/skills/catalog/base44-skills-setup)
- [Vercel Agent Eval - Frontend Design and React Skills](/hermes/skills/catalog/vercel-agent-eval-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Chain skills by phase: designer to deployment to troubleshooting for greenfield work.
- Start with the designer skill for the first App Spec.
- Run `doctl account get` after `doctl auth init` to confirm authentication.
- Run `scripts/validate_skills.py` and `pytest -q` after cloning to confirm the repository is sound.
- Review SECURITY.md before reporting vulnerabilities.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
