---
title: "Jcardif Agent Skills - Setup Guide"
description: "jcardif/agent-skills: 0.3K combined installs across 2 listings; skills for scientific papers and Markdown linting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jcardif-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "scientific writing", "latex", "markdown"]
---

# Jcardif Agent Skills - Setup Guide

**Source:** [jcardif/agent-skills](https://www.skills.sh/jcardif/agent-skills) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-02-24, two skills at `skills/<name>/SKILL.md` with reference files (9 files).
**Category:** Writing and documentation / academic papers and Markdown
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

Jcardif's agent-skills is a small collection of two AI agent skills in the Agent Skills format. scientific-paper writes and edits scientific and academic papers in LaTeX through a six-phase research methodology; markdownlint enforces style and consistency in Markdown files using markdownlint-cli2.

Both skills are instruction-plus-reference packages: scientific-paper carries LaTeX, scientific-method and writing-style references, and markdownlint carries a rules reference.

## Installation

The README documents both Context7 and skills.sh installs:

```bash
npx skills add Jcardif/agent-skills
```

```bash
npx ctx7 skills install /Jcardif/agent-skills
```

Both list the available skills; select the one you want to install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scientific-paper | 246 | Write and edit scientific and academic papers in LaTeX across the full research lifecycle. |
| markdownlint | 14 | Lint and fix Markdown files for style and consistency using markdownlint-cli2. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Documentation quality is a real failure mode for agents: inconsistent headings, trailing spaces and broken Markdown are exactly what markdownlint catches, and the skill insists the agent run the linter after every edit instead of skipping it. That one rule is worth adopting on its own.

scientific-paper covers the full research lifecycle, from problem formulation through publication-ready LaTeX, with a methodology phase, LaTeX standards and PhD-level rigor baked into the instructions. It is a compact alternative to larger academic-writing suites when the task is a paper or .tex document rather than a whole research program.

With only two skills and zero stars, this is a small, quiet package, but both carry clean security verdicts and the scope is clear.

## Usage

| You say | What happens |
|---|---|
| "Write a research paper on machine learning" | Loads scientific-paper and walks the six-phase methodology. |
| "Lint my README.md" | Loads markdownlint and runs markdownlint-cli2 against the file. |
| "Review this LaTeX document for notation" | Loads scientific-paper and checks packages, theorems and operator definitions. |
| "Structure my methods section" | Loads scientific-paper for methodology and reproducibility guidance. |
| "Fix my Markdown headings and trailing spaces" | Loads markdownlint and applies auto-fix for common issues. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Jcardif/agent-skills/main/skills/scientific-paper/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/Jcardif/agent-skills/main/skills/markdownlint/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scientific-paper | Pass | Pass | Pass |
| markdownlint | Pass | Pass | Pass |

The sample covers 2 of 2 indexed listings. Both listings carry a Pass across all three scanners; no Warn or Fail.

## Limitations

- Snapshot data, verified 2026-12-18: 260 combined installs across 2 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-02-24. Counts drift over time.
- Zero stars and a small footprint; treat this as community code and review before production use.
- markdownlint drives markdownlint-cli2, so the underlying linter must be available for fixes to apply.
- scientific-paper targets LaTeX output; results depend on the model's LaTeX capability.
- The README is brief and does not document per-skill edge cases; the SKILL.md files are the source of truth.

## Related

- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)
- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)
- [WebMCP Tools Skills - Agent-Ready Web Setup](/hermes/skills/catalog/googlechromelabs-webmcp-tools-setup)
- [K-Dense Scientific Agent Skills - Setup Guide](/hermes/skills/catalog/k-dense-scientific-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install via Context7 (npx ctx7 skills install /Jcardif/agent-skills) if you already use Context7.
- Always run the linter after writing or editing Markdown; the markdownlint skill insists on it.
- Use scientific-paper for the whole lifecycle, from problem formulation to publication-ready LaTeX.
- Keep the references/ files close; the skills load them for LaTeX standards and lint rules.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
