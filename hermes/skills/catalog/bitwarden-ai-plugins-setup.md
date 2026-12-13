---
title: "Bitwarden AI Plugins - Security Review Suite Setup"
description: "Setup guide for bitwarden/ai-plugins: 4.2K combined installs across 96 indexed listings; Bitwarden's curated Claude Code plugin marketplace."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bitwarden-ai-plugins/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "security", "code review"]
---

# Bitwarden AI Plugins - Setup Guide

**Source:** [bitwarden/ai-plugins](https://www.skills.sh/bitwarden/ai-plugins) via skills.sh - 4.2K combined installs across 96 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 167 stars, NOASSERTION license, `main` branch, last pushed 2026-12-11. Skills live under `plugins/<plugin>/skills/<name>/SKILL.md` across the README's 25-plugin table, with `.claude-plugin/marketplace.json` at the repo root.

**Category:** Claude Code plugin marketplace (security review, code review, delivery, design, testing)

**Quality Tier:** 🟡 Yellow. 20 of 96 sampled skills, 3 scanners each: 50 Pass, 10 Warn, 0 Fail.

bitwarden/ai-plugins is Bitwarden's curated marketplace of plugins for AI-assisted development at Bitwarden, distributed for use with Claude Code. The README lists 25 plugins spanning security review, code review, delivery lifecycle, design, testing, Atlassian access and Claude config validation. Add the marketplace once, then install individual plugins through Claude Code's `/plugin` command.

The skills.sh index lists 96 skills from this repo, dominated by the security and code review workstreams. The three most-installed skills are reviewing-security-architecture (147), threat-modeling (132) and retrospecting (123); the long tail reaches down to a handful of 2-install listings such as standard-review and searching-bitwarden-repos.

## Installation

Add the marketplace to Claude Code:

```bash
# Short form (GitHub owner/repo)
/plugin marketplace add bitwarden/ai-plugins

# Full GitHub URL
/plugin marketplace add https://github.com/bitwarden/ai-plugins
```

Restart Claude Code for the change to take effect, then install a plugin:

```bash
/plugin install plugin-name@bitwarden-marketplace
```

Plugins install to `~/.claude/plugins/` by default; restart Claude Code again after installing. You can also run `/plugin` interactively to manage marketplaces and plugins through a guided interface.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| reviewing-security-architecture | 147 | Review security architecture: authentication patterns, trust boundaries, encryption, authorization and cryptographic correctness. |
| threat-modeling | 132 | Create threat models: security goals, data flow diagrams, security definitions and STRIDE for new features. |
| retrospecting | 123 | Analyze Claude Code sessions (git history, conversation logs, code changes) into actionable retrospective reports. |
| reviewing-claude-config | 114 | Review CLAUDE.md, agents, prompts, commands, hooks and settings for security, structure and prompt quality. |
| avoiding-false-positives | 112 | Validate code review findings against rejection criteria and verification checks, dropping false positives. |
| analyzing-code-security | 112 | Manual security analysis against OWASP Top 10, API and Mobile Top 10, and CWE/SANS frameworks. |
| detecting-secrets | 111 | Detect hardcoded secrets, credential leaks and API keys; review secret handling and remediate exposure. |
| posting-review-summary | 108 | Post the final code review summary comment, including the No Verdict form, routed by output context. |
| classifying-review-findings | 105 | Classify review findings into CRITICAL, IMPORTANT, DEBT, SUGGESTED or QUESTION severity levels. |
| analyzing-git-sessions | 100 | Summarize git commits and changes in a timeframe for code review, retrospectives and work logs. |
| extracting-session-data | 98 | Locate, list, filter and extract structured data from Claude Code native session logs. |
| posting-bitwarden-review-comments | 96 | Emit inline review comments to a GitHub PR or local file, formatted to Bitwarden engineering standards. |
| reviewing-dependencies | 95 | Review Dependabot alerts, vulnerable dependencies and supply chain risk through Aikido scans. |
| triaging-security-findings | 93 | Triage Aikido, Dependabot and secret scanning findings; dismiss false positives and fix findings. |
| bitwarden-security-context | 92 | Provide foundational Bitwarden security principles (P01-P06), vocabulary and data classification standards. |
| perform-security-review | 83 | Coordinate a multi-agent end-to-end security review across code, dependencies, secrets and configs. |
| researching-jira-issues | 79 | Research and synthesize a Jira issue, its sub-tasks, blockers and linked Confluence documentation. |
| reviewing-dependency-changes | 76 | Review PR changes to dependency manifests and Renovate/Dependabot bot PRs for AppSec compliance. |
| architecting-solutions | 74 | Architect solutions at team level while staying coherent with Bitwarden's holistic architecture. |
| workflow-audit | 73 | Run the Bitwarden workflow linter (bwwl) read-only against repos and report findings. |
| workflow-fix | 71 | Apply fixes for workflow linter findings: mechanical fixes automatically, pause for judgment calls, re-lint and create draft PRs. |
| action-remediate | 71 | Remediate GitHub Actions findings from action-audit by applying the right ref fix and creating draft PRs. |
| action-audit | 70 | Audit GitHub Actions usage across an org read-only, reporting non-compliant action references. |

The remaining 73 indexed listings range from 2 to 69 installs.

## Why This Matters for Hermes Agents

Bitwarden built these plugins for its own engineers, so the skills encode production-hardened workflows rather than generic advice: an autonomous code review agent, a STRIDE threat-modeling practice, and dependency and secret scanning disciplines that map to how a real security team operates. For a Hermes agent working in a repo, they offer a ready-made, opinionated review loop: triage findings, classify severity, emit inline comments, then post the summary, with a separate skill for each stage.

The security depth is the differentiator. detecting-secrets, reviewing-dependencies and triaging-security-findings turn scanner output into decisions, and perform-security-review coordinates multiple specialized agents with a verification agent so a review is comprehensive rather than a single pass. The delivery and design plugins round out the suite with PR conventions, commit hygiene, feature flags, content style and brand application for teams that want their agent to follow the same conventions as their humans.

One caveat: these are Claude Code plugins, not drop-in Hermes skills. A Hermes agent can still read the SKILL.md files as reference material or port the individual workflows, but the install and auto-update machinery is Claude Code specific.

## Usage

| You say | What happens |
|---|---|
| "Review my code for security issues" | analyzing-code-security runs a manual review against OWASP Top 10 and CWE/SANS. |
| "Find hardcoded secrets in this repo" | detecting-secrets scans for credentials, leaked API keys and secret handling problems. |
| "Create a threat model for this feature" | threat-modeling produces security goals, a data flow diagram and STRIDE analysis. |
| "Triage my Aikido findings" | triaging-security-findings works the feed, dismisses false positives and fixes real findings. |
| "Research PROJ-123" | researching-jira-issues deep-reads the issue, its sub-tasks, blockers and Confluence docs. |
| "Audit my workflows" | workflow-audit runs the bwwl linter read-only and reports mechanical vs judgment findings. |
| "Post the review summary" | posting-review-summary writes the final summary comment, routed by output context. |

## Verification

Confirm the plugins landed in the Claude Code plugins directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls -l ~/.claude/plugins/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/bitwarden/ai-plugins/main/plugins/bitwarden-security-engineer/skills/threat-modeling/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| reviewing-security-architecture | Pass | Pass | Pass |
| threat-modeling | Pass | Pass | Pass |
| retrospecting | Pass | Pass | Pass |
| reviewing-claude-config | Pass | Pass | Pass |
| avoiding-false-positives | Pass | Pass | Warn |
| analyzing-code-security | Pass | Pass | Pass |
| detecting-secrets | Pass | Pass | Warn |
| posting-review-summary | Pass | Pass | Pass |
| classifying-review-findings | Pass | Pass | Pass |
| analyzing-git-sessions | Pass | Pass | Pass |
| extracting-session-data | Warn | Pass | Pass |
| posting-bitwarden-review-comments | Pass | Pass | Warn |
| reviewing-dependencies | Pass | Pass | Warn |
| triaging-security-findings | Pass | Pass | Warn |
| bitwarden-security-context | Pass | Pass | Pass |
| perform-security-review | Pass | Pass | Warn |
| researching-jira-issues | Pass | Pass | Warn |
| reviewing-dependency-changes | Pass | Pass | Warn |
| architecting-solutions | Pass | Pass | Warn |
| workflow-audit | Pass | Pass | Pass |

The sample covers 20 of the 96 indexed listings.

## Limitations

- Snapshot data, verified December 12, 2026: 4,246 combined installs across 96 indexed listings; 167 GitHub stars; NOASSERTION; last pushed 2026-12-11. Counts drift over time.
- The security verdicts cover only 20 of the 96 indexed listings; the other 76 have no published verdicts here.
- The repo license is NOASSERTION (GitHub could not detect a license), so treat the plugin code as unlicensed rather than permissively open source.
- This is a Claude Code marketplace: plugins install to `~/.claude/plugins/` and are managed through `/plugin`, so the skills are not installed as standalone Hermes skills.
- Auto-updates are off by default for third-party marketplaces; enable them in `/plugin` Marketplaces or update manually.

## Related

- [Snyk Studio Recipes - Security Fix Skills Setup](/hermes/skills/catalog/snyk-studio-recipes-setup)
- [Wispbit Skills - Code Review Standards Setup](/hermes/skills/catalog/wispbit-skills-setup)
- [AIBlueprint Skills - Claude Code Configuration Setup](/hermes/skills/catalog/melvynx-aiblueprint-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/plugin` interactively first to explore marketplaces and plugins through the guided interface before adding this one.
- Enable auto-update in `/plugin` Marketplaces so Claude Code refreshes marketplace data and updates plugins at startup.
- If you only need security work, install bitwarden-security-engineer: it holds the top-installed skill, reviewing-security-architecture (147 installs).
- Restart Claude Code after adding the marketplace and again after each plugin install.
- Use reviewing-dependencies for deep supply chain and license checks, not the lighter reviewing-dependency-changes manifest review.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
