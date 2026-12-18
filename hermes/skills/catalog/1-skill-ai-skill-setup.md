---
title: "AI Skill - Chinese Skill Discovery and Management Setup"
description: "1-skill/ai-skill: 0.6K combined installs. Chinese-language skill discovery and management over a curated, versioned recommendation library."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/1-skill-ai-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "skill discovery", "chinese language"]
---

# AI Skill - Setup Guide

**Source:** [1-skill/ai-skill](https://www.skills.sh/1-skill/ai-skill) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** [1-skill/ai-skill](https://github.com/1-skill/ai-skill) (5 stars; no LICENSE file; pushed 2026-04-13; branch main; one skill in `ai-skill/SKILL.md` plus recommendations.json, 4 files total)
**Category:** Skill Discovery / Chinese-Language Tooling
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

1-skill publishes a single Chinese-language skill for discovering and managing Agent skills. The author describes it as a curated store for Chinese users: it helps find, evaluate, install and manage skills across a catalog of 88,000+ listings, with a versioned recommendation library refreshed every 2 to 3 days and a 7-point safety verification pass on each recommendation.

The skill is bilingual in practice: it triggers on Chinese discovery phrases as well as English requests, and it routes Chinese-platform scenarios like Xiaohongshu posts, WeChat official accounts and Feishu docs to the appropriate skills. The recommendation data lives in `recommendations.json`, pulled remotely so the curated list updates without reinstalling.

## Installation

```bash
npx skills add 1-SKILL/ai-skill -g -y
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ai-skill | 585 | Chinese-language skill discovery and management: find, evaluate, install and manage Agent skills |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The English-first skill ecosystem leaves a real gap for Chinese-speaking builders: the same "what skill can do X" question is harder to answer when the request is in Chinese and the target workflows are Xiaohongshu posts, WeChat official accounts or Feishu docs. This skill is a discovery layer tuned for exactly that audience, with a curated recommendation list and safety checks instead of a raw search over the whole catalog.

The second gain is versioned curation. Because recommendations are pulled remotely and refreshed every 2 to 3 days, the skill points users at current, verified options rather than a frozen snapshot, which matters when the skill landscape moves as fast as it does.

The third is that it is a router, not a task executor. It deliberately does not trigger while the user is already executing a task with an installed skill, so it stays a discovery assistant that hands off to the right tool instead of competing with it.

## Usage

| You say | What happens |
|---|---|
| "Recommend a skill for writing Xiaohongshu posts" | The skill searches the curated library for Xiaohongshu-capable skills |
| "Find a skill for making presentations" | It matches a presentation skill and offers installation |
| "Recommend some useful skills" | It returns current recommendations from the versioned library |
| "What skills can help with SEO?" | It answers and matches SEO skills across the catalog |

## Verification

Read the skill definition and confirm the install landed. The URLs below returned HTTP 200 when checked with curl on Dec 18, 2026:

```bash
curl -sL https://raw.githubusercontent.com/1-skill/ai-skill/main/ai-skill/SKILL.md
curl -sL https://raw.githubusercontent.com/1-skill/ai-skill/main/README.md
```

Then confirm the skill directory and its recommendation data:

```bash
ls ~/.claude/skills/ai-skill/
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ai-skill | Pass | Warn | Warn |

Gen Agent Trust Hub passes, but Socket and Snyk both raise a Warn on the single skill. The Warns are consistent with the design: the skill pulls a remote `recommendations.json` at runtime and, when the user opts into installation, hands off to `npx skills` to fetch third-party skills, so remote-fetch and supply-chain exposure are part of the model rather than a surprise. Read its skills.sh page before production use and treat any auto-install flow as a trust boundary.

## Limitations

- No LICENSE file in the repo, and GitHub reports no license, so the default all-rights-reserved position applies despite the README stating MIT; ask the author before redistribution.
- Remote data dependency: the recommendation list is pulled at runtime, so the skill is only as current as its remote source and degrades if that endpoint is unavailable.
- Single-skill scope: it discovers and recommends skills but does not execute the tasks itself, so it must be paired with the skills it points to.
- The SKILL.md description is primarily Chinese with an English trigger section, so English-only tooling may not surface the full trigger surface.
- Snapshot data, verified 2026-12-18: 585 combined installs across 1 indexed listing; 5 GitHub stars; no LICENSE file; last pushed 2026-04-13. Counts drift over time.

## Related

- [Ziniao Skills - ERP and Store Automation Setup](/hermes/skills/catalog/ziniao-open-skills-setup)
- [Skill Atlas Skills - Social Scraping and Marketing Setup](/hermes/skills/catalog/skillatlas-skills-setup)
- [skill-creator - Anthropic's Skill Creation Framework](/hermes/skills/catalog/skill-creator-setup)
- [Agent Skill Creator - Skill Generation and Templating Setup](/hermes/skills/catalog/agent-skill-creator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat the remote `recommendations.json` as a trust boundary: review what a recommendation installs before running `npx skills` on it, even after the 7-point verification.
- Ask in Chinese to hit the full trigger surface; the skill's Chinese phrases cover discovery intents that English prompts may miss.
- Use it as a router, not a worker; let it hand off to the installed skill so the two never compete mid-task.
- Refresh expectations on the recommendation list every few days, since it is versioned and updates without reinstall.
- Flag the license ambiguity before any redistribution, since the README says MIT but the repo carries no LICENSE file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
