---
title: "WeChat Article Typesetting Skill - Layout Setup"
description: "cy-chenyue/wechat-typesetting-cy: 0.2K combined installs across 1 listing; designs a fresh WeChat article layout per piece with four publish gates."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cy-chenyue-wechat-typesetting-cy-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "wechat", "article layout", "typesetting"]
---

# WeChat Article Typesetting Skill - Setup Guide

**Source:** [cy-chenyue/wechat-typesetting-cy](https://www.skills.sh/cy-chenyue/wechat-typesetting-cy) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 76 stars, Apache-2.0 license, `main` branch, last pushed 2026-09-19, a single root `SKILL.md` with `references/`, `scripts/`, `assets/`, `evals/` and `tests/`, 27 files.
**Category:** WeChat Official Account article layout and typesetting
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

cy-chenyue/wechat-typesetting-cy is a single skill for typesetting WeChat Official Account articles. It deliberately ships no templates: it reads each article and designs the layout fresh, deriving the structure, reading rhythm, style, colors and fonts from the content itself. Two articles never get the same layout; the only invariant is that the result must display correctly after pasting into the WeChat editor.

The process is read, design on site (producing a design plan plus two alternative style directions), implement with WeChat-safe methods, then one-click copy from a preview page into the editor. Four independent publish gates run before delivery: content integrity, WeChat compatibility, output contract, and a real 390 px Chrome render.

## Installation

The README carries no `npx skills add` line; for any harness that supports Agent Skills, the skills.sh listing command is:

```bash
npx skills add cy-chenyue/wechat-typesetting-cy
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wechat-typesetting-cy | 209 | Reads an article and designs a fresh WeChat layout per piece, then verifies it through four publish gates before a one-click copy. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

WeChat article editors are strict about HTML: unsupported CSS, flex layout, iframes and unmarked text all break on paste, and a design that looks good in a browser can render badly on a phone. This skill encodes those constraints as hard rules plus a verified implementation method, so an agent produces a layout that survives the editor instead of a pretty page that fails on paste.

The design side is the more reusable lesson: the skill answers five questions about a piece (what the reader should feel, what shape the information takes, how fast it moves, what color the content world is, what form language fits) rather than pulling from a template. That is the difference between laying out content and decorating it.

For Hermes agents, the four publish gates are the close-the-loop part: content integrity, compatibility, output contract and a real mobile render each verify independently, so a deliverable is checked before it ships rather than after.

## Usage

| You say | What happens |
|---|---|
| "Lay out this article for my WeChat account" | Reads the article, designs a fresh layout, and hands back a preview page with a one-click copy button. |
| "Restyle it in a warmer, handmade look" | Re-designs the layout in the requested style direction without touching the text. |
| "Check my article before I publish" | Runs the four publish gates and reports any content, compatibility or contract failures. |
| "Match the style of a leading food account" | Benchmarks the chosen content direction and designs to that standard. |
| "Show me two other looks" | Produces two alternative style directions you can switch to in one sentence. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cy-chenyue/wechat-typesetting-cy/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wechat-typesetting-cy | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2027-01-01: 209 combined installs across 1 indexed listing; 76 GitHub stars; Apache-2.0; last pushed 2026-09-19. Counts drift over time.
- The skill is Chinese-market specific; its interface text and documentation are written for WeChat Official Account publishing in Chinese.
- The README and skill description are in Chinese, so English-speaking users rely on the SKILL.md structure and the repo scripts.
- There is a single indexed listing, so the sampled security verdict covers the whole suite.
- Last pushed 2026-09-19, so treat the tooling as a few months old when checking against the current WeChat editor.

## Related

- [GZH Design - WeChat Article Layout Skill Setup](/hermes/skills/catalog/gzh-design-skill-setup)
- [md2wechat - WeChat Official Account Publishing Setup](/hermes/skills/catalog/geekjourneyx-md2wechat-skill-setup)
- [WeChat Studio - Official Account Publishing Setup](/hermes/skills/catalog/chouheiwa-wechat-studio-setup)
- [WeChat Article Extractor - Article Extraction Setup](/hermes/skills/catalog/wechat-article-extractor-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the result ("lay this out for my account"), not the skill name; the skill derives the design from the article itself.
- Name a style direction or brand color in one sentence to switch the whole layout without re-typing the article.
- Approve the 390 px mobile render before pasting; the real-Chrome gate is the one that catches phone breakage.
- Keep media placeholders in place and swap them in the editor; videos must be inserted through the editor's video button, pasting will not carry them.
- Record a winning design as a reference case card in style-directions.md so it informs future work without being copied.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
