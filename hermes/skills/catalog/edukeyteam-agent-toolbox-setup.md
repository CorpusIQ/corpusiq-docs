---
title: "Edukey Agent Toolbox - Practical Agent Skills and Plugins"
description: "edukeyteam/agent-toolbox: 0.7K combined installs across 13 listings; practical skills for PRDs, ADRs, code review, design systems and safe operations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/edukeyteam-agent-toolbox-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "prd", "adr", "code review", "cloudflare"]
---

# Edukey Agent Toolbox - Setup Guide

**Source:** [edukeyteam/agent-toolbox](https://www.skills.sh/edukeyteam/agent-toolbox) via skills.sh - 0.7K combined installs across 13 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-20, 13 skill directories under `skills/` plus a root `plugin.json` and `.claude-plugin/` marketplace manifests (527 files).
**Category:** Developer tooling / planning, review and operations
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 29 Pass, 10 Warn, 0 Fail.

Edukey Agent Toolbox is a set of practical skills for AI agents, created by Edukey and shared with course participants, clients and the wider community. The skills help developers plan software, capture website design systems, respond to code review, record PR demo videos, work safely with Cloudflare and Atlassian on-prem, and keep learning after a course.

Beyond the skills CLI path, the repository is also a plugin marketplace for Codex, Claude Code and GitHub Copilot, all driven by a shared root `plugin.json`. The safe-operations skills are the most distinctive: cloudflare-safe and atlassian-onprem-safe route reads through local read-only tokens the agent never sees, and apply changes only with human approval.

The toolbox spans writing (PRDs, ADRs, AGENTS.md), review and ops (code review responses, web performance audits, agent usage analytics), and specialized flows (legacy codebase investigation, demo video capture, product research and a course coach).

## Installation

The recommended installer is the skills CLI, run from your project root:

```bash
npx --yes skills@latest add EdukeyTeam/agent-toolbox --skill create-design-system
```

Replace `create-design-system` with any other skill name, or install the whole toolbox at once:

```bash
npx --yes skills@latest add EdukeyTeam/agent-toolbox --skill '*'
```

Codex CLI registers the repo as a plugin marketplace, then installs the toolbox plugin:

```bash
codex plugin marketplace add EdukeyTeam/agent-toolbox
codex plugin add agent-toolbox@edukey-agent-toolbox
```

Claude Code and GitHub Copilot use the same marketplace model:

```bash
claude plugin marketplace add EdukeyTeam/agent-toolbox
claude plugin install agent-toolbox@edukey-agent-toolbox
```

```bash
copilot plugin install EdukeyTeam/agent-toolbox
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-design-system | 111 | Extract design tokens, brand assets and a screenshot from a website URL via a Playwright-driven browser. |
| write-prd | 90 | Interview stakeholders and write a product requirements document for new or existing products. |
| write-adr | 87 | Write Architecture Decision Records covering system design, data models and API contracts. |
| respond-to-code-review | 84 | Address and answer review comments on GitHub, GitLab or Bitbucket pull requests. |
| legacy-codebase-workflows | 71 | Investigate and change unfamiliar legacy repos with local maps and verified source evidence. |
| cloudflare-safe | 68 | Inspect a Cloudflare account through a read-only token and propose human-approved changes. |
| write-agents-md | 58 | Create, audit or reduce root and nested AGENTS.md files from copy-first templates. |
| agent-usage-analytics | 31 | Analyze agent token usage, costs and quotas into an offline HTML report. |
| web-performance-audit | 27 | Measure live-page Core Web Vitals with Lighthouse and DevTools into Markdown and HTML reports. |
| atlassian-onprem-safe | 17 | Read self-hosted Bitbucket, Jira and Confluence through local credential wrappers. |
| course-coach | 11 | Coach a course participant on agent features and build a personalized post-course plan. |
| research-shops | 4 | Research products across shops, classifieds and forums with an interview-first flow. |
| qa-demo-video | 3 | Record and condense a short PR demo video of a web app UI when screenshots cannot show it. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

The safe-operations skills solve a real trust problem: giving an agent credentials to a live Cloudflare or Atlassian account is risky. These skills keep the token in a local file the agent never reads, and route writes through human approval, which is a pattern worth borrowing for any credential-bearing agent workflow.

The writing skills are broadly useful and stack-agnostic: write-prd, write-adr and write-agents-md encode interview and copy-first workflows that produce consistent artifacts across projects. The legacy-codebase-workflows skill is the heavyweight, shipping its own local retrieval engine and repository-map tooling for codebases too large to read in one pass.

For builders wiring agents into PR review, the repo itself demonstrates the loop: it reviews its own pull requests with Claude Code and PR-Agent through reusable GitHub Actions workflows.

## Usage

| You say | What happens |
|---|---|
| "Write a PRD for this feature" | Uses write-prd to interview stakeholders and produce a structured requirements doc. |
| "Document this architecture decision" | Uses write-adr to write a decision record with context and tradeoffs. |
| "Answer these review comments on the PR" | Uses respond-to-code-review to inspect and address feedback on GitHub, GitLab or Bitbucket. |
| "Add a DNS record safely" | Uses cloudflare-safe to propose the change for human approval via a read-only token. |
| "Audit this site's Core Web Vitals" | Uses web-performance-audit for a Lighthouse report with prioritized fixes. |
| "Record a demo video for this PR" | Uses qa-demo-video to plan, record and condense an MP4 with ffmpeg, then attach it. |

## Verification

Confirm a sample SKILL.md exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/EdukeyTeam/agent-toolbox/main/skills/create-design-system/SKILL.md | head -12
```

List user-level installs and refresh them after adding skills:

```bash
npx --yes skills@latest list -g
npx --yes skills@latest update -g
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-design-system | Pass | Pass | Warn |
| write-prd | Pass | Pass | Pass |
| write-adr | Pass | Pass | Pass |
| respond-to-code-review | Pass | Pass | Warn |
| legacy-codebase-workflows | Pass | Pass | Warn |
| cloudflare-safe | Pass | Pass | Warn |
| write-agents-md | Pass | Pass | Pass |
| agent-usage-analytics | Pass | Pass | Warn |
| web-performance-audit | Pass | Pass | Warn |
| atlassian-onprem-safe | Pass | Pass | Warn |
| course-coach | Pass | Pass | Warn |
| research-shops | Pass | Pass | Warn |
| qa-demo-video | Pass | Pass | Warn |

All 13 indexed listings were sampled. Three pass all three scanners (write-prd, write-adr, write-agents-md); the other ten carry a Snyk Warn. There are no Fail results.

## Limitations

- Snapshot data, verified 2026-12-22: 662 combined installs across 13 indexed listings; 1 GitHub star; MIT license; last pushed 2026-12-20. Counts drift over time.
- Ten of 13 skills carry a Snyk Warn; review the warn details on skills.sh before production use.
- The repo is MIT, but legacy-codebase-workflows ships its own Apache 2.0 license with notices in NOTICE.txt and THIRD_PARTY.md.
- Several skills need first-run tool setup (Playwright, Lighthouse, ffmpeg, tokens) that is not part of the skills CLI install.
- Brand assets extracted by create-design-system may carry their own licensing; check usage rights before redistributing.

## Related

- [Vercel Open Agents - Cloud Agent Skills Setup Guide](/hermes/skills/catalog/vercel-labs-open-agents-setup)
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Canva Skills - Design Workflows for Agents](/hermes/skills/catalog/canva-sdks-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- For a whole-team setup, install the toolbox as a plugin marketplace rather than skill-by-skill; the root plugin.json covers Codex, Claude and Copilot.
- Use `-g` on the skills CLI only when you want a skill in every project for your user account.
- Keep write tokens out of prompts entirely; the safe-operations skills are designed around read-only tokens the agent never sees.
- Add `--skill '*'` once to pull the full toolbox into a project, then trim what you do not use.
- Read each skill's own SKILL.md for first-run requirements before assuming the CLI install is sufficient.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
