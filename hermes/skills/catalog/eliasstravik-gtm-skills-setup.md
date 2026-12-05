---
title: "Elias Stravik GTM Skills - Go-to-Market Playbook Setup"
description: "eliasstravik/gtm-skills: 3,428 combined installs across 15 indexed listings - open source GTM skills for a workspace, ICPs, personas, and workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/eliasstravik-gtm-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "go-to-market", "gtm", "sales", "revops"]
---

# Elias Stravik GTM Skills - Setup Guide

**Source:** [eliasstravik/gtm-skills](https://www.skills.sh/eliasstravik/gtm-skills) via skills.sh - 3,428 combined installs across 15 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [eliasstravik/gtm-skills](https://github.com/eliasstravik/gtm-skills), 27 stars, MIT license, branch main, last pushed 2026-10-15, not archived. 7 SKILL.md files under `skills/<name>/` in a 331-file tree.

**Category:** Go-to-Market Skills - open source GTM skills for coding agents.

**Quality Tier:** 🟡 Yellow - 15 sampled skills: 30 Pass, 15 Warn, 0 Fail. Warns sit on Socket and Snyk across 10 of the 15 skills, with no Fail cells.

eliasstravik/gtm-skills is an open source skill set that keeps an organization's facts, ideal customer profiles (ICPs), and personas in a git-backed Markdown workspace, qualifies prospects against them in conversation, and turns that context into saved workflows that run locally or on Vercel. The set ships 15 indexed listings, of which 7 are full SKILL.md skills - gtm-agent, gtm-get-started, gtm-icp, gtm-persona, gtm-qualify-prospects, gtm-workflow, and gtm-workspace - plus a workflow recipe and lead and account helper listings that skills.sh indexes by name and installs only.

The skills split ownership cleanly: gtm-workspace hosts the organization record, members, and workspace health and is the standard every other skill links to; gtm-icp defines the companies the organization sells to with 13 company criteria; gtm-persona defines the people it sells to with 11 person criteria; gtm-qualify-prospects runs in-conversation fit checks that write nothing; and gtm-workflow turns repeated questions into saved, scheduled runs with typed result tables, row and spend caps, and a Vercel deploy path. gtm-agent deploys the Slack agent to Vercel, and gtm-get-started onboards newcomers. The README describes the set as 100% free and open source, installed with one command and running locally or hosted on Vercel with Neon.

## Installation

```bash
# Add the full GTM Skills set (skills.sh global install)
npx skills add eliasstravik/gtm-skills -g
```

Then say "how do I get started" (or run the gtm-get-started skill) to walk through each missing step, and "set up a GTM workspace for your org" to create the git-backed workspace under ~/.gtm/.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gtm-icp | 555 | Create, update, delete, or check an ideal customer profile (ICP) in a GTM workspace; owns the ICP files and their 13 company criteria. |
| gtm-workspace | 550 | Create, set up, import, open, check, repair, or share the GTM workspace, its members, and organization facts; hosts the standards every other skill links to. |
| gtm-workflow | 550 | Create, change, run, test, schedule, deploy, upgrade, inspect, or delete saved GTM workflows, tables, runs, diagrams, and groups, plus the Vercel project they deploy to. |
| gtm-persona | 548 | Create, update, delete, or check buyer and stakeholder personas; owns the persona files and their 11 person criteria. |
| gtm-qualify-prospects | 542 | In-conversation fit checks of supplied people or companies against saved ICPs and personas; writes nothing. |
| gtm-agent | 437 | Deploy, set up, connect, check, repair, or upgrade GTM Agent, the Slack GTM agent that runs these skills on Vercel. |
| gtm-workflow-enrich-network | 161 | Network enrichment recipe for gtm-workflow: enrich your network, connections, or followers. |
| gtm-get-started | 50 | Onboarding for newcomers: looks at the workspace and walks through each missing step, handing off to the owning skill. |
| gtm-lead-segmentation | 5 | Lead segmentation. |
| gtm-lead-scoring | 5 | Lead scoring. |
| gtm-lead-research | 5 | Lead research. |
| gtm-context | 5 | GTM context. |
| gtm-account-segmentation | 5 | Account segmentation. |
| gtm-account-scoring | 5 | Account scoring. |
| gtm-account-research | 5 | Account research. |

The table covers all 15 indexed listings; the repository carries SKILL.md descriptions for 7 of them, and the remaining 8 are listed by name and installs only.

## Why This Matters for Hermes Agents

For a Hermes agent this is a self-contained go-to-market layer with a clean division of labor. The one-command global install pulls every skill in at once, and each of the 7 core skills is a SKILL.md with explicit trigger phrasings, so the agent can read the routing contract before acting instead of guessing which skill owns a request. The routing is designed so one skill owns each domain and hands off to the others: gtm-workspace owns the organization record and members, gtm-icp and gtm-persona own the market and buyer definitions, gtm-qualify-prospects owns in-conversation fit checks, and gtm-workflow owns saved runs. The workspace is plain Markdown in a git repository, which means every durable change is a reviewable, plain-language commit rather than an opaque database write, and the agent can show a proposal before writing anything. Saved workflows give each run a typed result table with a stable key, cost, and error per row, state the cost before every run, and cap rows and spend, so the agent has hard limits to respect rather than an open-ended loop. The ~/.gtm/ workspace path makes activation and inspection cheap to verify.

## Usage

| You say | What happens |
|---|---|
| "Set up a GTM workspace for Acme" | gtm-workspace creates the git-backed workspace, fills the organization record, and can share it as a private GitHub repository. |
| "Create an ICP for lean B2B SaaS" | gtm-icp drafts the ideal customer profile, shows it, and saves it under the workspace only when you approve. |
| "Create a persona for revenue leaders" | gtm-persona drafts the buyer persona and saves it on approval. |
| "Is quillhr.com a fit?" | gtm-qualify-prospects checks the company against saved ICPs and returns a verdict, writing nothing. |
| "Build a workflow that scores our inbound companies" | gtm-workflow scaffolds the workflow and result table, states the cost, and runs it on your say-so, locally or on Vercel. |
| "Get gtm-agent running for Acme in Slack" | gtm-agent deploys the Slack agent and its workflow project to Vercel; you approve once in Slack. |
| "How do I get started" | gtm-get-started looks at the workspace and walks through each missing step with the owning skill. |

## Verification

```bash
# Confirm a skill landed after the global install
ls ~/.claude/skills/gtm-workspace/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/eliasstravik/gtm-skills/main/skills/gtm-icp/SKILL.md | head -n 5

# Confirm the README at the pinned branch
curl -s https://raw.githubusercontent.com/eliasstravik/gtm-skills/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gtm-icp | Pass | Warn | Pass |
| gtm-workspace | Pass | Warn | Warn |
| gtm-workflow | Pass | Warn | Warn |
| gtm-persona | Pass | Pass | Warn |
| gtm-qualify-prospects | Pass | Pass | Warn |
| gtm-agent | Pass | Warn | Warn |
| gtm-workflow-enrich-network | Pass | Warn | Warn |
| gtm-get-started | Pass | Warn | Warn |
| gtm-lead-segmentation | Pass | Pass | Pass |
| gtm-lead-scoring | Pass | Pass | Pass |
| gtm-lead-research | Pass | Pass | Pass |
| gtm-context | Pass | Pass | Warn |
| gtm-account-segmentation | Pass | Pass | Pass |
| gtm-account-scoring | Pass | Pass | Warn |
| gtm-account-research | Pass | Pass | Pass |

Of the 45 sampled cells, 30 are Pass, 15 are Warn, and 0 are Fail; no skill carries a Fail, and the Warn cells sit across Socket and Snyk on 10 of the 15 skills.

## Limitations

- Snapshot data, verified 2026-12-05: 3,428 combined installs across 15 indexed listings; 27 GitHub stars; MIT license; last pushed 2026-10-15. Counts drift over time.
- The repository carries full SKILL.md descriptions for only 7 of the 15 indexed listings; the remaining 8 (the lead and account helpers, gtm-context, and the enrich-network recipe) are listed by name and installs only.
- The workflow side is dependency-heavy: the workflow-template subtree is most of the 331-file tree, and hosted runs assume Vercel plus a Neon database and an AI Gateway key.
- Ten of the 15 sampled skills carry a Warn verdict on Socket and/or Snyk, so vet those scanner pages before production use.
- The Slack agent path (gtm-agent) requires a separate deploy to Vercel and a Slack app approval; it is not usable from a plain local install alone.

## Related

- [Swan GTM Skills - Go-to-Market Suite Setup](/hermes/skills/catalog/swan-gtm-skills-setup) - another GTM skill suite.
- [GTM Agents - Go-to-Market & Sales Methodology](/hermes/skills/catalog/gtm-agents-setup) - GTM methodology skills.
- [Claude GTM Plugin Skills - GTM Teams Setup](/hermes/skills/catalog/claude-gtm-plugin-setup) - GTM plugin skills for teams.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install once with `npx skills add eliasstravik/gtm-skills -g`, then start with "how do I get started" so gtm-get-started routes you through the missing steps in order.
- Set up gtm-workspace before anything else; every other skill depends on it and links to its standards.
- Use gtm-qualify-prospects for one-off fit checks (it writes nothing), and reserve gtm-workflow for checks you want saved and scheduled.
- Approve ICP and persona drafts before they are saved; every durable change is proposed in plain language first.
- For hosted runs, have Vercel, Neon, and the AI Gateway key ready before asking gtm-workflow or gtm-agent to deploy.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
