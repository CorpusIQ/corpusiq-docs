---
title: "AgentSeek Skills - LangChain and LangSmith Dev Setup"
description: "ob-labs/agentseek: 1,841 installs across 6 listings; LangChain engineering, LangSmith tracing, documentation and repo-card skills for AI app developers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agentseek-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "langchain", "langsmith", "agent"]
---

# AgentSeek Skills - Setup Guide

**Source:** [ob-labs/agentseek](https://www.skills.sh/ob-labs/agentseek) via skills.sh - 1.8K combined installs across 6 indexed listings; first seen 2026-12-06 (morning sweep).

**GitHub:** [ob-labs/agentseek](https://github.com/ob-labs/agentseek), 210 stars, Apache-2.0 license, branch main, last pushed 2026-10-08, not archived. Seven SKILL.md files spread across skills/, src/skills/ and a deepagents content-builder template, inside an application-development toolkit for AI ecosystem apps built by the OceanBase OSS team.

**Category:** Agent Development Skills - LangChain and LangGraph engineering, LangSmith tracing, documentation and repo visualization.

**Quality Tier:** 🟡 Yellow - the trust and Socket scanners pass every sampled skill, with two Snyk Warn cells, three unparsed cells and no Fail.

AgentSeek is a lifecycle toolkit for building AI apps, and the two skills that carry almost all the installs are the ones a LangChain developer reaches for mid-debug. `langchain-dev-guide` collects LangChain and LangGraph engineering pitfalls with verified fixes: DeepAgents, structured output, OpenAI-compatible model integration (including Chinese provider adapters for DeepSeek, Qwen and GLM), middleware, streaming and multi-agent orchestration. `langsmith-trace` covers tracing setup and trace debugging, from CLI install to adding tracing to a LangGraph app and inspecting run IO. Together they address the two most common moments in agent development, "why is my chain misbehaving" and "what actually ran".

The smaller skills round out the dev loop. `documentation-writer` is a Diataxis-structured technical writer with templates for tutorial, how-to, reference and explanation. `github-repo-cards` fetches repo or trending info with the gh CLI and renders SVG or PNG stat cards. The template skills under the deepagents content-builder cover blog and social output for the scaffolded app. The publisher's focus on Chinese LLM providers makes it unusually useful for teams integrating DeepSeek, Qwen or GLM behind an OpenAI-compatible interface.

## Installation

```bash
# Install the AgentSeek CLI
uv tool install agentseek

# Or add the skills through the skills.sh CLI
npx skills add ob-labs/agentseek
```

The CLI is optional for the skills themselves; the LangChain and LangSmith skills work as plain SKILL.md files once added. Check the repository README for the current CLI subcommands.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| langchain-dev-guide | 938 | LangChain and LangGraph pitfalls and verified fixes, including Chinese provider adapters. |
| langsmith-trace | 767 | Add LangSmith tracing to a LangGraph app and inspect run IO for debugging. |
| documentation-writer | 58 | Write Diataxis-structured tutorials, how-tos, references and explanations. |
| github-repo-cards | 53 | Fetch repo or trending stats and render SVG or PNG card images. |

The remaining 2 indexed listings range from 3 to 22 installs (local-greeting and langchain-cn-models).

## Why This Matters for Hermes Agents

LangChain and LangGraph move fast enough that an agent's training data is often stale on the exact pattern that broke. The dev guide's value is that it records verified fixes rather than guesses, and it covers the DeepAgents and Chinese-provider adapters that most prompt libraries skip. The tracing skill pairs with it: when a graph behaves unexpectedly, the trace is where the truth is, and a skill that knows how to add and read traces saves a debugging cycle. The documentation skill is a quiet win for teams that ship docs alongside code, because Diataxis structure is easy to ask for and rarely produced by default. The repo-card skill is the lightest of the set but useful for auto-generating project status visuals.

## Usage

| You say | What happens |
|---|---|
| "Why is my LangGraph agent looping?" | langchain-dev-guide maps the pitfall and the verified fix. |
| "Add LangSmith tracing to this app" | langsmith-trace wires tracing and shows how to read the run IO. |
| "Integrate DeepSeek behind OpenAI-compatible" | langchain-dev-guide covers the Chinese provider adapter path. |
| "Write the docs for this module" | documentation-writer produces Diataxis tutorial, how-to or reference pages. |
| "Make a repo stats card" | github-repo-cards renders an SVG or PNG card from gh CLI data. |

## Verification

```bash
# Confirm the skill landed
ls ~/.claude/skills/ | grep -E 'langchain|langsmith'
# Read the langchain-dev-guide contract
curl -s https://raw.githubusercontent.com/ob-labs/agentseek/main/skills/langchain-dev-guide/SKILL.md | head -n 12
# Confirm the CLI if installed
agentseek --help
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| langchain-dev-guide | Pass | Pass | Pass |
| langsmith-trace | Pass | Pass | Warn |
| documentation-writer | Pass | Pass | Pass |
| github-repo-cards | Pass | Pass | Warn |
| local-greeting | Pass | Pass | Pass |
| langchain-cn-models | not parsed | not parsed | not parsed |

Of the 18 sampled cells, 13 are Pass, 2 are Warn, 3 are unparsed (langchain-cn-models) and 0 are Fail.

## Limitations

- Snapshot data, verified 2026-12-06: 1,841 combined installs across 6 indexed listings; 210 GitHub stars; Apache-2.0; last pushed 2026-10-08. Counts drift over time.
- Last push was 2026-10-08, so the LangChain guidance may lag the current release; verify against the framework docs.
- Only 6 of the repository's many files are indexed as skills; the templates and application code are not part of this suite.
- langchain-cn-models returned unparsed verdict cells on skills.sh, so its security posture is unreviewed.
- Some skills assume a Python LangChain project; the JavaScript ecosystem is not the focus.

## Related

- [MariaDB Skills - Database Engineering for Agents](/hermes/skills/catalog/mariadb-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Reach for langsmith-trace before rewriting a graph; the trace usually names the real problem.
- langchain-dev-guide is most valuable at the moment a pattern misbehaves, not as a first read.
- Use documentation-writer for any module that ships with docs; Diataxis structure is worth the consistency.
- Treat the Chinese-provider adapter guidance as a starting point and confirm against the provider's current API.
- Check the last push date before trusting framework advice; LangChain changes quickly.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
