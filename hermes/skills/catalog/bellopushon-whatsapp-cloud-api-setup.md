---
title: "WhatsApp Cloud API - Messaging Integration Skill Setup"
description: "bellopushon/whatsapp-cloud-api: 0.8K combined installs; a WhatsApp Cloud API reference skill for messages, webhooks, templates, and media."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bellopushon-whatsapp-cloud-api-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "whatsapp", "cloud api", "messaging", "webhooks"]
---

# WhatsApp Cloud API - Setup Guide

**Source:** [bellopushon/whatsapp-cloud-api](https://www.skills.sh/bellopushon/whatsapp-cloud-api) via skills.sh - 0.8K combined installs across 1 indexed listing; surfaced in the December 10, 2026 sweep

**GitHub:** [bellopushon/whatsapp-cloud-api](https://github.com/bellopushon/whatsapp-cloud-api), 15 stars, MIT, branch main, last pushed 2026-07-01, not archived. One SKILL.md at skills/whatsapp-cloud-api/SKILL.md backed by ten reference files.

**Category:** Messaging integration: the WhatsApp Cloud API and the Meta WhatsApp Business Platform.

**Quality Tier:** 🟡 Beta. One listing sampled: Gen Agent Trust Hub Pass, Socket Pass, Snyk Warn; MIT licensed and actively laid out, with a single unverified Warn to review.

This skill is a compact, agent-readable reference for the WhatsApp Cloud API. It packs the surface an integration actually touches into one SKILL.md plus ten topic references: sending text, media, templates, and interactive messages; receiving webhooks; managing the conversation lifecycle and phone numbers; and handling error codes. It is aimed at an agent that is building or debugging a WhatsApp integration rather than an end user, so the content is endpoint and payload shaped rather than tutorial shaped. The ten reference files let an agent pull only the section it needs (MEDIA, TEMPLATES, WEBHOOKS, ERROR-CODES, and so on) instead of loading the whole API in one block.

## Installation

The repository ships one skill under `skills/whatsapp-cloud-api/`. Install it through skills.sh or copy the directory into your agent's skills path:

```bash
npx skills add bellopushon/whatsapp-cloud-api
```

The SKILL.md body carries the platform reference; the `references/` directory holds the per-topic detail (CONVERSATIONS, MESSAGING, MEDIA, TEMPLATES, INTERACTIVE, WEBHOOKS, PHONE-NUMBERS, ERROR-CODES, COEXISTENCE).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| whatsapp-cloud-api | 828 | Building WhatsApp messaging integrations: sending text, media, templates, and interactive messages, receiving webhooks, and handling conversation lifecycle, phone numbers, and error codes. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

WhatsApp Cloud API work is error-prone in exactly the places an agent tends to be vague: message payload shapes, webhook verification, template approval rules, and error codes that change the retry behavior. This skill front-loads that detail so an agent building a messaging integration starts from the correct request and response shapes instead of approximating them. The split into ten references is the useful design choice: a task about sending media loads MEDIA; a task about a failing webhook loads WEBHOOKS and ERROR-CODES, keeping the context focused. For an operator wiring agent-driven customer messaging, that grounding reduces the round trips spent correcting malformed calls.

## Usage

| You say | What happens |
|---|---|
| Send a WhatsApp message with the new template | Loads the template send path and payload shape. |
| Why is my WhatsApp webhook failing verification | Loads WEBHOOKS and ERROR-CODES to check the challenge and signature handling. |
| Reply to a customer with a media attachment | Loads MEDIA for upload and send. |
| Set up an interactive button message | Loads INTERACTIVE for reply-button and list payloads. |
| Manage the phone number registration | Loads PHONE-NUMBERS for the registration flow. |
| What does error code 131030 mean | Loads ERROR-CODES with the meaning and retry guidance. |

## Verification

```bash
ls skills/whatsapp-cloud-api/references
curl -sL https://raw.githubusercontent.com/bellopushon/whatsapp-cloud-api/main/skills/whatsapp-cloud-api/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-10). The references directory holds ten topic files alongside the main SKILL.md.

## Security

skills.sh verdict for the single listing (verified 2026-12-10); re-check the skill's security page on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| whatsapp-cloud-api | Pass | Pass | Warn |

One of one listings sampled carries a real verdict. Snyk reports Warn; Gen Agent Trust Hub and Socket both Pass.

## Limitations

- Snapshot data, verified 2026-12-10: 828 combined installs across 1 indexed listing; 15 GitHub stars; MIT; last pushed 2026-07-01. Counts drift over time.
- A single Snyk Warn is the only non-Pass verdict; it is unverified beyond the headline, so review the Snyk report before production use.
- The reference tracks the Meta WhatsApp Business Platform API as of mid-2026; Meta changes payload and policy details, so confirm against the live docs for anything rate or policy sensitive.
- The skill is a reference, not an SDK; an agent still needs credentials, a registered phone number, and a webhook endpoint to do real work.

## Related

- [Hermes WhatsApp Secretary - Setup Guide](/hermes/skills/catalog/hermes-whatsapp-secretary-setup/)
- [AgentMail Skills - Agent-Native Email Setup](/hermes/skills/catalog/agentmail-skills-setup/)
- [Agent Slack Skills - Slack API for Agent Setup](/hermes/skills/catalog/agent-slack-skills-setup/)
- [iMessage - Agent Messaging Setup](/hermes/skills/catalog/imessage-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load only the reference file a task needs; the ten-file split exists so the agent does not carry the whole API at once.
- Check ERROR-CODES before deciding to retry a failed send, since some codes are terminal and retrying them only adds load.
- Template messages need prior approval; verify the template state in the Business Manager before debugging the send call.
- Keep webhook signature verification in the integration from day one; deleting it to make tests pass is the usual source of a later incident.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
