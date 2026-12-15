---
title: "Maximem Synap SDK - Agent Memory Layer Setup"
description: "vaibhav0806/maximem_synap_sdk: 1.3K combined installs across 2 listings; a memory layer SDK with a synap skill for AI agent memory."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vaibhav0806-maximem-synap-sdk-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "agent memory", "memory layer", "sdk"]
---

# Maximem Synap SDK - Setup Guide

**Source:** [vaibhav0806/maximem_synap_sdk](https://www.skills.sh/vaibhav0806/maximem_synap_sdk) via skills.sh - 1.3K combined installs across 2 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 0 stars, Apache-2.0, `main` branch, last pushed 2026-07-13, an SDK monorepo with `packages/integrations/` framework connectors, `packages/sdks/` and a `skills/` directory
**Category:** Agent memory layer / SDK
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

`vaibhav0806/maximem_synap_sdk` is the open-source SDK surface for Maximem Synap, a managed memory layer for AI agents. The repo ships Python and JavaScript SDKs plus drop-in integration packages for LangChain, LangGraph, LlamaIndex, CrewAI, AutoGen, Google ADK, OpenAI Agents, Semantic Kernel, Haystack and Pydantic AI. The README pitches Synap as the number one system on LongMemEval (92%) and LoCoMo (93.2%) with sub-15ms anticipatory retrieval; those are the README's own benchmark claims, not independently verified here.

Two agent skills live under `skills/`: synap (1,267 installs) and synap-codex (1 install). Both carry the same SKILL.md description, teaching a coding agent how to wire the memory layer into a codebase, from SDK setup and multi-tenant scoping to ingestion and retrieval.

## Installation

The README documents the SDK install first; the memory engine runs as a hosted Maximem cloud service, so an API key is required and there is nothing to self-host:

```bash
# Python
pip install maximem-synap

# JavaScript / TypeScript
npm install @maximem/synap-js-sdk
```

Framework integrations are separate installable packages (for example `pip install maximem-synap-langchain` or `pip install maximem-synap-crewai`). The skills themselves live at `skills/synap/` and `skills/synap-codex/`; the README points at the synap skill but does not document a skill-install command, so the generic skills.sh form applies:

```bash
npx skills add vaibhav0806/maximem_synap_sdk
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| synap | 1,267 | Add persistent, structured long-term memory to AI agents; covers SDK setup, scoping (User/Customer/Client), ingestion, retrieval and one drop-in package per framework. |
| synap-codex | 1 | Codex-oriented copy of the same memory skill; identical SDK setup, scoping, ingestion and retrieval coverage. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

This suite turns agent memory into a callable, named capability instead of a research task. A Hermes agent that needs cross-session memory can invoke one skill and get a working SDK wiring path plus the right drop-in package for the host framework, rather than re-deriving the API surface.

The framework coverage is the differentiator: LangChain, CrewAI, LlamaIndex, AutoGen, OpenAI Agents and more are all first-class integration targets, so the memory layer is not tied to one stack. For builders, the interesting pattern is the multi-tenant scoping hierarchy (client, customer, user, conversation) that one fetch call merges in parallel, which matters for B2B agents that serve many users.

Note the boundary: only the SDKs and integrations are open source; the memory engine is a hosted cloud service with an API key, so adopting this means a dependency on Maximem's platform rather than a self-hosted store.

## Usage

| You say | What happens |
|---|---|
| "Give my agent persistent memory across sessions" | The synap skill wires the SDK, configures scoping and sets up ingestion and retrieval. |
| "Add memory to my LangChain agent" | The skill points at maximem-synap-langchain and the SynapChatMessageHistory class. |
| "Add memory to my CrewAI crew" | The skill points at maximem-synap-crewai and the SynapStorageBackend. |
| "I want the JavaScript SDK" | The skill covers @maximem/synap-js-sdk and the createClient flow. |
| "Record a message and fetch context later" | The skill's example shows record_message then a later fetch returning the formatted context. |

## Verification

Probe the skills before installing. Both SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/vaibhav0806/maximem_synap_sdk/main/skills/synap/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/vaibhav0806/maximem_synap_sdk/main/skills/synap-codex/SKILL.md | head -12
```

Skills live under `skills/<name>/SKILL.md` with parallel `reference/` and `examples/` trees. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| synap | Pass | Pass | Fail |
| synap-codex | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. synap carries a Snyk Fail, so review that skill closely before production use.

## Limitations

- Snapshot data, verified 2026-12-15: 1,268 combined installs across 2 indexed listings; 0 GitHub stars; Apache-2.0; last pushed 2026-07-13. Counts drift over time.
- Only the SDKs and integrations are open source; the memory engine runs as a hosted Maximem cloud service and requires an API key.
- The repository has not been pushed since 2026-07-13, so the suite is stable but not under active development.
- The benchmark figures (92% LongMemEval, 93.2% LoCoMo) are vendor README claims and are not independently verified.
- synap-codex is a mirror of synap with an identical SKILL.md description, so the two listings add little beyond the primary skill.

## Related

- [AgentMemory Setup - Persistent Memory for Hermes Agents](/hermes/skills/catalog/agentmemory-setup)
- [Hermes Advanced Memory - Setup Guide](/hermes/skills/catalog/hermes-advanced-memory-setup)
- [LangChain Agent Skills](/hermes/skills/catalog/langchain-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Get the API key before installing; every integration in the README's quickstart needs one.
- Pick the drop-in package for your framework instead of wiring the raw SDK by hand.
- Read the Requirements section: Python 3.9+ for the Python SDK, Node 18+ for the JavaScript SDK.
- Prefer the synap skill over synap-codex; the latter is an identical copy for Codex-oriented agents.
- The multi-tenant scoping (client, customer, user, conversation) is the feature to study if you serve many users.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
