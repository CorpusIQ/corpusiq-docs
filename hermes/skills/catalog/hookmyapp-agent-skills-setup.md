---
title: "HookMyApp Agent Skills - WhatsApp Integration Setup"
description: "hookmyapp/agent-skills: 0.1K combined installs across 1 listing; a skill for WhatsApp, Instagram and Facebook Messenger integration via HookMyApp."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hookmyapp-agent-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "whatsapp", "instagram", "meta api"]
---

# HookMyApp Agent Skills - Setup Guide

**Source:** [hookmyapp/agent-skills](https://www.skills.sh/hookmyapp/agent-skills) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-11-21, one skill under `skills/integrate-hookmyapp/SKILL.md` with `references/`, `scripts/` and `assets/`, 55 files.
**Category:** WhatsApp, Instagram and Facebook Messenger integration via HookMyApp
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

hookmyapp/agent-skills is a single integration skill for connecting WhatsApp Business, Instagram or a Facebook Page to your application through HookMyApp. It covers receiving webhooks, sending messages, managing WhatsApp templates and media, publishing Instagram and Facebook posts and reels, moderating comments, and reading Page insights.

The skill walks an agent through installing and authenticating the HookMyApp CLI, connecting channels via Meta Embedded Signup or OAuth, configuring webhook forwarding, retrieving credentials, and then sending messages over raw HTTP or the typed `whatsapp`, `instagram` and `facebook` CLI commands. Browser-only steps are marked so the agent knows when to prompt you.

## Installation

```bash
npx skills add hookmyapp/agent-skills --all --global
```

Works with Claude Code, Cursor, Codex CLI, Gemini CLI and other compatible agents. Prerequisites are Node.js 20 or later and a HookMyApp account. The skill checks for the HookMyApp CLI before running commands; if `hookmyapp` is missing it installs `@gethookmyapp/cli` with npm.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| integrate-hookmyapp | 128 | Connect WhatsApp, Instagram or a Facebook Page and send messages, manage templates and read insights. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill shows how to turn a multi-channel messaging API into a step-by-step agent workflow. Instead of pasting a long API reference into a prompt, the agent follows a documented path: authenticate, connect a channel, forward webhooks, mint a gateway token, then send messages or manage templates.

For a Hermes agent, the useful parts are the concrete CLI commands and the clear separation of browser-only steps from scriptable ones. The skill marks the default login flow, WhatsApp Embedded Signup and Instagram OAuth as steps the human must act on, so the agent knows when to pause.

The tradeoff is a single-skill surface with mixed verdicts: one Pass, one Warn and one Fail across the three scanners, and everything depends on a third-party hosted platform.

## Usage

| You say | What happens |
|---|---|
| "Connect WhatsApp Business to my app" | Loads integrate-hookmyapp and walks through Embedded Signup. |
| "Send a WhatsApp message to this number" | Runs the wa-send-message script with your channel credentials. |
| "Publish this reel to Instagram" | Uses the Instagram publishing path via the CLI. |
| "Read my Facebook Page insights" | Pulls Page insights through the integration. |
| "Set up a sandbox to test first" | Creates a sandbox session before wiring production. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hookmyapp/agent-skills/main/skills/integrate-hookmyapp/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| integrate-hookmyapp | Pass | Warn | Fail |

The sample covers the single indexed listing, with 1 Pass, 1 Warn and 1 Fail across the three scanners. The Warn cell lands on Socket and the Fail cell on Snyk. Review the Snyk finding before production use, and keep channel credentials and gateway tokens out of version control.

## Limitations

- Snapshot data, verified 2027-01-01: 128 combined installs across 1 indexed listing; 1 GitHub star; MIT; last pushed 2026-11-21. Counts drift over time.
- The suite is a single skill, so its value is the depth of the HookMyApp integration rather than breadth.
- Everything depends on the HookMyApp hosted platform and its CLI, which the skill installs on first use.
- The Snyk scanner reports a Fail for this skill, so audit its dependency chain before production use.
- Browser-only steps (Embedded Signup, OAuth) still need a human to act, so the workflow is not fully autonomous.

## Related

- [Kapso Agent Skills - WhatsApp Business Setup](/hermes/skills/catalog/gokapso-agent-skills-setup)
- [WhatsApp Cloud API - Messaging Integration Skill Setup](/hermes/skills/catalog/bellopushon-whatsapp-cloud-api-setup)
- [Hermes WhatsApp Secretary - Setup Guide](/hermes/skills/catalog/hermes-whatsapp-secretary-setup)
- [AgentMail Skills - Agent Email Inbox Setup](/hermes/skills/catalog/agentmail-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the HookMyApp CLI first so the skill skips the bootstrap step.
- Start in a sandbox session, then wire the production channel once messages look right.
- Use the typed `whatsapp`, `instagram` and `facebook` CLI commands for scripting; raw HTTP works from your own backend code.
- Be ready to act on the marked browser-only steps, since the agent cannot complete OAuth alone.
- Review the Snyk Fail finding and keep the minted gateway token out of any committed file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
