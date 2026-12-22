---
title: "Chadboyda GTM Skills - Go-to-Market Agent Suite Setup"
description: "chadboyda/agent-gtm-skills: 3.1K combined installs across 18 listings; turn any coding agent into a full-stack go-to-market operator."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chadboyda-agent-gtm-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "go-to-market", "growth", "outbound", "sales"]
---

# Chadboyda GTM Skills - Setup Guide

**Source:** [chadboyda/agent-gtm-skills](https://www.skills.sh/chadboyda/agent-gtm-skills) via skills.sh - 3.1K combined installs across 18 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 96 stars, no LICENSE file, `main` branch, last pushed 2026-02-13, 18 skills each at `skills/<name>/SKILL.md` plus a `.claude-plugin/` marketplace and a docs site (21 files).
**Category:** Go-to-market / growth operations
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 50 Pass, 3 Warn, 1 Fail.

chadboyda/agent-gtm-skills turns a general-purpose coding agent into a go-to-market operator. The 18 skills are dense, opinionated playbooks (300 to 900 lines each) covering one GTM function apiece, organized into strategy, outbound, inbound, paid, retention and operations, with 9,800+ lines across the full revenue surface.

The README positions them as a fix for generic advice: each skill ships real frameworks, 2025-2026 benchmarks, and decision matrices with actual numbers. They work with any agent that reads .md skill files, including Claude Code, Codex CLI, Cursor, Windsurf, GitHub Copilot, Gemini CLI and Cline.

## Installation

The README offers three install paths. As a Claude Code plugin:

```text
/plugin marketplace add chadboyda/agent-gtm-skills
/plugin install agent-gtm-skills
```

Via the README's CLI (all skills, or a chosen subset):

```bash
npx add-skill chadboyda/agent-gtm-skills
npx add-skill chadboyda/agent-gtm-skills --skill ai-cold-outreach ai-sdr lead-enrichment
```

Or manually:

```bash
git clone https://github.com/chadboyda/agent-gtm-skills.git
cp -r agent-gtm-skills/skills/* .claude/skills/
```

The skills.sh listing command is `npx skills add chadboyda/agent-gtm-skills`; the README itself uses `npx add-skill`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| solo-founder-gtm | 215 | Complete solo-founder GTM playbook, from stack selection through agent team design and when to hire. |
| lead-enrichment | 214 | Enrichment waterfalls, ICP scoring and contact verification. |
| ai-cold-outreach | 214 | AI cold outreach from signal detection through conversion. |
| ai-ugc-ads | 213 | UGC ad campaigns, creator recruitment and AI scaling. |
| paid-creative-ai | 181 | AI ad creative generation and performance optimization. |
| ai-sdr | 171 | AI SDR deployment and qualification automation. |
| positioning-icp | 168 | ICP definition, positioning and messaging architecture. |
| social-selling | 168 | LinkedIn selling, DM sequences and social pipeline. |
| ai-pricing | 159 | Pricing strategy and margin management for AI products. |
| multi-platform-launch | 155 | Multi-channel launches and the Product Hunt playbook. |
| content-to-pipeline | 155 | Content-led GTM from creation through pipeline attribution. |
| video-outreach | 153 | Video-first outreach and async selling. |
| gtm-engineering | 152 | GTM automation with n8n, Make and agent orchestration. |
| ai-seo | 152 | Programmatic SEO and AI Overviews optimization. |
| gtm-metrics | 150 | GTM metrics, dashboards and pipeline measurement. |
| sales-motion-design | 149 | PLG versus sales-led motion selection and design. |
| expansion-retention | 149 | Churn reduction, expansion revenue and automated customer success. |

The remaining 1 indexed listing is partner-affiliate (147 installs), partner and affiliate program design.

## Why This Matters for Hermes Agents

Go-to-market is a repeatable skill set, and this suite turns it into loadable context. Instead of a model pulling generic 2021 advice from memory, an agent routes positioning, pricing, outbound and retention questions into a dedicated playbook with current benchmarks and decision matrices. The stack is composable: the README maps "I want to" goals onto skill combinations with a recommended start point, so an agent can chain positioning-icp into ai-pricing into multi-platform-launch.

For Hermes builders the interesting pattern is the cross-referencing: skills point at each other, so a full-funnel workflow can assemble itself from individual skills. The operations layer (gtm-engineering, solo-founder-gtm, gtm-metrics) is where the automation value sits, showing how to wire n8n, Clay and AI SDRs into one motion.

## Usage

| You say | What happens |
|---|---|
| "Define our ICP and build an enrichment waterfall" | Routes to positioning-icp and lead-enrichment. |
| "Build a cold outreach sequence for my SaaS" | Loads ai-cold-outreach with the 3-line cold email framework and sequence design. |
| "How should I price my AI agent product?" | Loads ai-pricing for charge metrics, tiers and margin management. |
| "Set up an AI SDR system with Clay and Instantly" | Routes to ai-sdr plus gtm-engineering. |
| "Plan a multi-platform launch" | Loads multi-platform-launch with the 16-channel playbook. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/chadboyda/agent-gtm-skills/main/skills/ai-cold-outreach/SKILL.md | head -20
```

After installing, ask an agent a GTM-shaped question (for example "price my AI product") and confirm the matching skill loads automatically.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| solo-founder-gtm | Pass | Pass | Pass |
| lead-enrichment | Pass | Pass | Pass |
| ai-cold-outreach | Pass | Pass | Pass |
| ai-ugc-ads | Pass | Pass | Pass |
| paid-creative-ai | Pass | Pass | Pass |
| ai-sdr | Pass | Pass | Pass |
| positioning-icp | Pass | Pass | Pass |
| social-selling | Pass | Pass | Pass |
| ai-pricing | Pass | Pass | Pass |
| multi-platform-launch | Fail | Pass | Pass |
| content-to-pipeline | Pass | Pass | Pass |
| video-outreach | Pass | Pass | Pass |
| gtm-engineering | Pass | Pass | Pass |
| ai-seo | Warn | Warn | Warn |
| gtm-metrics | Pass | Pass | Pass |
| sales-motion-design | Pass | Pass | Pass |
| expansion-retention | Pass | Pass | Pass |
| partner-affiliate | Pass | Pass | Pass |

The sample covers all 18 indexed listings. Sixteen skills return clean Pass verdicts across all three scanners; multi-platform-launch carries a Fail on the Gen Agent Trust Hub and ai-seo carries Warn on all three. Review the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 3,065 combined installs across 18 indexed listings; 96 GitHub stars; no LICENSE file; last pushed 2026-02-13. Counts drift over time.
- The README's License section states MIT, but the repository has no LICENSE file and GitHub reports no license; treat the terms as unverified.
- The README's install CLI is `npx add-skill`, not the standard `npx skills add` command the skills.sh catalog uses.
- The README notes the benchmarks are 2025-2026 and should be refreshed annually as the AI GTM landscape shifts.
- Skills are .md playbooks with no executable code, but multi-platform-launch and ai-seo carry non-Pass security verdicts.

## Related

- [Craig Hewitt Skills - Founder, Sales and Creator Setup](/hermes/skills/catalog/craighewitt-skills-setup)
- [Revnu Plugin - Go-to-Market Agent Suite Setup](/hermes/skills/catalog/revnu-plugin-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the README's "I want to" table to pick the right skill combination for a workflow.
- Invoke a skill directly with its slash command, for example `/ai-cold-outreach` or `/positioning-icp`.
- Combine lead-enrichment, ai-cold-outreach and ai-sdr when building an outbound engine; the README marks lead-enrichment as the start point.
- Refresh the skills annually since the benchmarks are pinned to 2025-2026.
- Skills cross-reference each other, so load the whole stack rather than a single skill for full-funnel work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
