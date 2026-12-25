---
title: "Lovstudio Skills - 268 Free Agent Skills Suite Setup"
description: "lovstudio/skills: 4.4K combined installs across 96 listings; free agent skills for creative work, productivity, development, office docs and video."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lovstudio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "document conversion", "office automation", "video creation", "creative work"]
---

# Lovstudio Skills - Setup Guide

**Source:** [lovstudio/skills](https://www.skills.sh/lovstudio/skills) via skills.sh - 4.4K combined installs across 96 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 74 stars, MIT license, `main` branch, last pushed 2026-12-23, one skill per folder under `skills/<name>/SKILL.md`, 5,629 files.
**Category:** Office automation, document conversion, design, content creation and video production (PDF, Word, slide decks, forms, images, WeChat tooling, videos)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 42 Pass, 9 Warn, 3 Fail.

lovstudio/skills is the top-level index for the Lovstudio ecosystem, a large catalog of free agent skills for creative work, productivity and development. The README counts 268 free skills while skills.sh indexes 96 listings, and installs concentrate in document conversion (PDF, Word, slide decks), form filling, image creation and a wide set of WeChat and Chinese content tooling. Every public skill is free to install with no sign-in, membership or credits required; third-party services, media and models keep their own terms.

The suite spans office automation (any2pdf, any2docx, any2deck), design and branding, academic writing and translation, content creation, and a full video creation section. Many skills depend on a shared branding-consistency skill that keeps visible copy aligned with its audience and publishing context.

## Installation

The repository ships its own installer. Install one skill by name, or pull the catalog through the skills.sh listing:

```bash
npx lovstudio skills add video-studio -g -y
npx skills add lovstudio/skills
```

The README's installer is `npx lovstudio skills add <name>` (`-g` installs globally, `-y` skips prompts); the README carries no `npx skills add` line, so `npx skills add lovstudio/skills` is the skills.sh listing command. Dependencies resolve automatically and free distribution files are read from the catalog.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lovstudio-thesis-polish | 146 | Polish an MBA thesis across language, structure, argument and originality. |
| lovstudio-png2svg | 117 | Convert a PNG to a crisp SVG with the background removed and curves smoothed. |
| lovstudio-write-professional-book | 114 | Write a full multi-chapter technical, tutorial or monograph book from an outline. |
| lovstudio:any2pdf | 103 | PDF Master: typeset Markdown into a publication-quality PDF with 16 themes, including Songti reading. |
| lovstudio-any2pdf | 102 | PDF Master (hyphen-prefixed listing of the same skill): typeset Markdown to a publication-quality PDF. |
| contract-review-pro | 101 | Four-layer professional contract review with structured risk comments, a summary, opinion and a Mermaid flowchart. |
| lovstudio-translation-review | 97 | Review a Chinese to English translation against the original across six quality dimensions. |
| lovstudio:any2docx | 94 | Word Master: convert Markdown into a clean, professionally styled Word document. |
| lovstudio-any2deck | 93 | Turn any content into a styled slide deck with 17 looks, exportable to PPTX or PDF. |
| lovstudio-fill-form | 91 | Fill Word (.docx) form templates automatically with clean CJK typography. |
| lovstudio-anti-wechat-ai-check | 90 | Legacy scan of Chinese text for surface writing patterns; new work routes to lov-human-writing. |
| lovstudio-expense-report | 86 | Turn a pile of invoices into a categorized Excel expense report. |
| lovstudio-image-creator | 85 | Create an image, designed graphic or image prompt. |
| lovstudio-fill-web-form | 84 | Answer online forms using your own knowledge base as the source of truth. |
| lovstudio-any2docx | 83 | Word Master (hyphen-prefixed listing of the same skill): convert Markdown to a styled Word document. |
| lov-branding-consistency | 82 | Keep visible copy aligned with its audience, brand role, component and publishing context. |

The remaining 80 indexed listings range from 19 to 81 installs.

## Why This Matters for Hermes Agents

Document conversion is a recurring chore that is easy to get subtly wrong: PDF typesetting, Word styling and slide layout all have exacting rules that a generic agent tends to approximate. This suite packages those rules as small, task-scoped skills, so a Hermes agent produces a publication-quality PDF, a clean Word file or a styled deck instead of an unstyled export.

The suite is also a broad bridge to Chinese market workflows: WeChat article handling, Xiaohongshu research, Chinese to English translation review, ICP website filing and Chinese text scanning for AI writing patterns. Builders serving those markets get tested tooling instead of improvising against unfamiliar platforms.

The heavy dependency on branding-consistency is worth noting: outputs stay on-brand because a shared skill enforces audience and brand role. For Hermes agents, that means install one workflow skill and the brand guard travels with it.

## Usage

| You say | What happens |
|---|---|
| "Convert this Markdown into a styled PDF" | Loads any2pdf and typesets the content with one of 16 themes. |
| "Make a slide deck from my notes" | Loads any2deck and turns the content into a styled deck, exported to PPTX or PDF. |
| "Turn these invoices into an expense report" | Loads expense-report and produces a categorized Excel report. |
| "Fill in this Word form" | Loads fill-form and fills the .docx template with clean CJK typography. |
| "Review this contract for me" | Loads contract-review-pro and returns a four-layer review with risk comments and a summary. |
| "Make a short video from my interview recording" | Loads a video creation skill and cuts the footage into a vertical short with captions. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lovstudio/skills/main/skills/any2pdf/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/lovstudio/skills/main/skills/contract-review-pro/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lovstudio-thesis-polish | Pass | Pass | Pass |
| lovstudio-png2svg | Pass | Pass | Pass |
| lovstudio-write-professional-book | Warn | Pass | Warn |
| lovstudio:any2pdf | not parsed | not parsed | not parsed |
| lovstudio-any2pdf | Pass | Pass | Pass |
| contract-review-pro | Pass | Pass | Warn |
| lovstudio-translation-review | Pass | Pass | Pass |
| lovstudio:any2docx | not parsed | not parsed | not parsed |
| lovstudio-any2deck | Pass | Pass | Pass |
| lovstudio-fill-form | Pass | Pass | Pass |
| lovstudio-anti-wechat-ai-check | Pass | Pass | Pass |
| lovstudio-expense-report | Pass | Pass | Pass |
| lovstudio-image-creator | Pass | Warn | Warn |
| lovstudio-fill-web-form | Pass | Warn | Warn |
| lovstudio-any2docx | Pass | Pass | Pass |
| lov-branding-consistency | Pass | Pass | Warn |
| lovstudio-event-poster | Fail | Pass | Fail |
| lovstudio-document-illustrator | Pass | Pass | Pass |
| lovstudio-wxmp-cracker | Warn | Pass | Fail |
| lovstudio-pdf2png | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings, with 42 Pass, 9 Warn and 3 Fail across the three scanners. The three Fail cells land in lovstudio-event-poster (Gen Agent Trust Hub and Snyk) and lovstudio-wxmp-cracker (Snyk). Two listings (lovstudio:any2pdf and lovstudio:any2docx) carry not parsed for all three scanners, so no verdict exists for them yet.

## Limitations

- Snapshot data, verified 2026-12-24: 4,375 combined installs across 96 indexed listings; 74 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict here; the rest are unreviewed.
- The README counts 268 skills while skills.sh indexes 96 listings, so the catalog size differs by source.
- Two listings (lovstudio:any2pdf and lovstudio:any2docx) have not parsed verdicts on all three scanners, so their security pages carry no result yet.
- The README uses its own `npx lovstudio skills add` installer; the `npx skills add lovstudio/skills` listing command is separate.
- Many skills target Chinese market platforms (WeChat, Xiaohongshu, ICP filing) and some require local accounts or third-party services with their own terms.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Novel Writer Skills - Chinese Fiction Writing Suite Setup](/hermes/skills/catalog/novel-writer-skills-setup)
- [CC Polymath - Atomic Skills Discovery Setup Guide](/hermes/skills/catalog/rand-cc-polymath-setup)
- [Skill Stack - Context Engineering Skills Setup](/hermes/skills/catalog/skill-stack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `npx lovstudio skills add <name>`; the full catalog is large and short lists route more reliably.
- Let branding-consistency install as a dependency; it keeps every output's copy on-brand without extra work.
- Pair any2pdf, any2docx and any2deck when one document must ship as PDF, Word and slides.
- Prefer the hyphen-prefixed listings for installs; the colon-prefixed listings point at the same skills but carry no parsed security verdict.
- Legacy skills (anti-wechat-ai-check, article output) route new work to their replacements, so check the description before relying on them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
