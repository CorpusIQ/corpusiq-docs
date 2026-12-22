---
title: "DARE - De-Anthropocentric Research Engine Setup"
description: "yogsoth-ai/de-anthropocentric-research-engine: 3.6K combined installs across 96 listings; a 271-skill research graph for AI-native science."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yogsoth-ai-de-anthropocentric-research-engine-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "research", "science", "autonomous agents"]
---

# DARE - Setup Guide

**Source:** [yogsoth-ai/de-anthropocentric-research-engine](https://www.skills.sh/yogsoth-ai/de-anthropocentric-research-engine) via skills.sh - 3.6K combined installs across 96 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 568 stars, NOASSERTION license (README states MIT + NO CLAUDE, MITNC-1.0), `main` branch, last pushed 2026-12-21, 271 skills in `skills/<name>/SKILL.md` plus 4 product shells (287 files).
**Category:** AI research / autonomous research graph
**Quality Tier:** 🟡 Yellow. 20 of 96 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

DARE (De-Anthropocentric Research Engine) is a research skill graph from Yogsoth AI, built by Pthahnix. It is not a tool that helps you do research; it is the research procedure itself, written as 271 markdown skills an agent executes. You set a direction, DARE crystallizes it into a North Star and an executable Research Spec, then runs the spec phase by phase against explicit completion gates and backtrack conditions.

The graph layers 51 tactics over 216 SOPs, with 4 product shells (entry, catalog, write-spec, execute-spec). Nothing runs before the spec is approved, and an interrupted run resumes from the last complete append-only checkpoint. The library ships with no runtime, no dependencies, and no API key, and it binds to no retrieval tool.

The design is notable for two commitments. First, an arsenal rather than a pipeline: tactics are loaded in any order and the spec records the conditions under which its sequence is abandoned. Second, contracts rather than prose: every node carries input contract, procedure, output contract, quality gates, and a failure clause, so a node finishes only when a stated condition is objectively satisfied, never because its steps were performed.

## Installation

The README documents one install path, which takes the whole graph:

```bash
npx skills add yogsoth-ai/de-anthropocentric-research-engine --skill '*'
```

Run it from your own project directory, not from a clone of the repository. A partial install breaks call edges, because a tactic that loads a missing SOP has no fallback. Nothing else needs configuring: no `npm install`, no API keys, no MCP config file.

Two entry points follow:

```text
/dare
/research-catalog
```

`/dare` is the guided path: it crystallizes a North Star and ResearchBrief, drafts a staged spec for your approval, then executes it with checkpoints. `/research-catalog` skips the North Star and approval steps and exposes the 51-tactic index as a toolbox, so the agent plans its own route.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| validate-research-gap | 40 | Test whether an apparent research gap is real and persistent, not an evidence-acquisition artifact. |
| design-mitigation | 39 | Design an intervention that prevents, detects, or removes a failure mode and state residual risk. |
| apply-veto-filter | 39 | Eliminate alternatives that violate a hard threshold and report the exact violation. |
| classify-research-gap | 39 | Classify a candidate research gap by type and record implications for next actions. |
| structured-consensus | 39 | Map disagreement, iterate evidence, and terminate with an output contract of stable consensus. |
| instantiate-transfer | 39 | Turn an abstract transferred principle into a concrete target-domain design. |
| decompose-research-question | 38 | Decompose a complex research question into MECE subquestions and schedule answering order. |
| detect-coverage-gap | 38 | Identify absent or weakly covered regions in a coverage matrix, graph, or taxonomy. |
| score-fmea-risk | 38 | Score severity, occurrence, and detectability to derive action priority for a failure mode. |
| parse-patent-claim | 38 | Parse independent and dependent claim structure and map features to functions. |
| map-analogy | 38 | Map source structure and relations to a target and annotate match quality. |
| identify-obstacles | 38 | Enumerate obstacles blocking a target direction with type and evidence. |
| classify-assumption-vulnerability | 38 | Classify assumptions by load-bearing importance and vulnerability. |
| elicit-weights | 38 | Produce a normalized criterion-weight vector using a selected elicitation method. |
| assess-ranking-consistency | 38 | Audit pairwise and ranking coherence and identify inconsistent cycles. |
| discover-biological-analog | 38 | Identify biological systems that achieve a target function under comparable constraints. |
| canonicalize-entity | 38 | Resolve aliases and near-duplicates into canonical entities while preserving provenance. |
| assess-patent-claim-scope | 38 | Assess claim protection breadth, limitations, overlap, and design-around vulnerability. |
| drill-five-whys | 38 | Ask why iteratively, evidence-checking each causal step toward root cause. |
| navigate-patent-classification | 38 | Traverse IPC and CPC classification neighborhoods to expand or delimit a domain. |
| evaluate-compatibility | 38 | Evaluate logical, empirical, and normative compatibility of a candidate combination. |
| measure-portfolio-diversity | 38 | Quantify portfolio diversity across feature, mechanism, domain, or failure-mode dimensions. |
| biologize-problem | 38 | Translate a problem into biological function and constraint language for analogy search. |
| identify-bottleneck | 38 | Identify the limiting dimension or dependency currently constraining progress. |
| apply-perturbation | 38 | Apply a controlled change to a factor or condition and record the response. |
| construct-evidence-network | 38 | Construct a network-meta-analysis evidence graph and evaluate connectivity. |
| analyze-patent-citation-network | 38 | Analyze patent citation and family relationships to identify central prior art. |
| biomimetic-transfer | 38 | Reframe a problem in biological terms and transfer the causal mechanism back. |
| extract-biological-strategy | 38 | Extract the causal strategy by which a biological analog achieves its function. |
| analogical-discovery | 38 | Abstract relational structure, map it to a target, and instantiate transferable mechanisms. |
| specify-relationship | 38 | Specify direction, functional form, and theoretical basis among variables. |
| trace-patent-family | 38 | Trace priority, family membership, and citations until family structure stabilizes. |
| extract-evidence-record | 38 | Extract a schema-declared evidence record from a source with provenance. |
| build-domain-ontology | 38 | Construct a tool-independent domain ontology with typed relations and hierarchy. |
| trace-assumption-cascade | 38 | Trace downstream claims and methods that fail when an assumption is invalidated. |
| structured-red-team | 38 | Map attack surfaces, generate attack vectors, and aggregate weaknesses. |
| search-minimal-flip | 38 | Search for the smallest change that flips a target conclusion or claim. |
| analyze-temporal-trajectory | 38 | Analyze ordered trajectories including regime changes and inflection points. |
| evaluate-optionality | 38 | Evaluate staging, deferral, and reversible-commitment option value under uncertainty. |
| map-patent-white-space | 38 | Map protected feature combinations and identify plausibly unprotected white space. |
| select-solution-variants | 38 | Select candidate variants under fitness, novelty, constraint, and diversity criteria. |
| validate-mitigation-effect | 38 | Re-run the failure test after a mitigation and verify risk actually decreases. |
| construct-hierarchy | 38 | Construct an acyclic is-a, part-of, instance-of hierarchy with explicit roots. |
| assess-patent-legal-status | 38 | Classify observed patent legal status and flag jurisdiction dependence. |
| audit-explanatory-compression | 38 | Test whether a simple explanation earns its compression by making risky predictions. |
| mine-patent-landscape | 38 | Map a patent landscape using families, classifications, assignees, and filing dynamics. |
| counterfactual-causal-analysis | 38 | Intervene on factors, construct counterfactual worlds, and test necessity and sufficiency. |

The remaining 49 indexed listings range from 37 to 37 installs.

## Why This Matters for Hermes Agents

Research is where most agent pipelines fall over: a fixed sequence of stages cannot return from experiment design back to literature review when the evidence base turns out to be insufficient. DARE replaces that with a navigable arsenal whose routing authority sits with the executing agent, and whose plan is a first-class object that records when it should be abandoned.

The completion contract is the part worth copying. Every tactic ends because a stated condition is objectively satisfied, not because its steps were performed; every failure clause states what the output looks like when the work did not hold. That gives the caller a diagnosis instead of silence, which is exactly what a builder needs when wiring an agent into a longer pipeline.

The state design is also load-bearing for agents: eight Delta fields append to per-phase context files as numbered checkpoints, and earlier checkpoints are never edited. The live plan is a projection rebuilt by replaying those events, so plan and history cannot drift apart, and recovery is a matter of replaying to the last complete checkpoint.

For a Hermes-style agent that already has retrieval, the library fits cleanly because it binds to no retrieval tool and declares no MCP server, API key, or allowed-tools field. You hand results in from whatever search you already have, and the graph owns everything downstream.

## Usage

| You say | What happens |
|---|---|
| "Give me a research direction for membrane-protein folding" | Crystallizes a North Star and ResearchBrief, drafts a staged Research Spec for approval, then executes it phase by phase with checkpoints. |
| "/research-catalog" | Exposes the 51-tactic capability menu; the agent plans its own route and loads tactics as it goes. |
| "Validate whether this research gap is real" | Runs validate-research-gap and keeps every candidate rejected as closed on record. |
| "Red-team this conclusion" | Maps attack surfaces, generates attack vectors, and aggregates weaknesses into a resilience picture. |
| "What breaks if this assumption is false?" | Traces the assumption cascade and distinguishes local from cascading failure. |
| "Map the white space in this patent landscape" | Mines the patent landscape and maps plausibly unprotected feature combinations. |
| "Design an experiment that could falsify this" | Runs design-falsification-test with explicit completion criteria and a failure clause. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yogsoth-ai/de-anthropocentric-research-engine/main/skills/validate-research-gap/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/yogsoth-ai/de-anthropocentric-research-engine/main/skills/dare/SKILL.md | head -12
```

After installing, run `/dare` with a small research direction and confirm it returns a Research Spec for your approval before executing. The README notes that `context/` is a runtime artifact created in your own project, not part of the repository.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| validate-research-gap | Pass | Warn | Pass |
| design-mitigation | Pass | Pass | Pass |
| apply-veto-filter | Pass | Pass | Pass |
| classify-research-gap | Pass | Pass | Pass |
| structured-consensus | Pass | Warn | Pass |
| instantiate-transfer | Pass | Pass | Pass |
| decompose-research-question | Pass | Pass | Pass |
| detect-coverage-gap | Pass | Pass | Pass |
| score-fmea-risk | Pass | Pass | Pass |
| parse-patent-claim | Pass | Pass | Pass |
| map-analogy | Pass | Pass | Pass |
| identify-obstacles | Pass | Pass | Pass |
| classify-assumption-vulnerability | Pass | Pass | Pass |
| elicit-weights | Pass | Pass | Pass |
| assess-ranking-consistency | Pass | Pass | Pass |
| discover-biological-analog | Pass | Pass | Pass |
| canonicalize-entity | Pass | Pass | Pass |
| assess-patent-claim-scope | Pass | Pass | Pass |
| drill-five-whys | Pass | Pass | Pass |
| navigate-patent-classification | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. Every sampled skill carries a Pass on the Gen Agent Trust Hub and Snyk; two (validate-research-gap and structured-consensus) carry Warn on Socket. The library declares no tools, API keys, or MCP servers, so the review surface is mostly the skill text itself.

## Limitations

- Snapshot data, verified 2026-12-22: 3,606 combined installs across 96 indexed listings; 568 GitHub stars; NOASSERTION license (the README states MIT + NO CLAUDE, MITNC-1.0, which is not a standard permissive OSI license); last pushed 2026-12-21. Counts drift over time.
- The 96 indexed listings are flat research operations; 49 of them sit at 37 installs and are summarized in the tail line above.
- A partial install breaks the graph: tactics that reference a missing SOP have no fallback, so the whole-library install is the intended path.
- The library owns coverage, saturation, and stop conditions but not retrieval; you must supply search tools from your own agent.
- The custom `/research-catalog` route gives up the approval step and the checkpoint log, so an interrupted run does not resume.
- The MITNC-1.0 clause restricts use by one named party; treat the license terms before redistribution or commercial embedding.

## Related

- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Evlog Skills - Structured Logging Review for Agents](/hermes/skills/catalog/evloghq-evlog-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole graph with `--skill '*'`; a partial install silently breaks tactics that load a missing SOP.
- Read the five-part structure (input contract, procedure, output contract, quality gates, failure clause) of any tactic before wiring it into a pipeline.
- Use `/dare` for production research and reserve `/research-catalog` for exploratory work you do not need to resume.
- Pair the STRUCTURING family with a persistent knowledge graph such as the recommended wiki-vault MCP server.
- When swapping retrieval providers, no skill edit is needed; the library is explicitly decoupled from retrieval.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
