---
title: "Embarko Deploy Skill - Deploy to Embarko Setup"
description: "embarko-ai/skill: 0.2K combined installs across 3 listings; a deploy skill that packages and ships an app to Embarko with a live URL."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/embarko-ai-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "deployment", "hosting", "embarko"]
---

# Embarko Deploy Skill - Setup Guide

**Source:** [embarko-ai/skill](https://www.skills.sh/embarko-ai/skill) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 3 stars, no LICENSE file, `main` branch, last pushed 2026-12-23, a single root SKILL.md with a scripts/ folder, 5 files.
**Category:** Deployment and hosting (deploy to Embarko, managed hosting)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 5 Pass, 3 Warn, 1 Fail.

Embarko is a managed hosting environment that builds an app automatically from source (no Dockerfile) and serves it at a generated URL. The skill adds one thing: `scripts/deploy.sh`, which packages the app, uploads it, waits for the build and prints the live URL. Everything else (timers, crash alerts, file storage, showcase pages) lives in the Embarko agent guide, which is the single source of truth for those features.

skills.sh indexes three listings (embarko-deploy, deploy and hostnsoft-deploy); the repository ships a single embarko-deploy skill, so the other two are index aliases with no counterpart in the current tree.

## Installation

Install the skill with the skills CLI (drop `-g` for a repo-local install):

```bash
npx skills add embarko-ai/skill --skill embarko-deploy -g
```

Or copy the repository contents into your project, for example `.claude/skills/embarko-deploy/`. Then set your deploy token when you have one:

```bash
export DEPLOY_TOKEN="..."
```

No Embarko key yet? Ask Claude to deploy anyway; it can deploy anonymously as a temporary app, or email you an Embarko key without a dashboard visit.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| embarko-deploy | 196 | Deploys an app to Embarko via scripts/deploy.sh, packaging, uploading and returning a live URL, plus timers, alerts, file storage and showcase. |
| hostnsoft-deploy | 1 | An indexed listing with no counterpart in the current repository tree, which ships a single embarko-deploy skill. |
| deploy | 1 | An indexed listing with no counterpart in the current repository tree, which ships a single embarko-deploy skill. |

No indexed listings fall below the cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Deploying an app is the step where a coding agent's work either becomes real or stays a local experiment. This skill compresses the whole path into one script an agent can run, so "deploy this to Embarko" ends in a live URL rather than a checklist the agent has to reason through.

The design is deliberately small: one deploy script plus a maintained external guide, so the skill stays current without the agent carrying a large knowledge payload. Guardrails protect against the most common failure: Embarko refuses a deploy made from an older version than what is live, so a teammate's changes are never taken off the live app by accident.

For Hermes agents, the value is a reliable, reviewable deploy step with real side effects scoped to one command, plus follow-on capabilities (timers, alerts, file storage, showcase) reachable through the same skill.

## Usage

| You say | What happens |
|---|---|
| "Deploy this app to Embarko" | embarko-deploy packages the app, uploads it and returns a live URL. |
| "Set up a daily report timer" | the skill configures a scheduled task on the deployed app. |
| "Let users upload photos" | the skill wires app file storage and returns a public link. |
| "Showcase this app" | the skill lists it on a public or event showcase page. |
| "Pull the code that is live now" | the skill downloads the live version into the working directory. |

## Verification

Confirm the skill and its deploy script exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/embarko-ai/skill/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/embarko-ai/skill/main/scripts/deploy.sh | head -8
```

After installing, confirm embarko-deploy appears in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| embarko-deploy | Pass | Pass | Fail |
| hostnsoft-deploy | Pass | Warn | Pass |
| deploy | Warn | Warn | Pass |

All three listings were sampled: 5 Pass, 3 Warn and 1 Fail. The single Fail sits in the Snyk column for embarko-deploy; hostnsoft-deploy carries a Socket Warn, and deploy carries Warns in the Gen Agent Trust Hub and Socket columns. The skill calls an external API and runs a deploy script, so review both before use.

## Limitations

- Snapshot data, verified 2026-12-24: 198 combined installs across 3 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-12-23. Counts drift over time.
- The deploy and hostnsoft-deploy listings have no counterpart in the current repository tree, which ships a single embarko-deploy skill.
- The skill calls an external API, so the agent needs outbound network access; sandboxed browser tools may need embarko.ai and related domains allowlisted.
- Deploys from an older version than what is live are refused, so pull the live code before editing an app someone else deployed.

## Related

- [Vinext - Next.js on Vite Migration Skill Setup](/hermes/skills/catalog/cloudflare-vinext-setup)
- [Surreal Skills - SurrealDB 3 Agent Skill Setup](/hermes/skills/catalog/24601-surreal-skills-setup)
- [ara.so OpenClaw Config - Agent Operations Setup](/hermes/skills/catalog/adisinghstudent-ara-so-setup)
- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the result ("deploy this to Embarko"), not the skill name; the agent loads the skill from its description.
- Pull before you edit an app another session deployed, so a teammate's changes are not overwritten.
- Read the Embarko agent guide at embarko.ai/docs for errors, secrets, domains and rollback.
- Deploy anonymously first to try it, then claim the app with an Embarko key.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
