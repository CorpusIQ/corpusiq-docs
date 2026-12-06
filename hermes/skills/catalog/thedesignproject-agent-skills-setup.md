---
title: "Design Project Skills - Design Systems and A11y Setup"
description: "thedesignproject/agent-skills: 4,627 installs across 25 listings; design-system extraction, Figma generation, WCAG 2.2 audits and frontend design skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thedesignproject-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "design system", "figma", "accessibility", "frontend"]
---

# Design Project Skills - Setup Guide

**Source:** [thedesignproject/agent-skills](https://www.skills.sh/thedesignproject/agent-skills) via skills.sh - 4.6K combined installs across 25 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [thedesignproject/agent-skills](https://github.com/thedesignproject/agent-skills), 111 stars, MIT license, branch main, last pushed 2026-12-03, not archived. 26 SKILL.md files in a 123-file tree. Under skills/<name>/, one folder per skill with its own SKILL.md, plus a downloads/ ZIP for the designer-brain skill.

**Category:** Design Engineering Skills - design systems, Figma generation, accessibility audits, frontend design and product briefs.

**Quality Tier:** 🟡 Yellow - all sampled skills are Pass on the trust and socket scanners, with Warn cells on two rows and no Fail.

A builder-community skill collection with a design bias and unusually good coverage of the design-to-code seam. `extract-design-system` pulls colour, type and spacing primitives straight off a public site and writes starter token files; `ai-component-metadata` and `agentic-design-systems` make a component library machine-readable so the agent knows when and how to use a component rather than guessing from its name; `figma-use` is declared a mandatory prerequisite before any `use_figma` MCP call, with `figma-generate-design` translating a coded page into Figma.

The rest of the set fills in the practice around it: WCAG 2.2 accessibility audits, `frontend-design` with an explicit brief to avoid the generic AI aesthetic, marketing psychology for message work, prompt engineering with evaluation rubrics, PRD generation from a transcript, single-file HTML presentations, and `caveman` - an ultra-compressed communication mode that claims roughly 75 percent token reduction while keeping technical accuracy. `build-my-designer-brain` is the odd one out and the most personal: a guided interview that builds a reusable critique and taste profile.

## Installation

```bash
# Install from the interactive list of every skill
npx skills add thedesignproject/agent-skills

# Install specific skills, globally
npx skills add thedesignproject/agent-skills -s figma-use -s frontend-design -g

# The designer-brain skill also ships as a ZIP for Claude upload
curl -LO https://github.com/thedesignproject/agent-skills/raw/refs/heads/main/downloads/build-my-designer-brain.zip
```

Each skill is either a slash command or auto-triggered, and the README states which for every row. The designer-brain ZIP is installed through the Claude interface (Customize, Skills, Create skill, Upload) and needs file creation enabled.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| extract-design-system | 331 | Pull design primitives from a live website and generate starter token files. |
| ai-component-metadata | 301 | Generate structured metadata per component so an agent knows when and how to use it. |
| frontend-design | 298 | Build distinctive production-grade interfaces while avoiding the generic AI aesthetic. |
| figma-use | 278 | Mandatory context before any use_figma MCP call, preventing the common read and write failures. |
| web-design-guidelines | 275 | Apply web design guidelines to a page or component set. |
| accessibility | 264 | Audit and improve accessibility against WCAG 2.2, including keyboard and screen reader paths. |
| figma-generate-design | 237 | Translate a coded page or view into Figma instead of rebuilding it by hand. |
| marketing-psychology | 229 | Apply anchoring, social proof, scarcity and framing to marketing copy and layout. |
| prompt-engineer | 225 | Write and evaluate prompts with templates, output schemas and rubrics. |
| find-skills | 208 | Discover and install skills when the agent does not know a capability exists. |
| agentic-design-systems | 205 | Design or audit a component library whose primary consumer is an AI agent. |
| caveman | 198 | Compress communication to cut token use while keeping technical accuracy. |
| create-skill | 186 | Author a new SKILL.md for Cursor or another agent host. |

The remaining 12 indexed listings range from 4 to 182 installs.

## Why This Matters for Hermes Agents

The design-to-code seam is where agents produce their most recognizable output: identical sans-serif headings, flat cards, and a component library that only a human can navigate. Three skills here attack that directly. Agentic design systems make the library legible to the agent, extraction turns an existing site into tokens instead of a guess, and the frontend-design brief explicitly names the AI aesthetic as a failure mode. The Figma prerequisite skill is the smallest but the most useful in practice, because a failed MCP write is expensive and the skill exists to prevent it. For CorpusIQ s own site work, the accessibility audit and the token extraction are the two with immediate reuse.

## Usage

| You say | What happens |
|---|---|
| "Extract the design tokens from this site" | extract-design-system reads the public page and writes starter token files. |
| "Audit this page against WCAG 2.2" | accessibility reports issues with the keyboard and screen reader paths. |
| "Make our component library agent-readable" | agentic-design-systems scaffolds machine-readable metadata for components. |
| "Push this page into Figma" | figma-use primes the MCP call and figma-generate-design writes the layout. |
| "Build a landing page that does not look AI-generated" | frontend-design applies a distinctive direction instead of the default aesthetic. |
| "Turn this transcript into a PRD" | create-prd researches the codebase and writes a structured PRD. |

## Verification

```bash
# Confirm a skill landed
ls ~/.claude/skills/accessibility/SKILL.md
# Read the accessibility contract
curl -s https://raw.githubusercontent.com/thedesignproject/agent-skills/main/skills/accessibility/SKILL.md | head -n 12
# Check the skill index
curl -s https://raw.githubusercontent.com/thedesignproject/agent-skills/main/README.md | head -n 20
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| extract-design-system | Pass | Pass | Warn |
| ai-component-metadata | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| figma-use | Pass | Pass | Pass |
| web-design-guidelines | Pass | Pass | Warn |
| accessibility | Pass | Pass | Pass |
| figma-generate-design | Pass | Pass | Pass |
| marketing-psychology | Pass | Pass | Pass |
| prompt-engineer | Pass | Pass | Pass |
| find-skills | Pass | Warn | Warn |
| agentic-design-systems | Pass | Pass | Pass |
| caveman | Pass | Pass | Pass |
| create-skill | Pass | Pass | Pass |
| writing-skills | Pass | Pass | Pass |
| presentation | Pass | Pass | Pass |
| create-prd | Pass | Pass | Pass |
| business-kickoff-workshop | Pass | Pass | Warn |
| pr-branch-naming | Pass | Pass | Pass |
| ux-audit | Warn | Warn | Warn |
| performance-review-self-assessment | Pass | Pass | Pass |

Of the 60 sampled cells, 52 are Pass, 8 are Warn, and 0 are Fail; no sampled skill carries a Fail cell.

## Limitations

- Snapshot data, verified 2026-12-05: 4,627 combined installs across 25 indexed listings; 111 GitHub stars; MIT; last pushed 2026-12-03. Counts drift over time.
- The 25 indexed listings cover the top of the repository; the README catalog is the authoritative skill list and is longer.
- figma-use and figma-generate-design need the Figma MCP server and a Figma file, so the MCP path is a separate setup.
- build-my-designer-brain needs file creation enabled and is installed through the client UI rather than the CLI.
- Several skills are opinionated about style; treat frontend-design as a direction to reconcile with an existing brand, not a house style.
- Last push was 2026-12-03, so the set is current, but individual skills change without a release note.

## Related

- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [UI Skills - Design Engineer Skill Registry Setup](/hermes/skills/catalog/ibelick-ui-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install figma-use alongside any Figma work: the README makes it a hard prerequisite for use_figma calls.
- Run extract-design-system on your own site first; it gives the agent a real token base instead of a guess.
- Pair accessibility with your build check, not as a one-off review; WCAG 2.2 covers things a linter misses.
- Use caveman on long debugging sessions when context is the constraint, and exit it for design or copy work.
- Read find-skills early: it is the cheapest way for an agent to discover a capability it does not know it has.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
