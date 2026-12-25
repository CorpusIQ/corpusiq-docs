---
title: "Happy Figure Skill - Scientific Figure Prompts Setup"
description: "baikemark/happy-figure-skill: 0.2K combined installs across 1 listing; turns research content into structured scientific figure prompts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/baikemark-happy-figure-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "scientific figures", "research", "image prompts"]
---

# Happy Figure Skill - Setup Guide

**Source:** [baikemark/happy-figure-skill](https://www.skills.sh/baikemark/happy-figure-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 214 stars, `main` branch, last pushed 2026-06-03, GitHub metadata reads NOASSERTION while the README states CC BY-NC-SA 4.0, one SKILL.md at the root with references/ and a scripts/ helper, 12 files.
**Category:** Scientific figure prompt generation for AI image models
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

happy-figure-skill compiles papers, figure captions, proposals and research plans into structured, reproducible prompts for scientific image models. It does not generate images itself; it reads research content, picks a domain master (CS/ML, materials chemistry, biomedicine, or an adaptive unknown-domain master), a figure type and a model card, then emits a prompt tuned for Nano Banana Pro, Qwen Image 2, GPT Image 2 and similar models.

It is the agent-skill companion to the Happy Figure tutorial by Datawhale. The repository README is Chinese (with an English translation), and the single indexed listing is the root SKILL.md plus a references/ set for domain, figure-type and model cards.

## Installation

```bash
npx skills add BAIKEMARK/happy-figure-skill
```

Then in Claude Code or Codex, ask for the outcome rather than the skill name, for example "Use happy-figure-skill to turn this methods section into a technical roadmap prompt for Nano Banana Pro."

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| happy-figure-skill | 190 | Compile papers, abstracts, methods and captions into structured figure prompts: it chooses a domain master, figure type and model card, then emits a reproducible prompt. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Scientific figures fail in predictable ways: hallucinated data, wrong labels, misleading arrows and text the model mangles. This skill attacks that by separating three decisions (domain, figure type, target model) and constraining each, so the output is a prompt with a visible-text whitelist, an explicit ban on fabricated content and a defined arrow semantics.

For builders, the useful pattern is the domain-master design: CS/ML papers get ACM/NeurIPS-style information organization while biomedicine gets BioRender/Cell-style visual language, and unknown fields get an adaptive master instead of a generic one. That is a routing layer worth copying for any multi-domain generation task.

## Usage

| You say | What happens |
|---|---|
| "Make a graphical abstract prompt from this paper" | Reads the paper, picks a domain master and emits a Graphical Abstract prompt for the chosen model. |
| "Turn my methods into a technical roadmap" | Produces a technical-roadmap figure prompt with step counts and reading direction constrained. |
| "Make a mechanism diagram for this reaction" | Selects the materials-chemistry master and emits a mechanism prompt with cause and effect arrows. |
| "Match the style of this reference figure" | Applies a reference-style patch on top of the chosen master, copying only layout and palette. |
| "Output only the final prompt" | Skips the explanation and returns just the drawing prompt. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/baikemark/happy-figure-skill/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| happy-figure-skill | Pass | Pass | Pass |

The single sampled skill carries 3 Pass across all three scanners. Note the repository is licensed CC BY-NC-SA 4.0 (non-commercial) even though GitHub metadata reads NOASSERTION.

## Limitations

- Snapshot data, verified 2026-12-24: 190 combined installs across 1 indexed listing; 214 GitHub stars; GitHub metadata reads NOASSERTION while the README states CC BY-NC-SA 4.0 (non-commercial); last pushed 2026-06-03. Counts drift over time.
- It produces prompts only; it does not generate images, retouch outputs or run post-processing.
- It refuses to fabricate data charts, statistics or significance markers; those must come from real data.
- Output is a draft, not a submission-ready figure; the README asks authors to verify science, labels and arrows before publishing.

## Related

- [Qodex AI Agent Skills - 81 Skill Starter Library](/hermes/skills/catalog/qodex-ai-agent-skills-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [10x CLI Skills - Course Content for Agents](/hermes/skills/catalog/10x-cli-skills-setup)
- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the skill confirm the direction with 2-3 short candidates before paying for generation when style would change the prompt.
- Name the target model only when it changes label density or structure; otherwise it defaults to a model-neutral prompt.
- Keep figure text to a few short labels; the model mangles long sentences.
- Treat the prompt as a draft; human-verify science, arrows and labels before submission.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
