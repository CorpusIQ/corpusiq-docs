---
title: "Kitaru Skills - AI Agent Workflow Suite Setup"
description: "zenml-io/kitaru-skills: 0.7K combined installs across 12 listings; agent skills for designing and building durable AI agent workflows with Kitaru."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zenml-io-kitaru-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "agent observability", "evaluators", "traces", "replay"]
---

# Kitaru Skills - Setup Guide

**Source:** [zenml-io/kitaru-skills](https://www.skills.sh/zenml-io/kitaru-skills) via skills.sh - 0.7K combined installs across 12 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 6 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-22, 11 skills in `skills/` plus a release skill in `.claude/skills/` (72 files).
**Category:** Agent observability / evaluation workflow skills
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 24 Pass, 5 Warn, 7 Fail.

Kitaru records agent runs as evidence-rich sessions, and this repository holds the skills for experiencing, connecting and using it. The suite supports a value-first guided tour, custom adapter and importer development, evidence-led investigations, durable annotations, versioned cohorts, evaluator selection and validation, model-read insights across many sessions, and bounded replay experiments.

The workflow keeps human observations separate from agent suggestions, and follows Kitaru's five-step method: Observe, Judge, Define, Replay and Compare. Investigation is the front door for real agents and traces; the guided tour is the first-time path; insights, trace-viewer, validate-evaluator and replay-experiment build on the evidence the investigation produces.

## Installation

Install the skills with the cross-host installer:

```bash
npx skills add zenml-io/kitaru-skills
```

The skills track the Kitaru CLI, MCP, SDK and adapter contracts and require Kitaru 0.22 or newer:

```bash
uv add "kitaru[cli,mcp,worker]>=0.22"
```

Claude Code users can install the same skills as a plugin:

```bash
/plugin marketplace add zenml-io/kitaru-skills
/plugin install kitaru@kitaru
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kitaru-investigation | 110 | The front door: connect an agent, import or record traces, guide human review, define a cohort and evaluator, then hand off to replay. |
| kitaru-replay-experiment | 109 | Run one safe, bounded replay comparison against an accepted cohort and exact evaluators. |
| kitaru-importer-builder | 108 | Build and validate a custom trace importer for a provider or format with no built-in importer. |
| kitaru-adapter-builder | 108 | Select a supported adapter or build a project-local one for an unsupported Python or TypeScript framework. |
| kitaru-guided-tour | 103 | A first-time, value-first tour with the PydanticAI returns agent example, ending in one bounded replay. |
| skills-release | 89 | Cut a release of the kitaru-skills repo: push to main, bump the plugin version and publish the marketplace release. |
| kitaru-hosted-onboarding-tour | 67 | Guide the controlled ZenML Pro onboarding runner through a concise, resume-safe tour. |
| kitaru-validate-evaluator | 16 | Check one evaluator against criterion-specific human verdicts and assess it on held-out cases. |
| kitaru-insights | 9 | Read many sessions with subagents, find recurring failure patterns and save a structured insight report. |
| kitaru-trace-viewer | 5 | Build single-file HTML trace viewers that open sessions inside chat hosts that support MCP Apps. |
| kitaru-workspace-push | 4 | Move a local Kitaru workspace to the managed cloud, dry run first. |
| kitaru-authoring | 1 | Indexed listing with no SKILL.md in the current tree; evaluator authoring lives under kitaru-investigation. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Most agent observability tools stop at showing you what happened. Kitaru's skills close the loop: turn reviewed evidence into an evaluator, replay one bounded change against it, and keep human judgement as the gate. That structure is what turns trace data into a durable workflow instead of a log viewer.

The insights skill is the strongest fit for a multi-agent operator. It dispatches subagents to read dozens of sessions, finds failure patterns that fixed counters miss, measures how common each is across a cohort, and writes a structured insight report that hands off to investigation or a replay experiment.

The skills are also honest about gaps: when a framework cannot record, adapter-builder or importer-builder creates the missing integration, and each skill verifies the installed Kitaru version and public schema before acting, stopping when the contract is unavailable.

## Usage

| You say | What happens |
|---|---|
| "Investigate why this session gave a bad answer" | kitaru-investigation imports the session and guides review toward an accepted behavior and cohort. |
| "Replay this cohort with the new prompt" | kitaru-replay-experiment runs a bounded comparison and reports improved, regressed or inconclusive. |
| "I do not have an agent yet, show me Kitaru" | kitaru-guided-tour runs the PydanticAI returns agent example with a three-session review. |
| "Read last week's sessions and find the problems" | kitaru-insights dispatches subagents and saves a structured multi-finding insight report. |
| "Import this provider's JSONL trace export" | kitaru-importer-builder builds and validates a custom importer. |
| "Validate this judge against my labels" | kitaru-validate-evaluator compares the judge to human verdicts before the statistics. |
| "Copy my local workspace to the cloud" | kitaru-workspace-push runs a dry run, then copies agents, connections and sessions. |

## Verification

Confirm the two highest-install skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zenml-io/kitaru-skills/main/skills/kitaru-investigation/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/zenml-io/kitaru-skills/main/skills/kitaru-guided-tour/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kitaru-investigation | Pass | Pass | Fail |
| kitaru-replay-experiment | Pass | Pass | Fail |
| kitaru-importer-builder | Pass | Pass | Fail |
| kitaru-adapter-builder | Pass | Pass | Fail |
| kitaru-guided-tour | Pass | Pass | Warn |
| skills-release | Pass | Pass | Pass |
| kitaru-hosted-onboarding-tour | Pass | Pass | Fail |
| kitaru-validate-evaluator | Pass | Pass | Fail |
| kitaru-insights | Pass | Warn | Warn |
| kitaru-trace-viewer | Pass | Pass | Warn |
| kitaru-workspace-push | Fail | Pass | Warn |
| kitaru-authoring | Pass | Pass | Pass |

The sample covers 12 of 12 listings. The Gen Agent Trust Hub passes 11 of 12 (kitaru-workspace-push fails), Socket passes 11 of 12 (kitaru-insights warns), and Snyk is the weak spot with 7 Fails and 3 Warns. The importer, adapter, replay and investigation skills run provider SDK code, so review the scripts and re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 729 combined installs across 12 indexed listings; 6 GitHub stars; Apache-2.0 license; last pushed 2026-12-22. Counts drift over time.
- Provider API imports, connections, analyzers and insight handoffs need Kitaru 0.26 or newer; linking insights to an experiment run needs 0.30.0.
- kitaru-authoring is indexed with 1 install but has no SKILL.md in the current tree; the evaluator-authoring reference lives inside kitaru-investigation.
- MCP is preferred but not required; a missing MCP server does not block a path the CLI fully supports, and the host must be reloaded after MCP changes.
- kitaru-hosted-onboarding-tour is intended only for the controlled ZenML Pro onboarding runner, not for manual use.

## Related

- [AG Kit - Antigravity Agent Engineering Kit Setup](/hermes/skills/catalog/ag-kit-setup)
- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [ACE Studio Agent Skills - AI Music Studio Setup](/hermes/skills/catalog/beatmagic-acestudio-agent-plugin-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Route first-time users to kitaru-guided-tour and real agents to kitaru-investigation; do not mix the two paths.
- Keep the human as the judge: the skills select, summarize and compile evidence, and the human supplies whole-session verdicts.
- Review the Kitaru MCP server guide before enabling write or destructive capabilities; read-only mode is the safe default.
- Link insight reports to an experiment run so replays have a durable, citable outcome.
- Re-run the guided tour only against the checked-in Langfuse JSONL so no live credentials or paid model calls are spent.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
