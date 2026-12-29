---
title: "Bolna AI Skills - Voice Agent Building Suite Setup"
description: "bolna-ai/skills: 1.5K combined installs across 30 listings; official skills for building and operating Bolna voice agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bolna-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "voice ai", "voice agents", "telephony"]
---

# Bolna AI Skills - Setup Guide

**Source:** [bolna-ai/skills](https://www.skills.sh/bolna-ai/skills) via skills.sh - 1.5K combined installs across 30 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-12-04, one skill per top-level folder (SKILL.md plus scripts, references and assets), 113 files.
**Category:** Voice AI agents (build, deploy, call, monitor and compliance for the Bolna voice platform)
**Quality Tier:** 🟠 Orange. 20 of 30 sampled skills, 3 scanners each: 46 Pass, 12 Warn, 2 Fail.

bolna-ai/skills is the official skills collection for Bolna Voice AI: one command teaches Claude Code, Cursor, Codex or any Agent Skills host to build, deploy and operate production voice agents. The suite covers agent creation, outbound calling and batch campaigns, inbound and SIP trunk setup, webhooks, RAG knowledge bases, compliance and debugging, with each skill carrying its own scripts and reference files.

The skills tell an assistant what to do; the Bolna MCP server lets it act in your account, with a REST API fallback. Thirty listings are indexed on skills.sh, and the repository ships a matching skill per top-level folder.

## Installation

Install every skill, a single skill by name, or target one agent:

```bash
npx skills add bolna-ai/skills
npx skills add bolna-ai/skills --skill create-agent
npx skills add bolna-ai/skills -a claude-code
```

Then export your API key from the Bolna dashboard:

```bash
export BOLNA_API_KEY="..."
```

Skills describe what to do; connect the Bolna MCP server to let them act in your account, or they fall back to the REST API without it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-agent | 81 | Build a Bolna v2 voice agent end to end: system prompt, welcome message, LLM, voice, transcriber, telephony, latency, guardrails, knowledge bases and tools. |
| get-executions | 79 | Fetch call executions, raw logs, transcripts, recordings, costs, statuses and hangup details for debugging, analytics or CRM sync. |
| debug-bolna-calls | 79 | Diagnose a call from its execution ID or a symptom and report the cause, the evidence and the exact agent field to change. |
| bolna-graph-agents | 78 | Design node-based voice flows with LLM, expression and event edges, static nodes, RAG and real-time event injection. |
| setup-inbound | 78 | Wire a voice agent to answer inbound calls, with IVR menus, caller identification and multilingual auto-switching. |
| setup-webhook | 77 | Configure webhooks for real-time call status and execution updates for CRM sync and post-call automation. |
| setup-tools | 77 | Add function tools so an agent can transfer, fetch or post via HTTP, book Cal.com slots or capture DTMF during a call. |
| setup-api-key | 77 | Generate, store and verify the BOLNA_API_KEY and check wallet and concurrency with the user API. |
| manage-subaccounts | 77 | Create and manage enterprise sub-accounts with isolated workspaces and per-tenant usage reporting. |
| manage-phone-numbers | 77 | Search, buy and list Bolna-hosted DIDs for the US and India, including Indian compliance prerequisites. |
| manage-agents | 77 | List, patch, update, delete and stop queued calls for v2 voice agents. |
| make-call | 77 | Initiate, schedule, personalize, retry and stop outbound voice calls, including callbacks and dynamic variables. |
| create-knowledgebase | 77 | Create and manage knowledge bases from PDFs or URLs for RAG over FAQs, policies and product docs. |
| add-provider | 77 | Add, list and remove providers for telephony, LLM, speech-to-text and text-to-speech services. |
| manage-violations | 76 | List call violations, inspect details and submit evidence files for compliance review. |
| create-batch | 76 | Create, schedule, monitor, stop and delete CSV-driven batch calling campaigns with per-recipient variables. |

The remaining 14 indexed listings range from 1 to 75 installs.

## Why This Matters for Hermes Agents

Voice agents are multi-step systems, and the failure modes (long silences, interrupts, wrong caller context, hangups) are hard to debug from logs alone. This suite turns each operating task into a small, script-backed skill, so a Hermes agent can build a Hindi appointment-booking agent or debug a failed call from its execution ID instead of improvising Bolna API calls.

The skills are grounded: each carries runnable Python scripts and reference files (provider matrix, call statuses, hangup codes) rather than prose alone. Compliance is first-class, with disposition extraction, violation review and India-specific DLT and calling-hours guidance, which matters for builders shipping voice at scale.

## Usage

| You say | What happens |
|---|---|
| "Create a Hindi voice agent for appointment booking" | Loads create-agent and builds the agent with the current v2 API, voice, telephony and guardrails. |
| "Place a test call to +91..." | Loads make-call and schedules or places the call with dynamic variables. |
| "My Bolna call has a long silence before each response" | Loads debug-bolna-calls and names the cause and the field to change. |
| "Upload leads.csv as a batch campaign" | Loads create-batch and schedules and monitors the campaign. |
| "Set up an inbound IVR for sales, support and billing" | Loads setup-inbound and wires IVR menus and routing. |
| "Add post-call dispositions for lead quality" | Loads create-disposition and pulls typed outcomes from every transcript. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bolna-ai/skills/main/create-agent/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/bolna-ai/skills/main/setup-api-key/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and that the BOLNA_API_KEY is exported before any live call action.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-agent | Pass | Pass | Warn |
| get-executions | Pass | Pass | Warn |
| debug-bolna-calls | Pass | Pass | Warn |
| bolna-graph-agents | Pass | Pass | Warn |
| setup-inbound | Pass | Warn | Warn |
| setup-webhook | Pass | Pass | Warn |
| setup-tools | Pass | Pass | Fail |
| setup-api-key | Pass | Pass | Pass |
| manage-subaccounts | Pass | Pass | Pass |
| manage-phone-numbers | Pass | Pass | Warn |
| manage-agents | Pass | Pass | Warn |
| make-call | Pass | Pass | Pass |
| create-knowledgebase | Pass | Pass | Warn |
| add-provider | Pass | Pass | Pass |
| manage-violations | Pass | Pass | Warn |
| create-batch | Pass | Pass | Pass |
| setup-sip-trunk | Pass | Pass | Fail |
| create-disposition | Pass | Pass | Pass |
| bolna-voice-prompt | Pass | Pass | Pass |
| prompt-writing | Pass | Pass | Warn |

The sample covers 20 of 30 indexed listings, with 46 Pass, 12 Warn and 2 Fail across the three scanners. The two Fail cells land on setup-tools and setup-sip-trunk (Snyk). The other 10 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 1,532 combined installs across 30 indexed listings; 5 GitHub stars; MIT; last pushed 2026-12-04. Counts drift over time.
- Only 20 of the 30 indexed listings carry a sampled verdict above; the other 10 are unreviewed here.
- Live actions need a Bolna account and a BOLNA_API_KEY; the skills call the MCP server or REST API.
- Sub-account management is an enterprise feature that requires org admin access.
- The prompt-writing skill outputs a strict sectioned structure that is not optional when drafting voice prompts.

## Related

- [Vapi Skills - Voice AI Agent Building Setup](/hermes/skills/catalog/vapi-skills-setup)
- [LiveKit Agent Skills - Voice Agent Lifecycle](/hermes/skills/catalog/livekit-agent-skills-setup)
- [Deepgram Skills - Speech and Voice Agent Suite](/hermes/skills/catalog/deepgram-skills-setup)
- [Twilio Agent Skills - SMS, Voice and Messaging APIs](/hermes/skills/catalog/twilio-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill with `--skill <name>` to keep the skill list short and routing reliable.
- Export BOLNA_API_KEY before the first run so the bundled scripts can act on your account.
- Pair skills with the Bolna MCP server for read and write tools, or they fall back to the REST API.
- Pass an execution ID to debug-bolna-calls rather than describing only the symptom.
- Run create-disposition on transcripts to get typed outcomes you can route on.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
