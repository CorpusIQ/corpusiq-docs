---
title: "Bee Skill - Wearable AI Context and Memory Setup"
description: "bee-computer/bee-skill: 0.3K combined installs across 1 listing; real-time context and life history from the Bee wearable AI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bee-computer-bee-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "wearable ai", "memory", "context", "personal assistant"]
---

# Bee Skill - Setup Guide

**Source:** [bee-computer/bee-skill](https://www.skills.sh/bee-computer/bee-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 44 stars, no LICENSE file in the tree (the README states MIT), `main` branch, last pushed 2026-06-07, one skill at `bee-cli/SKILL.md`, 4 files.
**Category:** Wearable AI personal context and memory (real-time conversations, life history, search)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

bee-computer/bee-skill is the agent skill for Bee, a wearable AI that captures and transcribes the owner's conversations. The single skill (bee-cli) gives an agent real-time access to the last 10 hours of conversation context plus a searchable life history: personal facts, relationships, work, preferences, places and photos.

The skill is a thin wrapper over the Bee CLI, which requires an authenticated Bee session. All Bee data is end-to-end encrypted and accessed through authenticated API calls. The repository's tree has no LICENSE file, but the README states MIT, so treat licensing as a mismatch to confirm before reuse.

## Installation

Install the skill, then make sure the Bee CLI and an authenticated Bee account are in place:

```bash
npx skills add bee-computer/bee-skill
```

The Bee CLI is a separate install (see the bee-computer/bee-cli releases). After installing, ask the agent for the current context and it starts with "bee now" to pull the last 10 hours of conversations.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bee-cli | 348 | Real-time context and life history from the Bee wearable AI: conversations, facts, relationships, search. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent context dies with the session; Bee is a device that persists it in the background and hands it back on demand. For a Hermes agent, the skill closes the gap between "what was just discussed" and "what the model actually knows": a "bee now" lookup returns the last 10 hours of utterances, and the life-history search answers who, what and when questions without a fresh interview each time.

The value is concentration of context: preferences, relationships, voice memos and past discussions live in one searchable store, so an agent can personalize answers instead of asking the user to re-explain their life. The skill's scope is intentionally narrow (it delegates command detail to the Bee CLI), which keeps the wrapper small and the data access authenticated and encrypted.

## Usage

| You say | What happens |
|---|---|
| "What was I just talking about?" | bee-cli pulls recent conversations with full utterance transcripts. |
| "Who is John and how do I know him?" | bee-cli searches the life history for relationships and context. |
| "Summarize the meeting that just ended" | bee-cli reads back the recent conversation with the relevant detail. |
| "What have I been working on this week?" | bee-cli searches past conversations, daily summaries and facts. |
| "What restaurant did Mike recommend?" | bee-cli searches conversation history for the specific mention. |
| "Manage my todos and facts" | bee-cli reads and updates the stored facts and todos. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bee-computer/bee-skill/main/bee-cli/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and that `bee now` returns recent conversation context (an authenticated Bee session is required).

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bee-cli | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell sits in Snyk. The skill itself accesses Bee data only through authenticated API calls, and the vendor states all data is end-to-end encrypted.

## Limitations

- Snapshot data, verified 2027-01-02: 348 combined installs across 1 indexed listing; 44 GitHub stars; no LICENSE file (README states MIT); last pushed 2026-06-07. Counts drift over time.
- The repository tree has no LICENSE file while the README states MIT, so confirm the license with the vendor before redistributing the skill content.
- The skill requires the Bee CLI and an authenticated Bee account; it is not useful without the device or an active session.
- The skill surfaces highly personal data (conversations, relationships, locations), so treat its output as sensitive in any agent context.
- The repository has not been pushed since June 2026, so the skill is stable but not actively maintained.

## Related

- [AgentMemory Setup - Persistent Memory for Hermes Agents](/hermes/skills/catalog/agentmemory-setup)
- [claude-mem - Persistent Memory for Coding Agents Setup](/hermes/skills/catalog/claude-mem-setup)
- [Basic Memory Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/basic-memory-skills-setup)
- [ai-memory - Cross-Agent Long-Term Memory Setup](/hermes/skills/catalog/akitaonrails-ai-memory-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every session with "bee now" for the last 10 hours of context before answering questions.
- Use the life-history search for "who" and "when" questions instead of asking the user to repeat themselves.
- Keep the Bee data encrypted and access it only through the authenticated CLI, never by scraping or copying it.
- Pair Bee context with durable memory for facts that should outlive the conversation.
- Confirm the license ambiguity before reusing any of the skill's own content.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
