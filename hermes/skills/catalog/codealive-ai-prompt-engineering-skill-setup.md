---
title: "Prompt Engineering Skill - CodeAlive AI Setup"
description: "codealive-ai/prompt-engineering-skill: 0.2K combined installs across 2 listings; archived prompt-engineering skill, now in ai-driven-development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/codealive-ai-prompt-engineering-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "prompt engineering", "ai-driven development"]
---

# Prompt Engineering Skill - Setup Guide

**Source:** [codealive-ai/prompt-engineering-skill](https://www.skills.sh/codealive-ai/prompt-engineering-skill) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 21 stars, no LICENSE file (the README states MIT), `main` branch, archived, last pushed 2026-05-04, one SKILL.md at the repo root with a `references/` directory of prompting guides (17 files).
**Category:** Prompt engineering
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

This repository is the archived home of a prompt-engineering skill that has been consolidated into the CodeAlive-AI/ai-driven-development umbrella collection. The original skill now lives at ai-driven-development/skills/prompt-engineering, and this archive remains read-only for git history reference.

The skill's reference material spans the breadth of prompt craft: prompting techniques and an introduction, a failure taxonomy, a prompt audit checklist, prompting risks, and mistake categories covering context, debt, hallucinations, security and structure, plus family-specific prompting guides for Claude, Gemini 3 and GPT-5. The two indexed listings are the skill itself and a misspelled duplicate of the same name.

## Installation

The repository is archived; install from the new consolidated location instead:

```bash
npx skills add CodeAlive-AI/ai-driven-development --skill prompt-engineering
```

Or install the whole umbrella collection (18 skills plus 1 hook):

```bash
npx skills add CodeAlive-AI/ai-driven-development
```

For a Claude Code plugin install, use `/plugin marketplace add CodeAlive-AI/ai-driven-development` then `/plugin install ai-driven-development@ai-driven-development`. Issues and pull requests for the prompt-engineering skill should be filed against the new repository.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| prompt-engineering | 97 | Universal prompt-engineering guidance, now maintained in ai-driven-development. |
| prompt-engeneering | 69 | Misspelled duplicate listing of the same skill; resolves to the same archived repo. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

The reference directory reads as a complete prompt engineering handbook in skill form: an introduction, a catalog of techniques, a taxonomy of failures, and mistake lists that name the failure modes (lost context, technical debt, hallucinations, security slips, structure errors) with a checklist to audit a prompt before use.

For a builder, the notable part is the consolidation model: eight separate skill and protocol repositories were merged into one umbrella collection that follows the Agent Skills open standard, so the skills work across Claude Code, Codex CLI, OpenCode, Cursor, Gemini CLI, Antigravity and any agent that supports `npx skills add`.

Because the source repo is archived, the practical guidance is to install from ai-driven-development; the archived listing remains for anyone whose tooling still points at the old path.

## Usage

| You say | What happens |
|---|---|
| "Improve this prompt" | The skill applies its techniques and failure taxonomy to the prompt. |
| "Audit my prompt before I ship it" | The prompt audit checklist runs through risks and structure. |
| "Why did the model hallucinate here?" | The mistakes-hallucinations reference explains the failure mode. |
| "Write a prompt for Gemini 3" | The family-specific guide applies Gemini 3 prompting conventions. |

## Verification

Confirm the archived SKILL.md exists on the `main` branch before relying on the old path:

```bash
curl -fsSL https://raw.githubusercontent.com/codealive-ai/prompt-engineering-skill/main/SKILL.md | head -12
```

The live skill is maintained at ai-driven-development/skills/prompt-engineering, so verify the new location before installing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| prompt-engineering | Pass | Pass | Warn |
| prompt-engeneering | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. Both carry a Warn on Snyk and a Pass on the other two scanners, with no Fail results.

## Limitations

- Snapshot data, verified 2026-12-21: 166 combined installs across 2 indexed listings; 21 GitHub stars; no LICENSE file; last pushed 2026-05-04. Counts drift over time.
- The repository is archived and read-only; install and issues belong to the ai-driven-development repository.
- The README states MIT, but the archived repository carries no LICENSE file.
- The two indexed listings resolve to the same skill; one is a misspelled duplicate.
- The skill's reference material was authored before the consolidation and may not reflect the latest umbrella-collection revisions.

## Related

- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Dot Skills - 96-Skill Agent Engineering Collection Setup](/hermes/skills/catalog/dot-skills-setup)
- [Open SDD Skills - Spec-Driven Development Setup](/hermes/skills/catalog/open-skilled-sdd-setup)
- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install from ai-driven-development rather than this archive, so you receive updates.
- Run the prompt audit checklist before any production-facing prompt.
- Read the family-specific guide for the model you are actually targeting rather than mixing conventions.
- Treat the mistake references as a checklist: context, debt, hallucinations, security and structure.
- File issues against the new repository, not this archived one.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
