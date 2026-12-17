---
title: "Email Marketing Bible - Campaign Safety-Gate Setup"
description: "cosmoblk/email-marketing-bible: 0.5K combined installs across 1 listing; email marketing planning, copy and send-safety gates for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cosmoblk-email-marketing-bible-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "email marketing", "deliverability", "campaigns"]
---

# Email Marketing Bible - Setup Guide

**Source:** [cosmoblk/email-marketing-bible](https://www.skills.sh/cosmoblk/email-marketing-bible) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 398 stars, MIT license, `main` branch, last pushed 2026-11-12, SKILL.md at skills/email-marketing-bible/SKILL.md (a root SKILL.md also exists).
**Category:** Email marketing / campaign planning, copy and send-safety for agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

cosmoblk/email-marketing-bible is an email marketing operating manual for AI agents, written by George Hartley, who founded SmartrMail. The skill plans, writes, designs, audits and sends email, and a hard send-safety gate holds every send to more than one person until the operator types "send it".

Sixteen reference files carry the depth: deliverability, compliance, copy, design, segmentation, cold email, messaging channels, platforms, benchmarks, playbooks, models, agent operations, flows, measurement, thresholds and sources. Each dated fact carries a source link, an evidence label and a Last checked date, so the agent never invents a figure.

## Installation

For Codex, Cursor, Gemini CLI and other agents the README documents:

```bash
npx skills add CosmoBlk/email-marketing-bible
```

Claude Code (plugin route):

```
/plugin marketplace add CosmoBlk/email-marketing-bible
/plugin install email-marketing-bible@email-marketing-bible
```

Claude on the web or desktop: upload the ZIP from the repo's latest release and add it under Customize > Skills. ChatGPT, Gemini or any chat app: paste the prompt that points the agent at the root SKILL.md and the llms.txt guide. Pick one route per Claude account; the ZIP and the plugin together load the skill twice.

You can start without connecting anything: the skill drafts, audits and plans in chat. To build or send inside your ESP, connect it through MCP, an API or a connector; the send gate still applies.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| email-marketing-bible | 483 | Plan, write, design, audit and send email campaigns with hard send-safety gates, across any ESP an agent can reach through MCP, an API or a connector. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents now build the campaign, segment the audience, draft the copy and stage the send; the marketer directs. That only works if the agent runs on real benchmarks and hard guardrails. This skill is that discipline layer: the patterns that repeat across industries, the mistakes that destroy deliverability, anti-slop rules for copy and design, and the send-safety gate that keeps one prompt from mailing the wrong thing to the whole list.

For Hermes specifically, the gate-first core is the point: it survives a long session because the rules and send gates live in a short core SKILL.md, with depth loaded from reference files only when a task needs it. Deliverability triage (SPF, DKIM, DMARC, bounces, complaints), compliance gates (GDPR, CAN-SPAM, CASL, PECR, Spam Act) and ESP operation all ship with the package.

## Usage

| You say | What happens |
|---|---|
| "Audit my Klaviyo account for a DTC skincare brand doing $2M/year." | Reviews flows, segments, deliverability and compliance, then builds the highest-value missing flow. |
| "My emails land in Gmail promotions and opens dropped from 22% to 14%." | Step-by-step deliverability triage covering authentication, DNS, Gmail Postmaster v2 and content. |
| "Here is a draft welcome email. Make it sound like a person, not an AI." | Rewrites with proven frameworks (PAS, AIDA, BAB) and strips the AI tells before send. |
| "Plan a three-email welcome series, keep everything as drafts." | Plans the series, asks for missing inputs, and holds everything as drafts until you approve a send. |
| "Design a launch email. List 15 directions first." | Seeds design directions, builds the pick as MJML or React Email, and runs a critic loop on the render. |
| "Check GDPR and CAN-SPAM before this send." | Applies the compliance gates, with CCPA noted as a privacy rule. |
| "Compare ESPs for a 50k list on a small budget." | Compares platforms by list size, budget and how an agent can drive each one. |

## Verification

Probe the skill before installing. The SKILL.md under skills/ returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/CosmoBlk/email-marketing-bible/main/skills/email-marketing-bible/SKILL.md | head -20
```

A root SKILL.md also exists and is the one the ChatGPT paste route points at. After install, ask the agent to restate its send gates before trusting it with a list.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| email-marketing-bible | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. email-marketing-bible carries Warn on Snyk, and Pass on both the Gen Agent Trust Hub and Socket; there are no Fail cells.

## Limitations

- Snapshot data, verified 2026-12-16: 483 combined installs across 1 indexed listing; 398 GitHub stars; MIT license; last pushed 2026-11-12. Counts drift over time.
- The skill is a guidance and gate layer, not a sender: actually sending requires connecting your ESP through MCP, an API or a connector.
- Not for transactional email API code or parsing inbound mail.
- Sixteen reference files are read only on demand; depth is progressive disclosure rather than one large load.
- Disclosure: the author co-founded Nitrosend, one of the platforms the skill compares.
- The long-form guide (19 chapters) is being rebuilt for v3; where a chapter and a reference file disagree, the reference file wins.

## Related

- [Email Best Practices Skill - Deliverability for Agents](/hermes/skills/catalog/email-best-practices-skill-setup)
- [React Email Skill - Template Authoring for Agents](/hermes/skills/catalog/react-email-skill-setup)
- [Agent Email CLI Skill - Setup Guide](/hermes/skills/catalog/agent-email-cli-setup)
- [Sales Page Copywriting - Hostile Validation Setup](/hermes/skills/catalog/yashaiguy-dev-sales-page-copywriting-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load the skill before any agent stages, schedules or sends to more than one person; the gate is the point.
- Pick one install route per Claude account (ZIP or plugin, not both) to avoid loading the skill twice.
- Check any number it gives you: every dated fact carries a source link and a Last checked date.
- Start without connecting anything; the skill drafts, audits and plans in chat first.
- Point the agent at the references/ files when a task deepens into deliverability or compliance.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
