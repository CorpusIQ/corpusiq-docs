---
title: "SuperClaude Skills - Claude Code Persona Suite Setup"
description: "tony363/superclaude: 4,505 installs across 43 listings; specialist agent personas and command workflows for Claude Code agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tony363-superclaude-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "agent personas", "software engineering"]
---

# SuperClaude Skills - Setup Guide

**Source:** [tony363/superclaude](https://www.skills.sh/tony363/superclaude) via skills.sh - 4.5K combined installs across 43 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [Tony363/SuperClaude](https://github.com/Tony363/SuperClaude), 21 stars, MIT license, branch main, last pushed 2026-12-07, not archived. Forty-three SKILL.md files live under .claude/skills/, inside a larger framework repo (about 440 files) that also ships agent personas, command templates and a Python orchestration layer.

**Category:** Agent Persona and Software-Engineering Skills - specialist subagent personas plus structured command workflows for Claude Code style agents.

**Quality Tier:** 🟠 Orange - sc-mcp is the only sampled skill with a Fail cell (Gen Agent Trust Hub); the other 59 sampled cells are Pass or Warn.

SuperClaude is a config-first meta-framework for Claude Code that ships 19 agent personas, 26 structured commands and 43 skills. The skills split four ways: 8 agent persona skills (performance engineer, security engineer, fullstack developer, Kubernetes specialist, technical writer, React specialist, data engineer and ML engineer), 26 sc-* command workflows, 6 GitNexus code-intelligence skills and 3 utility skills (ask, ask-multi and learned).

The highest-install listings cluster around estimation, design and the specialist engineering personas. agent-performance-engineer and agent-security-engineer are the top two personas; sc-estimate produces effort and complexity estimates and sc-design produces architecture and API specifications. The sc-* commands attach a repeatable methodology to each development step (implement, test, tdd, principles, mcp and more), and the GitNexus skills add code exploration, debugging and impact analysis. A push on 2026-12-07 confirms active development.

## Installation

```bash
# Clone the framework (Python 3.10+)
git clone https://github.com/Tony363/SuperClaude.git
cd SuperClaude

# Install into Claude Code; the installer links components into ~/.claude
python -m SuperClaude install
python -m SuperClaude install --list-components   # core, agents, commands, modes, mcp, mcp_docs
python -m SuperClaude install --dry-run           # preview the plan
```

The installer backs up ~/.claude, copies the framework docs (CLAUDE_CORE.md, RULES_*.md, FLAGS.md) and core agents into it, and adds @ imports to ~/.claude/CLAUDE.md. The commands component links the .claude/skills/ directory, including the 26 sc-* command skills, into ~/.claude/skills/ so they load in every project; the links point at the checkout, so keep it where it is. For the orchestration layer, run `pip install -e .`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agent-performance-engineer | 556 | System optimization, bottleneck identification and scalability engineering. |
| agent-security-engineer | 402 | DevSecOps, cloud security, compliance frameworks and zero-trust architecture. |
| sc-estimate | 184 | Development estimates for tasks, features or projects with complexity and scope analysis. |
| agent-fullstack-developer | 156 | End-to-end feature ownership from database to UI with stack-wide integration. |
| sc-design | 113 | System architecture, API and component interface design with specifications. |
| agent-technical-writer | 108 | API documentation, user guides and technical content. |
| agent-react-specialist | 107 | React 18+ patterns, performance optimization, hooks and server components. |
| agent-kubernetes-specialist | 101 | Container orchestration, cluster management and cloud-native deployments. |

The remaining 35 indexed listings range from 1 to 99 installs.

## Why This Matters for Hermes Agents

Most agentic coding setups lean on one general persona and a handful of prompts. SuperClaude is the other model: a roster of specialist personas selected by keyword and task, each with a domain methodology. The personas are the durable value here: a security-first or performance-first framing changes what the agent looks for before it writes a line. The sc-* commands attach a repeatable procedure to each step, and sc-principles and sc-tdd put validation gates in the loop rather than hoping for clean output. For a Hermes user the immediate takeaways are the estimation and design skills, which compress planning, and the GitNexus skills, which make a large codebase queryable before an edit. The tradeoff is that this is a whole framework adoption for Claude Code, not a small set of standalone prompts; several workflows expect the framework's own installer and PAL or Rube MCP.

## Usage

| You say | What happens |
|---|---|
| "Estimate this feature" | sc-estimate returns effort, complexity and scope analysis. |
| "Review our API design" | sc-design produces architecture and interface specifications. |
| "Harden this service" | agent-security-engineer applies a DevSecOps and zero-trust lens. |
| "Find why this is slow" | agent-performance-engineer profiles and locates the bottleneck. |
| "Write the release docs" | agent-technical-writer drafts user-facing documentation. |
| "Refactor this React screen" | agent-react-specialist applies React 18+ patterns. |

## Verification

```bash
# Confirm the skills landed in the Claude Code skills directory
ls ~/.claude/skills/ | grep -E 'sc-mcp|agent-performance-engineer'

# Read one skill contract before relying on it
curl -s https://raw.githubusercontent.com/Tony363/SuperClaude/main/.claude/skills/agent-performance-engineer/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agent-performance-engineer | Pass | Pass | Pass |
| agent-security-engineer | Pass | Warn | Pass |
| sc-estimate | Pass | Pass | Pass |
| agent-fullstack-developer | Pass | Pass | Pass |
| sc-design | Pass | Pass | Pass |
| agent-technical-writer | Pass | Pass | Pass |
| agent-react-specialist | Pass | Pass | Pass |
| agent-kubernetes-specialist | Pass | Pass | Pass |
| sc-improve | Pass | Pass | Pass |
| sc-brainstorm | Warn | Pass | Warn |
| sc-tdd | Pass | Pass | Pass |
| sc-principles | Pass | Pass | Pass |
| sc-test | Pass | Pass | Warn |
| sc-mcp | Fail | Warn | Warn |
| sc-implement | Pass | Pass | Warn |
| sc-document | Warn | Warn | Pass |
| sc-analyze | Pass | Pass | Pass |
| agent-data-engineer | Pass | Pass | Pass |
| sc-workflow | Pass | Warn | Pass |
| sc-readme | Warn | Pass | Pass |

Of the 60 sampled cells, 48 are Pass, 11 are Warn, and 1 is Fail (sc-mcp carries the only Fail cell, on Gen Agent Trust Hub).

## Limitations

- Snapshot data, verified 2026-12-06: 4,505 combined installs across 43 indexed listings; 21 GitHub stars; MIT license; last pushed 2026-12-07. Counts drift over time.
- SuperClaude is a whole-framework adoption for Claude Code, not a set of standalone prompts; several sc-* commands assume the installer and the framework's own loop and MCP integrations.
- The install index and the repo tree disagree on two skills: sc-eda carries 1 install but has no matching directory in the current tree, while sc-cicd-setup exists in the tree but is not in the index. The learned-skills-index listing corresponds to the learned skill directory.
- sc-mcp wires external MCP servers (PAL and Rube); its Fail cell on Gen Agent Trust Hub is worth checking before enabling.
- The optional Sondera security harness is not bundled; it needs Rust, Ollama models and a separate install.

## Related

- [PStack Skills - Engineering Discipline Suite Setup](/hermes/skills/catalog/pstack-setup)
- [Skills for OpenCode - Engineering Workflow Suite Setup](/hermes/skills/catalog/skills-for-open-code-setup)
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run python -m SuperClaude install --list-components first to see exactly what will be linked into ~/.claude before the real install.
- Keep the checkout where it is; the command-skill links point into it, so moving it breaks them until you re-run the installer.
- Use sc-estimate and sc-design before writing code; they compress planning and give sc-implement a specification to work against.
- Pair an agent-* persona with a sc-* command to run a specialist through a structured, quality-gated workflow.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
