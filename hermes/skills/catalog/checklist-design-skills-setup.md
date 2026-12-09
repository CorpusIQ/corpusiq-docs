---
title: "Checklist Design Skills - UI Review Checklists Setup"
description: "checklist-design/skills: 1.6K combined installs across 2 indexed listings; one design-review skill grounded in 100+ published UI checklists."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/checklist-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "design review", "ui checklist", "accessibility"]
---

# Checklist Design Skills - Setup Guide

**Source:** [checklist-design/skills](https://www.skills.sh/checklist-design/skills) via skills.sh - 1.6K combined installs across 2 indexed listings; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [checklist-design/skills](https://github.com/checklist-design/skills), 125 stars, MIT license, branch main, last pushed 2026-10-30, not archived. The checklist-design skill ships as two identical copies: .agents/skills/checklist-design/SKILL.md (the neutral path Cursor, Gemini CLI and Codex read by default) and skills/checklist-design/SKILL.md (the npx and plugin install source), each with the same 100+ bundled checklist reference files.

**Category:** Design review grounded in Checklist Design's published UI checklists.

**Quality Tier:** 🟡 Yellow. 4 Pass, 2 Warn, 0 Fail across 2 sampled skills; both carry a Snyk Warn.

checklist-design/skills is a single design-review skill grounded in Checklist Design's 100+ published checklists, for Claude Code, Cursor, Codex, Gemini CLI and about twenty other tools. It has two modes: audit works through the matching checklist item by item and reports what is present, partially present or missing and whether each gap matters; critique gives quick, honest peer-style feedback on hierarchy, layout, typography, colour, accessibility, interaction and polish. Give it a screenshot, mockup, live URL or local build and it picks the mode itself.

The indexed checklist-design listing carries 1,572 installs. A second listing, design-critique (3 installs), has no matching directory in the current tree; the README describes critique as one of the two modes inside the checklist-design skill rather than a separate skill.

## Installation

From your project root (recommended for any Agent Skills-compatible tool):

```bash
npx skills add checklist-design/skills
```

Add -a to target specific agents, since the installer only auto-selects the ones it detects:

```bash
npx skills add checklist-design/skills -a claude-code -a cursor -a codex
```

Verify with npx skills list. For the Claude Code plugin (adds the UserPromptSubmit trigger hook):

```text
/plugin marketplace add checklist-design/skills
/plugin install checklist-design@checklist-design
```

Manual copy with no build step:

```bash
cp -r skills/checklist-design your-project/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| checklist-design | 1,572 | Design review grounded in 100+ published UI checklists, with audit and critique modes for screenshots, mockups, live URLs and local builds. |

The remaining 1 indexed listing is design-critique (3 installs), with no matching directory in the current repo tree; the README treats critique as a mode of checklist-design.

## Why This Matters for Hermes Agents

Design review is a place where agents over-claim: a generic model will say a screen looks fine without checking anything. checklist-design grounds the review in 100+ published checklists that ship as local reference files, so the audit runs with no network call, no API key and no failure mode. The audit/critique split matters: audit is a completeness check that reports present, partially present, missing and why each gap matters, while critique is opinion written like a designer's comment. The skill is deliberately honest: partially present gets its own status, not needed here is a neutral marker, and there is no score or percentage to game. The critique mode also carries a blocklist of AI-report words and a rule to name real strengths, which is a directly reusable anti-slop pattern for any agent that writes design feedback. Bundling the reference data locally is also the pattern Anthropic's own skills use, for the same reason: a web-fetch tool cannot retrieve URLs that only appear inside a skill's instructions.

## Usage

| You say | What happens |
|---|---|
| Critique this design | The skill gives quick peer-style feedback on hierarchy, layout, typography, colour, accessibility, interaction and polish. |
| Does this look right? | It picks audit or critique mode automatically and says which in the opening line. |
| Roast my landing page | Critique mode, written like a designer leaving a comment for a colleague. |
| What's missing from this checkout? | Audit mode walks the matching checklist item by item and reports the gaps. |
| Check this against the Login checklist | Explicit audit against the named checklist. |
| /checklist-design audit | Forces the item-by-item check regardless of what the skill detects. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/checklist-design/skills/main/.agents/skills/checklist-design/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/checklist-design/skills/main/skills/checklist-design/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/checklist-design/skills
```

Both SKILL.md copies and the skills.sh source page resolve (all three paths return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| checklist-design | Pass | Pass | Warn |
| design-critique | Pass | Pass | Warn |

Both sampled skills carry a Snyk Warn; 2 of 2 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 1,575 combined installs across 2 indexed listings; 125 GitHub stars; MIT license; last pushed 2026-10-30. Counts drift over time.
- The checklist-design skill ships as two identical copies (.agents/skills/checklist-design/ and skills/checklist-design/); updates must land in both trees.
- design-critique (3 installs) is indexed but has no matching directory in the current tree; it is the critique mode, not a separate skill.
- Audit and critique need a way to see the design: an image in the conversation, a live URL or dev server via a browser MCP, or a Figma file via Figma's MCP server.
- The checklist content is bundled locally and refreshed by a scheduled GitHub Action (refresh-checklists.yml); keeping it current depends on running npx skills update.

## Related

- [Inclusive Design Skills - Accessibility Design Setup](/hermes/skills/catalog/inclusive-design-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Unslop - AI-Looking UI Redesign Skill Setup](/hermes/skills/catalog/heydamir-unslop-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Paste a screenshot instead of a URL when the target is not publicly reachable; the skill asks rather than guessing how something renders.
- Use /checklist-design audit for completeness checks and /checklist-design critique for quick opinion; with no mode it picks for itself and says which.
- The npx path installs only the skills/ folder; the plugin path adds the UserPromptSubmit hook, which improves plain-language reliability.
- If the hook does not fire after a plugin update, run /reload-plugins or restart; hook changes need a reload.
- On update, run /plugin marketplace update checklist-design first, then /plugin update checklist-design@checklist-design; the order matters.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
