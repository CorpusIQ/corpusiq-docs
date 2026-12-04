---
title: "GZH Design - WeChat Article Layout Skill Setup"
description: "isjiamu/gzh-design-skill: 2.5K combined installs across 1 indexed listing, Markdown to paste-ready WeChat article HTML for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gzh-design-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "wechat", "markdown", "html", "content layout"]
---

# GZH Design - Setup Guide

**Source:** [isjiamu/gzh-design-skill](https://www.skills.sh/isjiamu/gzh-design-skill) via skills.sh - 2.5K combined installs across 1 indexed listing; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [isjiamu/gzh-design-skill](https://github.com/isjiamu/gzh-design-skill), 4,528 stars, AGPL-3.0 license (GitHub metadata reports NOASSERTION), branch main, last pushed 2026-10-21, not archived. A single gzh-design skill ships as SKILL.md at the repo root, with six theme reference files under references/ and two validation scripts under scripts/.

**Category:** Content layout - Markdown to WeChat Official Account HTML with themed components and deterministic validation

**Quality Tier:** 🟡 Yellow. 1 of 1 skills sampled: 3 Pass, 0 Warn, 0 Fail across the three scanners. All three scanners pass, but the repo is AGPL-3.0 (copyleft), so it does not clear the permissive-license bar for Green.

gzh-design-skill is a WeChat Official Account layout skill for AI agents such as Claude Code, Codex, and Cursor. You write Markdown, and the skill assembles it into fully inline-styled HTML that pastes into the WeChat editor without losing formatting. It ships six ready-made themes plus a theme generator, and it enforces WeChat's platform restrictions with two deterministic Python scripts rather than model memory.

The six themes are moyu green (default), red-white, graphite minimal, zen whitespace, moyu ticket, and olive journal. The skill adds automatic section numbering, keyword underlining, pull-quote cards, tables of contents, code blocks, images, and GIF badges. It is layout-only: the README states it does not write articles, only formats existing Markdown.

## Installation

Recommended one-liner:

```bash
npx skills add https://github.com/isjiamu/gzh-design-skill
```

Or clone it manually into the Claude Code skills directory:

```bash
git clone https://github.com/isjiamu/gzh-design-skill.git ~/.claude/skills/gzh-design
```

The README also supports asking any agent (Claude Code, Codex, Cursor) to find and install the repo itself.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gzh-design | 2,539 | Turn Markdown into paste-ready WeChat article HTML with themed layouts |

All 1 indexed listing appears in the table above.

## Why This Matters for Hermes Agents

gzh-design-skill shows a clean pattern for turning a platform's quirks into deterministic checks. WeChat's editor strips style tags, class attributes, grid, and absolute positioning, so the skill inlines every style and wraps each text node in a span, and then validates the output with a script instead of trusting the model to remember the rules. That is the durable idea: hard platform constraints live in a validation script, not in a prompt. The theme system is the second idea, a library of component libraries plus a generator that produces a new theme from a one-line description or a reference image, then registers it for reuse. For any Hermes agent that produces formatted content, this is a working reference for how to keep output style-stable across models while leaving the model free to fill in content.

## Usage

| You say | What happens |
|---|---|
| "Lay out this article.md in moyu green" | The skill assembles the Markdown into inline-styled WeChat HTML using the moyu green theme |
| "Generate a new theme from this reference image" | The theme generator produces a 45 to 75 block component library and registers it as a reusable theme |
| "Check my HTML output" | validate_gzh_html.py scans the final HTML for banned tags and punctuation and must report 0 ERROR |
| "Lint the component library" | component_lint.py checks the source theme files for anti-patterns before assembly |
| "Convert this Word document" | The format-normalize reference normalizes docx, PDF, or plain text into Markdown before theming |
| "Layout this in several themes" | The skill lays out the same article across multiple themes for comparison |

## Verification

After install, confirm the skill registered:

```bash
npx skills list | grep gzh-design
```

Review the SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/isjiamu/gzh-design-skill/main/SKILL.md
```

The two validation scripts run locally after assembly:

```bash
python3 scripts/component_lint.py .
python3 scripts/validate_gzh_html.py out.html
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gzh-design | Pass | Pass | Pass |

All three scanners return Pass for the single sampled skill. The licence is copyleft, which is a redistribution concern rather than a code-risk flag.

## Limitations

- Snapshot data, verified 2026-12-03: 2,539 combined installs across 1 indexed listing; 4,528 GitHub stars; AGPL-3.0 license; last pushed 2026-10-21. Counts drift over time.
- AGPL-3.0 is copyleft: derivatives must be open-sourced and network deployments must disclose source. GitHub metadata reports NOASSERTION, but the LICENSE file and README both state AGPL-3.0.
- The skill is layout-only and does not write articles; Word, PDF, and plain-text inputs go through format normalization first.
- Output targets the WeChat Official Account editor specifically; it is not for web pages, PPT, posters, or other platforms.
- The primary README is Chinese; README.en.md exists but is not the main source of truth.

## Related

- [Xiaohongshu Skills - RED Content Operations](/hermes/skills/catalog/xiaohongshu-skills-setup)
- [Baoyu Design - Local Artifact Editors for Agents](/hermes/skills/catalog/baoyu-design-setup)
- [design-review - Setup Guide](/hermes/skills/catalog/design-review-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run validate_gzh_html.py and require 0 ERROR before delivering; the skill's quality loop depends on it.
- Start with the default moyu green theme for tutorials and product roundups; the README maps each theme to an article type.
- Use the theme generator when the six built-in themes do not fit, rather than hand-editing HTML.
- Keep a Markdown source file; the skill formats, it does not author.
- Re-run npx skills add to update, or git pull in the install directory.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
