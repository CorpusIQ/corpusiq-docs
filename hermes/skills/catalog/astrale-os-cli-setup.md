---
title: "Astrale OS CLI - Instance and Domain Skills Setup"
description: "astrale-os/cli: 12.3K combined installs across 5 listings; CLI skills for managing Astrale instances, Domains, and Cloudflare-backed Services."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/astrale-os-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "cli", "developer platform", "domain", "cloudflare"]
---

# Astrale OS CLI - Setup Guide

**Source:** [astrale-os/cli](https://www.skills.sh/astrale-os/cli) via skills.sh - 12.3K combined installs across 5 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 0 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-28, one skill per folder (`skills/<name>/SKILL.md` with references), 744 files.
**Category:** Command-line tooling for managing Astrale instances and Domains (instances, identity, graph, Domain deployments, Services, Studio, Views).
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 10 Pass, 0 Warn, 5 Fail.

astrale-os/cli ships the Astrale CLI, a standalone executable that manages Astrale instances, Domains, identity, the graph and Cloudflare-backed Services. Five indexed skills cover the CLI surface itself, Domain development and migration, Services deployment, frontend design for Domain Views, and the quickstart loop. The installer bundles the skill manager, Domain Studio, the viewer and the Bun runtime, so no Node or npm is required to run it.

The five skills carry sharply different install counts: astrale-cli (6,092) and astrale-domain (6,069) dominate, while astrale-quickstart (1) is indexed but nearly uninstalled. Each release embeds all five skills, and the CLI manages them without npx.

## Installation

Install the standalone CLI with the official installer:

```bash
curl -fsSL https://raw.githubusercontent.com/astrale-os/cli/main/install.sh | sh
```

The installer places one verified executable at `~/.astrale/bin/astrale`. Astrale manages its own skills without npx; run `astrale skills configure` (or `astrale skills configure --yes` when no terminal is attached), `astrale skills status`, and `astrale skills update` to install, check and refresh them. The GitHub README carries no `npx skills add` command; `npx skills add astrale-os/cli` is the skills.sh listing command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| astrale-cli | 6,092 | Which astrale command fits the need: instance and identity selection, graph reads and writes, files, calls, durable Executions, Domain installs, Views and issue reports. |
| astrale-domain | 6,069 | Create, modify, test, migrate or debug Astrale Domains: Schema, Policies, Action and Workflow runtime, scheduled jobs, integrations, Views, Datasets and deployment. |
| astrale-services | 105 | Deploy and manage Cloudflare-backed Services on the Admin instance: Workers, APIs, infrastructure crons and hosted Domain releases. |
| astrale-frontend-design | 74 | Design, implement, review and refine focused product interfaces for Astrale Domain Views in the Astrale GUI. |
| astrale-quickstart | 1 | Start building on an Astrale instance: set up the machine, pick the instance, clone its repository, then loop code, push, deploy and verify. |

No indexed listings fall below the table cutoff; all 5 appear above.

## Why This Matters for Hermes Agents

Astrale is a full application platform with its own graph, identity model and Cloudflare-backed Services, and the CLI surface is large enough that an agent needs a map rather than a man page. The astrale-cli skill encodes which command fits which need plus the decisions and pitfalls the built-in help does not state, which is exactly the layer a Hermes agent is missing when it shells out to a CLI it has never used.

The two heavy skills split cleanly: astrale-domain owns the Domain lifecycle (Schema, Policies, Workflow runtime, deployment), while astrale-services owns infrastructure on the Admin instance. An agent building a Domain should load astrale-domain and pull only the references the phase needs, instead of the whole suite.

astrale-quickstart is the entry point the start prompt names, but its near-zero install count is a signal to verify it against the current release before relying on it. Because the installer embeds skills per release, a Hermes agent should run `astrale skills status` before trusting that a skill exists locally.

## Usage

| You say | What happens |
|---|---|
| "Set up a new Astrale app" | Loads astrale-quickstart and walks through machine setup, instance selection, repo clone and the build loop. |
| "Create a Domain with a scheduled job" | Loads astrale-domain and follows the phased workflow for Schema, Policies and Workflow runtime. |
| "Which CLI command do I use for this?" | Loads astrale-cli and maps the need to the right command plus its pitfalls. |
| "Deploy a Worker to the Admin instance" | Loads astrale-services and scaffolds, deploys and promotes a Service. |
| "Redesign this Domain View" | Loads astrale-frontend-design and works on layout, React components and interaction polish. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/astrale-os/cli/main/skills/astrale-cli/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/astrale-os/cli/main/skills/astrale-domain/SKILL.md | head -8
```

After installing, run `astrale skills status` to confirm the skills are present, and read a SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| astrale-cli | Pass | Pass | Fail |
| astrale-domain | Pass | Pass | Fail |
| astrale-services | Pass | Pass | Fail |
| astrale-frontend-design | Pass | Pass | Pass |
| astrale-quickstart | Fail | Pass | Fail |

The sample covers all 5 indexed listings, with 10 Pass, 0 Warn and 5 Fail across the three scanners. Four listings fail Snyk (astrale-cli, astrale-domain, astrale-services, astrale-quickstart), and astrale-quickstart also fails Gen Agent Trust Hub; astrale-frontend-design is clean. Re-check the Snyk findings before relying on the bundled dependencies.

## Limitations

- Snapshot data, verified 2026-12-28: 12,341 combined installs across 5 indexed listings; 0 GitHub stars; Apache-2.0; last pushed 2026-12-28. Counts drift over time.
- astrale-cli and astrale-domain carry almost all installs; astrale-services, astrale-frontend-design and astrale-quickstart are far smaller.
- The standalone executable is the only supported distribution; the npm package is deprecated.
- The installer embeds skills per release, so a locally stale copy may lag the skills.sh listing.

## Related

- [Halo CLI - Halo CMS Terminal Skills Setup](/hermes/skills/catalog/halo-dev-cli-setup)
- [Coralogix cx CLI - Observability Agent Skills Setup](/hermes/skills/catalog/coralogix-cx-cli-setup)
- [Temps Skills - Self-Hosted Platform Suite Setup](/hermes/skills/catalog/gotempsh-temps-setup)
- [Coolify Manager - Self-Hosted Deploy Troubleshooting Setup](/hermes/skills/catalog/ajmcclary-coolify-manager-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the standalone executable once and let `astrale skills configure` handle the skills; do not mix the deprecated npm package with it.
- Load astrale-domain for Domain work and pull only the references the phase needs, instead of the whole suite.
- Run `astrale skills status` after any `astrale update` to confirm the embedded skills match the release.
- Keep `ASTRALE_CHANNEL` on `latest` unless you are testing; beta releases move independently.
- Use `astrale issue` to file reports; the reference it returns tracks triage status.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
