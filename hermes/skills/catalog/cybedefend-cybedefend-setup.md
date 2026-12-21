---
title: "CybeDefend - Agentic ASPM Security Audit Setup"
description: "cybedefend/cybedefend: 0.4K combined installs across 2 listings; agentic ASPM with a one-command security audit."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cybedefend-cybedefend-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "application security", "aspm", "sast", "vulnerability scanning"]
---

# CybeDefend - Setup Guide

**Source:** [cybedefend/cybedefend](https://www.skills.sh/cybedefend/cybedefend) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 591 stars, AGPL-3.0 license, `main` branch, last pushed 2026-12-18, two skills at `skills/cybedefend/SKILL.md` and `skills/cybedefend-setup/SKILL.md` within a large self-hosted platform (5,006 files).
**Category:** Application security (ASPM)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 0 Warn, 2 Fail.

CybeDefend is a self-hosted, agentic application security posture management platform positioned as the open source Snyk alternative. One command in your coding agent runs a full security audit: open source scanners find known patterns, an AI scanner (your own coding agent) reviews every entry point for flaws static scanners cannot see, and every finding is judged against the code and proven with an exploit written as a test.

The suite ships two skills. `cybedefend` runs the audit of the repository you are in and answers SHIP or NOT YET with what blocks and the fix for each. `cybedefend-setup` installs and configures the self-hosted Community Edition on a server, behind HTTPS, or with scans on a Kubernetes cluster. Behind both sits a full platform: a team dashboard, YAML policies, an MCP server with 21 tools, and integrations for GitHub, GitLab, Jira, Linear, Slack and CI.

## Installation

```bash
npx skills add CybeDefend/cybedefend -g
```

Then open your coding agent in the repository to audit and type:

```text
/cybedefend
```

That is the whole install: no token to copy, no file to edit, no server to start. Alternatively install it as a plugin from the agent's own plugin manager (`/plugin marketplace add CybeDefend/cybedefend` then `/plugin install cybedefend@cybedefend`). It works with Claude Code, Codex, Cursor and any agent that reads skills, and needs Docker with Compose 2.24.4 or later, about 4 GB of memory, git and Node.js.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cybedefend | 198 | Full security audit of the current repository in one command, before each deploy. |
| cybedefend-setup | 178 | Install and configure a self-hosted Community Edition with Docker Compose, HTTPS or Kubernetes scans. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

This turns the agent itself into the scanner. The first run sets everything up without asking: it starts the dashboard on the first open port from 8080, creates an admin and a personal access token, creates the project and a default policy, and connects the MCP server. Later runs review what the branch changed and the entry points that reach it.

The method is what distinguishes it from a static linter: the AI scanner maps every entry point, writes the guarantees of the code as plain sentences, and only promotes a lead to a finding when a test in your own suite fails for the reason it claims. Everything else lands on the dashboard as a note that cannot block.

For a builder, the practical payoff is a verdict plus proof. The report counts entry points reviewed, findings kept and findings set aside, and each blocking finding carries its exploit test and its fix, so a fix can be verified rather than trusted.

## Usage

| You say | What happens |
|---|---|
| "/cybedefend" | Runs the full audit and answers SHIP or NOT YET with what blocks. |
| "/cybedefend deep" | Runs a heavier audit for a release, with a verdict on every function. |
| "/cybedefend fix" | Fixes what blocks, each fix proven by a test. |
| "/cybedefend scan" | Runs the scanners and the verdict; `--quick` runs the core scanners. |
| "/cybedefend-setup" | Installs the instance with you on a server or Kubernetes cluster. |
| "/cybedefend import results.sarif" | Sends another tool's SARIF file to your dashboard. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/CybeDefend/cybedefend/main/skills/cybedefend/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/CybeDefend/cybedefend/main/skills/cybedefend-setup/SKILL.md | head -12
```

After installing, run `/cybedefend` in a repository; the first run reports the steps it takes (scanners, AI scanner, triage, dashboard, report).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cybedefend | Pass | Pass | Fail |
| cybedefend-setup | Pass | Pass | Fail |

The sample covers 2 of 2 indexed listings. Both carry a Fail on Snyk and a Pass on the other two scanners. The skills orchestrate Docker containers and download scanner images on first run, so review the scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 376 combined installs across 2 indexed listings; 591 GitHub stars; AGPL-3.0 license; last pushed 2026-12-18. Counts drift over time.
- The platform is AGPL-3.0 with a network clause: if you modify it and let users interact with it over a network, you must offer them your modified source.
- The first run downloads scanner images (about 6 GB) and may take a few minutes; building from source when images cannot be pulled takes 15 to 30 minutes.
- Both skills carry a Snyk Fail; review the security pages on skills.sh before production use.
- The audit changes no application code and sends no request to a deployed system, but it does run code from the repository's own test suite to prove findings.

## Related

- [OpenMotion - Open-Source Motion Graphics Studio Setup](/hermes/skills/catalog/nexu-io-openmotion-setup)
- [Open Computer Use - Codex Alternative Setup Guide](/hermes/skills/catalog/ifuryst-open-computer-use-setup)
- [nao Skills - Agentic BI Context Setup](/hermes/skills/catalog/nao-setup)
- [Notion CLI - Full Notion API from the Terminal Setup](/hermes/skills/catalog/4ier-notion-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/cybedefend` before each deploy; later runs only review what the branch changed.
- Read the default policy first: critical and high findings block, as does any secret in the code, while medium findings warn.
- Keep the master key (`secret-key`) backed up and never change it; it encrypts integration credentials and secret findings.
- Use `/cybedefend live` to replay proven flaws with throwaway data rather than trusting the report alone.
- Import other scanners' SARIF with `/cybedefend import <file>` to keep your existing tools in one dashboard.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
