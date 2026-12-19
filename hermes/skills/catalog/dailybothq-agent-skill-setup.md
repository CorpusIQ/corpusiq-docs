---
title: "Dailybot Agent Skill - Team Reporting Setup"
description: "dailybothq/agent-skill: 0.4K combined installs; official Dailybot skill suite for agent reporting, check-ins, forms, chat and Plan."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dailybothq-agent-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "team reporting", "check-ins", "chat", "agent communication"]
---

# Dailybot Agent Skill - Setup Guide

**Source:** [dailybothq/agent-skill](https://www.skills.sh/dailybothq/agent-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-12-07, a `skills/dailybot/` router plus focused sub-skills for reports, check-ins, forms, chat and Plan, mirrored under `.agents/skills/` (343 files).
**Category:** Team reporting / agent communication
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 0 Pass, 1 Warn, 2 Fail.

The Dailybot agent skill suite connects coding agents to team reporting, check-ins, forms, chat and Dailybot Plan. Long-running agents need to report outcomes, receive instructions and keep human teammates informed across sessions and repositories, and this suite teaches those workflows through a router plus focused sub-skills.

The suite uses the Dailybot CLI when available, or the HTTP API in restricted environments, with authentication, consent and repository context shared across the suite. Sub-skills cover reporting progress, reading pending messages, completing check-ins, submitting and authoring forms, sending chat and email, giving kudos, managing labels and workflows, and working Dailybot Plan tasks with agent attribution. On skills.sh the source is indexed as dailybothq/agent-skill, while the README and install command use DailybotHQ/agent-skill.

## Installation

The README installs a pinned release with the cross-agent skills CLI:

```bash
npx skills add DailybotHQ/agent-skill@v3.23.12
```

Then ask the agent to set up Dailybot and report work. With the CLI installed, the first checks are:

```bash
dailybot --version
dailybot status --auth
dailybot login
```

For a manual pinned checkout instead of skills.sh:

```bash
git clone --branch v3.23.12 --depth 1 https://github.com/DailybotHQ/agent-skill.git dailybot-skill
cd dailybot-skill
./setup.sh --host codex
```

Only `skills/dailybot/` is installed; contributor docs, tests and the `.agents/` mirror remain in the source repository. The suite baseline is `dailybot-cli >= 3.9.0`, with higher minimums for Plan, multi-org sign-in and the messenger.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dailybot | 437 | Official Dailybot agent skill suite: report progress, read messages, complete check-ins, submit forms, send chat and email, and manage Dailybot Plan. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents that run unattended lose their most important property: visibility into what they did. The Dailybot suite gives a Hermes agent a first-class reporting channel, so outcomes, blockers and instructions flow to the team instead of vanishing into a terminal log.

The router-plus-sub-skills architecture is the design worth copying. One entry skill dispatches to focused sub-skills for report, check-in, forms, chat and Plan, each with its own trigger and consent boundary, so an agent loads only the workflow it needs instead of one monolithic prompt.

The consent model is the other reason to study this suite: CLI installation, global auto-activation and hook configuration are separate consent boundaries, and reporting failures never block the repository's own development or validation gates. That separation is exactly how a reporting layer should behave inside a serious agent harness.

## Usage

| You say | What happens |
|---|---|
| "Set up Dailybot and report this work" | Installs the CLI (with consent), guides login and offers reporting hooks. |
| "Report what I just finished" | Sends `dailybot agent update` with the outcome. |
| "Complete my check-in" | Runs the check-in lifecycle. |
| "Send this update to the team channel" | Posts to Slack/Teams/Discord/Google Chat. |
| "Read the review task I was handed" | Runs `task brief` and writes back agent-attributed work. |
| "Ask Dailybot a question" | Runs `dailybot ask` headlessly. |

## Verification

Confirm the router skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/DailybotHQ/agent-skill/main/skills/dailybot/SKILL.md | head -20
```

After installing, confirm the CLI and auth state:

```bash
dailybot --version
dailybot status --auth
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dailybot | Fail | Warn | Fail |

The single sampled skill carries a Fail on the Gen Agent Trust Hub and Snyk and a Warn on Socket. The skill sends the content you choose to Dailybot and installs a CLI, so review TRUST.md and the security policy before production use; reports and messages are not a code backup, and credentials must never be placed in prompts or public logs.

## Limitations

- Snapshot data, verified 2026-12-19: 437 combined installs across 1 indexed listing; 3 GitHub stars; MIT license; last pushed 2026-12-07. Counts drift over time.
- The skills.sh source is indexed as dailybothq/agent-skill while the README and install command use DailybotHQ/agent-skill; the GitHub repository is the same.
- The security verdicts are poor (2 Fail, 1 Warn); review TRUST.md, the authentication reference and SECURITY.md before production use.
- Only `skills/dailybot/` is installed; contributor docs, tests and the `.agents/` mirror stay in the source repository.
- The suite baseline requires dailybot-cli >= 3.9.0; Plan commands need >= 3.25.0, and the messenger needs >= 3.31.0.

## Related

- [10x CLI Skills - Course Content for Agents](/hermes/skills/catalog/10x-cli-skills-setup)
- [ADHD Skill - Divergent Thinking for Agents](/hermes/skills/catalog/adhd-skill-setup)
- [ara.so OpenClaw Config - Agent Operations Setup](/hermes/skills/catalog/adisinghstudent-ara-so-setup)
- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Respect the closest `.dailybot/profile.json`; omit identity, auth-profile and metadata flags it already provides.
- Keep credentials in the CLI's auth storage or the opt-in gitignored `.dailybot/env.json`, never in prompts or logs.
- Capture the report link (`View: https://app.dailybot.com/agents/report/<id>`) when confirming delivery.
- Use `.dailybot/disabled` to opt a repository out of automated reporting and polling.
- Reporting failures never block development or validation gates, so wire reports best-effort rather than gating builds on them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
