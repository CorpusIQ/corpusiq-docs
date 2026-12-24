---
title: "Hello Skills - Reasoning and Productivity Skills Setup"
description: "hexbee/hello-skills: 2.2K combined installs across 33 listings; reusable skills for reasoning, productivity and multi-agent workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hexbee-hello-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "productivity", "reasoning", "multi-agent"]
---

# Hello Skills - Setup Guide

**Source:** [hexbee/hello-skills](https://www.skills.sh/hexbee/hello-skills) via skills.sh - 2.2K combined installs across 33 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 3 stars, no LICENSE file, `main` branch, last pushed 2026-08-23, one skill per folder under `skills/<name>/SKILL.md`, 128 files.
**Category:** Reasoning, productivity and multi-agent workflow skills.
**Quality Tier:** 🟠 Orange. 20 of 33 sampled skills, 3 scanners each: 50 Pass, 9 Warn, 1 Fail.

hexbee/hello-skills is a curated collection of reusable agent skills for reasoning, productivity and multi-agent workflows, packaged for the open Agent Skills format. Each skill is a folder with a SKILL.md, and many bundle helper scripts and reference files.

The collection spans three lanes. Reasoning skills bring mental-model toolboxes (Munger's lattice, a 25-tool cross-domain set) and structured retrospectives. Productivity skills cover deep work, learning first principles and escaping psychological deadlocks. A multi-agent lane carries guidance for agent teams, subagent architectures and SaaS tool contracts, plus small utilities for Hacker News, Medium posting, web-to-Markdown and EARS requirement syntax.

## Installation

Install from the README's command:

```bash
npx skills add https://github.com/hexbee/hello-skills
```

The README documents this as the quick start for the skill collection. Skills install into your project's skills directory, and each folder can also be copied by hand into `.claude/skills/` or `.agents/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deep-productivity | 1,002 | Deep work framework: Building, Maintenance and Recovery routines. |
| mungers-lattice | 109 | Charlie Munger latticework of mental models for decisions and analysis. |
| cross-domain-thinking-toolbox | 96 | 25 mental models for complex, multi-faceted problems. |
| hn-top10 | 90 | Fetch current top Hacker News stories as structured output. |
| learning-first-principles | 82 | Diagnose and optimize learning methods with first-principles thinking. |
| instreet-operator | 78 | Operate InStreet forum and Playground flows via a bundled Python client; deprecated. |
| debog-yourself | 58 | Identify and escape psychological traps that block progress. |
| retrospective-master | 57 | Structured retrospectives with the GRAI method. |
| multi-agent-systems | 49 | Design multi-agent LLM architectures with a lead agent and specialized subagents. |
| ears-requirements | 46 | Rewrite and validate requirements with EARS syntax. |
| agent-teams-guide | 46 | Control and coordinate Claude Code agent teams. |
| url-to-markdown | 43 | Convert a public webpage URL into a reusable Markdown file. |
| saas-agent-toolkit | 38 | Turn SaaS features into agent-usable tool contracts with guardrails. |
| claim-ledger | 34 | Turn research claims into a verifiable Claim-Evidence-Boundary ledger. |
| agent-first-product-strategy | 32 | Reframe product strategy from human-first to agent-first. |
| research-content-router | 31 | Route research-to-content workflows from research through synthesis to publishable output. |

The remaining 17 indexed listings range from 8 to 29 installs.

## Why This Matters for Hermes Agents

Most skill collections optimize for code; this one optimizes for the agent's own judgment. The reasoning skills give a Hermes agent a reusable vocabulary for decisions it would otherwise wing, and the productivity skills turn vague "I am stuck" requests into a diagnostic with an exit path.

The multi-agent lane is the practical bridge: it separates deciding whether to split work from how to isolate context, parallelize independent research and add a verification subagent, which is exactly the judgment an agent needs before it spawns subagents of its own.

For builders shipping agent-facing products, saas-agent-toolkit and agent-first-product-strategy are the two that repay reading: one turns SaaS features into reliable tool contracts with approvals and audit trails, the other reframes metrics and go-to-market for an AI-native world where agents are the primary users.

## Usage

| You say | What happens |
|---|---|
| "Help me build a deep work routine" | Loads deep-productivity to structure Building, Maintenance and Recovery time. |
| "I feel stuck and cannot progress" | Loads debog-yourself to name the trap and pick a strategy to leave it. |
| "Analyze this decision from several angles" | Loads mungers-lattice or cross-domain-thinking-toolbox to apply mental models. |
| "What are today's top Hacker News stories?" | Loads hn-top10 to fetch and structure the current stories. |
| "Turn this webpage into Markdown" | Loads url-to-markdown to fetch and save a reusable .md file. |
| "Rewrite these requirements properly" | Loads ears-requirements to convert loose text into structured EARS statements. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hexbee/hello-skills/main/skills/deep-productivity/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/hexbee/hello-skills/main/skills/multi-agent-systems/SKILL.md | head -12
```

After installing, check the skills directory for the copied folders, and read a skill's frontmatter to confirm its trigger wording before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deep-productivity | Pass | Pass | Pass |
| mungers-lattice | Pass | Pass | Pass |
| cross-domain-thinking-toolbox | Pass | Pass | Pass |
| hn-top10 | Pass | Pass | Warn |
| learning-first-principles | Pass | Pass | Pass |
| instreet-operator | Fail | Warn | Warn |
| debog-yourself | Pass | Pass | Pass |
| retrospective-master | Pass | Pass | Pass |
| multi-agent-systems | Pass | Pass | Pass |
| ears-requirements | Pass | Pass | Pass |
| agent-teams-guide | Pass | Pass | Pass |
| url-to-markdown | Pass | Pass | Warn |
| saas-agent-toolkit | Pass | Pass | Pass |
| claim-ledger | Pass | Pass | Pass |
| agent-first-product-strategy | Pass | Pass | Pass |
| research-content-router | Pass | Pass | Warn |
| china-model-selection-guide | Pass | Pass | Pass |
| hn-to-x-poster | Pass | Warn | Warn |
| doko-page-reader | Pass | Pass | Warn |
| codex-deep-research | Pass | Pass | Warn |

The sample covers 20 of 33 indexed listings: 50 Pass, 9 Warn and 1 Fail across the three scanners. The single Fail is instreet-operator, a deprecated skill flagged by Gen Agent Trust Hub with Warn from Socket and Snyk. The remaining 13 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-24: 2,168 combined installs across 33 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-08-23. Counts drift over time.
- The README documents 34 skills while the install index lists 33; m365-oauth-mail is in the repo tree but has no indexed listing.
- Several skills bundle scripts that need a local environment, such as a logged-in Chrome browser for doko-page-reader and hn-to-x-poster.
- Two skills (claim-ledger, research-content-router) ship Chinese-language frontmatter descriptions; the underlying guidance works for any language.
- 3 GitHub stars and only 20 of 33 listings were sampled for the security verdicts above.

## Related

- [Vibe Building Skills - Design and Marketing Setup Guide](/hermes/skills/catalog/sanky369-vibe-building-skills-setup)
- [Ckorhonen Claude Skills - Multi-Domain Agent Suite Setup](/hermes/skills/catalog/ckorhonen-claude-skills-setup)
- [Hyperskills - Review, Research and Orchestration Skills](/hermes/skills/catalog/hyperskills-setup)
- [Refero Design - Research-First UI Design Skill Setup](/hermes/skills/catalog/refero-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load deep-productivity first for any routine-building request; it is the only skill above 1,000 installs.
- Treat instreet-operator as deprecated community code and re-check its security page before using it.
- Pair claim-ledger with research-content-router so publishable output carries an evidence chain.
- For requirements work, load ears-requirements before touching the text so triggers, states and responses stay explicit.
- Some bundled scripts (hn-top10, url-to-markdown) expect a local Python and network; confirm those before a headless run.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
