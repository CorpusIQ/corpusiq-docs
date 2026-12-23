---
title: "Armory Skills - Production-Grade Agent Skills Setup"
description: "mathews-tom/armory: 7.6K combined installs across 96 listings; production-grade review, planning, research and media skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mathews-tom-armory-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "planning", "research", "media"]
---

# Armory Skills - Setup Guide

**Source:** [mathews-tom/armory](https://www.skills.sh/mathews-tom/armory) via skills.sh - 7.6K combined installs across 96 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 349 stars, MIT license, `main` branch, last pushed 2026-12-18, `skills/<skill-name>/SKILL.md` layout (agents/, commands/, hooks/ and extensions/ sit alongside) with 1387 files.
**Category:** Production-grade AI coding agent skills
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 50 Pass, 9 Warn, 1 Fail.

Armory is a curated collection of production-grade packages for AI coding agents, published by Mathews-Tom. It spans seven package types (skills, agents, hooks, rules, commands, utilities and presets) plus an optional native-extensions tier, where each package is a self-contained, opinionated workflow for a specific task domain, tested in real workloads rather than assembled as examples.

The skills catalog covers review and quality (PR review, architecture review, manuscript audit), planning (feasibility, idea validation, task decomposition), research and analysis (YouTube search, literature review), and media production (HTML presentations, Remotion video, concept-to-image). The top listings are html-presentation (263 installs), feasibility-assessor (188) and manuscript-review (186), with a long tail of specialized helpers below them.

## Installation

Install all skills with the skills CLI:

```bash
npx skills add Mathews-Tom/armory
```

Install a single skill, or list before installing:

```bash
npx skills add Mathews-Tom/armory -s architecture-reviewer
npx skills add Mathews-Tom/armory -l
```

A Claude Code plugin marketplace route also exists:

```bash
claude plugin marketplace add Mathews-Tom/armory
```

A profile installer (`just install-profile core`, `uv run scripts/install.py`) and an interactive Python TUI are available for repository-level installs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| html-presentation | 263 | Convert documents, outlines or notes into self-contained HTML slide decks with Reveal.js or vertical scroll navigation and multiple themes. |
| feasibility-assessor | 188 | Assess whether a business idea is technically buildable and financially viable, covering CAC/LTV, revenue modeling, break-even and go/no-go verdicts. |
| manuscript-review | 186 | Pre-publication manuscript audit with a section-level refactoring report, citation hygiene and submission-readiness checks. |
| devils-advocate | 156 | Challenge AI-generated plans, code and designs via pre-mortem, inversion and Socratic questioning to surface blind spots and failure modes. |
| architecture-reviewer | 143 | Architecture reviews across seven dimensions (structural, scalability, enterprise readiness, performance, security, ops, data) with scored reports. |
| humanize | 128 | Detect and remove AI-generated writing patterns while preserving meaning and facts via a deterministic scan and preservation check. |
| youtube-search | 125 | Search YouTube by keyword and return structured video metadata via yt-dlp with no API keys. |
| architecture-diagram | 118 | Generate architecture diagrams as editable SVG with native AWS, Azure and GCP icons, plus an optional draw.io mxGraph companion. |
| manuscript-provenance | 117 | Computational provenance audit verifying every number, table and figure in a manuscript derives from code, not manual entry. |
| debug-investigator | 116 | Hypothesis-driven debugging for non-obvious bugs, intermittent failures and regressions that need bisection. |
| remotion-video | 115 | Create Remotion (React) motion graphics and videos with audio sync, web fonts and TailwindCSS. |
| idea-validator | 115 | Validate a business idea via parallel sub-agents: Lean Canvas, JTBD, market research, SWOT/PESTLE and a weighted scorecard. |
| filesystem | 114 | File and directory operations via Claude Code built-in tools, replacing the Filesystem MCP server. |
| code-refiner | 114 | Deep code simplification and refactoring across Python, Go, TypeScript and Rust, preserving behavior. |
| md-to-pdf | 112 | Convert Markdown to styled PDFs with Mermaid diagrams, LaTeX/KaTeX math, tables and code highlighting. |
| pr-review | 110 | Diff-based PR review across code quality, test coverage, silent failures, type design and comment quality with severity-ranked findings. |

The remaining 80 indexed listings range from 8 to 104 installs.

## Why This Matters for Hermes Agents

Armory packages are context-free and opinionated: each one defines the inputs, outputs, edge cases and failure modes for a single task domain, which is exactly what an agent needs to run a repeatable workflow instead of improvising. Because every skill is a standalone directory, a Hermes agent can load only the ones a given task calls for.

The review tier is the strongest signal. pr-review, architecture-reviewer and manuscript-review all produce severity-ranked findings with explicit pass/fail gates, so an agent can hand back an auditable verdict rather than a loose opinion. The provenance and citation audits extend that discipline to research output, where a number either traces to code or it does not.

The planning tier encodes a deliberate sequence (decision map to plan prompts to task decomposition to milestone runner) so an agent can carry a feature from an unresolved idea to a merged milestone without re-deciding the process each time.

## Usage

| You say | What happens |
|---|---|
| "Review my PR" | Runs pr-review over the diff and returns severity-ranked findings across quality, tests, types and comments. |
| "Turn this outline into slides" | html-presentation renders a self-contained HTML deck with Reveal.js or scroll navigation. |
| "Is this startup idea worth building?" | feasibility-assessor and idea-validator run unit economics and a weighted scorecard to a go/no-go verdict. |
| "Draw my AWS setup" | architecture-diagram emits editable SVG with native cloud icons and optional draw.io output. |
| "Make this sound human" | humanize scans for AI writing patterns and rewrites while preserving facts. |
| "Why is this query slow?" | sql-optimizer interprets EXPLAIN, flags N+1 and full scans, and rewrites the query. |
| "Poke holes in my plan" | devils-advocate runs pre-mortem and Socratic challenge to surface failure modes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mathews-tom/armory/main/skills/html-presentation/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mathews-tom/armory/main/skills/architecture-reviewer/SKILL.md | head -12
```

After installing, confirm the chosen skill directory exists under `skills/` and read its `SKILL.md` frontmatter to check the trigger wording matches how you intend to invoke it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| html-presentation | Pass | Pass | Pass |
| feasibility-assessor | Pass | Pass | Pass |
| manuscript-review | Pass | Pass | Warn |
| devils-advocate | Pass | Pass | Pass |
| architecture-reviewer | Pass | Pass | Pass |
| humanize | Pass | Pass | Warn |
| youtube-search | Pass | Pass | Warn |
| architecture-diagram | Pass | Pass | Warn |
| manuscript-provenance | Pass | Pass | Pass |
| debug-investigator | Pass | Pass | Pass |
| remotion-video | Pass | Pass | Fail |
| idea-validator | Pass | Pass | Warn |
| filesystem | Pass | Pass | Pass |
| code-refiner | Pass | Pass | Pass |
| md-to-pdf | Warn | Pass | Pass |
| pr-review | Pass | Pass | Warn |
| ux-expert | Pass | Pass | Pass |
| concept-to-image | Pass | Warn | Pass |
| youtube-analysis | Pass | Pass | Warn |
| sql-optimizer | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. One listing carries a Fail (remotion-video on Snyk), and nine Warn verdicts sit across ten listings; everything else passes. The media skills run render toolchains, so review those before giving them write access.

## Limitations

- Snapshot data, verified 2026-12-22: 7,607 combined installs across 96 indexed listings; 349 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The install index outruns the sampled set: only 20 of 96 listings carry skills.sh security verdicts, so the other 76 are unrated.
- Several packages live outside `skills/` (agents/, commands/, hooks/, extensions/), and native extensions install only through an explicit per-host lifecycle, not the all-in-one plugin.
- remotion-video carries a Snyk Fail; read its security page before using it for client work.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a task needs with `-s <name>`; the full set spans 96 listings and most are domain-specific.
- Use the planning tier in its intended order (decision-map, plan-prompts, task-decomposer, milestone-runner) rather than picking one at random.
- For a PR, let pr-review own the verdict and cite its severity ranking back to the author.
- Read a skill's `SKILL.md` frontmatter before relying on it, since each package documents its own triggers and failure modes.
- Probe the profile installer with `--profile core --type skill` to resolve a curated bundle before installing everything.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
