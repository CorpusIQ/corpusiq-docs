---
title: "Rafael Quintanilha Skills - Orchestration and PT-BR Setup"
description: "rafaelquintanilha/skills: 0.5K combined installs across 2 listings; Codex subagent orchestration and native Brazilian Portuguese writing skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rafaelquintanilha-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "codex orchestration", "portuguese writing"]
---

# Rafael Quintanilha Skills - Setup Guide

**Source:** [rafaelquintanilha/skills](https://www.skills.sh/rafaelquintanilha/skills) via skills.sh - 0.5K combined installs across 2 indexed listings; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 53 stars, no LICENSE file, `master` branch, last pushed 2026-09-11, two self-contained skills under `skills/<name>/SKILL.md` (each with an `agents/` file; better-portuguese also ships `references/`), 52 files.
**Category:** Agent orchestration and Brazilian Portuguese (PT-BR) writing
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

rafaelquintanilha/skills is a small two-skill repository by Rafael Quintanilha. It pairs `orchestrate`, a skill for coordinating Codex subagents, with `better-portuguese`, a skill for writing and editing natural Brazilian Portuguese. Both skills ship as self-contained directories with their own `SKILL.md`, and the repository validates itself with a shared `npm run validate` step.

The better-portuguese skill is unusually evaluation-driven: the repository carries an `evals/better-portuguese/` tree with a baseline, a harness, judge scripts and dozens of fixtures, so the writing quality bar is measured rather than asserted. The orchestrate skill targets Codex and its collaboration tools, and the README recommends installing it globally for Codex.

## Installation

Install both skills with the skills CLI, or one skill by name:

```bash
npx skills@latest add rafaelquintanilha/skills
npx skills@latest add rafaelquintanilha/skills --skill better-portuguese
```

Orchestrate is built for Codex and its collaboration tools, so install it globally for Codex:

```bash
npx skills@latest add rafaelquintanilha/skills --skill orchestrate --agent codex --global
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| orchestrate | 348 | Coordinate Codex subagents when independent work improves completion time or review quality; keeps tightly coupled work with the root agent. |
| better-portuguese | 159 | Write, rewrite, translate, edit or review PT-BR prose with native syntax, vocabulary, punctuation and cadence; preserves technical terms and identifiers. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Delegating independent work to subagents is a core agent pattern, and getting the split wrong is expensive: handing tightly coupled work to a subagent fragments context, while doing everything in the root agent leaves parallelism on the table. The orchestrate skill encodes the decision - delegate when independent work materially improves time or review quality, keep coupled work local - so the split is explicit rather than improvised.

For builders targeting Brazilian users, better-portuguese closes a real quality gap. Machine translation and English-first prose read as foreign to PT-BR readers, and the skill's rules for syntax, punctuation and cohesion, plus its rule to preserve technical terms, keep documentation and UI copy native instead of merely translated. The evaluation harness behind it makes that claim measurable.

## Usage

| You say | What happens |
|---|---|
| "Split this repo-wide refactor across subagents" | Loads orchestrate and decides which work to delegate to Codex subagents and which to keep coupled. |
| "Rewrite this changelog in Brazilian Portuguese" | Loads better-portuguese and rewrites with native PT-BR syntax and cadence. |
| "Translate this help text to PT-BR" | Loads better-portuguese and translates while preserving technical terms and identifiers. |
| "Review this Portuguese transcript" | Loads better-portuguese and edits for punctuation, cohesion and vocabulary. |
| "Coordinate independent Codex tasks" | Loads orchestrate and assigns clear ownership with integrated results. |

## Verification

Confirm the two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rafaelquintanilha/skills/master/skills/orchestrate/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/rafaelquintanilha/skills/master/skills/better-portuguese/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| orchestrate | Pass | Pass | Pass |
| better-portuguese | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings, with 5 Pass and 1 Warn across the three scanners. The single Warn lands in better-portuguese under Snyk; both listings were sampled, so neither is left unreviewed here.

## Limitations

- Snapshot data, verified 2026-12-31: 507 combined installs across 2 indexed listings; 53 GitHub stars; no LICENSE file; last pushed 2026-09-11. Counts drift over time.
- The repository carries no LICENSE file, so treat it as source-available rather than under a standard permissive license.
- orchestrate is built for Codex and its collaboration tools; other agents get the coordination guidance but not the Codex-specific tooling.
- better-portuguese is scoped to PT-BR: the skill itself says not to use it for other Portuguese varieties, verbatim quotations or literal transcripts.
- The better-portuguese evaluation fixtures and harness live under `evals/` and are not part of the installed skill.

## Related

- [Paperclip Skills - AI Agent Orchestration Setup](/hermes/skills/catalog/paperclipai-paperclip-setup)
- [BMad Loop - BMAD Dev Cycle Orchestrator Setup](/hermes/skills/catalog/thecontstruct-bmad-loop-setup)
- [Claude Writing Skills - Long-form Writing Toolkit Setup](/hermes/skills/catalog/xiaomoboy-claude-writing-skills-setup)
- [i18nstack - Localization Toolkit for Coding Agents Setup](/hermes/skills/catalog/i18n-agent-i18nstack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Use better-portuguese when the source material is English but the audience is PT-BR, not merely because a conversation is in Portuguese.
- Ask for the result, not the skill name: the agent picks the right skill from its description.
- If you work in Codex, install orchestrate globally so its collaboration guidance is always available.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
