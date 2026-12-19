---
title: "Woosal1337 Blog - ASD-STE100 Writing Skills Setup"
description: "woosal1337/blog: 0.3K combined installs across 2 listings; ASD-STE100 Simplified Technical English writing skill plus an STE style."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/woosal1337-blog-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "simplified technical english", "writing", "style"]
---

# Woosal1337 Blog - Setup Guide

**Source:** [woosal1337/blog](https://www.skills.sh/woosal1337/blog) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 550 stars, NOASSERTION license, `main` branch, last pushed 2026-12-17, the asd-ste100 skill at `videos/ep01-the-cure-for-ai-slop/asd-ste100/SKILL.md`; ste-writing has no counterpart in the tree (350 files).
**Category:** Writing style / Simplified Technical English
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

This is the personal blog and portfolio of Ege Vusal Chelebi, built with Next.js 14, MDX and Tailwind, and it ships a writing skill inside its video episode folder. The asd-ste100 skill enforces ASD-STE100 Simplified Technical English as a standing style rule rather than an on-request tool, with two layers: one governs the words of every text a human reads, and the other governs the shape of a reply.

The companion listing, ste-writing, appears on skills.sh with 5 installs but has no counterpart in the current repo tree and no description on the listing, so its contents are unverified. The repo license is mixed: code is MIT while blog content and images are all rights reserved, and GitHub reports NOASSERTION.

## Installation

The repo README documents the blog site (`bun install` and `bun dev`) and carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add woosal1337/blog
```

The asd-ste100 skill lives at `videos/ep01-the-cure-for-ai-slop/asd-ste100/` with its own install.py, a Claude Code plugin manifest and Python hooks, so a manual install means copying that folder rather than the repo root.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| asd-ste100 | 283 | Applying ASD-STE100 Simplified Technical English to prose, with strict and STE-flavored word modes. |
| ste-writing | 5 | Not present in the current repo tree and not described on the listing; verify on skills.sh before use. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

The asd-ste100 skill enforces ASD-STE100 Simplified Technical English as a standing style rule rather than an on-request tool, which is the difference between a linter and a style guide. Its two layers split cleanly: layer one governs every word a human reads, and layer two governs the shape of a reply, next action first with numbered steps and no preamble. It explicitly does not touch code, identifiers or command syntax, so it can run over prose without mangling source. The skill is embedded in a personal blog repo rather than a dedicated skills repo, which is why the skills.sh listing is woosal1337/blog. The companion listing, ste-writing, has no counterpart in the current tree, so its description is unverified.

## Usage

| You say | What happens |
|---|---|
| "Rewrite this runbook in Simplified Technical English" | asd-ste100 applies the strict word mode to procedures and safety text. |
| "Remove the AI slop from this page" | The skill rewrites the prose and enforces the controlled style rules. |
| "Make this error message clearer" | asd-ste100 applies the strict mode to the message wording. |
| "Draft a reply that a reader can act on" | Layer two orders the reply: next action first, numbered steps, no preamble. |
| "Check this doc for STE violations" | The skill reviews the text and flags words outside the controlled vocabulary. |

## Verification

Confirm the asd-ste100 skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/woosal1337/blog/main/videos/ep01-the-cure-for-ai-slop/asd-ste100/SKILL.md | head -20
```

The ste-writing listing has no counterpart in the tree, so there is no SKILL.md URL to probe for it; check its skills.sh page directly before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| asd-ste100 | Pass | Pass | Pass |
| ste-writing | Pass | Warn | Pass |

The sample covers 2 of 2 indexed listings with 5 Pass and 1 Warn. The single Warn is ste-writing on Socket; asd-ste100 passes all three scanners. The asd-ste100 skill bundles Python hooks, so review those scripts before installing them into a code review pipeline.

## Limitations

- Snapshot data, verified 2026-12-18: 288 combined installs across 2 indexed listings; 550 GitHub stars; NOASSERTION license; last pushed 2026-12-17. Counts drift over time.
- ste-writing has no counterpart in the current repo tree and no description on the listing; its contents and purpose are unverified.
- The repo is a personal blog plus an embedded skill, so the skill folder must be audited in isolation rather than the whole repository.
- The license is mixed: code is MIT while blog content and images are all rights reserved, and GitHub reports NOASSERTION.
- The skill ships Python hooks and an install.py under the episode folder; review those before adding them to a pipeline.

## Related

- [ASD-STE100 Skill - Simplified Technical English](/hermes/skills/catalog/asd-ste100-skill-setup)
- [Claude Blog - AI Blog Writing and SEO Plugin Setup](/hermes/skills/catalog/claude-blog-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- The skill ships a Claude Code plugin manifest and an install.py under the episode folder; check that path for a manual install.
- Two word modes exist: strict for procedures and safety text, STE-flavored for general prose (the default).
- Load it before writing prose, not just when asked to remove AI slop.
- ste-writing has no tree counterpart; verify what it is on skills.sh before relying on it.
- Audit the skill folder in isolation, since the surrounding repository is a blog site.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
