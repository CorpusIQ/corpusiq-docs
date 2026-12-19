---
title: "LLM Council - Five Advisor Decision Skill Setup"
description: "aiwithremy/claude-skills-llm-council: 2.2K combined installs across 1 listing; run decisions through 5 AI advisors with peer review and final verdict."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aiwithremy-claude-skills-llm-council-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "decision support", "llm", "deliberation"]
---

# LLM Council - Setup Guide

**Source:** [aiwithremy/claude-skills-llm-council](https://www.skills.sh/aiwithremy/claude-skills-llm-council) via skills.sh - 2.2K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 3,667 stars, no LICENSE file, `main` branch, last pushed 2026-04-26, a single SKILL.md at the repo root with README.md (2 files).
**Category:** Decision support and LLM deliberation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

LLM Council is a single Claude skill by Ole Lehmann that turns one question into five expert opinions plus a final verdict. It adapts Andrej Karpathy's LLM Council methodology: five advisors each reason about the question from a different angle, peer-review each other's takes, and a chairman synthesizes the result into one recommendation that shows where the advisors agree, where they clash, and what to actually do.

The skill works in Claude Code and Claude Cowork (claude.ai), and it is purely a prompt/instruction file with no scripts. The README is explicit about scope: it shines on decisions with genuine uncertainty and a high cost of getting it wrong, and it is the wrong tool for single-right-answer questions, creation tasks or summarization.

## Installation

The README has no terminal install command and no `npx skills add` line; it walks non-technical users through asking Claude to install the SKILL.md. The skills.sh listing command is:

```bash
npx skills add aiwithremy/claude-skills-llm-council
```

The README's two manual paths both lean on Claude to place the file. Either paste the install request into a new chat:

```text
Please install this Claude skill for me. The SKILL.md file lives in this GitHub repo: https://github.com/aiwithremy/claude-skills-llm-council
```

Or download SKILL.md from the repo and ask Claude to set it up from the downloaded file. Claude fetches or reads the file and puts it in the right location, or tells you exactly what to click if your setup needs a manual upload.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| llm-council | 2,177 | Run one question through 5 AI advisors with peer review and a chairman's final verdict. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Single-model answers hide their own uncertainty: you get one perspective and no way to tell if it is great or merely plausible. The council pattern fixes that by forcing multiple independent takes on the same question, then surfacing agreement and disagreement explicitly before a recommendation is offered. For a builder, the valuable artifact is less the specific skill than the process it encodes, which is portable to any multi-turn agent setup.

Because the whole skill is one SKILL.md with no code, it is also the lowest-risk way to add an adversarial or red-team layer to a decision loop: install it and trigger it on a launch, pricing or architecture choice to get disagreement on demand.

The honest scoping matters too. The README lists bad council questions up front (fact lookups, creation tasks, summarization), which keeps the skill from being misapplied as a general assistant. That boundary discipline is worth copying into any skill you write.

## Usage

| You say | What happens |
|---|---|
| "Should I launch a $97 workshop or a $497 course?" | Five advisors weigh in from different angles, peer-review each other, and the chairman returns a synthesized recommendation. |
| "pressure-test this pricing page" | The council critiques the copy and pricing from multiple perspectives. |
| "Which of these 3 positioning angles is strongest?" | Advisors argue each angle and the chairman reports where they agree and clash. |
| "war room this hiring decision" | Five perspectives plus peer review plus a final verdict on the hire. |
| "run the council on whether to pivot from X to Y" | The council stress-tests the pivot and returns a recommendation with the disagreement spelled out. |
| "What's the capital of France?" | The README flags this as a bad council question: one right answer, no need for perspectives. |

## Verification

Confirm the skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aiwithremy/claude-skills-llm-council/main/SKILL.md | head -12
```

The repo has just two files (README.md and SKILL.md), so that fetch is the whole skill. After install, trigger it with any of the README's phrases ("council this", "run the council on ...", "pressure-test this", "stress-test this", "war room this") and confirm the five advisors plus verdict run.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| llm-council | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. The skill carries Pass on the Gen Agent Trust Hub and Socket, and a Warn on Snyk. It has no scripts or dependencies, so the surface is the prompt text itself, which is worth a read before trusting the process.

## Limitations

- Snapshot data, verified 2026-12-19: 2,177 combined installs across 1 indexed listing; 3,667 GitHub stars; no LICENSE file; last pushed 2026-04-26. Counts drift over time.
- The repo has no LICENSE file, so treat it as source-available until a license grant is added.
- The skill is a single instruction file with no code; it orchestrates the host model's own reasoning rather than executing anything.
- It is a decision-support tool, not a general assistant; the README warns it off single-right-answer questions, creation and summarization.
- The skill is described for Claude Code and Claude Cowork; behavior on other SKILL.md-capable hosts is unverified.

## Related

- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [Codex Plugin for Claude Code - Setup Guide](/hermes/skills/catalog/openai-codex-plugin-cc-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the council only where there is real uncertainty and a bad call is expensive; for a known answer it will only tell you what you did not want to hear.
- Pick any of the README's trigger phrases ("council this", "run the council on X", "pressure-test this", "war room this") to fire it.
- Because the skill has no scripts, read the SKILL.md once so you know exactly what the advisors are instructed to do before you lean on the verdict.
- It runs in Claude Cowork (claude.ai) as well as Claude Code, so the same skill covers the browser and terminal surfaces.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
