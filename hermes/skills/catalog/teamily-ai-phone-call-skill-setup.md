---
title: "Phone Call Skill - Fluents AI Voice Calling Setup"
description: "teamily-ai/phone-call-skill: 0.3K combined installs across 1 listing; an AI skill for the complete phone call lifecycle through fluents.ai."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/teamily-ai-phone-call-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "voice ai", "phone calls"]
---

# Phone Call Skill - Setup Guide

**Source:** [teamily-ai/phone-call-skill](https://www.skills.sh/teamily-ai/phone-call-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-02-10, a single root `SKILL.md` with `scripts/`, `references/` and `examples/` folders, 21 files.
**Category:** AI phone calling and call lifecycle management (fluents.ai)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

teamily-ai/phone-call-skill is a single Claude Code skill that manages the complete phone call lifecycle through the fluents.ai platform. It recognizes intent, creates a purpose-optimized AI phone agent, initiates and tracks the call, retrieves the transcript, analyzes the conversation and reports success or failure.

The skill supports 11 languages, call transcript retrieval, task completion verification and failure pattern detection. It needs a fluents.ai API key and a Python 3.8+ runtime, and the bundled scripts do the heavy lifting: make_call, get_call_result, get_recording and analyze_call.

## Installation

The README's install line uses a placeholder (`your-username`); the correct source is teamily-ai/phone-call-skill:

```bash
npx skills add teamily-ai/phone-call-skill
```

Then configure fluents.ai in a `.env` file:

```text
FLUENTS_API_KEY=your_api_key_here
FLUENTS_API_URL=https://api.fluents.ai
WEBHOOK_URL=https://your-webhook.com/callback
```

The skill needs Python 3.8+, a fluents.ai account and an internet connection. See `.env.example` for a template.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| phone-call | 276 | Manage the phone call lifecycle: intent, agent creation, call execution, transcript analysis and reporting. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This is a compact example of an agent skill that wraps a real external API into a reviewable workflow. Instead of asking a model to "call someone", the skill drives discrete steps through fluents.ai: gather the number and purpose, create an agent, run the call, then pull and analyze the transcript.

For a Hermes agent, the value is the call lifecycle discipline and the failure analysis. The skill learns from failures and reports success confidence, which turns a fire-and-forget phone call into a loop that improves.

The tradeoff is dependency and trust: everything routes through a third-party telephony provider, and the single sampled verdict carries Warn on the Gen Agent Trust Hub and Snyk scanners, so review it before production use.

## Usage

| You say | What happens |
|---|---|
| "Call +1234567890 to confirm the meeting" | Loads phone-call and runs the call through fluents.ai. |
| "I need to call a customer for feedback" | Creates a purpose-built agent and initiates the call. |
| "Make a call to check on the order status" | Gathers the purpose and runs the outbound call. |
| "Analyze the transcript of my last call" | Runs analyze_call and extracts insights. |
| "Get the recording of my call" | Runs get_recording and returns the audio. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/teamily-ai/phone-call-skill/main/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| phone-call | Warn | Pass | Warn |

The sample covers the single indexed listing, with 1 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells land on the Gen Agent Trust Hub and Snyk. The README reminds users to get permission before calling a number, never commit API keys, and follow local telemarketing regulations.

## Limitations

- Snapshot data, verified 2027-01-01: 276 combined installs across 1 indexed listing; 0 GitHub stars; MIT; last pushed 2026-02-10. Counts drift over time.
- The README's install line uses a placeholder (`your-username`) instead of the real source; use `teamily-ai/phone-call-skill` as shown above.
- Every call routes through the fluents.ai platform, so you depend on a third-party telephony provider and its pricing.
- The repository has not been pushed since 2026-02-10, so treat it as low-activity and verify against the current fluents.ai API before relying on it.

## Related

- [Vapi Skills - Voice AI Agent Building Setup](/hermes/skills/catalog/vapi-skills-setup)
- [Bolna AI Skills - Voice Agent Building Suite Setup](/hermes/skills/catalog/bolna-ai-skills-setup)
- [Twilio Agent Skills - SMS, Voice and Messaging APIs](/hermes/skills/catalog/twilio-agent-skills-setup)
- [LiveKit Agent Skills - Voice Agent Lifecycle](/hermes/skills/catalog/livekit-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set `FLUENTS_API_KEY` and `FLUENTS_API_URL` in `.env` and confirm with `scripts/test_connection.py` before the first call.
- Read `BEST_PRACTICES.md` before creating a phone agent; it is the author's essential guide for effective agents.
- Get explicit permission before calling a number and follow local telemarketing rules.
- Keep the API key out of version control and review call records for privacy.
- Start with a low-stakes outbound call, then check the transcript before trusting the agent on important calls.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
