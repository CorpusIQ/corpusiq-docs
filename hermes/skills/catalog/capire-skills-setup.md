---
title: "CAP Skills - SAP Cloud Application Programming Setup"
description: "capire/skills: 1.4K combined installs across 10 listings; SAP CAP skills for development, upgrades, CDS review and multitenancy."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/capire-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "sap", "cap", "cds"]
---

# CAP Skills - Setup Guide

**Source:** [capire/skills](https://www.skills.sh/capire/skills) via skills.sh - 1.4K combined installs across 10 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 23 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-09, a `skills/` directory plus `agents/` templates and a `.claude-plugin/` marketplace
**Category:** SAP Cloud Application Programming Model skills / enterprise development
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 21 Pass, 3 Warn, 6 Fail.

`capire/skills` is SAP's curated set of skills for building and maintaining CAP (Cloud Application Programming Model) applications. The suite covers the full lifecycle: guided co-development, CDS data-model review, remote-service integration, multitenancy, event-driven messaging, environment checks, troubleshooting, and version upgrades.

The top indexed skill, cap-developer, carries 453 installs and is the general-purpose CAP build reference for both Node.js and Java. cap-upgrade (288) and cap-add-remote-service (271) follow. Three more skills (cap-inner-loop, cap-cql, cap-hcql) are prepared on the `2bmain` branch for CAP 10.3 and are not part of the default install yet.

## Installation

The README documents the skills CLI as the primary install, plus a Claude Code plugin and a VS Code Copilot plugin path:

```bash
npx skills add https://github.com/capire/skills.git
```

Claude Code plugin:

```text
/plugin marketplace add capire/skills
/plugin install cap-developer@cap
```

The README also documents symlink and copy installs for manual setups. Skills land at `skills/<name>/SKILL.md`, and two optional OpenCode agent templates (CAPNodeDeveloper, CAPJavaDeveloper) ship under `agents/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cap-developer | 453 | Build and extend CAP apps in Node.js or Java: CDS modeling, annotations, and custom handlers. |
| cap-upgrade | 288 | Upgrade a CAP project to the latest CDS version via `cds upgrade`, plus manual major jumps. |
| cap-add-remote-service | 271 | Integrate CAP packages or OData APIs into a CAP Node.js app, verified across HTTP with Calesi. |
| cap-trivia | 194 | Run an interactive CAP trivia quiz that searches CAP docs via MCP and asks multiple-choice questions. |
| cap-guided-dev | 48 | Guided, staged co-development of a whole CAP app, one step at a time, delegating to specialist skills. |
| cap-check-setup | 24 | Check a CAP dev environment (Node, npm, @sap/cds-dk, Java, Maven, CF CLI, kubectl) and report gaps. |
| cap-troubleshooting | 23 | Diagnose a CAP Node.js app that is not working: collect diagnostics, check common issues, suggest fixes. |
| cap-cds-review | 23 | Review CDS data models for correctness and best practices, producing a severity-rated report. |
| cap-mtx | 20 | Develop and deploy multitenant CAP Node.js SaaS apps with @sap/cds-mtxs. |
| cap-messaging | 19 | Add event-driven pub-sub messaging to a CAP Node.js app, from local to SAP Event Mesh. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

SAP CAP is a large, fast-moving framework, and getting its idioms right matters for enterprise work. These skills encode the official SAP guidance for CDS modeling, handlers, upgrades, and multitenancy, so a Hermes agent can produce convention-correct CAP code instead of improvising.

The upgrade skill is the standout: CAP versions move frequently, and `cds upgrade` plus the manual major-jump workflow means an agent can take a legacy project forward without hand-waving. The cds-review skill adds a quality gate for data models, which is the kind of structured, severity-rated feedback that agents otherwise tend to skip.

For builders, the notable pattern is the split between cap-developer (reference material for self-contained tasks) and cap-guided-dev (an eleven-stage co-development flow). That separation shows how to design a skill suite that serves both one-shot and collaborative workflows.

## Usage

| You say | What happens |
|---|---|
| "Add a service to my CAP project" | cap-developer guides the entity, service, and handler work with Node.js or Java idioms. |
| "Review my CDS model" | cap-cds-review produces a structured report with severity-rated findings. |
| "Upgrade this project to the latest CDS" | cap-upgrade drives `cds upgrade` and handles manual version jumps. |
| "Check my dev environment" | cap-check-setup inspects Node, npm, Java, Maven and reports what is missing. |
| "Add event-driven messaging" | cap-messaging wires pub-sub via srv.emit/srv.on and the transactional outbox. |
| "Walk me through building a CAP app step by step" | cap-guided-dev runs the eleven-stage collaborative flow. |

## Verification

Probe the skills before installing. The cap-developer skill and the README both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/capire/skills/main/skills/cap-developer/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/capire/skills/main/README.md | head -20
```

Skills live under `skills/<name>/SKILL.md`. The three CAP 10.3 skills (cap-inner-loop, cap-cql, cap-hcql) live on the `2bmain` branch only, so confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cap-developer | Pass | Pass | Fail |
| cap-upgrade | Pass | Pass | Fail |
| cap-add-remote-service | Pass | Pass | Fail |
| cap-trivia | Pass | Pass | Warn |
| cap-guided-dev | Pass | Pass | Warn |
| cap-check-setup | Pass | Pass | Fail |
| cap-troubleshooting | Pass | Pass | Fail |
| cap-cds-review | Pass | Pass | Pass |
| cap-mtx | Pass | Pass | Warn |
| cap-messaging | Pass | Pass | Fail |

The sample covers 10 of 10 indexed listings. Six skills carry a Snyk Fail and three a Snyk Warn, so review the security pages before wiring this suite into production.

## Limitations

- Snapshot data, verified 2026-12-15: 1,363 combined installs across 10 indexed listings; 23 GitHub stars; Apache-2.0; last pushed 2026-12-09. Counts drift over time.
- Three CAP 10.3 skills (cap-inner-loop, cap-cql, cap-hcql) are prepared on the `2bmain` branch and are not part of the default install yet.
- Six of the ten sampled skills carry a Snyk Fail, so the suite is not a clean pass across all scanners.
- Some current skills refer to cap-inner-loop for optional lifecycle guidance even though it is not on `main` yet.
- The two OpenCode agent templates (CAPNodeDeveloper, CAPJavaDeveloper) install separately from the skills and are not pulled in by the skills CLI.

## Related

- [SAP Skills - BTP, CAP and ABAP Agent Suite](/hermes/skills/catalog/sap-skills-setup)
- [SAP AI Skills Library - Enterprise Agent Skills Setup](/hermes/skills/catalog/sap-ai-skills-library-setup)
- [Open UX Tools - SAP Fiori Agent Skills Setup](/hermes/skills/catalog/sap-open-ux-tools-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole suite via `npx skills add https://github.com/capire/skills.git` and pull only the skills you need for a given task.
- Use cap-guided-dev for greenfield projects and cap-developer for self-contained edits, matching the README's own split.
- Treat cap-cds-review as a pre-merge gate for CDS changes, since it returns severity-rated findings.
- Watch the `2bmain` branch if you need cap-inner-loop, cap-cql, or cap-hcql ahead of CAP 10.3.
- For the full plugin experience with auto-updates, prefer the Claude Code plugin over a manual copy.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
