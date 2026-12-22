---
title: "DSPy Skills - Programming Not Prompting LMs Setup"
description: "lebsral/DSPy-Programming-not-prompting-LMs-skills: 1.1K combined installs across 95 listings; build reliable AI features with DSPy."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lebsral-dspy-programming-not-prompting-lms-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "dspy", "llm"]
---

# DSPy Skills - Setup Guide

**Source:** [lebsral/DSPy-Programming-not-prompting-LMs-skills](https://www.skills.sh/lebsral/DSPy-Programming-not-prompting-LMs-skills) via skills.sh - 1.1K combined installs across 95 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 13 stars, no LICENSE file, `main` branch, last pushed 2026-06-28, skills at `skills/<name>/SKILL.md` with per-skill audit.yaml, examples.md, and reference.md (494 files).
**Category:** LLM programming / DSPy framework
**Quality Tier:** 🟠 Orange. 20 of 95 sampled skills, 3 scanners each: 45 Pass, 14 Warn, 1 Fail.

DSPy Skills is a library of 95 AI skills for Claude Code, Cursor, Codex, Cline, Windsurf, and other coding agents, built on the DSPy framework for programming language models with composable modules instead of hand-written prompts. The pitch is right in the name: programming, not prompting.

The entry point is a single router skill, `/ai-do`. You describe what you want to build in plain language, and it routes you to the right skill with a ready-to-use prompt and install instructions. Behind it sit problem-oriented skills (build a chatbot, stop hallucinations, switch models, parse messy text) and, for people who already think in DSPy vocabulary, API-first skills keyed to specific modules like dspy.Predict, dspy.ChainOfThought, and dspy.MIPROv2.

Each skill directory holds a SKILL.md with the main instructions, plus examples.md and reference.md loaded on demand, an audit.yaml, and evals. You do not need to know DSPy to use the skills; they guide you through everything.

## Installation

The recommended path installs all 95 skills in one command:

```bash
npx skills add lebsral/DSPy-Programming-not-prompting-LMs-skills
```

The CLI prompts you to pick skills and agents. Install everything non-interactively with:

```bash
npx skills add lebsral/DSPy-Programming-not-prompting-LMs-skills --all -y
```

Or install globally:

```bash
npx skills add lebsral/DSPy-Programming-not-prompting-LMs-skills -g
```

A Claude Code plugin marketplace route and a git-clone route are also documented, and the router alone can be installed as a single slash command with `curl` into `~/.claude/commands/ai-do.md`. Manage installed skills with `npx skills list`, `npx skills check`, `npx skills update`, and `npx skills remove`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ai-stopping-hallucinations | 94 | Stop AI from making things up: citation enforcement, faithfulness checks, and grounding via retrieval. |
| ai-switching-models | 63 | Switch providers or models without breaking things, with re-optimization and model comparison. |
| ai-do | 29 | Router: describe your AI problem and get routed to the right skill with a ready-to-use prompt. |
| ai-building-chatbots | 27 | Build a conversational assistant with memory and state for support, helpdesk, or onboarding. |
| ai-reasoning | 26 | Add multi-step reasoning with ChainOfThought, ProgramOfThought, and MultiChainComparison. |
| ai-improving-accuracy | 25 | Measure and systematically improve AI quality with evaluation and prompt optimization. |
| ai-sorting | 24 | Auto-sort, categorize, or label content with classification and intent detection. |
| ai-fine-tuning | 23 | Fine-tune models on your data to maximize quality and cut costs. |
| ai-parsing-data | 23 | Pull structured data from messy text: invoices, emails, entities, and text-to-JSON. |
| ai-generating-data | 23 | Generate synthetic training data when real examples are scarce. |
| ai-taking-actions | 22 | Build AI that calls APIs, uses tools, and completes multi-step tasks. |
| ai-scoring | 22 | Score, grade, or evaluate things against a rubric with justifications. |
| ai-writing-content | 21 | Generate articles, reports, blog posts, and marketing copy with AI. |
| ai-following-rules | 21 | Make AI follow rules and policies: format enforcement, JSON schema, and constraints. |
| ai-monitoring | 21 | Know when AI breaks in production: quality tracking, drift detection, and alerting. |
| ai-testing-safety | 21 | Red-team AI and find jailbreaks and prompt injections before launch. |
| ai-fixing-errors | 21 | Fix broken AI features: parse errors, timeouts, and intermittent failures. |
| ai-querying-databases | 21 | Text-to-SQL and natural language database questions over Postgres, MySQL, and Snowflake. |

The remaining 77 indexed listings range from 3 to 20 installs.

## Why This Matters for Hermes Agents

Prompt engineering fails at scale because prompts are brittle: a string that works for GPT-4 breaks on Claude, and tuning by trial and error plateaus fast. DSPy replaces that with composable modules that compile into optimized prompts, and these skills wrap that approach into a menu a coding agent can follow step by step.

The router is the piece worth adopting. A single `/ai-do` entry point means an agent, or a user who does not know the catalog, can state an intent in plain language and get routed to the right skill with a ready-to-run prompt and an install line. That pattern lowers the cost of entry to zero.

The per-skill layout is also agent-friendly: SKILL.md carries the instructions, while examples.md and reference.md stay out of context until needed, so the agent is not paying tokens for reference material it never uses.

For a builder wiring agents into a product, the problem-oriented skills map directly to production concerns: accuracy, cost, safety, monitoring, and error recovery. The 28-skill dspy-build, 9-skill dspy-quality, and 8-skill dspy-ops plugin groups are a reasonable default install for a shipping AI feature.

## Usage

| You say | What happens |
|---|---|
| "/ai-do I want to build a support ticket classifier" | Routes to ai-sorting, generates a ready-to-run prompt, and tells you what to install. |
| "My AI keeps making up facts" | Loads ai-stopping-hallucinations and adds citation enforcement and grounding via retrieval. |
| "Switch us from OpenAI to Anthropic without breaking outputs" | Loads ai-switching-models and re-optimizes prompts for the new provider. |
| "Pull invoices out of these messy emails into JSON" | Loads ai-parsing-data and builds a structured extraction pipeline. |
| "Is our AI safe to launch?" | Loads ai-testing-safety and runs adversarial and jailbreak testing before release. |
| "Why did our AI give that wrong answer?" | Loads ai-fixing-errors to diagnose parse errors, timeouts, and intermittent failures. |
| "Deploy our AI behind an API" | Loads ai-serving-apis to wrap the pipeline in FastAPI endpoints. |

## Verification

Confirm the router and a sample skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lebsral/DSPy-Programming-not-prompting-LMs-skills/main/skills/ai-do/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/lebsral/DSPy-Programming-not-prompting-LMs-skills/main/skills/ai-sorting/SKILL.md | head -12
```

After installing, run `npx skills list` to confirm the skills landed in your agent, then try `/ai-do` with a small problem to confirm routing works. `npx skills check` reports whether updates are available.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ai-stopping-hallucinations | Pass | Warn | Pass |
| ai-switching-models | Pass | Pass | Pass |
| ai-do | Pass | Pass | Warn |
| ai-building-chatbots | Pass | Warn | Warn |
| ai-reasoning | Pass | Pass | Warn |
| ai-improving-accuracy | Pass | Pass | Warn |
| ai-sorting | Pass | Pass | Pass |
| ai-fine-tuning | Pass | Pass | Pass |
| ai-parsing-data | Pass | Pass | Warn |
| ai-generating-data | Pass | Pass | Pass |
| ai-taking-actions | Pass | Pass | Warn |
| ai-scoring | Pass | Pass | Warn |
| ai-writing-content | Pass | Pass | Fail |
| ai-following-rules | Pass | Pass | Warn |
| ai-monitoring | Pass | Pass | Warn |
| ai-testing-safety | Pass | Pass | Warn |
| ai-fixing-errors | Pass | Pass | Pass |
| ai-querying-databases | Pass | Pass | Warn |
| ai-searching-docs | Pass | Pass | Warn |
| ai-kickoff | Pass | Pass | Pass |

The sample covers 20 of 95 indexed listings. Every sampled skill passes the Gen Agent Trust Hub; 14 sampled skills carry a Warn (mostly on Snyk) and ai-writing-content carries a Snyk Fail. The skills guide the agent through installing third-party Python packages, so review the dependency chains your workflow pulls in.

## Limitations

- Snapshot data, verified 2026-12-22: 1,127 combined installs across 95 indexed listings; 13 GitHub stars; no LICENSE file; last pushed 2026-06-28. Counts drift over time.
- The repository carries no LICENSE file, so redistribution terms are unstated; treat the code as all-rights-reserved until the author clarifies.
- Only 18 of 95 indexed listings carry 21 or more installs; the other 77 sit at 3 to 20 installs and are summarized in the tail line above.
- Skills guide the agent through installing DSPy and third-party packages; the underlying Python dependency chains are the main supply-chain surface, and one sampled skill carries a Snyk Fail.
- The repo is actively reorganized, and a README note warns that `npx skills update` may fail on pre-1.12.2 installs, which need a remove-and-reinstall.

## Related

- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [React Router Skills - Data and Framework Modes](/hermes/skills/catalog/react-router-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `/ai-do` alone; it routes to the right skill and tells you what to install, so you do not need to learn 95 names.
- Install the three problem groups (dspy-build, dspy-quality, dspy-ops) as a default set for shipping an AI feature, and reach for the dspy-api group when you think in DSPy vocabulary.
- Re-run `npx skills add ... --all -y` when new skills are released; `npx skills update` only updates what you already have.
- If an update fails after a version change, remove and reinstall rather than fighting the YAML migration.
- Let the agent load examples.md and reference.md on demand instead of pasting them into context; that is how the skill keeps token cost down.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
