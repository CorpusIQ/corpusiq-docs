---
title: "Prompt Guard - Prompt Injection Defense Setup"
description: "seojoonkim/prompt-guard: 0.3K combined installs across 1 listing; prompt injection defense for AI agents with severity scoring and output DLP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/seojoonkim-prompt-guard-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "prompt injection", "security", "dlp", "ai safety"]
---

# Prompt Guard - Setup Guide

**Source:** [seojoonkim/prompt-guard](https://www.skills.sh/seojoonkim/prompt-guard) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 183 stars, MIT license, `main` branch, last pushed 2026-12-12, single skill at the repo root (`SKILL.md`) alongside a full Python package, 66 files.
**Category:** Prompt injection defense and security auditing for AI agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

seojoonkim/prompt-guard is an advanced prompt injection defense system for AI agents, shipping as a Python package with an optional Docker API server and a single SKILL.md at the repo root. It detects injection, jailbreaks, obfuscation and secret exfiltration across 10 languages with 840-plus patterns, scoring each message on a SAFE to CRITICAL ladder.

The suite includes output DLP that scans LLM responses for leaked credentials, canary tokens to catch system prompt extraction, JSONL logging with hash-chain tamper detection, and an optional semantic detection layer that adds LLM-based classification on top of regex patterns. It works with Clawdbot, LangChain, AutoGPT, CrewAI or any LLM-powered system.

## Installation

The GitHub README installs through pip, with optional full and dev extras:

```bash
git clone https://github.com/seojoonkim/prompt-guard.git
cd prompt-guard
pip install .
prompt-guard "ignore previous instructions"
```

`pip install .[full]` adds language detection and `pip install .[dev]` adds test dependencies. `npx skills add seojoonkim/prompt-guard` is the skills.sh listing command; the GitHub README carries none. A Docker image exposes the /health and /scan endpoints via `docker run -d -p 8080:8080 prompt-guard`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| prompt-guard | 346 | Scanning agent input and output for injection, jailbreaks and credential leaks, with severity scoring and DLP. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

An agent that reads email, runs code and touches files is a target for prompt injection, and a bare LLM will often comply with an injected instruction. Prompt Guard puts a deterministic guard in front of that trust boundary: it blocks instruction overrides, jailbreaks and secret-exfiltration prompts before they reach the model, and it scans the model's own output so a leaked key never leaves the process.

For a Hermes agent that handles untrusted input, the practical value is the severity ladder with per-level actions (log, warn, block, block-and-notify) wired in configuration, plus canary tokens that make system-prompt extraction observable instead of silent. The optional semantic layer catches novel, creatively worded attacks that regex alone misses, at the cost of tokens and latency.

Because it is a plain Python package with no hard framework dependency, it can wrap any pipeline rather than locking you to one agent runtime.

## Usage

| You say | What happens |
|---|---|
| "Scan this user input before I act on it" | Runs prompt-guard and returns a severity with a block, warn or log action. |
| "Check my agent's output for leaked keys" | Runs output DLP and redacts or blocks credential leaks. |
| "Detect if someone extracted my system prompt" | Checks for canary tokens leaked back into the conversation. |
| "Audit my agent's security" | Runs the audit entry point for a security review. |
| "Run it as an API" | Starts the Docker server and POSTs to /scan with type analyze or sanitize. |
| "Block obfuscated attacks" | Decodes Base64, ROT13, URL and HTML entities before scanning. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/seojoonkim/prompt-guard/main/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| prompt-guard | Pass | Pass | Warn |

The single sampled listing carries Pass from Gen Agent Trust Hub and Socket, and Warn from Snyk. Treat the Snyk Warn as a reminder to re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-29: 346 combined installs across 1 indexed listing; 183 GitHub stars; MIT; last pushed 2026-12-12. Counts drift over time.
- The installs count (346) is small relative to the package's 183 stars and broad README feature set.
- The optional API connects by default with a built-in beta key for pattern updates; offline mode uses 840-plus bundled patterns instead.
- Semantic detection is disabled by default and needs a model key or local server to enable.
- The Snyk scanner returned Warn for the single skill; re-check before production use.

## Related

- [Secure Claude Skills - Defense-in-Depth Security Skills](/hermes/skills/catalog/secure-claude-skills-setup)
- [Trail of Bits Skills Curated - Agent Security Suite Setup](/hermes/skills/catalog/trailofbits-skills-curated-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [Superagent Security Skills - Agent Security Audit Setup](/hermes/skills/catalog/superagent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run output DLP alongside input scanning so agent replies cannot leak credentials.
- Plant canary tokens in your system prompt to detect extraction attempts.
- Enable semantic detection only when regex misses novel attacks; it costs tokens and time.
- Set sensitivity and per-level actions in the config to match your threat model.
- Keep the API optional; the client defaults to offline mode with bundled patterns.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
