---
title: "Screen Creative Skills - AI Film and Drama Creation Setup"
description: "vangong1999/screen-creative-skills: 6.1K combined installs across 31 listings; AI film and TV creation skills from novel screening to script planning."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vangong1999-screen-creative-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "film production", "drama scripts", "story analysis"]
---

# Screen Creative Skills - Setup Guide

**Source:** [vangong1999/screen-creative-skills](https://www.skills.sh/vangong1999/screen-creative-skills) via skills.sh - 6.1K combined installs across 31 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 565 stars, MIT license, `master` branch, last pushed 2026-12-23, skills under `category/<group>/<skill>/SKILL.md` with a parallel `english-version/` translation tree, 186 files.
**Category:** AI film and TV content creation (drama script planning, story analysis, and IP evaluation)
**Quality Tier:** 🟠 Orange. 20 of 31 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

Screen Creative Skills (vangong1999/screen-creative-skills) is a 31-skill suite for AI-assisted film and television creation. It spans vertical short drama, mid-length drama, long-form TV, film scripts, and IP adaptation from novels and comics. The author shares AI and agent news on X as @huahua11022.

The skills form a full production pipeline: novel screening, story analysis, character analysis, evaluation, creation, series analysis, workflow orchestration, result processing, tools, and knowledge research. Each skill is a standard Agent Skills directory (a SKILL.md plus optional references/ and scripts/) in the open Agent Skills format, usable across Claude Code, Cursor, and Codex. An english-version/ tree carries translated copies of every skill.

## Installation

The README installs via git clone and a per-agent install script, so you can symlink the suite into one or more agents at once. The skills.sh listing installs the suite with `npx skills add vangong1999/screen-creative-skills`; the README itself carries no `npx skills add` line.

```bash
git clone https://github.com/VanGong1999/screen-creative-skills.git
cd screen-creative-skills

./scripts/install-skills.sh claude    # to ~/.claude/skills
./scripts/install-skills.sh cursor    # to ~/.cursor/skills
./scripts/install-skills.sh codex     # to ~/.agents/skills
./scripts/install-skills.sh all       # all three
./scripts/install-skills.sh cursor en # English skills
```

Install into the current project instead with a target directory (for example `./scripts/install-skills.sh .claude/skills`), then validate structure, frontmatter, links and naming with `python3 scripts/validate-skills.py`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| drama-creator | 1,038 | Write and polish vertical short-drama scripts, including outlining, episode drafting, and pacing and hook edits. |
| drama-planner | 467 | Build vertical short drama planning schemes with emotional value analysis, golden three-second hooks, and three-act structure. |
| drama-evaluator | 296 | Score stories against vertical short drama standards, from core satisfaction points and story types. |
| drama-analyzer | 233 | Extract main plot points and analyze dramatic function, turning points and emotional nodes. |
| character-profile | 202 | Generate detailed character profiles for cast bibles, actor references and character sheets. |
| script-evaluator | 192 | Evaluate film and TV scripts across ideological, artistic and entertainment value, with structured scoring. |
| mind-map-generator | 162 | Create visual mind maps via generateTreeMind, returning an image URL and edit link. |
| ip-evaluator | 162 | Evaluate the adaptation value of a novel or comic IP using public web signals plus content. |
| story-outliner | 161 | Summarize characters, relationships and plots into a fluent story outline. |
| plot-keypoints | 160 | Organize the story main line and arrange major plot points by development stage. |
| character-relationships | 159 | Map character relationships, including types, traits, evolution and plot impact. |
| series-analyzer | 156 | Analyze aired series with scene-by-scene and five-element analysis plus web search. |
| drama-workflow | 156 | Orchestrate long-form plot-point and dramatic-function analysis from preprocessing to result merge. |
| web-search | 155 | Fetch latest market information and industry trends for short-drama topics. |
| story-five-elements | 155 | Analyze five core story elements and produce a structured report with an optional mind map. |
| story-outline-evaluator | 151 | Score story outlines on market potential, innovation attributes and content highlights. |

The remaining 15 indexed listings range from 85 to 149 installs.

## Why This Matters for Hermes Agents

The suite is a ready-made map of how to turn a story into a production-ready script, which is exactly the kind of long, multi-stage workflow an agent struggles to hold in context. Each stage is a separate skill with its own references, so an agent can load only the step it is on rather than all 31 at once.

The evaluation skills are the most transferable part for builders: drama-evaluator, script-evaluator and story-outline-evaluator encode concrete scoring dimensions that you can reuse as the grading logic in your own pipeline even if you do not use their exact prompts.

For teams shipping short-drama or IP tooling, the novel-screening and evaluation skills describe a working daily flow: summarize candidates, score them, and rank the top few, which the README says runs in about 15 minutes versus 1 to 2 days by hand.

The workflow skills (drama-workflow and plot-workflow) show a clean pattern for chaining many analysis steps into one orchestrated pass, including explicit sub-skill call chains in their frontmatter.

## Usage

| You say | What happens |
|---|---|
| "Analyze this novel and score its short-drama potential" | Loads novel-summarizer and drama-evaluator to outline and grade the story. |
| "Write an 80-episode vertical short drama from this outline" | Loads drama-planner then drama-creator to plan and draft the episodes. |
| "Generate character profiles for my cast" | Loads character-profile to build detailed character sheets from the story text. |
| "Evaluate this film script before we greenlight it" | Loads script-evaluator for the three-dimension scored review. |
| "Break down how this hit series is structured" | Loads series-analyzer for a scene-by-scene and five-element analysis. |
| "Map the relationships between my main characters" | Loads character-relationships to build the relationship web and conflict lines. |
| "Run the full plot-point analysis pipeline on this long novel" | Loads drama-workflow to split, analyze and merge the report. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/VanGong1999/screen-creative-skills/master/category/creation/drama-creator/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/VanGong1999/screen-creative-skills/master/category/evaluation/drama-evaluator/SKILL.md | head -12
```

After installing, run `python3 scripts/validate-skills.py` to confirm the frontmatter, links and naming are intact, and read a skill's frontmatter `description` before relying on its auto-trigger.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| drama-creator | Pass | Pass | Pass |
| drama-planner | Pass | Pass | Pass |
| drama-evaluator | Pass | Pass | Warn |
| drama-analyzer | Pass | Pass | Pass |
| character-profile | Pass | Pass | Pass |
| script-evaluator | Pass | Pass | Pass |
| mind-map-generator | Pass | Pass | Pass |
| ip-evaluator | Pass | Pass | Pass |
| story-outliner | Pass | Pass | Pass |
| plot-keypoints | Pass | Pass | Pass |
| character-relationships | Pass | Pass | Pass |
| series-analyzer | Pass | Pass | Warn |
| drama-workflow | Pass | Pass | Fail |
| web-search | Pass | Pass | Warn |
| story-five-elements | Pass | Pass | Pass |
| story-outline-evaluator | Pass | Pass | Warn |
| knowledge-query | Pass | Pass | Pass |
| text-splitter | Pass | Pass | Warn |
| plot-points-analyzer | Pass | Pass | Warn |
| detailed-plot-analyzer | Pass | Pass | Pass |

The sample covers 20 of 31 indexed listings. Every skill passes Gen Agent Trust Hub and Socket; the only flags are Snyk-only, with 1 Fail (drama-workflow) and 6 Warn. These are prompt-and-reference skills with a few Python helper scripts, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 6,055 combined installs across 31 indexed listings; 565 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- The primary SKILL.md files are written in Chinese, with the English versions in a parallel english-version/ tree; the two trees are translated copies, so keep them in sync when you edit.
- The web-facing skills (ip-evaluator and web-search) make network calls; the others work on the text you provide.
- The install index and the current tree can drift: a few listings carry install counts while the tree is the source of truth for what actually ships.
- The skills are instruction layers that only help when the agent actually invokes them; they do nothing useful without a story or script to process.

## Related

- [Bailian CLI - Alibaba Model Studio Agent Skills Setup](/hermes/skills/catalog/modelstudio-cli-setup)
- [Agent Reference Skills - 174 Role Playbooks](/hermes/skills/catalog/agent-reference-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the stages you use rather than the whole 31-skill suite, and rely on each SKILL.md description to trigger the right one.
- Chain the workflow skills (drama-workflow, plot-workflow) for long texts instead of calling analysis skills one by one.
- Use ip-evaluator for rights and greenlight checks that need web signals, and novel-evaluator for text-only screening.
- Run `python3 scripts/validate-skills.py` after any edit to the SKILL.md frontmatter or references.
- Read the docs/skill-dependencies.md and docs/workflow-examples.md files for the recommended call chains before composing your own.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
