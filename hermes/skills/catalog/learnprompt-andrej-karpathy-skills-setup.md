---
title: "LearnPrompt Karpathy Skills - Agent Methods Suite Setup"
description: "learnprompt/andrej-karpathy-skills: 2.9K combined installs across 15 listings; 15 Karpathy-inspired agent skills distilled from his public posts and Gists."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/learnprompt-andrej-karpathy-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "karpathy", "agentic engineering", "methodology"]
---

# LearnPrompt Karpathy Skills - Setup Guide

**Source:** [learnprompt/andrej-karpathy-skills](https://www.skills.sh/learnprompt/andrej-karpathy-skills) via skills.sh - 2.9K combined installs across 15 indexed listings; first seen Dec 14, 2026 (evening sweep)
**GitHub:** 134 stars, MIT license, `main` branch, last pushed 2026-07-10, one top-level directory per skill plus an `install.sh`
**Category:** Agent methodology and workflow skills
**Quality Tier:** 🟠 Orange - Snyk flags one sampled skill with Fail and two with Warn, on a repo whose README is a third-party learning compilation of Karpathy's public posts.

`learnprompt/andrej-karpathy-skills` packages 14 working methods plus one router, all distilled from Andrej Karpathy's public X posts and Gists between 2023 and 2026. Each skill has a trigger phrase, an execution flow, and an acceptance criterion, and the suite can be chained into four named workflows: idea to launch, research to publish, anti-bias decisions, and a monthly checkup.

The router, karpathy-methodology, picks which method to load based on the task. The README is written in Chinese and carries an explicit disclaimer: this is a learning compilation with translation and packaging only, not endorsed by Karpathy himself. The skills themselves are English with clear trigger conditions.

## Installation

The README gives a one-line install for Codex, Claude Code, OpenCode, OpenClaw, and Hermes:

```bash
npx skills add learnprompt/andrej-karpathy-skills
```

Skills sit at the repo root, one directory per skill, each with its own SKILL.md. The repo also ships `install.sh` and a `.claude-plugin/marketplace.json`, and the README documents four workflows that chain multiple skills in sequence.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| karpathy-agentic-engineering | 219 | Run agent-driven workflows with a 7-step inner loop and clear success criteria. |
| karpathy-methodology | 206 | Route to the right Karpathy method for the task at hand. |
| karpathy-minimalism | 205 | Cut dependencies and rewrite bloated code as minimal, agent-native tools. |
| karpathy-education-first | 200 | Make everything you build teachable with nano-project explanations. |
| karpathy-understanding-first | 199 | Verify what the AI built and own your understanding of it. |
| karpathy-supply-chain-hygiene | 197 | Audit dependencies and shrink the supply chain attack surface. |
| karpathy-system-prompt-learning | 197 | Encode strategy into system prompts so the model behaves predictably. |
| karpathy-llm-wiki | 194 | Build and maintain an LLM-powered personal knowledge base. |
| karpathy-autoresearch | 193 | Run an autonomous research loop that iterates on experiments and git branches. |
| karpathy-vibe-to-agentic | 188 | Move a vibe-coded prototype to rigorous, production-ready iteration. |
| karpathy-idea-files | 188 | Capture ideas as abstract Gist-style specs for agents to implement. |
| karpathy-output-evolution | 187 | Upgrade LLM output from plain text to HTML, slides, and dashboards. |
| karpathy-meta-reflection | 186 | Audit which skills are atrophying versus improving in a monthly pass. |
| karpathy-practice-environments | 184 | Build sandbox environments where agents can try, fail, and learn. |
| karpathy-llm-simulator | 181 | Simulate expert debates and opposing viewpoints instead of one answer. |

All 15 indexed listings clear the 150-install threshold and appear in the table above.

## Why This Matters for Hermes Agents

This suite is a distillation of Karpathy's public engineering philosophy turned into executable skills. The value is not any single prompt but the pairings: vibe-to-agentic formalizes the transition from prototype to disciplined iteration, and understanding-first is the counterweight that insists you verify what the agent built rather than outsourcing your judgment.

The methodology router is the piece most other suites lack. Instead of loading everything, it selects two or three skills for the task, which keeps context small and the workflow focused. For a Hermes agent that already carries a large skill library, a routing skill that maps task type to method is a useful pattern to copy.

The llm-simulator and supply-chain-hygiene skills apply directly to agent operations: one stress-tests a decision by simulating opposing experts, and the other audits the dependencies an agent is about to pull in.

## Usage

| You say | What happens |
|---|---|
| "Set up an agentic workflow for this repo" | karpathy-agentic-engineering applies the 7-step inner loop. |
| "I don't know which method to use" | karpathy-methodology routes the task to the right skills. |
| "Audit this project's dependencies" | karpathy-supply-chain-hygiene reviews and pins dependencies. |
| "This prototype kind of works, now what" | karpathy-vibe-to-agentic formalizes the path to production. |
| "Argue against this idea" | karpathy-llm-simulator simulates opposing experts. |
| "Make a nano tutorial from this code" | karpathy-education-first writes a beginner-facing explanation. |

## Verification

Probe the skills before installing. The agentic-engineering skill and the README both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/learnprompt/andrej-karpathy-skills/main/karpathy-agentic-engineering/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/learnprompt/andrej-karpathy-skills/main/README.md | head -20
```

Every skill is a top-level directory with a SKILL.md at the repo root; karpathy-methodology also carries a `references/index.md`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-14) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| karpathy-agentic-engineering | Pass | Pass | Pass |
| karpathy-methodology | Pass | Pass | Pass |
| karpathy-minimalism | Pass | Pass | Pass |
| karpathy-education-first | Pass | Pass | Warn |
| karpathy-understanding-first | Pass | Pass | Pass |
| karpathy-supply-chain-hygiene | Pass | Pass | Pass |
| karpathy-system-prompt-learning | Pass | Pass | Pass |
| karpathy-llm-wiki | Pass | Pass | Warn |
| karpathy-autoresearch | Pass | Pass | Pass |
| karpathy-vibe-to-agentic | Pass | Pass | Fail |
| karpathy-idea-files | Pass | Pass | Pass |
| karpathy-output-evolution | Pass | Pass | Pass |
| karpathy-meta-reflection | Pass | Pass | Pass |
| karpathy-practice-environments | Pass | Pass | Pass |
| karpathy-llm-simulator | Pass | Pass | Pass |

The sample covers all 15 indexed listings, so this is a full census. karpathy-vibe-to-agentic carries the only Snyk Fail, and education-first and llm-wiki carry Snyk Warns; the other twelve sampled skills are all-Pass.

## Limitations

- Snapshot data, verified 2026-12-14: 2,924 combined installs across 15 indexed listings; 134 GitHub stars; MIT; last pushed 2026-07-10. Counts drift over time.
- The repository has not been pushed since 2026-07-10, so the skills are stable but not under active development.
- This is a third-party compilation of Karpathy's public posts and Gists with translation and packaging only; it is not endorsed by Karpathy.
- The README is written in Chinese while the SKILL.md bodies are English, so non-Chinese readers should rely on the skill files themselves.
- The skills are markdown instructions with no scripts or network calls, but several embed opinions that may not suit every project.

## Related

- [Karpathy Guidelines - Coding Discipline Skill](/hermes/skills/catalog/karpathy-guidelines-setup)
- [Karpathy LLM Wiki - Knowledge Base Skill Setup](/hermes/skills/catalog/karpathy-llm-wiki-setup)
- [Superpowers - Agentic Skills Framework & Development](/hermes/skills/catalog/superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with karpathy-methodology and let it route you instead of loading all 15 skills.
- Chain idea-files, agentic-engineering, minimalism, and supply-chain-hygiene for the idea-to-launch workflow.
- Use llm-simulator for decisions and understanding-first for everything the agent built for you.
- The four README workflows are the intended entry point; name them explicitly to avoid the router being shadowed by other skills.
- Keep the skills lean: karpathy-minimalism pairs naturally with supply-chain-hygiene for dependency-light projects.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
