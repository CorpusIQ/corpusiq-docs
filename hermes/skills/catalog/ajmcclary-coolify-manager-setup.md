---
title: "Coolify Manager - Self-Hosted Deploy Troubleshooting Setup"
description: "ajmcclary/coolify-manager: 0.6K combined installs across 1 listing; Coolify deployment management, health checks and WordPress fixes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ajmcclary-coolify-manager-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "coolify", "deployment", "wordpress", "self-hosted"]
---

# Coolify Manager - Setup Guide

**Source:** [ajmcclary/coolify-manager](https://www.skills.sh/ajmcclary/coolify-manager) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 18 stars, no LICENSE file, `main` branch, last pushed 2025-10-26, SKILL.md at the repo root with `references/` and `scripts/` subdirectories.
**Category:** Coolify deployment management / infrastructure troubleshooting skill
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 0 Warn, 2 Fail.

ajmcclary/coolify-manager is a Claude skill for managing and troubleshooting Coolify deployments. It bundles workflows for Coolify server management, WordPress troubleshooting, service diagnostics, SSL certificate checks, container access and deployment operations, driven through the official Coolify CLI and API.

References split across three files (api_endpoints.md, cli_commands.md, wordpress_fixes.md) plus two scripts: install_coolify_cli.sh for platform-aware CLI setup and check_health.sh for health diagnostics. The SKILL.md sits at the repo root.

## Installation

The README documents a manual install: download the skill and place it in your Claude skills directory, or clone the repo:

```bash
git clone https://github.com/ajmcclary/Coolify-Manager.git
cd Coolify-Manager
bash scripts/install_coolify_cli.sh
export PATH="$HOME/.local/bin:$PATH"
coolify context add production https://your-coolify-instance.com YOUR_API_TOKEN
bash scripts/check_health.sh
```

Prerequisites: a Coolify instance URL and an API token from the dashboard at /security/api-tokens.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| coolify-manager | 584 | Manage and troubleshoot Coolify deployments via the official CLI and API: server management, WordPress fixes, service diagnostics, SSL checks, container access and app/database management. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Coolify troubleshooting is operational and repetitive: check resource status, read logs, restart a service, fix an .htaccess typo, verify an SSL cert, switch context between staging and production. A skill that encodes those workflows, plus a health-check script, turns a down site into a scripted diagnosis instead of a guess.

The skill is anchored on the official Coolify CLI and API, so the commands the agent emits are the same ones an operator would run by hand. The bundled installer handles macOS/Linux and x86_64/ARM64 detection, and multi-context support means the agent can switch environments without hand-editing URLs.

For builders running self-hosted infrastructure, this is a small, focused capability rather than a full platform: one skill, three reference files, two scripts.

## Usage

| You say | What happens |
|---|---|
| "Check the status of my Coolify services" | Runs coolify resource list and the bundled health-check script. |
| "My WordPress site is down after an .htaccess change" | Walks the WordPress fixes: access the container, inspect and repair .htaccess. |
| "Deploy my application" | Runs coolify deploy APP_UUID against the configured context. |
| "Check the SSL certificate for my site" | Runs the openssl s_client check to inspect certificate dates. |
| "Switch my deployment to staging" | Uses coolify context use staging, then deploys. |
| "Increase PHP limits in WordPress" | Appends php_value directives to .htaccess in the WordPress container. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/ajmcclary/coolify-manager/main/SKILL.md | head -12
```

The repo ships the skill definition (SKILL.md), a development guide (CLAUDE.md), three reference files and two scripts. The frontmatter description covers Coolify CLI/API management, WordPress troubleshooting and SSL/container/application debugging.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| coolify-manager | Fail | Pass | Fail |

The sample covers 1 of 1 indexed listings. coolify-manager fails both the Gen Agent Trust Hub and Snyk scanners and passes Socket.

## Limitations

- Snapshot data, verified 2026-12-16: 584 combined installs across 1 indexed listing; 18 GitHub stars; no LICENSE file; last pushed 2025-10-26. Counts drift over time.
- License is unclear: the tree has no LICENSE file, while the README's License section says "MIT License - See repository for details".
- Requires a live Coolify instance and an API token; the skill manages deployments but does not install Coolify itself.
- Last pushed 2025-10-26, so the CLI/API references may lag newer Coolify releases (the README targets Coolify v4.0.0-beta.380+ and CLI 1.0.3).
- The security verdict is the weakest in this batch: Fail on both the Gen Agent Trust Hub and Snyk, Pass on Socket.

## Related

- [Docker Agent Skills - Container Workflow Suite](/hermes/skills/catalog/docker-agent-skills-setup)
- [vps-server-management Setup Guide](/hermes/skills/catalog/vps-server-management-setup)
- [Hostinger MCP - Web Hosting and VPS Operations Setup](/hermes/skills/catalog/hostinger-mcp-setup)
- [Sealos Skills - Kubernetes Cloud OS Deployment Setup](/hermes/skills/catalog/sealos-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run scripts/check_health.sh after install to confirm the CLI, contexts and connection before trusting the skill.
- Scope the API token tightly: read access for status/logs, write access for deploys/restarts.
- Use coolify context list and context use to switch environments without editing URLs.
- Keep references/wordpress_fixes.md handy for the common .htaccess and PHP-limit cases.
- Because the skill fails two security scanners, review the skill and its scripts before pointing it at production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
