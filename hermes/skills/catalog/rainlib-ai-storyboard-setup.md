---
title: "AI Storyboard - Film Storyboarding Agent Skills Setup"
description: "rainlib/ai-storyboard: 1.2K combined installs across 4 listings; Claude skills that turn scripts into beat boards, storyboards, and motion prompts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rainlib-ai-storyboard-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "storyboarding", "video generation", "prompt engineering"]
---

# AI Storyboard - Setup Guide

**Source:** [rainlib/ai-storyboard](https://www.skills.sh/rainlib/ai-storyboard) via skills.sh - 1.2K combined installs across 4 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 64 stars, GPL-3.0 license, main branch, last pushed 2026-01-11, skills under .claude/skills/name/SKILL.md with per-skill reference files and templates, 27 files.
**Category:** Film and video storyboarding / AI media generation skills
**Quality Tier:** 🟢 Green. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

AI Storyboard (rainlib/ai-storyboard) is an AI-driven storyboard production system built on the Claude Agent plus Skill architecture. A Producer agent coordinates four specialized sub-agents, Scriptwriter, Storyboard Artist, Director, and Animator, through a five-stage pipeline from script to motion prompts.

The system enforces a 4C framework (Clear, Concise, Consistent, Progressive) and produces prompts targeting Nano Banner, Midjourney, Gemini, and DALL-E. The README is written in Chinese, while the generated prompts themselves are English for best image and video model compatibility.

## Installation

The README carries no npx skills add line. The skills.sh listing command is:

```bash
npx skills add rainlib/ai-storyboard
```

The README's quick start is workflow-oriented rather than install-oriented: create an episode script in script/, then interact with Claude in stages (beat breakdown, beat board, sequence board, motion prompts). The system reads scripts from script/ and writes generated artifacts to outputs/, with no external dependencies beyond Claude Code or claude.ai/code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scriptwriter-skill | 551 | Create episodic scripts with series continuity and adapt story concepts into visual narratives. |
| film-storyboard-skill | 411 | Create storyboards from scripts and generate visual prompts for beat boards or sequence boards. |
| storyboard-review-skill | 106 | Review storyboard outputs at any production stage and provide QA feedback for the Director agent. |
| animator-skill | 89 | Convert static image sequences into motion prompts for AI video platforms. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

The AI Storyboard system is a clean example of role-based sub-agent orchestration expressed as skills. Each stage has an owner, an input contract, and an output artifact, with a Director agent applying a PASS/FAIL review loop that escalates to the Producer after three failures. That review loop is a transferable quality-gate pattern for any multi-step agent pipeline.

The 4C framework (Clear, Concise, Consistent, Progressive) is a compact prompt-engineering discipline worth borrowing directly: word-count budgets per prompt type, verbatim repetition of character identifiers for consistency, and layered inheritance from beat breakdown through sequence board to motion prompts.

The progressive disclosure structure is also instructive: each skill keeps a short SKILL.md up front and loads methodology, motion libraries, and templates from separate reference files only when needed, keeping the agent's context small.

## Usage

| You say | What happens |
|---|---|
| "Write episode 3 of my series" | Loads scriptwriter-skill and writes a script with series continuity and enough beats. |
| "Generate a beat breakdown for this script" | Loads film-storyboard-skill and extracts nine key narrative moments. |
| "Make a beat board from this breakdown" | Loads film-storyboard-skill and emits a nine-cell visual prompt board. |
| "Review this storyboard for consistency" | Loads storyboard-review-skill and returns PASS/FAIL with revision notes. |
| "Turn these stills into motion prompts" | Loads animator-skill and writes motion prompts for the video model. |
| "Adapt my story concept into a visual narrative" | Loads scriptwriter-skill and converts the concept into a beat-ready script. |

## Verification

Confirm the scriptwriter skill exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rainlib/ai-storyboard/main/.claude/skills/scriptwriter-skill/SKILL.md | head -12
```

After installing, confirm the other three skills under .claude/skills/ and the four agent definitions under .claude/agents/ are present, then read the frontmatter description of the skill you plan to use.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scriptwriter-skill | Pass | Pass | Pass |
| film-storyboard-skill | Pass | Pass | Pass |
| storyboard-review-skill | Pass | Pass | Pass |
| animator-skill | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings. All 12 scanner cells pass across Gen Agent Trust Hub, Socket, and Snyk.

## Limitations

- Snapshot data, verified 2026-12-23: 1,157 combined installs across 4 indexed listings; 64 GitHub stars; GPL-3.0; last pushed 2026-01-11. Counts drift over time.
- The README and methodology docs are written in Chinese; the generated prompts are English only.
- The README describes the system as an internal tool with methodology based on public film production standards.
- The GPL-3.0 license applies to any redistribution or derivative work, including skills built on these templates.
- The pipeline assumes a script-first workflow with specific file naming under script/ and outputs/.

## Related

- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [LLM Council - Five Advisor Decision Skill Setup](/hermes/skills/catalog/aiwithremy-claude-skills-llm-council-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Follow the file naming convention (script/ep01-title.md, outputs/beat-board-prompt-ep01.md) so stages chain.
- Establish the character description in Beat 1 and repeat it verbatim in later beats for consistency.
- Let the Director review each stage before moving on, since the pipeline inherits visual elements layer by layer.
- Keep prompt word counts within the 4C budgets (visual description 80-120 words, motion prompt 40-80 words).
- Prompt in English even if the project language is Chinese, since models perform best on English prompts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
