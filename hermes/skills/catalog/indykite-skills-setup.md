---
title: "IndyKite Skills - Graph Identity and Authorization Setup"
description: "indykite/skills: 1.5K combined installs across 29 listings; skills for coding agents using IndyKite graph identity and authorization."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/indykite-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "identity", "authorization", "graph database"]
---

# IndyKite Skills - Setup Guide

**Source:** [indykite/skills](https://www.skills.sh/indykite/skills) via skills.sh - 1.5K combined installs across 29 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 4 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-15, skills flat at the repo root as `<name>/SKILL.md` with `assets/`, `references/` and `scripts/` per skill (167 files).
**Category:** Identity / authorization
**Quality Tier:** 🟠 Orange. 20 of 29 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

IndyKite Skills is a collection of skills for coding agents that work with IndyKite, the graph-based identity, authorization and AI-agent integration platform. Each skill is a self-contained bundle of instructions plus scripts, references or assets that an agent loads on demand for a specialized task against the IndyKite Graph (IKG).

The skills span four areas: ContX IQ (CIQ) policies for reading and writing the graph, AuthZEN authorization decisions and policy management, the Capture API for bulk graph ingestion, and infrastructure skills such as the MCP server and the Agent Gateway. A glossary in the README defines the acronyms (IKG, CIQ, AuthZEN, IAG, A2A, MCP) once rather than repeating them per skill.

## Installation

The recommended path is the skills CLI. Install all skills, or a single one:

```bash
npx skills add indykite/skills
npx skills add indykite/skills -g
npx skills add indykite/skills --skill indykite-mcp-server --agent claude-code
npx skills add indykite/skills --list
```

Useful flags: `-g/--global` for user scope, `-a/--agent` to target one or more agents, `-s/--skill` to limit to one or more skills, `--copy` to copy instead of symlink, and `-y/--yes` for CI. In Claude Code, the repo also ships a plugin:

```text
/plugin marketplace add indykite/skills
/plugin install indykite-skills
```

After installing, restart the agent (or reload its config) and verify with `npx skills list`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| indykite-mcp-server | 83 | Make live AuthZEN/KBAC decisions and run ContX IQ graph queries from an agent over the Model Context Protocol. |
| indykite-ciq-create-relationship | 79 | Author a CIQ policy plus Knowledge Query that creates a relationship between two existing IKG nodes. |
| indykite-ciq-create-node | 79 | Author a CIQ policy plus Knowledge Query that creates a brand-new node in the IKG. |
| indykite-agent-gateway | 79 | Configure the IndyKite Agent Gateway in front of A2A agents or MCP servers to admit callers through one AuthZEN decision. |
| indykite-ciq-read | 78 | Author a read-only CIQ policy plus Knowledge Query and run it as a parameterized read. |
| indykite-ciq-delete | 78 | Author a CIQ policy plus Knowledge Query that deletes a node, relationship or properties. |
| indykite-ciq-create-node-with-link | 78 | Create a node and link it to existing nodes atomically in one execute call. |
| indykite-ciq-add-relationship-property | 78 | Set properties on an existing relationship via a CIQ policy and Knowledge Query. |
| indykite-ciq-add-property | 78 | Set one or more properties on an existing node via CIQ. |
| indykite-authzen-search-subject | 61 | List subjects allowed to perform an action on a resource (who can provision). |
| indykite-authzen-search-resource | 60 | List resources a subject may act on for a given action. |
| indykite-authzen-search-action | 60 | List actions a subject may perform on a resource. |
| indykite-authzen-evaluations | 60 | Run many KBAC authorization decisions in one call with per-entry overrides. |
| indykite-authzen-evaluation | 60 | Make a single yes/no KBAC authorization decision for one subject-action-resource triple. |
| indykite-authzen-kbac-policies | 43 | Author and manage a KBAC authorization policy through the Config API. |
| indykite-capture-upsert-relationships | 41 | Build the Capture API JSON to connect existing nodes with typed relationships. |
| indykite-capture-delete-relationships | 41 | Build the Capture API JSON to disconnect nodes while keeping them. |

The remaining 12 indexed listings range from 5 to 40 installs.

## Why This Matters for Hermes Agents

Authorization is the kind of task where an agent must be exactly right, not approximately right, and this suite turns a complex graph permission model into small, single-purpose skills with explicit triggers and anti-triggers. The README states plainly that activation is not guaranteed and depends on the agent's matching algorithm, which is honest guidance builders can copy.

The layered design is the interesting part: CIQ skills author a policy plus its Knowledge Query and run it, AuthZEN skills make the yes/no decision, and the search skills enumerate what is allowed. Each skill points at the others for the adjacent job, so an agent never needs to hold the whole authorization model in one context window.

The Agent Gateway and MCP server skills extend the same model to agent-to-agent calls: every request is admitted through a single AuthZEN decision over the delegation chain, with capability checks limiting which tools and skills a caller may use. For Hermes builders exposing agents to other agents, that pattern is directly applicable.

## Usage

| You say | What happens |
|---|---|
| "Can ada PROVISION gpu-node-7?" | `indykite-authzen-evaluation` makes one KBAC decision and returns a boolean for the triple. |
| "Which servers can linus provision?" | `indykite-authzen-search-resource` enumerates the resources a subject may act on. |
| "Write a policy letting a Person PROVISION a Server within budget" | `indykite-authzen-kbac-policies` authors and publishes the KBAC policy. |
| "Add these people and cars to the graph" | `indykite-capture-upsert-nodes` builds a ready-to-send Capture API node upsert payload. |
| "Create a Track node with title and loudness via CIQ" | `indykite-ciq-create-node` authors and runs a CIQ policy and Knowledge Query. |
| "Which IKG node does this user's token map to?" | `indykite-ciq-whoami` resolves the token to the subject type and id. |

## Verification

Confirm a skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/indykite/skills/main/indykite-mcp-server/SKILL.md | head -12
```

After installing, run `npx skills list` to confirm the skills are present for the current scope, then ask the agent something the description matches (for `indykite-mcp-server`, anything about initialising an MCP session or debugging a 401).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| indykite-mcp-server | Pass | Pass | Fail |
| indykite-ciq-create-relationship | Pass | Pass | Pass |
| indykite-ciq-create-node | Pass | Pass | Pass |
| indykite-agent-gateway | Pass | Pass | Warn |
| indykite-ciq-read | Pass | Pass | Pass |
| indykite-ciq-delete | Pass | Pass | Pass |
| indykite-ciq-create-node-with-link | Pass | Pass | Pass |
| indykite-ciq-add-relationship-property | Pass | Pass | Pass |
| indykite-ciq-add-property | Pass | Pass | Pass |
| indykite-authzen-search-subject | Pass | Pass | Pass |
| indykite-authzen-search-resource | Pass | Pass | Pass |
| indykite-authzen-search-action | Pass | Pass | Pass |
| indykite-authzen-evaluations | Pass | Pass | Pass |
| indykite-authzen-evaluation | Pass | Pass | Pass |
| indykite-authzen-kbac-policies | Pass | Pass | Warn |
| indykite-capture-upsert-relationships | Pass | Pass | Pass |
| indykite-capture-delete-relationships | Pass | Pass | Warn |
| indykite-capture-upsert-nodes | Pass | Pass | Warn |
| indykite-capture-delete-relationship-properties | Pass | Pass | Warn |
| indykite-capture-delete-nodes | Pass | Pass | Pass |

The sample covers 20 of 29 indexed listings: 54 Pass, 5 Warn and 1 Fail across the three scanners. Every skill carries a Pass on the Gen Agent Trust Hub and on Socket. The single Fail is `indykite-mcp-server` on Snyk, and the five Warns are on Snyk as well. The skills shell out to scripts that call the IndyKite APIs with a Bearer token, so review the per-skill `scripts/` before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 1,484 combined installs across 29 indexed listings; 4 GitHub stars; Apache-2.0 license; last pushed 2026-12-15. Counts drift over time.
- The skills assume an IndyKite project and credentials (`API_URL`, `API_KEY`, `BEARER_TOKEN` and others); the bundle install prompts for six credentials at install time.
- Activation is not guaranteed by the CLI: whether an agent fires a skill automatically depends on the agent's matching algorithm, the model and what else is installed.
- The skills encode IndyKite-specific vocabulary (IKG, CIQ, AuthZEN, IAG) that is defined in the README glossary, not in each skill.
- End-to-end verification is documented only for Claude Code and Gemini CLI; other agents receive files at the right path but their native `SKILL.md` triggering is their own behaviour.

## Related

- [Dagster Skills - Data Orchestration Setup](/hermes/skills/catalog/dagster-skills-setup)
- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [AI Evals Skills - Product-Specific Evaluations](/hermes/skills/catalog/ai-evals-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the single-decision `indykite-authzen-evaluation` for one yes/no question and the batch or search skills for enumerations, not the other way around.
- Author the policy with `indykite-authzen-kbac-policies`, then decide with `indykite-authzen-evaluation`; the policy skills never make decisions themselves.
- For CIQ writes, prefer the atomic create-node-with-link over two separate calls when the node must be wired in one operation.
- Keep the Bearer token out of chat and source control; the per-skill `scripts/` read credentials from environment variables.
- If a skill does not activate when expected, re-read its `description` and `## When to use` section, tighten the wording, and reinstall.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
