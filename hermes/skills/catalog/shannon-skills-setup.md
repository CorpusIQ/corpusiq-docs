---
title: "Shannon Skill - Autonomous AI Pentesting Setup"
description: "unicodeveloper/shannon: 3.0K combined installs. An autonomous AI pentesting skill that analyzes source and proves vulnerabilities with real exploits."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shannon-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "pentesting", "security", "offensive security"]
---

# Shannon Skill - Setup Guide

**Source:** [unicodeveloper/shannon](https://www.skills.sh/unicodeveloper/shannon) via skills.sh - 3.0K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [unicodeveloper/shannon](https://github.com/unicodeveloper/shannon) - 59 stars, no LICENSE file, branch main, last pushed 2026-03-09; a flat five-file repo with SKILL.md, CLAUDE.md and README.md at the root plus scripts/setup-shannon.sh and scripts/sync.sh under scripts/.

**Category:** Security - an autonomous AI pentesting skill wrapping Keygraph Shannon

**Quality Tier:** 🟡 Yellow - Gen Agent Trust Hub and Snyk warn on the one sampled listing while Socket passes.

The repo ships a single skill, shannon, that turns the KeygraphHQ Shannon white-box security framework into a Claude Code slash command. It analyzes source code, maps attack vectors, and runs real exploits, so it only reports vulnerabilities it can prove. The skills.sh index lists one listing at 3,041 installs. The README states the wrapper is AGPL-3.0, but the repo reports no license and no LICENSE file appears in the five-file tree.

## Installation

```bash
npx skills add unicodeveloper/shannon
```

For a global install:

```bash
npx skills add unicodeveloper/shannon -g -y
```

Shannon runs entirely in containers, so Docker or Podman plus Git and Anthropic credentials (API key, OAuth, Bedrock, or Vertex) are required before the first run.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shannon | 3,041 | Run autonomous white-box pentests that analyze source code, identify attack vectors, and execute real exploits to prove vulnerabilities before they reach production. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Shannon is a worked example of a security loop that lives inside one skill: pre-recon with static analysis and external scans, live attack-surface mapping, five parallel vulnerability agents (injection, XSS, SSRF, authentication, authorization), then parallel exploitation and a report with a reproducible proof of concept for every finding. Its "no exploit, no report" rule is the interesting discipline: it suppresses false positives by only surfacing findings backed by a working exploit, a standard worth copying into any Hermes agent that emits security claims. The authorization gate and production-target warning are directly reusable as a safety pattern for any agent that takes destructive actions, and the scope controls show how to let an operator bound what an autonomous agent is allowed to test.

## Usage

| You say | What happens |
|---|---|
| "/shannon http://localhost:3000 myapp" | Confirms authorization, then runs a full autonomous pentest across five OWASP categories. |
| "/shannon --workspace=audit-q1 http://staging.example.com backend-api" | Runs the pentest under a named workspace against a staging target. |
| "/shannon --scope=xss,injection http://localhost:8080 frontend" | Limits the run to specific vulnerability categories. |
| "/shannon status" | Checks on running pentests. |
| "/shannon results" | Prints the latest report. |

## Verification

Fetch the skill definition before installing to review the frontmatter and instructions:

```bash
curl -sL https://raw.githubusercontent.com/unicodeveloper/shannon/main/SKILL.md
```

Read the README for prerequisites, configuration and usage:

```bash
curl -sL https://raw.githubusercontent.com/unicodeveloper/shannon/main/README.md
```

The tree holds five files: SKILL.md, CLAUDE.md, README.md, scripts/setup-shannon.sh and scripts/sync.sh.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shannon | Warn | Pass | Warn |

Two of three auditors warn on the one sampled listing: Gen Agent Trust Hub flags it and Snyk flags it, while Socket passes, which is why the tier above is Yellow. The verdicts do not cover the repo's other material facts. The README claims AGPL-3.0 for the wrapper, but the repo reports no license and no LICENSE file is present in the tree, so reuse terms are undefined. The skill runs real attacks against a target and asks for authorization confirmation before each run; never point it at a system you do not own or lack written authorization to test.

## Limitations

- Snapshot data, verified 2026-11-29: 3,041 combined installs across 1 indexed listing; 59 GitHub stars; no LICENSE file; last pushed 2026-03-09. Counts drift over time.
- The repo reports no license while the README states the wrapper is AGPL-3.0; no LICENSE file sits in the five-file tree, so reuse terms are not settled.
- A full pentest runs roughly one to one and a half hours and costs about $50 in Claude Sonnet tokens, so it is not a quick check.
- The skill requires Docker or Podman and AI provider credentials before it can run, and it executes genuine exploits against a live target.
- The last push was March 2026; treat it as a maintained but quiet single-wrapper repo at 59 stars.

## Related

- [CTF Security Skills - Offensive Security Suite Setup](/hermes/skills/catalog/ctf-security-skills-setup)
- [SecSkills - Offensive and Defensive Security Skills](/hermes/skills/catalog/secskills-setup)
- [Security Skills - Pentest and Compliance Suite](/hermes/skills/catalog/securityskills-setup)
- [Ghost Security Skills - AppSec Agent Plugin Setup](/hermes/skills/catalog/ghostsecurity-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read SKILL.md before installing; the curl path above returns the whole skill.
- Keep early runs scoped with --scope until you trust the target and the output volume.
- Run inside the Docker sandbox the skill sets up, never against production targets without written sign-off.
- Confirm authorization at the first prompt; the skill gates every pentest on it.
- Prefer npx skills add unicodeveloper/shannon for reproducibility.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
