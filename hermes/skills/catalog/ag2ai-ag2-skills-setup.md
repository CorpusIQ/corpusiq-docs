---
title: "AG2 Skills - Multi-Agent Framework Developer Setup"
description: "Setup guide for ag2ai/ag2-skills: 1.8K combined installs across 27 listings; AG2 framework skills for tools, networks, memory and eval."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ag2ai-ag2-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "ag2", "multi-agent", "python framework"]
---

# AG2 Skills - Multi-Agent Framework Developer Setup

**Source:** [ag2ai/ag2-skills](https://www.skills.sh/ag2ai/ag2-skills) via skills.sh - 1.8K combined installs across 27 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 12 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-10. Skills live at `skills/<name>/SKILL.md` with optional `scripts/`, `references/` and `assets/` helpers, and each ships a matching `skills/<name>.zip` for claude.ai upload.

**Category:** AG2 multi-agent framework developer skills

**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

ag2ai/ag2-skills documents the AG2 Python agent framework, the `ag2` namespace rather than AG2 Classic's `autogen`. The suite is a map of the framework's surface: custom and built-in tools, structured output, multimodal input, memory, subagent delegation, human-in-the-loop, telemetry, testing, evaluation and the multi-agent network stack.

Every SKILL.md records the AG2 version it targets in `metadata.ag2_version`, and the collection is verified against ag2 1.4.1, pinned in `COMPATIBILITY.json`. Each AG2 bump ships as a tagged release named `ag2-<version>` with all skill zips attached, so you can install from an older release to match an older AG2.

## Installation

Install the whole collection with the skills CLI:

```bash
npx skills add ag2ai/ag2-skills
```

Or a single skill by appending `@<skill-name>`:

```bash
npx skills add ag2ai/ag2-skills@ag2-quickstart
```

Manual install for Claude Code:

```bash
git clone https://github.com/ag2ai/ag2-skills.git
cp -r ag2-skills/skills/ag2-overview ~/.claude/skills/
cp -r ag2-skills/skills/ag2-quickstart ~/.claude/skills/
```

For claude.ai, upload the skill's `.zip` from `skills/` in the project's Skills settings, or paste the contents of `SKILL.md`. AG2 agents can load a local skills directory through the built-in Skills toolkit (see ag2-use-builtin-tools).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ag2-subagent-delegation | 77 | Delegate work from one agent to explicit worker agents via Agent.as_tool() and subagent tools. |
| ag2-quickstart | 77 | Build a minimal AG2 Agent end to end and run the multi-turn reply.ask() pattern. |
| ag2-knowledge-and-memory | 76 | Persist agent memory across runs and shape per-turn context with assembly policies. |
| ag2-hitl | 76 | Pause an agent for human input or gate tool calls with approval. |
| ag2-add-custom-tool | 76 | Add a custom Python tool to an Agent with the @tool decorator. |
| ag2-overview | 75 | Map of AG2 1.4 capabilities and which sibling skill to reach for. |
| ag2-ag-ui | 75 | Expose an Agent over the AG-UI protocol for web frontends. |
| ag2-use-builtin-tools | 74 | Wire AG2's shipped tools (web search, code execution, MCP) into an Agent. |
| ag2-testing | 73 | Test agents and tools without hitting a real LLM provider. |
| ag2-structured-output | 73 | Get a typed Python value back from an Agent instead of free text. |
| ag2-observers-and-alerts | 73 | Monitor an agent's stream, detect loops, track token spend and halt on FATAL alerts. |
| ag2-multimodal-input | 73 | Send images, audio, video or documents into an Agent alongside text. |
| ag2-telemetry | 72 | Add OpenTelemetry traces to an Agent. |
| ag2-shell-tool | 72 | Let an Agent run shell commands or code in sandboxed backends. |
| ag2-network-workflow | 69 | Build a declarative TransitionGraph workflow channel for orchestrated handoffs. |
| ag2-network-tools-and-views | 69 | Shape what a network agent perceives and which LLM tools it can call. |
| ag2-network-governance | 69 | Govern a multi-agent network with rules, expectations and audit. |
| ag2-network-quickstart | 68 | Build a multi-agent AG2 network with Hub, channels and adapters. |
| ag2-evaluation | 68 | Evaluate, test and track an agent offline with suites and scorers. |

The remaining 8 indexed listings range from 1 to 67 installs.

## Why This Matters for Hermes Agents

AG2 is one of the more capable multi-agent Python frameworks, and this suite is its own documentation mapped into skills. A Hermes agent that builds on AG2 can reach for the exact skill instead of reading framework docs: ag2-overview routes the request, ag2-quickstart scaffolds the first working Agent, and the network skills cover everything from a two-party channel to governed multi-agent systems.

The skills encode the hard-won details that are easy to get wrong, such as the migration away from the deprecated TaskConfig and GroupChat patterns, the approval gates for human-in-the-loop, and the difference between subagent delegation and a full network with a shared hub. Each description lists both when to use a skill and which sibling to reach for instead.

For builders, the strongest pattern is the test and evaluation pair: ag2-testing scripts LLM turns with TestConfig so agents and tools can be exercised without a real provider, and ag2-evaluation grades them in CI with regression diffs. Version pinning matters here because the API moves fast, so match the skill release to the AG2 version you run.

## Usage

| You say | What happens |
|---|---|
| "Build a minimal AG2 agent" | ag2-quickstart scaffolds the Agent and the multi-turn reply.ask() pattern. |
| "Add a custom tool to my agent" | ag2-add-custom-tool defines the tool with @tool and typed results. |
| "Let two agents talk to each other" | ag2-network-quickstart opens a Hub and a channel between the agents. |
| "Get typed output from this agent" | ag2-structured-output returns a parsed Python value instead of free text. |
| "Approve the agent before it deletes" | ag2-hitl gates the tool call behind an approval request. |
| "Test my agent without a real LLM" | ag2-testing scripts the LLM turns with TestConfig and asserts the calls. |

## Verification

Confirm the collection installed, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/ag2ai/ag2-skills/main/skills/ag2-overview/SKILL.md
```

Skills are loaded on demand: only the name and description from frontmatter are present at startup, and the full SKILL.md loads when the agent decides the skill is relevant.

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ag2-subagent-delegation | Pass | Pass | Pass |
| ag2-quickstart | Pass | Pass | Pass |
| ag2-knowledge-and-memory | Pass | Pass | Pass |
| ag2-hitl | Pass | Pass | Pass |
| ag2-add-custom-tool | Pass | Pass | Pass |
| ag2-overview | Pass | Pass | Pass |
| ag2-ag-ui | Pass | Pass | Warn |
| ag2-use-builtin-tools | Pass | Pass | Warn |
| ag2-testing | Pass | Pass | Pass |
| ag2-structured-output | Pass | Pass | Pass |
| ag2-observers-and-alerts | Pass | Pass | Pass |
| ag2-multimodal-input | Pass | Pass | Warn |
| ag2-telemetry | Pass | Pass | Pass |
| ag2-shell-tool | Pass | Pass | Pass |
| ag2-network-workflow | Pass | Pass | Pass |
| ag2-network-tools-and-views | Pass | Pass | Warn |
| ag2-network-governance | Pass | Pass | Pass |
| ag2-network-quickstart | Pass | Pass | Pass |
| ag2-evaluation | Pass | Pass | Pass |
| ag2-eval-comparison | Pass | Pass | Pass |

The sample covers 20 of 27 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,794 combined installs across 27 indexed listings; 12 GitHub stars; Apache-2.0; last pushed 2026-12-10. Counts drift over time.
- These skills document the AG2 API (the `ag2` namespace) only, not AG2 Classic (the `autogen` namespace).
- The collection is verified against ag2 1.4.1; install from the matching tagged release for an older AG2.
- Snyk warns on ag2-ag-ui, ag2-use-builtin-tools, ag2-multimodal-input and ag2-network-tools-and-views; the other 16 sampled skills are clean across all three scanners.
- Install counts are modest (1 to 77, with the 26 framework skills between 50 and 77), so no single skill dominates the suite.

## Related

- [AG-UI Skills - Agent-User Interaction Protocol Setup](/hermes/skills/catalog/ag-ui-protocol-ag-ui-setup)
- [OpenAI Agents Python Skills - Multi-Agent Setup](/hermes/skills/catalog/openai-agents-python-skills-setup)
- [Vercel Eve Agent Skills - Official Eve Agent Framework](/hermes/skills/catalog/vercel-eve-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load ag2-overview first when the request spans features; it routes to the right sibling skill.
- Match the skill release to your AG2 version, since each SKILL.md pins its target in metadata.ag2_version.
- Use ag2-testing with TestConfig to exercise agents without a real provider, then ag2-evaluation to gate them in CI.
- For two or more collaborating agents, reach for the ag2-network skills rather than subagent delegation.
- Treat ag2-shell-tool's sandboxed backends as the safe default before exposing raw shell access.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
