---
title: "Outbound Engine - 36 Skill B2B Outbound System Setup"
description: "victor-shulga/outbound-engine-skills: 2,347 installs across 36 listings; a B2B outbound engine from signal sourcing to sequence copy and reply handling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/outbound-engine-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "outbound", "sales", "b2b", "gtm"]
---

# Outbound Engine - Setup Guide

**Source:** [victor-shulga/outbound-engine-skills](https://www.skills.sh/victor-shulga/outbound-engine-skills) via skills.sh - 2.3K combined installs across 36 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [victor-shulga/outbound-engine-skills](https://github.com/victor-shulga/outbound-engine-skills), 2 stars, MIT license, branch main, last pushed 2026-11-19, not archived. 36 SKILL.md files in a 81-file tree. Under skills/<name>/, 36 skills with signal-outbound as the master router and the rest grouped as sourcing, copy, enrichment and reporting.

**Category:** Go-to-Market Skills - ICP and personas, signal sourcing, enrichment, sequence copy, personalization and reply handling.

**Quality Tier:** 🟡 Yellow - the sampled skills pass the trust and socket scanners with Snyk Warn cells and one all-Pass row.

A complete outbound system rather than a copywriting pack: 36 skills that cover ICP and personas, signal sourcing, list research, enrichment, hypotheses, sequence copy, personalization, deliverability, reply handling, A/B testing and reporting. `signal-outbound` is the master skill. It runs the path from service page to signal catalog to scored account list to named contacts with verified emails to sequence to personalization pipeline to launch, and it enters mid-path when you already hold an artefact, checking that artefact against its own gate instead of restarting.

The methodology comes from a fractional CRO, and it has one sharp idea: do not look for companies that resemble your customers, look for the ones that described their own problem in public, most often in their job postings, and open with their words. Everything downstream follows from the split between an event that tells you when to write and a data point that tells you what to say. A signal fires on three to five percent of a base; a data point is available on nearly all of it, and a sequence built only on signals has nothing to open with for the rest.

## Installation

```bash
# Claude Code: add the marketplace then install the plugin
/plugin marketplace add victor-shulga/outbound-engine-skills
/plugin install outbound-engine@outbound-engine-skills

# Restart the session so the skills load
```

The README states that skills load at session start, so a restart after install is required. Skill names carry no prefixes: the order of the work is defined by `signal-outbound`, not by filenames.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| reply-objection-handler | 75 | Handle replies by objection type with a response that keeps the thread alive or ends it cleanly. |
| multi-channel-orchestrator | 75 | Coordinate a sequence across email and secondary channels without duplicate touches. |
| account-sourcing | 75 | Build a scored account list from the signals and ICP rules rather than a purchased list. |
| signal-research | 74 | Find the public signals that indicate a live problem, including job-posting language. |
| sequence-writer | 74 | Write the outbound sequence itself: angle, cadence and message structure. |
| personalization-pipeline | 74 | Turn signal and data-point research into per-contact opening lines at scale. |
| followup-sequence | 74 | Design the follow-up cadence with escalating value instead of reminder emails. |
| data-research | 74 | Collect the per-account data points the personalization layer needs. |
| ab-test-analyzer | 74 | Read A/B results and separate signal from noise before changing the sequence. |

The remaining 27 indexed listings range from 9 to 73 installs.

## Why This Matters for Hermes Agents

Outbound is where an agent produces the most confident, lowest-value text: generic sequences, invented personalization, and a report that counts sends rather than replies. This suite constrains the whole path, and the gate between steps is the useful part: an unreviewed account list does not become a sequence, and a signal without a data point does not become an opener. The diagnosis path is equally practical for a Hermes agent - when a campaign is underperforming, the skill checks the offer before it rewrites the copy, which is the correct order and the one most teams skip.

## Usage

| You say | What happens |
|---|---|
| "Run the outbound process for our agency" | signal-outbound walks the full path and stops at the gate before launch. |
| "Find accounts hiring for the problem we solve" | signal-research reads job postings and builds the signal catalog. |
| "Write a four-step sequence for these accounts" | sequence-writer produces the cadence with signal-linked angles. |
| "Personalize the first line for each contact" | personalization-pipeline combines signal and data point per row. |
| "A prospect replied with a pricing objection" | reply-objection-handler drafts the response for that objection class. |
| "Our reply rate dropped, what changed?" | signal-outbound diagnoses the campaign, checking the offer before the copy. |

## Verification

```bash
# Confirm the master skill landed
ls ~/.claude/skills/signal-outbound/SKILL.md
# Read the router contract
curl -s https://raw.githubusercontent.com/victor-shulga/outbound-engine-skills/main/skills/signal-outbound/SKILL.md | head -n 20
# List the skill folders
curl -s https://api.github.com/repos/victor-shulga/outbound-engine-skills/contents/skills | grep \"name\"
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| reply-objection-handler | Pass | Pass | Warn |
| multi-channel-orchestrator | Pass | Pass | Warn |
| account-sourcing | Pass | Pass | Warn |
| signal-research | Pass | Pass | Warn |
| sequence-writer | Pass | Pass | Warn |
| personalization-pipeline | Pass | Pass | Warn |
| followup-sequence | Pass | Pass | Warn |
| data-research | Pass | Pass | Warn |
| ab-test-analyzer | Pass | Pass | Pass |
| weekly-outreach-report | Pass | Pass | Warn |
| waterfall-enrichment | Pass | Pass | Warn |
| subject-line-generator | Pass | Pass | Warn |
| signal-outbound | Pass | Pass | Warn |
| signal-catalog | Pass | Pass | Warn |
| reply-audit | Pass | Pass | Warn |
| ps-line-generator | Pass | Pass | Pass |
| prospect-scoring | Pass | Pass | Warn |
| linkedin-sequence | Pass | Pass | Warn |
| hypothesis-builder | Pass | Pass | Warn |
| deliverability-audit | Pass | Pass | Pass |

Of the 60 sampled cells, 43 are Pass, 17 are Warn, and 0 are Fail; no sampled skill carries a Fail cell.

## Limitations

- Snapshot data, verified 2026-12-05: 2,347 combined installs across 36 indexed listings; 2 GitHub stars; MIT; last pushed 2026-11-19. Counts drift over time.
- Two GitHub stars and no releases: this is a consultant s methodology shipped as skills, so pin the commit you install.
- The 36 listings include orchestrator and reporting skills, so the count is workflows rather than distinct tactics.
- Deliverability skills describe practice, not infrastructure; you still need sending domains, warm-up and a compliant list source.
- The methodology assumes B2B service businesses with a named ICP; product-led or self-serve motions map poorly.
- Nothing here enforces consent or regional email law; the operator owns list provenance and opt-out handling.

## Related

- [Claude GTM Plugin Skills - GTM Teams Setup](/hermes/skills/catalog/claude-gtm-plugin-setup)
- [Elias Stravik GTM Skills - Go-to-Market Playbook Setup](/hermes/skills/catalog/eliasstravik-gtm-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with signal-outbound every time; entering mid-path is supported and it will check your artefact at the gate.
- Build the signal catalog before writing copy: the opener depends on it and retrofitting signals fails.
- Use waterfall-enrichment before personalizing, so the pipeline works on verified addresses only.
- When results drop, run the diagnosis path; it checks the offer before it touches the sequence.
- Keep the weekly report skill running from week one so the baseline exists when you start testing.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
