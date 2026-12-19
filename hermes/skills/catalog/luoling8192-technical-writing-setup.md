---
title: "Technical Writing - Chinese Internal Doc Style Setup"
description: "luoling8192/technical-writing: 0.3K combined installs across 1 listing; a Chinese internal technical writing style skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/luoling8192-technical-writing-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "technical writing", "documentation", "chinese", "style"]
---

# Technical Writing - Setup Guide

**Source:** [luoling8192/technical-writing](https://www.skills.sh/luoling8192/technical-writing) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 228 stars, MIT license, `main` branch, last pushed 2026-05-27, single skill at the repo-root `SKILL.md` plus `agents/openai.yaml` (5 files).
**Category:** Technical writing / internal documentation style
**Quality Tier:** 🟢 Green. 1 of 1 sampled skill, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

technical-writing is a single-skill agent for Chinese internal technical writing. It constrains the tone, syntax and structure of design documents, review drafts, postmortems and share-out posts so the output reads like a technical report instead of marketing copy or prose.

The skill's core rules are concrete: observe before concluding, avoid dash characters and English hyphens for clause separation in Chinese, unify Chinese quotes, cut buzzwords, and argue in numbered steps. It targets Claude Code, Cursor, Codex, Copilot, Windsurf, Gemini, Cline and AMP via skills.sh, with a manual symlink fallback.

## Installation

Install through skills.sh, which detects the current agent and writes to its skills directory:

```bash
npx skills add luoling8192/technical-writing
```

Manual fallback if you prefer not to use skills.sh:

```bash
git clone https://github.com/luoling8192/technical-writing.git ~/repos/technical-writing
mkdir -p ~/.claude/skills
ln -s ~/repos/technical-writing ~/.claude/skills/technical-writing
```

After install, call the skill with the agent's Skill tool or list it in the project's CLAUDE.md or AGENTS.md. OpenAI Codex users can register it via `agents/openai.yaml`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| technical-writing | 273 | Constrains the tone, syntax and structure of Chinese internal technical writing: design docs, review drafts, postmortems and share-outs. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill is a focused style constraint, not a generator. It does not produce content from a template; it rewrites and disciplines the agent's own output so technical documents observe evidence first, argue in numbered steps, and avoid filler and marketing phrasing. For a Hermes agent that writes internal reports in Chinese, that constraint set is a small, high-leverage addition.

The most transferable rules are language-agnostic: gather evidence before concluding, prefer lists over prose for structural information, and cut filler phrases. Even an English-writing agent benefits from the same discipline. The buzzword blocklist approach, a hard list of forbidden terms, is also a reusable mechanism for enforcing any house style.

## Usage

| You say | What happens |
|---|---|
| "Rewrite this design doc for internal review" | The skill restructures the document around background, current state, hypothesis, sections, impact and observability. |
| "This article reads like marketing copy" | The skill removes buzzwords, empty evaluatives and premature conclusions. |
| "Turn these chat logs into a shareable doc" | The skill organizes the discussion into a structured, argument-ordered document. |
| "Explain this module boundary and its evolution" | The skill constrains the explanation to observed facts with a numbered argument order. |
| "Check this draft for tone" | The skill flags buzzwords, translation-isms and conclusion-first phrasing. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/luoling8192/technical-writing/main/SKILL.md | head -8
```

After installing, confirm the skill directory exists in the agent skills folder and that `agents/openai.yaml` is present for Codex registration.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| technical-writing | Pass | Pass | Pass |

The sample covers the single indexed listing, which carries Pass across all three scanners with no Warn or Fail verdicts. The skill is a static instruction file with no scripts or network access, so there is little attack surface; review the Buzzword Blocklist in SKILL.md if you want to customize it.

## Limitations

- Snapshot data, verified 2026-12-18: 273 combined installs across 1 indexed listing; 228 GitHub stars; MIT license; last pushed 2026-05-27. Counts drift over time.
- The skill is written in Chinese and its rules are specific to Chinese technical prose, so non-Chinese output gains little beyond the general evidence-first discipline.
- It is not suited to UI copy, marketing copy, external help docs or mechanical API references.
- The repo has not been pushed since 2026-05-27, so treat the rule set as stable but unmaintained.

## Related

- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [Hermes Agent Self-Evolution - Auto-Learning Skill Framework](/hermes/skills/catalog/hermes-agent-self-evolution-setup)
- [Fintech Algorithms - Quantitative Finance Library Setup](/hermes/skills/catalog/islambaraka90-fintech-algorithms-library-setup)
- [Nature Skills - Academic Writing Setup](/hermes/skills/catalog/nature-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- List technical-writing in the project's CLAUDE.md or AGENTS.md so the agent uses it automatically for internal docs.
- Pair it with a design-doc or review workflow so the style constraint applies at the moment of writing.
- Add your own banned terms to the Buzzword Blocklist to extend the house style.
- For Codex, register via `agents/openai.yaml` instead of the skills.sh path.
- The manual symlink fallback keeps the repo editable so you can tune SKILL.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
