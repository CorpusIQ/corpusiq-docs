---
title: "Arcjet - Edge Security Skills Setup"
description: "arcjet/skills: 1,916 combined installs across 13 indexed listings of application security skills for rate limiting, bots, and abuse prevention."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/arcjet-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "application security", "rate limiting", "bot protection"]
---

# Arcjet - Edge Security Skills Setup

**Source:** [arcjet/skills](https://www.skills.sh/arcjet/skills) via skills.sh - 1,916 combined installs across 13 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [arcjet/skills](https://github.com/arcjet/skills), 6 stars, Apache-2.0 license, branch main, last pushed 2026-12-01, not archived. The main arcjet/SKILL.md sits at the repo root with references/ for guards, requests, MCP and the CLI, and nine integrate-arcjet-guard SKILL.md files cover per-framework adapters.

**Category:** Application security at the edge - rate limits, bot detection, prompt injection and abuse prevention.

**Quality Tier:** 🟡 Yellow. 10 of 13 skills sampled: 22 Pass, 8 Warn, 0 Fail verdicts across the three scanners. Snyk returned Warn on eight sampled skills and Pass on the other two; Gen Agent Trust Hub and Socket were Pass throughout.

Arcjet Skills turns a coding agent into an Arcjet security expert. Arcjet is a runtime security platform that ships with your code, and these skills teach an agent to add protection to HTTP routes, AI agent tool calls, MCP servers, background jobs and queue workers. Coverage spans rate limiting, bot detection, email validation, prompt injection detection, sensitive information blocking (including Rampart NER), content moderation, and abuse prevention, in JavaScript/TypeScript, Python and Go.

The core arcjet skill holds shared fundamentals and routes to adapter skills. Official Python adapters (LangChain, CrewAI, OpenAI Agents, Claude Agent SDK, Claude Managed Agents, Strands Agents, Google ADK) each get a dedicated integrate-arcjet-guard skill, as do Cloudflare Think and Microsoft Agent Framework for Go. JS Guard adapters ship as per-adapter reference files inside the arcjet skill, so the agent loads fundamentals plus exactly one adapter rather than the whole reference set. The credibility mechanism is fail-closed decisions: a guard returns a DENY that blocks or substitutes a tool call, and decisions can be verified through the Arcjet CLI, MCP server and Console.

## Installation

```bash
npx skills add arcjet/skills
```

The same skill is also bundled by the Arcjet plugin as a slash command for Claude Code and Cursor; the direct npx install stays portable across any agentskills.io-compatible client.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| arcjet | 791 | Core protection across routes, tool calls, MCP servers and queue workers |
| integrate-arcjet-guard-openai-agents-py | 131 | Guard OpenAI Agents Python tools with guard_tool |
| integrate-arcjet-guard-crewai | 130 | Register CrewAI PRE_TOOL_CALL hooks or wrap a BaseTool |
| integrate-arcjet-guard-claude-agent-sdk-py | 130 | Guard @tool and hooks in the Python Claude Agent SDK |
| integrate-arcjet-guard-strands-agents-py | 128 | Guard @tool and BeforeToolCallEvent in Strands Agents |
| integrate-arcjet-guard-claude-managed-agents-py | 128 | Screen user.message and gate custom tools in hosted sessions |
| integrate-arcjet-guard-langchain-py | 127 | Wrap a BaseTool or add ArcjetMiddleware on create_agent |
| integrate-arcjet-guard-agent-framework-go | 103 | Guard functools and MCP tools in Microsoft Agent Framework for Go |
| integrate-arcjet-guard-cloudflare-think | 93 | Delegate beforeToolCall to guardHooks in Cloudflare Think |
| integrate-arcjet-guard-google-adk-py | 91 | Assign guard_tool and guard_plugin in Python Google ADK |
| add-guard-protection | 50 | Add a Guard to an existing agent or service |
| protect-route | 7 | Protect a single HTTP route with Arcjet |

The table lists the top 12 of 13 indexed listings; add-ai-protection (7 installs) also ships.

## Why This Matters for Hermes Agents

A Hermes agent that writes an endpoint or an agent tool can leave it exposed to bots, prompt injection and abuse without realising it. These skills let Hermes add protection at the edge - rate limit a route, block bots, screen inbound prompts, and gate tool calls - using the exact adapter for the framework in play. The pack fits the security-hardening lane of a Hermes workflow: when a user asks to "protect my API" or "rate limit tool calls," Hermes loads the arcjet skill and the matching integrate-arcjet-guard adapter, then edits code with the right guard hooks. The verifiable property is the fail-closed decision: a guard returns DENY that substitutes or blocks the tool call, and the agent can confirm the decision through the Arcjet CLI or Console rather than trusting the edit alone.

## Usage

| You say | What happens |
|---|---|
| "Protect my API from bots" | Hermes loads arcjet and adds rate limiting and bot detection to the route handlers |
| "Rate limit the tool calls in this CrewAI agent" | Hermes loads integrate-arcjet-guard-crewai and registers PRE_TOOL_CALL hooks |
| "Block prompt injection on this LangChain agent" | Hermes loads integrate-arcjet-guard-langchain-py and wraps the tool or adds ArcjetMiddleware |
| "Secure my endpoint" | Hermes loads arcjet and picks the protection for the framework in use |
| "Add Arcjet to this Go agent" | Hermes loads integrate-arcjet-guard-agent-framework-go and guards the functools |
| "Screen inbound messages on hosted Claude sessions" | Hermes loads integrate-arcjet-guard-claude-managed-agents-py and gates on guard_events |

## Verification

```bash
ls ~/.claude/skills | grep -i arcjet
curl -s https://raw.githubusercontent.com/arcjet/skills/main/arcjet/SKILL.md | head -20
npx @arcjet/cli --help
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| arcjet | Pass | Pass | Warn |
| integrate-arcjet-guard-openai-agents-py | Pass | Pass | Warn |
| integrate-arcjet-guard-crewai | Pass | Pass | Warn |
| integrate-arcjet-guard-claude-agent-sdk-py | Pass | Pass | Warn |
| integrate-arcjet-guard-strands-agents-py | Pass | Pass | Warn |
| integrate-arcjet-guard-claude-managed-agents-py | Pass | Pass | Warn |
| integrate-arcjet-guard-langchain-py | Pass | Pass | Pass |
| integrate-arcjet-guard-agent-framework-go | Pass | Pass | Pass |
| integrate-arcjet-guard-cloudflare-think | Pass | Pass | Warn |
| integrate-arcjet-guard-google-adk-py | Pass | Pass | Warn |

22 Pass, 8 Warn and 0 Fail cells across 30 sampled cells; eight Snyk Warns and no Fails make this a broadly safe pack with a recurring Snyk flag to review per adapter.

## Limitations

- Snapshot data, verified 2026-12-04: 1,916 combined installs across 13 indexed listings; 6 GitHub stars; Apache-2.0 license; last pushed 2026-12-01. Counts drift over time.
- Three indexed listings (add-guard-protection, protect-route, add-ai-protection) are eval-only and do not ship their own SKILL.md in the tree.
- Guard decisions need an Arcjet account and API key to be enforced at runtime; the skills only write the integration code.
- The JS Guard adapters are per-adapter reference files, so an agent must load fundamentals plus exactly one adapter rather than the whole set at once.

## Related

- [Guard Skills - Code Safety Review Pack](/hermes/skills/catalog/guard-skills-setup) - a code-safety review pack that complements Arcjet's runtime protections
- [Ghost Security Skills - AppSec Agent Plugin Setup](/hermes/skills/catalog/ghostsecurity-skills-setup) - another AppSec agent plugin for security-aware coding
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup) - OWASP AI agent security guidance that pairs with Arcjet's guard skills
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the core arcjet skill first; the integrate-arcjet-guard adapters build on its fundamentals.
- Cheapest verification: curl the raw arcjet SKILL.md at the main branch and confirm the frontmatter renders.
- Expect a Snyk Warn on eight of ten sampled skills; re-check the skills.sh security pages per adapter before production use.
- Load fundamentals plus exactly one JS Guard adapter reference; loading the whole guards_js set wastes context.
- Guard decisions fail closed, so test the DENY path on a throwaway route before wiring it into a live tool.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
