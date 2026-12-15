---
title: "GTM System - Outbound Sales Workflow Setup"
description: "Setup guide for lagrowthmachine/gtm-system: 1.6K combined installs across 27 listings; Sales Navigator, campaigns, replies and ICP skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lagrowthmachine-gtm-system-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "outbound sales", "gtm"]
---

# GTM System - Outbound Sales Workflow Setup

**Source:** [lagrowthmachine/gtm-system](https://www.skills.sh/lagrowthmachine/gtm-system) via skills.sh - 1.6K combined installs across 27 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 54 stars, MIT license, `main` branch, last pushed 2026-12-14. Skills live under `skills/<name>/SKILL.md`, with nested `SUBSKILL.md` files for some; an `install.sh` script plus a `skills.sh.json` manifest drive the one-line install.

**Category:** Outbound sales and GTM workflows

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 41 Pass, 14 Warn, 5 Fail.

lagrowthmachine/gtm-system is La Growth Machine's open-source toolkit for outbound sales: Claude skills plus an MCP server that let an agent source leads, build Sales Navigator searches, write multichannel campaigns, and handle replies from the chat. Most skills work on their own with any stack, while the La Growth Machine skills act inside a workspace through the MCP.

The repository indexes 27 listings, though several carry install counts with no matching directory in the current tree. The top listings cover Sales Navigator search building, campaign authoring, ICP discovery, and reply handling, with a long tail of smaller workflow skills below.

## Installation

The one-line installer adds the skills and the La Growth Machine MCP server in one go:

```bash
curl -fsSL https://raw.githubusercontent.com/LaGrowthMachine/gtm-system/main/install.sh | sh
```

It installs the GTM skills (for Claude Code, Cursor, and Codex) via the skills CLI and registers the hosted LGM MCP with Claude Code. Re-running the script is safe. To review before running:

```bash
curl -fsSL https://raw.githubusercontent.com/LaGrowthMachine/gtm-system/main/install.sh -o lgm-install.sh
less lgm-install.sh
sh lgm-install.sh
```

To install a single skill without the MCP:

```bash
npx skills add LaGrowthMachine/gtm-system/skills/sourcing-skill
```

Manual install: clone and copy the skill folder:

```bash
git clone https://github.com/LaGrowthMachine/gtm-system.git
cd gtm-system
cp -r skills/sourcing-skill ~/.claude/skills/
```

The hosted MCP can also be added manually:

```bash
claude mcp add --scope user --transport http LaGrowthMachine \
  https://mcp.lagrowthmachine.com
```

Prerequisites: Claude Code (or Cursor, Codex, Amp, or another supported agent) and Node.js 18 or newer.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sales-nav-search-builder | 177 | Building a precise Sales Navigator search URL from a plain-language target. |
| multichannel-campaign-builder | 162 | Writing a full LinkedIn and email sequence from a short spec and building it as a draft campaign. |
| won-deal-icp-finder | 159 | Auditing closed-won deals to find your proven ICP and a look-alike target list. |
| campaign-impact-analyzer | 157 | Index-only listing; no matching directory in the current repository tree. |
| campaign-challenger | 155 | Benchmarking a campaign against your history and ranking campaigns by pipeline. |
| reply-draft-assistant | 125 | Drafting the answer to each reply from the full thread, sent only after approval. |
| weekly-performance-advisor | 113 | Weekly campaign cockpit (status, reply priority, first fix); ships as a sub-skill of performance-skill. |
| post-to-campaign | 110 | Turning a LinkedIn post into a draft campaign from its likers and commenters. |
| audience-icp-filter | 103 | Index-only listing; no matching directory in the current repository tree. |
| team-performance-dashboard | 100 | Index-only listing; no matching directory in the current repository tree. |
| objection-analyzer | 89 | Ranking objections in replies, grading responses, and writing battle cards. |
| outreach-icp-finder | 64 | Finding your proven ICP from outreach replies and building a look-alike audience. |
| outbound-nurture-engine | 56 | Index-only listing; no matching directory in the current repository tree. |
| reply-manager | 21 | Index-only listing; no matching directory in the current repository tree. |
| landing-page-builder | 7 | Index-only listing; no matching directory in the current repository tree. |
| analysis-skill | 6 | Answering questions about outreach history with your numbers and one next step. |
| sourcing-skill | 5 | Finding the right people to contact from a search, post, list or past yeses. |
| performance-skill | 5 | Weekly campaign review: status, replies to answer first, and a first fix. |
| outreach-skill | 5 | Building a campaign for leads from any source, written but never launched. |
| nurture-skill | 5 | Keeping not-now replies warm with matched content on a 6-week cadence. |
| hiring-signal-skill | 5 | Finding companies hiring for the roles you watch and writing messages from each job post. |

The remaining 6 indexed listings range from 3 to 3 installs.

## Why This Matters for Hermes Agents

For a Hermes agent doing outbound sales, this toolkit turns a chat session into a working GTM operator: it can source a list, turn a LinkedIn post's engagers into a campaign, write multichannel sequences, pressure-test them against what already converted, and draft every reply. The skills are plain SKILL.md files, so they run in any agent that reads them, not just Claude.

Connecting the La Growth Machine MCP upgrades the skills from draft-only to operational: the agent can import audiences, pull the inbox, read campaign stats, and send replies, always waiting for an explicit go before anything goes out. Nothing launches or sends without approval, which is the right default for outbound.

The suite is data-driven: campaigns are benchmarked against your own history, ICPs come from who actually replied, and replies are classified before they are drafted. For a builder wiring sales ops into an agent, it is a complete reference for a production outbound workflow.

## Usage

| You say | What happens |
|---|---|
| "Find RevOps leaders in EMEA SaaS" | sales-nav-search-builder returns a precise Sales Navigator search URL. |
| "Build a campaign for this persona" | multichannel-campaign-builder writes a LinkedIn and email sequence and drafts the campaign. |
| "Turn this post into outreach" | post-to-campaign imports the post's engagers and drafts a sequence from its idea. |
| "Who replies to my outreach" | outreach-icp-finder reads your campaign outcomes and names your proven ICP. |
| "Which campaigns drove pipeline" | campaign-challenger ranks campaigns by the deals they actually drove. |
| "Handle my inbox" | reply-draft-assistant classifies each reply and drafts answers for your approval. |
| "What objections do I get" | objection-analyzer ranks objections and writes the battle cards. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/LaGrowthMachine/gtm-system/main/skills/sales-nav-search-builder/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sales-nav-search-builder | Pass | Pass | Fail |
| multichannel-campaign-builder | Pass | Pass | Warn |
| won-deal-icp-finder | Pass | Pass | Warn |
| campaign-impact-analyzer | Pass | Pass | Fail |
| campaign-challenger | Pass | Pass | Warn |
| reply-draft-assistant | Pass | Pass | Warn |
| weekly-performance-advisor | Pass | Pass | Warn |
| post-to-campaign | Pass | Pass | Warn |
| audience-icp-filter | Pass | Pass | Pass |
| team-performance-dashboard | Pass | Pass | Warn |
| objection-analyzer | Pass | Pass | Warn |
| outreach-icp-finder | Pass | Pass | Fail |
| outbound-nurture-engine | Pass | Pass | Fail |
| reply-manager | Pass | Pass | Warn |
| landing-page-builder | Pass | Pass | Warn |
| analysis-skill | Pass | Pass | Warn |
| sourcing-skill | Pass | Pass | Fail |
| performance-skill | Pass | Pass | Warn |
| outreach-skill | Pass | Pass | Warn |
| nurture-skill | Pass | Pass | Warn |

The sample covers 20 of 27 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,647 combined installs across 27 indexed listings; 54 GitHub stars; MIT license; last pushed 2026-12-14. Counts drift over time.
- All 20 sampled listings pass Gen Agent Trust Hub and Socket; the 5 Fail cells are all Snyk verdicts (sales-nav-search-builder, campaign-impact-analyzer, outreach-icp-finder, outbound-nurture-engine, sourcing-skill).
- The install index outruns the tree: 14 skill directories are present, but the index lists 27 listings; 13 carry install counts with no matching top-level SKILL.md in the current tree (for example campaign-impact-analyzer, audience-icp-filter, team-performance-dashboard).
- The La Growth Machine skills need a La Growth Machine account (or free trial) and act only through the MCP; the standalone skills also work from a pasted CSV or export.
- Some skills nest shared sub-skills under skills/<name>/skills/SUBSKILL.md, which install with the parent skill and never on their own.

## Related

- [Outbound Engine - 36 Skill B2B Outbound System Setup](/hermes/skills/catalog/outbound-engine-skills-setup)
- [Claude GTM Plugin Skills - GTM Teams Setup](/hermes/skills/catalog/claude-gtm-plugin-setup)
- [Elias Stravik GTM Skills - Go-to-Market Playbook Setup](/hermes/skills/catalog/eliasstravik-gtm-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the one-line installer for the skills plus MCP; it is idempotent, so re-running it after a change is safe.
- Install the La Growth Machine skills as a set: they share context/offer.md and nested sub-skills that install with their parent.
- Keep the MCP connected for the operational steps (audiences, inbox, sends); without it the skills still draft but cannot act.
- Nothing sends without approval by design; keep that default on for outbound.
- Verify which skills exist in the current tree before scripting them, since the install index outruns the tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
