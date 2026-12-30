---
title: "NoxInfluencer Skills - Influencer Marketing Suite Setup"
description: "noxinfluencer/skills: 0.7K combined installs across 5 listings; influencer marketing skills for creator discovery, due diligence and video monitoring."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/noxinfluencer-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "influencer marketing", "creator discovery", "campaigns", "video monitoring"]
---

# NoxInfluencer Skills - Setup Guide

**Source:** [noxinfluencer/skills](https://www.skills.sh/noxinfluencer/skills) via skills.sh - 0.7K combined installs across 5 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 38 stars, NOASSERTION license, `main` branch, last pushed 2026-12-28, standalone skills under `skills/<name>/SKILL.md` with a plugin bundle under `plugins/noxinfluencer/skills/`, 450 files.
**Category:** Influencer marketing (creator discovery, campaign operations, monitoring and reporting, TikTok Shop research)
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 10 Pass, 2 Warn, 3 Fail.

NoxInfluencer/skills is an influencer marketing toolkit for creator discovery, due-diligence analysis, contact retrieval and video monitoring. It ships as standalone skills, a bundled plugin and a direct MCP connection, with five indexed listings: the product skill (noxinfluencer), the strategy manager (influencer-marketing-manager), the V2 entry, and the MCP and CLI variants.

The product skill drives creator research, campaign operations, monitoring and exports; the manager supplies business judgment for strategy, creator selection and partnership decisions. Live data and account operations require authorization, while strategy, writing and analysis of materials you provide work without a connection.

## Installation

Install either standalone skill, or both, with the skills CLI:

```bash
npx skills add https://github.com/NoxInfluencer/skills --skill noxinfluencer
npx skills add https://github.com/NoxInfluencer/skills --skill influencer-marketing-manager
```

Add `--agent` with one of codex, claude-code, cursor, openclaw or grok to target a specific agent, and `-g` for a user-level install across projects. As a plugin, Codex runs `codex plugin marketplace add NoxInfluencer/skills` then `codex plugin add noxinfluencer@noxinfluencer-codex`; Claude Code runs `claude plugin marketplace add https://github.com/NoxInfluencer/skills` then `claude plugin install noxinfluencer@noxinfluencer-plugins`. On the Hermes Skills Hub, run `hermes skills install skills-sh/noxinfluencer/skills/noxinfluencer`. For a direct MCP connection, use the server URL `https://skill.noxinfluencer.com/mcp` with HTTP transport and OAuth authentication.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| noxinfluencer | 626 | Creator discovery, outreach, campaign operations, monitoring, exports and account operations, selecting the CLI or MCP connection for each task. |
| influencer-marketing-manager | 28 | Business judgment for influencer marketing strategy, creator selection, partnership decisions, SOPs and automation design. |
| noxinfluencer-v2 | 27 | Legacy NoxInfluencer V2 entry for existing workflows, explicit V2 requests and migration. |
| noxinfluencer-mcp | 4 | Operate NoxInfluencer creator and campaign workflows through the plugin's connected MCP provider. |
| noxinfluencer-cli | 4 | Operate NoxInfluencer V2 creator and campaign workflows through the isolated CLI, including install, auth and access recovery. |

No indexed listings fall below the table cutoff; all 5 appear above.

## Why This Matters for Hermes Agents

Influencer marketing is research-heavy and easy to get wrong: picking creators, judging audiences, tracking deliverables and settling disputes all produce paper trails an agent can automate. This suite gives a Hermes agent the two halves of the job, a product skill for operations and a manager skill for judgment, so discovery and campaign work sit next to the strategy that decides which creators are worth a deal.

The manager is the unusual piece. It encodes business rules for goals, criteria, terms and operating procedures, and it is backed by a large eval suite of fixture conversations in the repository. That means a Hermes agent can lean on written judgment rather than improvising criteria per campaign.

## Usage

| You say | What happens |
|---|---|
| "Find creators for my skincare campaign in the US" | Loads noxinfluencer and returns matching creators with an explanation of how each fits the criteria. |
| "Define creator-selection criteria for this campaign" | Loads influencer-marketing-manager to set goals, criteria, terms and operating rules. |
| "Track the campaign videos these creators publish next" | Monitors matching videos and reports as they go live. |
| "Show my marketing-plan tasks" | Surfaces the intelligent marketing plan with its open tasks. |
| "Connect my NoxInfluencer account" | Walks through OAuth in your client before any live data or account operation. |
| "Upgrade my NoxInfluencer skills to the latest version" | Follows the official upgrade guide and confirms the V2 migration once. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/NoxInfluencer/skills/main/skills/noxinfluencer/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/NoxInfluencer/skills/main/skills/influencer-marketing-manager/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording. Live data and account operations still need the account connection described in the README.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| noxinfluencer | Pass | Pass | Warn |
| influencer-marketing-manager | Pass | Pass | Fail |
| noxinfluencer-v2 | Pass | Pass | Warn |
| noxinfluencer-mcp | Pass | Pass | Fail |
| noxinfluencer-cli | Pass | Pass | Fail |

The sample covers all 5 indexed listings, with 10 Pass, 2 Warn and 3 Fail across the three scanners. The three Fail cells all land in Snyk (influencer-marketing-manager, noxinfluencer-mcp and noxinfluencer-cli); the two Warn cells land in Snyk for noxinfluencer and noxinfluencer-v2. Every Gen Agent Trust Hub and Socket cell is Pass.

## Limitations

- Snapshot data, verified 2026-12-30: 689 combined installs across 5 indexed listings; 38 GitHub stars; NOASSERTION license; last pushed 2026-12-28. Counts drift over time.
- Live data and account operations require authorization; strategy, writing and analysis of materials you provide work without a connection.
- Four of the five listings carry small install counts (28, 27, 4, 4); the product skill accounts for 626 of the 689 combined installs.
- GitHub reports NOASSERTION; the repository ships a scoped LICENSE, licenses the standalone Manager under MIT-0, and applies a separate plugin license to plugin-specific material.
- The same skills appear in two tree layouts (`skills/<name>` and `plugins/noxinfluencer/skills/<name>`), so two SKILL.md copies can exist for one listing.

## Related

- [Superamped AI Marketing Skills - 18 Skill Suite Setup](/hermes/skills/catalog/superamped-ai-marketing-skills-setup)
- [TikTok Marketing Skills - Short-Form Content Setup](/hermes/skills/catalog/sergebulaev-tiktok-skills-setup)
- [Marketing Skills - Conversion, Copy, SEO and Growth Setup](/hermes/skills/catalog/mysticaltech-marketingskills-setup)
- [Upload-Post Larry Marketing Skill - TikTok Instagram Setup](/hermes/skills/catalog/upload-post-upload-post-larry-marketing-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the product skill first; the manager defaults to it for account operations.
- Add `--agent` and `-g` to pin the install to one agent and a user-level scope.
- Connect the account only when a job needs live data; analysis of materials you provide needs no connection.
- Ask for the result, not the skill name: the product skill picks the CLI or MCP connection for the task.
- Before upgrading, follow UPGRADE.md and confirm the V2 migration once up front.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
