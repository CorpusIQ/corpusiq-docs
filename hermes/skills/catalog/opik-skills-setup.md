---
title: "Opik Skills - LLM Observability and Evaluation Setup"
description: "comet-ml/opik-skills: 1,923 combined installs across 20 indexed listings of LLM observability and evaluation skills for the Opik platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/opik-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "llm observability", "evaluation", "opik"]
---

# Opik Skills - LLM Observability and Evaluation Setup

**Source:** [comet-ml/opik-skills](https://www.skills.sh/comet-ml/opik-skills) via skills.sh - 1,923 combined installs across 20 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [comet-ml/opik-skills](https://github.com/comet-ml/opik-skills), 9 stars, Apache-2.0 license, branch main, last pushed 2026-12-04, not archived. Eleven SKILL.md files live under skills/<name>/SKILL.md, with reference docs for tracing, evaluation and SDK snippets; the skills.sh index surfaces 20 listings including per-language and alias entries.

**Category:** LLM observability and evaluation - instrument, trace, evaluate and ship LLM apps on Opik.

**Quality Tier:** 🟠 Orange. 10 of 20 skills sampled: 25 Pass, 4 Warn, 1 Fail verdicts across the three scanners. Snyk returned the single Fail on opik-instrument and Warn on instrument, opik-explain, opik-diagnose and opik-test.

Opik Skills is the official skill pack for the Opik LLM observability and evaluation platform, built by Comet. It teaches coding agents to instrument applications with Opik tracing, run evaluations, and make ship-or-hold decisions from real numbers. The pack is generated: skills are authored in comet-ml/opik-mcp under plugins/opik/skills/ and published here automatically, so edits are overwritten by the next sync.

The skills form a workflow. opik is the SDK reference, opik-instrument adds tracing and verifies a trace lands, opik-evaluate builds and runs evaluations, opik-compare reads before/after deltas, and opik-verify issues the ship/hold verdict against an explicit release policy. The credibility mechanism is deterministic reads: every skill works over the SDK by default and uses the hosted Opik MCP only when connected, so results stay grounded in the same traces and experiments a human would inspect in the Opik UI.

## Installation

```bash
npx skills add comet-ml/opik-skills -g --all
```

Before use, authenticate Opik once in the environment where the agent runs:

```bash
opik configure          # Python
npx opik-ts configure   # TypeScript
```

To install the pack together with the Opik MCP server (no SDK needed):

```bash
uvx opik@latest mcp configure
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| opik | 570 | SDK reference: tracing, span types, framework integrations, prompt library |
| instrument | 389 | Add Opik tracing to an existing app and verify a trace lands |
| opik-instrument | 131 | End-to-end instrumentation with language and framework detection |
| opik-evaluate | 130 | Build and run an LLM evaluation, return scores and the experiment link |
| opik-explain | 118 | Root-cause a trace or a pattern across traces |
| opik-diagnose | 118 | Rank the traces worth attention: issues, errors, latency, regressions |
| opik-verify | 87 | Ship or hold verdict against an explicit release policy |
| opik-test | 87 | Turn a failing trace into a repeatable regression check |
| opik-optimize | 87 | Optimize a prompt with the Agent Optimizer, keep the winner |
| opik-compare | 87 | Compare a candidate against the baseline, read per-metric deltas |
| opik-online-eval | 86 | Take an LLM judge live on production traffic |
| opik-annotate | 1 | Set up a human annotation queue with a custom annotator view |

The table lists the top 12 of 20 indexed listings; opik-connect, threads-conversations, instrument-typescript, instrument-python, evaluation-suites, evaluate, agent-ops and agent-config also ship with 4 installs each.

## Why This Matters for Hermes Agents

A Hermes agent that changes a prompt or a retrieval step cannot tell whether the change helped without numbers. These skills give Hermes a closed loop: instrument the app, run an evaluation, compare the candidate against a baseline, then read a ship-or-hold verdict with every release criterion shown pass/fail. That fits the evaluation and quality-gating lane of a Hermes workflow, where an agent must ground a merge decision in measured deltas rather than a vibe. The mechanism that keeps answers grounded is deterministic reads over the SDK: the compare skill returns per-metric deltas and worst rows, and verify ties the verdict to an explicit policy of regressions, pass rate, safety-tagged cases, latency and cost budgets. Because every skill degrades to SDK scripting when the MCP is absent, Hermes keeps working without extra infrastructure.

## Usage

| You say | What happens |
|---|---|
| "Add Opik tracing to this FastAPI app" | Hermes runs opik-instrument, adds minimal tracing, and confirms a trace lands |
| "Instrument this TypeScript OpenAI app" | Hermes loads instrument and adds tracing for the detected framework |
| "Evaluate my agent against this dataset" | Hermes runs opik-evaluate and returns an experiment with scores and its link |
| "Did my fix work?" | Hermes runs opik-compare and reads back which cases broke and which were fixed |
| "Is this safe to ship?" | Hermes runs opik-verify and returns a verdict with each criterion pass/fail |
| "What is broken in production?" | Hermes runs opik-diagnose and returns a ranked shortlist of traces |

## Verification

```bash
ls ~/.claude/skills | grep -i opik
curl -s https://raw.githubusercontent.com/comet-ml/opik-skills/main/skills/opik/SKILL.md | head -20
opik --version
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| opik | Pass | Pass | Pass |
| instrument | Pass | Pass | Warn |
| opik-instrument | Pass | Pass | Fail |
| opik-evaluate | Pass | Pass | Pass |
| opik-explain | Pass | Pass | Warn |
| opik-diagnose | Pass | Pass | Warn |
| opik-verify | Pass | Pass | Pass |
| opik-test | Pass | Pass | Warn |
| opik-optimize | Pass | Pass | Pass |
| opik-compare | Pass | Pass | Pass |

25 Pass, 4 Warn and 1 Fail cells across 30 sampled cells; the single Snyk Fail on opik-instrument and four Warns mean this pack is worth a closer look before running instrument in production.

## Limitations

- Snapshot data, verified 2026-12-04: 1,923 combined installs across 20 indexed listings; 9 GitHub stars; Apache-2.0 license; last pushed 2026-12-04. Counts drift over time.
- The repository is generated from comet-ml/opik-mcp, so direct edits to these skills are overwritten by the next sync.
- Requires an Opik account and one-time authentication (opik configure or npx opik-ts configure) before skills can wire up instrumentation.
- The opik-instrument skill carries the only Snyk Fail; the remaining samples split between Pass and Warn on Snyk.

## Related

- [Langfuse Agent Skills - LLM Observability Setup](/hermes/skills/catalog/langfuse-agent-skills-setup) - another LLM observability platform, useful as a direct Opik alternative
- [LangSmith Skills - LLM Evaluation & Tracing Setup](/hermes/skills/catalog/langsmith-skills-setup) - LangChain's tracing and evaluation counterpart to Opik
- [Arize Phoenix Skills - LLM Observability for Agents](/hermes/skills/catalog/arize-phoenix-skills-setup) - open-source observability skills that pair with Opik's evaluation loop
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the full pack with `-g --all` so the workflow skills (instrument, evaluate, compare, verify) are all present; they are designed to chain.
- Run `opik configure` once before the first agent task, otherwise instrumentation skills will fail to land a trace.
- Cheapest verification: curl the raw opik SKILL.md at the main branch and confirm the frontmatter renders.
- Expect the opik-instrument skill to carry the only Snyk Fail; read the security page before using it in a production repo.
- Use the MCP only when you want live reads; the skills fall back to SDK scripting and keep working with no MCP.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
