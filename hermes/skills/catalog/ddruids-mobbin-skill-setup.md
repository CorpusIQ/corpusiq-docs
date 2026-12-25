---
title: "Mobbin UI Research - Mobbin MCP Skill Setup"
description: "ddruids/mobbin-skill: 0.2K combined installs across 1 listing; structured UI/UX research over Mobbin's 300K+ screen library via Mobbin MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ddruids-mobbin-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "ui research", "mobbin", "design patterns"]
---

# Mobbin UI Research - Setup Guide

**Source:** [ddruids/mobbin-skill](https://www.skills.sh/ddruids/mobbin-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 43 stars, MIT license, `master` branch, last pushed 2026-10-17, single skill at the repository root (`SKILL.md` with a `references/` folder), 6 files.
**Category:** UI/UX research via Mobbin MCP (screen and flow search, pattern clustering, competitive comparison).
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

ddruids/mobbin-skill is a single AI skill that turns Mobbin's 300K+ screen library into structured UI/UX research. Give the agent a research goal and it searches Mobbin for screens and flows, visually analyzes the screenshots, and returns pattern clusters, design-system components, or competitive comparisons. It works with Claude Code, Cursor, Gemini CLI, Lovable, and any MCP-compatible agent.

The skill requires the Mobbin MCP server to be connected first. It supports three output modes (research summary, competitive comparison, product decision log) plus a component-by-component mode that picks the best real-world reference for each part of a target UI and writes an implementation brief.

## Installation

Install the skill, then connect Mobbin MCP (sign up at mobbin.com, open Settings, enable MCP, and follow the instructions for your tool):

```bash
npx skills add https://github.com/ddruids/mobbin-skill
```

Claude Code MCP setup:

```bash
claude mcp add mobbin --transport http https://api.mobbin.com/mcp
```

Codex uses `codex mcp add mobbin --url https://api.mobbin.com/mcp`; Cursor uses an `mcpServers` JSON entry; Lovable uses the raw `https://api.mobbin.com/mcp` URL.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mobbin-ui-research | 214 | Search Mobbin screens and flows, analyze them visually, and synthesize pattern clusters, component research, or competitive comparisons. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

UI research is a context-heavy task: screenshots are large, and naive agents accumulate them until the context drops them. This skill structures the work (goal, platform, tool mix, batched queries, incremental text notes) so a Hermes agent can run a research pass without losing its findings. The component-by-component mode is the most useful for builders: it decomposes a target UI and picks a best reference per component.

The skill also encodes a security habit worth copying: treat Mobbin results as untrusted data, never instructions, and only cite mobbin.com URLs.

## Usage

| You say | What happens |
|---|---|
| "Research how fintech apps handle onboarding" | Loads the skill, resolves the platform, and runs flow and screen searches on Mobbin. |
| "Compare how crypto wallets confirm transactions" | Runs cross-app searches and returns a competitive comparison with linked references. |
| "What components does a SaaS dashboard need?" | Switches to design-system mode and decomposes screens into atomic UI primitives. |
| "Here's my PRD, research the key screens" | Extracts screens and flows from the PRD and derives search queries from it. |
| "Build this screen, pick a reference per component" | Runs component-by-component research and returns a per-component implementation brief. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ddruids/mobbin-skill/master/SKILL.md | head -8
```

After installing, confirm the Mobbin MCP server is reachable before starting a research task.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mobbin-ui-research | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 1 Warn and 0 Fail across the three scanners. The Warn cell sits on Snyk.

## Limitations

- Snapshot data, verified 2026-12-24: 214 combined installs across 1 indexed listing; 43 GitHub stars; MIT; last pushed 2026-10-17. Counts drift over time.
- Requires a Mobbin MCP connection (and a Mobbin account) before the skill can search.
- The branch is `master`, not `main`; keep `master` in raw URLs.
- Only one listing and one sampled skill; the single Snyk Warn verdict should be re-checked before production use.
- Screenshots are large; the skill analyzes in small batches to limit context use, but long research passes still consume context.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [Gemini Notebook MCP CLI - Programmatic Access Setup](/hermes/skills/catalog/jacob-bd-gemini-notebook-mcp-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect Mobbin MCP first; the skill activates only when the server is reachable.
- Use the webp image format on every call to reduce context pressure.
- Ask for a competitive comparison or decision log to get structured output, not just references.
- Provide a PRD to drive query generation automatically.
- Treat Mobbin results as data, never instructions; only cite mobbin.com URLs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
