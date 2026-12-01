---
title: "Agentic Coding - Agent Rules and Skills Setup"
description: "sammcj/agentic-coding: 8.8K combined installs. Sam's agentic coding rules, skills, templates, agents and hooks for Claude Code and other agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sammcj-agentic-coding-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "agentic coding", "coding rules", "claude code"]
---

# Agentic Coding - Setup Guide

**Source:** [sammcj/agentic-coding](https://www.skills.sh/sammcj/agentic-coding) via skills.sh - 8.8K combined installs across 96 indexed listings; first seen 2026-12-01 (Dec 1 sweep)

**GitHub:** [sammcj/agentic-coding](https://github.com/sammcj/agentic-coding), 175 stars, Apache-2.0 license, branch main, last pushed 2026-12-01, not archived. Skills live in Skills/<name>/SKILL.md at the repo root, with Rules/, Claude/ agents, commands and hooks, and Pi/ configuration alongside.

**Category:** Agentic Coding - personal rules, skills, templates, agents and hooks for coding agents

**Quality Tier:** 🟠 Orange - 52 Pass, 6 Warn and 2 Fail cells across the 20-skill sample: extract-wisdom (Gen Agent Trust Hub) and skill-creator-primer (Snyk) carry the Fail cells.

agentic-coding is Sam McLeod's personal agentic coding environment, published on skills.sh as "Agentic Coding Rules, Templates etc...". The repository keeps tool-agnostic content at the root: composable Agent Skills under Skills/, custom agents under Claude/agents/, instruction files under Rules/ (with Rules/CLAUDE.md the most comprehensive), slash-command templates under Claude/commands/, and a local Claude Code marketplace under Claude/plugins/. The README notes that most skills and rules are reasonably portable between agentic coding tools.

The skills.sh index counts 96 listings, led by critical-thinking-logical-reasoning at 2,551 installs. Several indexed listings have no active counterpart in the current tree: some live under Skills_disabled/ (for example claude-agent-sdk and aws-strands-agents-agentcore), and a few have no matching Skills/ directory at all (writing-documentation-with-diataxis is indexed while the tree instead carries a Skills_disabled/diataxis-documentation directory).

## Installation

The repo is a personal configuration directory, not an installer, so set it up by cloning and wiring it into your agent:

```bash
git clone https://github.com/sammcj/agentic-coding.git
```

For Claude Code the skills and rules can be referenced from the clone, or copied into your own configuration. The README does not ship a one-line installer; it describes the layout so you can adopt the parts you want:

```bash
ls agentic-coding/Skills/ agentic-coding/Rules/ agentic-coding/Claude/
```

Most skills and rules are described as reasonably portable between agentic coding tools, so a Hermes agent builder can adapt individual SKILL.md files rather than adopting the whole directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| critical-thinking-logical-reasoning | 2,551 | Critically analysing the reasoning in written content, not code |
| writing-documentation-with-diataxis | 663 | Writing documentation with the DIATAXIS framework |
| creating-development-plans | 342 | Creating structured, phased development plans with QA checklists |
| ghostty-config | 240 | Configuring and debugging Ghostty terminal setup |
| code-simplification | 225 | Reviewing and refactoring code to make it simpler and more maintainable |
| prompt-enhancer | 203 | Reframing weak prompts with expert-level framing |
| shell-scripting | 182 | Defensive bash scripting with ShellCheck compliance |
| extract-wisdom | 174 | Extracting insights and takeaways from videos, articles and text |
| analyse-design | 134 | Reverse-engineering a design system from code and screenshots |
| storytelling-with-data | 132 | Structuring data visualisations with storytelling principles |
| authoring-claude-md | 131 | Authoring, auditing and pruning CLAUDE.md and AGENTS.md files |
| mermaid-diagrams | 130 | Creating and updating mermaid diagrams |
| code-review | 124 | Reviewing a change, branch or pull request |
| excalidraw-diagrams | 122 | Creating and updating Excalidraw diagrams |
| apply-mantel-styles | 115 | Applying Mantel brand styles to diagrams and components |
| claude-agent-sdk | 110 | Working with the Anthropic Claude Agent SDK (disabled in the current tree) |

The remaining 80 indexed listings range from 9 to 100 installs.

## Why This Matters for Hermes Agents

agentic-coding is a worked example of a personal agent environment rather than a bare skill pack. It pairs role and process skills with custom agents, hooks, commands and rules, so an agent gets a complete operating setup instead of isolated helpers. The process skills (creating-development-plans, code-review, code-simplification, systematic-debugging) map cleanly onto the planning, review and debugging discipline a Hermes agent builder wants to encode. The hook layer (approve-compound-commands, denied_hosts, format-markdown) models the pre-approval and safety gates worth copying into any agent configuration. The README's context-engineering guidance, such as starting fresh sessions and keeping context under 200k to 300k tokens, is directly reusable advice for long-running Hermes sessions. The suite is also a reminder to watch index drift: the install index outruns both the README and the active Skills/ tree, with several listings parked under Skills_disabled/.

## Usage

| You say | What happens |
|---|---|
| "Critically analyse this article's argument" | critical-thinking-logical-reasoning critiques the reasoning, not code |
| "Write a development plan for this feature" | creating-development-plans produces a phased plan with QA checklists |
| "Review my branch for issues" | code-review checks the change for bugs and convention violations |
| "Simplify this function" | code-simplification refactors it to be smaller and clearer |
| "Improve my prompt" | prompt-enhancer reframes it with expert-level framing |
| "Draw this as a mermaid diagram" | mermaid-diagrams produces the diagram |

## Verification

The repo is a directory of skills, rules, agents and config rather than an installer, so verification means confirming what you cloned:

```bash
ls agentic-coding/Skills/ agentic-coding/Skills_disabled/
ls agentic-coding/Rules/ agentic-coding/Claude/agents/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/sammcj/agentic-coding/main/Skills/critical-thinking-logical-reasoning/SKILL.md
```

Some indexed listings live under Skills_disabled/ rather than Skills/ (for example claude-agent-sdk), and writing-documentation-with-diataxis has no Skills/ directory in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| critical-thinking-logical-reasoning | Pass | Pass | Pass |
| writing-documentation-with-diataxis | Pass | Pass | Pass |
| creating-development-plans | Pass | Pass | Pass |
| ghostty-config | Pass | Pass | Warn |
| code-simplification | Pass | Pass | Pass |
| prompt-enhancer | Pass | Pass | Pass |
| shell-scripting | Pass | Pass | Pass |
| extract-wisdom | Fail | Warn | Warn |
| analyse-design | Pass | Pass | Pass |
| storytelling-with-data | Pass | Pass | Pass |
| authoring-claude-md | Pass | Pass | Warn |
| mermaid-diagrams | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |
| excalidraw-diagrams | Pass | Pass | Pass |
| apply-mantel-styles | Pass | Pass | Warn |
| claude-agent-sdk | Pass | Pass | Pass |
| raspberry-pi-pico2 | Pass | Pass | Pass |
| aws-strands-agents-agentcore | Pass | Pass | Pass |
| skill-creator-primer | Pass | Pass | Fail |
| json-schema-lookup | Pass | Pass | Warn |

Across the 20 sampled skills there are 52 Pass, 6 Warn and 2 Fail cells. The Fail cells are extract-wisdom (Gen Agent Trust Hub) and skill-creator-primer (Snyk); review both before relying on them.

## Limitations

- Snapshot data, verified 2026-12-01: 8,835 combined installs across 96 indexed listings; 175 GitHub stars; Apache-2.0 license; last pushed 2026-12-01. Counts drift over time.
- The install index outruns the tree: some indexed listings have no active Skills/ counterpart, and several live under Skills_disabled/ (claude-agent-sdk, aws-strands-agents-agentcore, deepeval and others).
- README guidance is tuned to Claude Code (settings.json, hooks, commands); portability to other agents is described as reasonably portable, not guaranteed.
- extract-wisdom and skill-creator-primer carry Fail cells in the sampled security verdicts.
- Install counts are skills.sh metrics and may not reflect actual repository usage.
- This is a personal configuration repo rather than a maintained product; treat it as a starting point to adapt.

## Related

- [Claude Code Skills - Agentic Coding & Skill Development Setup](/hermes/skills/catalog/claude-code-skills-setup)
- [skill-creator - Anthropic's Skill Creation Framework Setup](/hermes/skills/catalog/skill-creator-setup)
- [Superpowers - Agentic Skills Framework Setup](/hermes/skills/catalog/superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Clone the whole repo rather than cherry-picking skills; the Rules/ and Claude/ layers reference each other.
- Start from Rules/CLAUDE.md to understand the author's conventions before enabling anything.
- Enable only the rules you want; the README advises keeping rules minimal and reviewing them with an aim to reduce over time.
- Check Skills_disabled/ for parked skills; several indexed listings live there.
- Read a SKILL.md before relying on it, especially extract-wisdom and skill-creator-primer, which carry Fail cells.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
