---
title: "Cloudflare Skill - Cloudflare Platform Reference Setup"
description: "dmmulroy/cloudflare-skill: 0.4K combined installs across 1 listing; a Cloudflare platform reference for Workers, storage, AI and networking."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dmmulroy-cloudflare-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "cloudflare", "workers", "infrastructure"]
---

# Cloudflare Skill - Setup Guide

**Source:** [dmmulroy/cloudflare-skill](https://www.skills.sh/dmmulroy/cloudflare-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 726 stars, MIT license, `main` branch, last pushed 2026-01-29, one skill at `skills/cloudflare/SKILL.md` with a `references/` tree of per-product docs plus a `/cloudflare` slash command (319 files).
**Category:** Cloud platform / Cloudflare development reference
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Cloudflare Skill is a single comprehensive skill that packages the Cloudflare platform reference docs for AI and LLM consumption. It covers Workers, Pages, storage (KV, D1, R2), AI (Workers AI, Vectorize, Agents SDK), networking (Tunnel, Spectrum), security (WAF, DDoS), and infrastructure-as-code (Terraform, Pulumi), plus 40+ other products.

Each product directory under references/ ships the same five files: a README with an overview and when-to-use guidance, api.md, configuration.md, patterns.md, and gotchas.md. The main SKILL.md holds decision trees for running code, storage, AI and ML, networking, security, media, and infrastructure-as-code. It was built for OpenCode but is a plain SKILL.md that any agent can load.

## Installation

```bash
curl -fsSL https://raw.githubusercontent.com/dmmulroy/cloudflare-skill/main/install.sh | bash
```

For a global install available in all projects, run the same command and pass the `--global` flag to the script. Once installed, the skill appears in OpenCode's available-skills list and loads automatically on Cloudflare tasks; other agents can read the skill folder directly. To update, run the `/cloudflare --update-skill` command in OpenCode.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cloudflare | 413 | Use for any Cloudflare development task: Workers, Pages, storage, AI, networking, security and infrastructure-as-code. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Cloudflare's platform is huge, and its docs are spread across many products. This skill consolidates them into one agent-loadable reference with per-product README, API, configuration, patterns, and gotchas files, so an agent does not have to guess at wrangler.toml shapes or binding syntax. The decision trees in the main SKILL.md are the highest-value part: they route a task (run code, pick storage, add AI, harden security) to the right product before any code is written. For a Hermes agent doing Cloudflare work, the gotchas files are the difference between a correct first try and a long debugging session. The install is a curl-to-bash one-liner, so review it before running.

## Usage

| You say | What happens |
|---|---|
| "Set up a D1 database with migrations" | The skill loads the Cloudflare D1 reference docs and patterns. |
| "Deploy a Worker with a KV store" | The decision tree routes to Workers and KV, with configuration and gotchas. |
| "Add Workers AI to this project" | Loads the Workers AI reference for models and bindings. |
| "Protect this API with WAF rules" | Loads the WAF reference for rules, configuration, and gotchas. |
| "Manage this setup with Terraform" | Loads the Terraform reference for infrastructure-as-code. |
| "Add a Tunnel for local dev" | Loads the Tunnel reference for networking setup. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dmmulroy/cloudflare-skill/main/skills/cloudflare/SKILL.md | head -12
```

The same host also serves the installer used in Installation, so a successful fetch of the SKILL.md confirms the repository path is live.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cloudflare | Pass | Warn | Pass |

The single listing carries a Socket Warn with Pass on the Gen Agent Trust Hub and Snyk. There are no Fails. The installer is a curl-to-bash script, so review install.sh before running it.

## Limitations

- Snapshot data, verified 2026-12-18: 413 combined installs across 1 indexed listing; 726 GitHub stars; MIT license; last pushed 2026-01-29. Counts drift over time.
- It is a single reference skill, not a toolkit; there are no bundled runtime scripts beyond the installer and the docs.
- The README is OpenCode-centric (the skill appears in OpenCode's available-skills list and uses the /cloudflare command), but the SKILL.md is plain and readable by other agents.
- The install is a curl-to-bash command; the pipeline executes a remote script with your shell, so review the script first.
- The references tree covers 40+ products, which can make the skill large to load in full.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the product gotchas.md before trusting a configuration suggestion.
- Use the decision trees in SKILL.md to route the task before writing code.
- Skim SKILL.md with `head` first to read the decision trees without loading the whole reference tree.
- Prefer the per-product references over the agent's memory of Cloudflare APIs.
- Review install.sh before piping it to bash.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
