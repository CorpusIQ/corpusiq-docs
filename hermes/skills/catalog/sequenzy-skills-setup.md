---
title: "Sequenzy Skills - Email Marketing Workflows Setup"
description: "sequenzy/skills: 0.4K combined installs across 15 listings; agent skills for operating Sequenzy email marketing and lifecycle workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sequenzy-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "email marketing", "lifecycle automation"]
---

# Sequenzy Skills - Setup Guide

**Source:** [sequenzy/skills](https://www.skills.sh/sequenzy/skills) via skills.sh - 0.4K combined installs across 15 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-12-26, one skill per folder (`skills/<skill>/SKILL.md` with agents and references), 82 files.
**Category:** Email marketing and lifecycle automation (Sequenzy campaigns, sequences, transactional email)
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 44 Pass, 1 Warn, 0 Fail.

Sequenzy Skills are versioned AI-agent skills for operating Sequenzy email marketing workflows from Claude Code, Codex, Hermes, Grok Build and other SKILL.md-compatible agents. Two skills are the core: sequenzy-email-marketing (the primary operating guide) and sequenzy (a concise compatibility alias). Around them sits a directory of thirteen provider-neutral email skills covering design, deliverability, campaigns, drip sequences, newsletters and agent-safe execution.

The point is that agents are increasingly asked to do real lifecycle marketing work, not just draft copy. These skills give an agent a precise operating guide so it can inspect account state, manage subscribers and segments, create campaigns or sequences, control their lifecycle (cancel, pause, resume), run A/B tests, enroll subscribers, triage inbox replies, and send transactional email without guessing command names or API payloads.

## Installation

Install the primary email-marketing skill from GitHub:

```bash
npx skills add Sequenzy/skills --skill sequenzy-email-marketing
```

Or the concise compatibility alias:

```bash
npx skills add Sequenzy/skills --skill sequenzy
```

For a specific agent when the skills CLI supports adapters:

```bash
npx skills add Sequenzy/skills --skill sequenzy-email-marketing -a claude-code -y
npx skills add Sequenzy/skills --skill sequenzy-email-marketing -a codex -y
```

Claude Code plugin: `claude plugin marketplace add Sequenzy/skills` then `claude plugin install sequenzy@sequenzy-plugins`. Hermes Agent: `hermes plugins install sequenzy` then `hermes plugins enable sequenzy`. Authenticate with your own Sequenzy account; the hosted MCP tools can change account data and send real email.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sequenzy-email-marketing | 119 | Operate campaigns, sequences, subscribers, segments and templates through the Sequenzy connector. |
| sequenzy | 33 | Concise compatibility alias for broad Sequenzy references; prefer the email-marketing skill. |
| emaildesignskill | 24 | Responsive email design, component systems, dark-mode behavior and accessibility checks. |
| emailworkflowskill | 20 | Workflow maps, lifecycle routing, trigger ownership and agent-readable operating paths. |
| emailautomationskill | 20 | Behavioral triggers, lifecycle journeys, automation governance and operational safeguards. |
| codexemailskill | 20 | Repo-aware email implementation workflows for codebases, templates and tests. |
| emaildeliverabilityskill | 18 | Inbox placement, authentication, sender reputation, complaint control and remediation. |
| emailagentskill | 18 | Agentic email planning, tool handoffs, safe execution and multi-agent coordination. |
| dripcampaignskill | 18 | Time-based nurture streams, branching logic, lead scoring hooks and conversion analysis. |
| claudeemailskill | 18 | Claude-oriented email prompts, campaign drafting, critique loops and human review. |
| claudeemailmarketing | 18 | Claude-assisted positioning, segmentation, lifecycle content and marketing review. |
| newsletterskill | 17 | Editorial calendars, issue structure, sponsorship inventory, reader growth and retention. |
| hermesemailskill | 17 | Fast delivery decisions, message QA, launch coordination and concise status handoffs. |
| emailcampaignskill | 17 | Campaign briefs, audience logic, creative QA, launch readiness and post-send analysis. |
| openclawemailskill | 16 | Open, inspectable email campaign operations and provider-neutral playbooks for agents. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Email marketing is a mutating-action domain, which makes it the wrong place for an agent to improvise. These skills encode the difference between safe and unsafe: verify access before mutating anything, review recipients and mutating actions before approving, and prefer the explicit email-marketing skill over the generic alias.

The provider-neutral directory is the part a builder can reuse beyond Sequenzy. Skills for deliverability, campaign briefs, editorial calendars, drip logic and agent-safe execution are written against the discipline, not the vendor, so a Hermes agent can bring the same operating discipline to another email platform.

The multi-agent install story is also concrete: the same repository installs as a Claude Code plugin, a Codex plugin, a Grok Build plugin, a Hermes Agent plugin and a Kiro power, with a single `SKILL.md` as the source of truth. That means one skill definition serves every agent a team runs.

## Usage

| You say | What happens |
|---|---|
| "Draft a 4-email onboarding sequence" | Loads sequenzy-email-marketing and drafts the sequence with a review URL. |
| "Check last 30 days of campaign stats" | Loads the skill and reads delivery and engagement stats without sending. |
| "Add a subscriber with tags beta and founder" | Loads the skill and saves the subscriber profile for review. |
| "Cancel the April launch and fix the schedule" | Loads the skill and cancels, reschedules, then returns the review URL. |
| "Triage unread inbox replies" | Loads the skill and summarizes conversations, replying to the simple ones. |
| "Audit our email deliverability" | Loads emaildeliverabilityskill and checks authentication and sender reputation. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sequenzy/skills/main/skills/sequenzy-email-marketing/SKILL.md | head -8
```

After installing, verify access before mutating anything:

```bash
sequenzy whoami
sequenzy account
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sequenzy-email-marketing | Pass | Pass | Warn |
| sequenzy | Pass | Pass | Pass |
| emaildesignskill | Pass | Pass | Pass |
| emailworkflowskill | Pass | Pass | Pass |
| emailautomationskill | Pass | Pass | Pass |
| codexemailskill | Pass | Pass | Pass |
| emaildeliverabilityskill | Pass | Pass | Pass |
| emailagentskill | Pass | Pass | Pass |
| dripcampaignskill | Pass | Pass | Pass |
| claudeemailskill | Pass | Pass | Pass |
| claudeemailmarketing | Pass | Pass | Pass |
| newsletterskill | Pass | Pass | Pass |
| hermesemailskill | Pass | Pass | Pass |
| emailcampaignskill | Pass | Pass | Pass |
| openclawemailskill | Pass | Pass | Pass |

The sample covers 15 of 15 indexed listings, with 44 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell is sequenzy-email-marketing (Snyk); every other listing is clean across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-28: 393 combined installs across 15 indexed listings; 3 GitHub stars; MIT; last pushed 2026-12-26. Counts drift over time.
- The hosted MCP tools can create or change subscribers, campaigns, sequences, templates and send real email; review mutating actions and recipient scope before approving.
- The API key (starting `seq_user_`) acts like a password for your Sequenzy account; never paste it into a chat.
- The thirteen provider-neutral skills are also published as separate repositories; installing one by bare name depends on the skills CLI registry supporting it.

## Related

- [Email Best Practices Skill - Deliverability for Agents](/hermes/skills/catalog/email-best-practices-skill-setup)
- [React Email Skill - Template Authoring for Agents](/hermes/skills/catalog/react-email-skill-setup)
- [Email Marketing Bible - Campaign Safety-Gate Setup](/hermes/skills/catalog/cosmoblk-email-marketing-bible-setup)
- [Email HTML MJML - Cross-Client Email Skill Setup](/hermes/skills/catalog/framix-team-skill-email-html-mjml-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer sequenzy-email-marketing over the sequenzy alias when both could apply.
- Run `sequenzy whoami` before any mutating call so you know you are acting on the right account.
- Read `references/use-cases.md` before non-trivial mutations.
- Keep the MCP connection scoped to OAuth, and use the API key only for headless or server runs.
- Review recipients and mutating actions before approving any send.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
