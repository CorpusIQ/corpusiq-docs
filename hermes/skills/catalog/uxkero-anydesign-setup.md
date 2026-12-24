---
title: "anydesign - Design System Extraction Skill Setup"
description: "uxkero/anydesign: 0.2K combined installs across 1 listing; a Claude skill that turns images, sites, and Figma files into a structured design.md."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uxkero-anydesign-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "design tokens", "figma", "design systems"]
---

# anydesign - Setup Guide

**Source:** [uxkero/anydesign](https://www.skills.sh/uxkero/anydesign) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 273 stars, MIT license, main branch, last pushed 2026-09-15, single skill at SKILL.md in the repo root with references/ and eight standalone scripts, 48 files.
**Category:** Design system extraction and reconstruction skills
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

anydesign (uxkero/anydesign) is a Claude skill that turns images, websites, and Figma files into a structured, machine-readable design spec. It produces a seven-section design.md, a W3C DTCG design-tokens.json, and an optional WCAG contrast report, and it can copy a single element, from a navbar to 3D art, as a rebuild prompt.

The skill has two modes picked automatically from the request: full analysis for a whole design system, and element mode for one component. Its output is plain Markdown and JSON that v0, Lovable, Cursor, Bolt, Claude Code, or a human designer can consume, and it ships eight pure-Python CLI scripts that run without Claude.

## Installation

The README carries no npx skills add line. The skills.sh listing command is:

```bash
npx skills add uxkero/anydesign
```

The README's own install path is a git clone plus a copy into the Claude skills directory:

```bash
git clone https://github.com/uxKero/anydesign.git
cp -r anydesign ~/.claude/skills/
cp -r anydesign /path/to/project/.claude/skills/
```

Optional extras install the companion script dependencies and a Chromium browser for the Playwright capture tool. To analyze Figma files, connect the Figma MCP in the Claude app.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| anydesign | 231 | Analyze images, websites, and Figma files into a structured design.md with a token system, component inventory, and reconstruction notes. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

anydesign turns design reverse-engineering from impressionistic description into a diagnostics workflow. Every inference carries a confidence marker, every color is a real extracted hex, and inventing a token is treated as worse than saying there is not enough information, which is the discipline that makes the output safe to hand to a downstream builder.

The DTCG token output is the transferable asset: it drops into Style Dictionary, Figma Variables, and Tokens Studio, so a Hermes agent can capture a reference design once and reuse the tokens across an entire codebase instead of re-deriving them per screen.

Element mode adds a second capability, turning one component into a scoped code spec or a token-grounded image prompt that embeds the exact extracted palette, which is how regenerated assets end up matching their source design.

## Usage

| You say | What happens |
|---|---|
| "Extract the design system from this site" | Runs full analysis and returns design.md plus design-tokens.json. |
| "Copy this navbar" | Runs element mode and captures the component as a rebuild prompt. |
| "What palette does this site use?" | Extracts CSS variables and dominant colors with exact hexes. |
| "Audit my Figma handoff against the live site" | Cross-references declared variables against actual usage and flags drift. |
| "Check the contrast on these colors" | Produces a WCAG 2.1 contrast report for the text and surface pairs. |
| "Recreate this 3D graphic in my own palette" | Emits a token-grounded image prompt with consistency notes. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/uxkero/anydesign/main/SKILL.md | head -12
```

After installing, confirm the skill activates on design-analysis intent, then optionally run scripts/extract_css_vars.py against a URL to verify the token extraction works standalone.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| anydesign | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. Gen Agent Trust Hub and Socket pass, with a single Snyk Warn on the anydesign skill.

## Limitations

- Snapshot data, verified 2026-12-23: 231 combined installs across 1 indexed listing; 273 GitHub stars; MIT; last pushed 2026-09-15. Counts drift over time.
- Figma analysis requires connecting the Figma MCP in the Claude app, which the skill itself does not provide.
- The Playwright capture script pulls Chromium on first run (about 300 MB).
- Element-mode image prompts carry an IP guardrail for original subjects rather than brand mascots, so branded art is deliberately out of scope.
- The skill ships as a single root SKILL.md rather than a conventional skills/name/SKILL.md layout.

## Related

- [Figma Console MCP Skills - Design Systems and A11y Setup](/hermes/skills/catalog/figma-console-mcp-skills-setup)
- [Designlang Skill - Extract Any Site's Design System](/hermes/skills/catalog/design-extract-skill-setup)
- [AI Design Skills - Landing Pages and Figma](/hermes/skills/catalog/elayadesign-ai-design-skills-setup)
- [Figma Token Sync - Design Token Drift Setup](/hermes/skills/catalog/firebenders-sync-figma-token-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run extract_css_vars.py first to confirm token extraction works before relying on the skill.
- Use verify_design.py to audit a design-tokens.json against the live URL and catch drift.
- Ask for element mode with a specific selector to capture a single component's bounding box and outerHTML.
- Pipe design-tokens.json straight into Style Dictionary or Figma Variables via DTCG.
- Use export_for_claude_design.py to bundle a design.md for upload to claude.ai/design.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
