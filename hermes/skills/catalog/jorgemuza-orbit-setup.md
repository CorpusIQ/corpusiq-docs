---
title: "Orbit CLI - Dev Lifecycle Service Skills Setup"
description: "jorgemuza/orbit: 0.9K combined installs across 13 listings; a unified CLI and skills for Jira, GitHub, GitLab and other dev lifecycle services."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jorgemuza-orbit-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "cli", "jira", "devops", "attestation"]
---

# Orbit CLI - Setup Guide

**Source:** [jorgemuza/orbit](https://www.skills.sh/jorgemuza/orbit) via skills.sh - 0.9K combined installs across 13 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-11-24, one skill per folder (`skills/<name>/SKILL.md` with references), 45 files.
**Category:** Dev lifecycle service CLI (Jira, Confluence, GitHub, GitLab, Bitbucket, GoCD, Azure DevOps, Forgejo) plus build attestation and token tracking.
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 15 Pass, 8 Warn, 16 Fail.

orbit is a unified CLI for managing connections to development lifecycle services: Jira, Confluence, GitLab, GitHub, Forgejo and Gitea, Bitbucket, GoCD and Azure DevOps, plus build-provenance attestation via Sigstore and AI token tracking (tkm). Each service ships as an indexed skill under `skills/<name>/SKILL.md`, and the CLI adds profiles, secrets resolution and a shared retry layer.

The repository carries no LICENSE file, and every sampled skill except format-docs carries at least one Fail or Warn from the skills.sh scanners. Install counts are modest and flat: jira (143), gitlab (136) and confluence (109) lead, with forgejo (1) at the tail.

## Installation

Install the CLI via Homebrew, the install script, or Scoop:

```bash
brew install jorgemuza/tap/orbit
curl -sSfL https://raw.githubusercontent.com/jorgemuza/orbit/main/install.sh | sh
scoop bucket add jorgemuza https://github.com/jorgemuza/scoop-bucket && scoop install orbit
```

Install individual skills with the Claude Code skills CLI: `npx @anthropic-ai/claude-code-skills --skills jira,confluence,github,forgejo,gitlab,bitbucket,gocd,format-docs --from github:jorgemuza/orbit`. The GitHub README carries no `npx skills add` line; `npx skills add jorgemuza/orbit` is the skills.sh listing command. There is also a Claude Code plugin: `/plugin install jorgemuza/orbit`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jira | 143 | Create, list, view, edit and transition Jira issues, manage sprints and epics, dashboards, filters and custom fields, with wiki-markup descriptions. |
| gitlab | 136 | Manage GitLab projects, merge requests, pipelines, jobs, branches, tags, issues and variables. |
| confluence | 109 | Create, update and view Confluence pages, publish markdown directories, check hierarchy and control page width. |
| format-docs | 84 | Prepare and restructure markdown for Confluence publishing. |
| draxarp | 79 | Manage Draxarp Intelligence projects, tasks, specs, docs, memories, sprints and knowledge graph via the orbit CLI. |
| github | 71 | Create and manage GitHub repositories, pull requests, issues, releases, branches, secrets and workflow runs. |
| bitbucket | 69 | Manage Bitbucket projects, repos, PRs, branches, tags, reviewer conditions and approvals. |
| tkm | 62 | Track AI token consumption, costs and usage trends by model and session. |
| gocd | 47 | Manage GoCD pipelines, agents, environments, config repos, users, plugins and server configuration. |
| attestation | 45 | Verify, download and inspect build provenance attestations (Sigstore bundles and SLSA provenance). |
| qmetry | 25 | Manage QMetry test cases, test cycles and test executions. |
| azure-devops | 10 | Manage Azure DevOps projects, work items and saved queries via WIQL. |
| forgejo | 1 | Manage Forgejo and Gitea repositories, PRs, issues, Actions runs and releases. |

No indexed listings fall below the table cutoff; all 13 appear above.

## Why This Matters for Hermes Agents

A Hermes agent that works across a mixed toolchain - Jira for tickets, GitHub and GitLab for code, Confluence for docs - normally juggles a different CLI and auth per service. orbit collapses that into one command with profiles, so a single profile switch moves the agent between projects without re-authenticating every tool.

The skills are the map for the CLI: each one documents its service's flags, workflows and gotchas (Jira's wiki markup, Forgejo's run-number vs API-id mismatch) that a bare man page leaves out. The attestation skill adds a capability most agents lack: verifying a binary's Sigstore or SLSA provenance before trusting it.

The security posture is the reason to be careful: ten of thirteen skills fail Gen Agent Trust Hub and there is no LICENSE file, so a Hermes agent should treat this as community code and review each skill before wiring it to production credentials.

## Usage

| You say | What happens |
|---|---|
| "Create a Jira ticket" | Loads jira and runs orbit jira issue create with the right project and type. |
| "Publish my docs to Confluence" | Loads confluence and publishes the markdown directory with a dry-run first. |
| "Check if my binary is legit" | Loads attestation and verifies the Sigstore bundle or SLSA provenance. |
| "Why did CI fail?" | Loads forgejo or github and inspects the failed workflow run log. |
| "What am I spending on AI?" | Loads tkm and reports token usage and cost per model. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jorgemuza/orbit/main/skills/jira/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jorgemuza/orbit/main/skills/attestation/SKILL.md | head -8
```

After installing, run `orbit version` to confirm the CLI, and `orbit service ping` to test a configured connection.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jira | Fail | Pass | Fail |
| gitlab | Fail | Warn | Fail |
| confluence | Fail | Pass | Warn |
| format-docs | Pass | Pass | Pass |
| draxarp | Pass | Warn | Pass |
| github | Pass | Pass | Fail |
| bitbucket | Fail | Pass | Warn |
| tkm | Fail | Pass | Warn |
| gocd | Fail | Pass | Fail |
| attestation | Fail | Pass | Fail |
| qmetry | Fail | Warn | Pass |
| azure-devops | Fail | Warn | Fail |
| forgejo | Fail | Pass | Warn |

The sample covers all 13 indexed listings, with 15 Pass, 8 Warn and 16 Fail across the three scanners. Ten of the 13 skills fail Gen Agent Trust Hub, and six of those also fail Snyk; format-docs is the only clean skill. The repository ships no LICENSE file, so review the source before production use.

## Limitations

- Snapshot data, verified 2026-12-28: 881 combined installs across 13 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-11-24. Counts drift over time.
- The repository has no LICENSE file, so reuse and redistribution terms are unspecified.
- Ten of the 13 skills fail Gen Agent Trust Hub; treat the CLI and skills as community code pending your own review.
- Install counts are modest and flat, with forgejo at 1 and most skills under 150 installs.
- Secrets are resolved at runtime via 1Password or Infisical references; the 1Password CLI must be installed and authenticated.

## Related

- [Atlassian aCLI Skill - Jira and Confluence Setup](/hermes/skills/catalog/peetzweg-acli-skill-setup)
- [Lufox Jira Skills - Issue, Worklog and Sprint CLI Setup](/hermes/skills/catalog/lufox-digital-jira-skill-setup)
- [Atlassian MCP Server - Official Remote MCP Setup](/hermes/skills/catalog/atlassian-atlassian-mcp-server-setup)
- [FuDesign2008 Open Skills - Jira, Git and Workflow Setup](/hermes/skills/catalog/fudesign-open-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Store secrets as 1Password or Infisical references instead of plain text in the profile config.
- Run `orbit service ping` after adding a service to catch bad credentials before a batch of commands.
- Use `--output json` for scripts and agents; the table output is for humans.
- Pre-resolve secrets with `orbit auth` before a long run to avoid repeated biometric prompts.
- Verify releases with cosign or `gh attestation verify` before trusting a downloaded binary.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
