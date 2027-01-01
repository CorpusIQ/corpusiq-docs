---
title: "Mathbullet Skills - Math Explanation and Citation Setup"
description: "mathbullet/skills: 1.6K combined installs across 11 listings; math explanation skills for HTML docs, sourced writing, surveys and Japanese text."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mathbullet-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "math", "citation", "japanese"]
---

# Mathbullet Skills - Setup Guide

**Source:** [mathbullet/skills](https://www.skills.sh/mathbullet/skills) via skills.sh - 1.6K combined installs across 11 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 210 stars, MIT license, `main` branch, last pushed 2026-11-11, one skill per folder under plugins/<name>/skills/<name>/SKILL.md, 63 files.
**Category:** Math explanation and sourced writing (HTML explainers, citations, surveys, Japanese text)
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 29 Pass, 4 Warn, 0 Fail.

mathbullet publishes agent skills from its Japanese math-explanation channel. The skills center on producing visual HTML explanations, quoting and citing sources correctly, and writing in Japanese. Several skills depend on each other: the sourced-writing skills reference documenting-with-sources and writing-quotation, and the repository renders a dependency graph in the README.

The suite has a bilingual split. Some skills, such as survey, documenting-with-sources and writing-quotation, are documented in English and apply to any sourced deliverable. Others, such as html, ja-text-communication and ja-explainer, carry Japanese descriptions and target Japanese-language output.

## Installation

Install every skill, or a single skill by name:

```bash
npx skills add mathbullet/skills
```

```bash
npx skills add mathbullet/skills --skill html
```

Claude Code can also install from the plugin marketplace:

```text
/plugin marketplace add mathbullet/skills
/plugin install html@skills
/plugin install grilling-viz@skills
/plugin install d-cards@skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| html | 384 | Create or edit visual HTML explanation documents for concepts, mechanisms and survey content. |
| writing-quotation | 183 | Formatting rules for quoting external sources in Markdown, always inside fenced code blocks. |
| documenting-with-sources | 179 | Conventions for Markdown documents that cite external sources, with mandatory citation and source lists. |
| explain | 174 | Indexed listing with no counterpart in the current repository tree. |
| ja-text-communication | 173 | Japanese text-communication rules applied before writing any chat response, report or document. |
| survey | 167 | Investigate a topic across papers, articles and posts, then deliver an indexed Markdown report. |
| grilling-viz | 154 | Turn grilling questions into a copyable HTML answer sheet with choices and free input. |
| paper-details | 124 | Indexed listing with no counterpart in the current repository tree. |
| ja-explainer | 44 | Norms for summarizing and explaining papers and articles in Japanese. |
| d-cards | 33 | Decision cards for laying out choices and free-form answers. |
| explain-via-html | 2 | Indexed listing with no counterpart in the current repository tree. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Sourced writing is where agents fail quietly. A survey or paper explainer that cites a source it never read, or that blurs the line between quotation and prose, looks authoritative while being wrong. This suite bakes those rules into skills: documenting-with-sources makes citation mandatory, and writing-quotation forces quotations into fenced code blocks with source references.

The visual-output skills are equally practical. html and grilling-viz turn concepts and question sets into copyable HTML documents, which is exactly the kind of deliverable an agent is often asked to produce but rarely does well by hand.

For builders whose users write in Japanese, ja-text-communication and ja-explainer encode language-specific norms, a reminder that good agent skills can be locale-scoped rather than universal.

## Usage

| You say | What happens |
|---|---|
| "Explain this concept as an HTML page" | Loads html and produces a visual HTML explanation document. |
| "Survey the literature on X" | Loads survey and delivers an indexed Markdown report across sources. |
| "Quote this paper correctly" | Loads writing-quotation and formats the quotation in a fenced code block with a source reference. |
| "Summarize this paper in Japanese" | Loads ja-explainer and applies Japanese explanation norms. |
| "Turn my questions into a shareable answer sheet" | Loads grilling-viz and returns a copyable HTML sheet with choices. |

## Verification

Confirm the html skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mathbullet/skills/main/plugins/html/skills/html/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| html | Pass | Warn | Warn |
| writing-quotation | Pass | Pass | Pass |
| documenting-with-sources | Pass | Pass | Pass |
| explain | Pass | Pass | Pass |
| ja-text-communication | Pass | Pass | Pass |
| survey | Pass | Pass | Warn |
| grilling-viz | Pass | Pass | Pass |
| paper-details | Pass | Pass | Pass |
| ja-explainer | Pass | Pass | Pass |
| d-cards | Pass | Pass | Pass |
| explain-via-html | Pass | Pass | Warn |

All 11 listings were sampled, with 29 Pass, 4 Warn and 0 Fail across the three scanners. The Warn cells sit in html (Socket and Snyk), survey (Snyk) and explain-via-html (Snyk). No Fail findings, but re-check before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 1,617 combined installs across 11 indexed listings; 210 GitHub stars; MIT; last pushed 2026-11-11. Counts drift over time.
- The README is primarily in Japanese, with an English translation at README-en.md.
- Three listings (explain, paper-details, explain-via-html) have no counterpart in the current repository tree.
- Several skills depend on each other, so install a sourced-writing skill together with documenting-with-sources and writing-quotation.

## Related

- [Calliope Writing Skills - Fiction Editor Agent Suite Setup](/hermes/skills/catalog/calliope-editor-writing-skills-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)
- [ELI5 - Explain Anything to Any Audience Setup](/hermes/skills/catalog/dreambigou-eli5-setup)
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the sourced-writing skills as a set so survey and ja-explainer find their citation dependencies.
- Ask for the result, not the skill name: the agent picks the right explainer from its description.
- Use survey for cross-source roundups and html when the deliverable should be visual.
- Keep an English context for the English-documented skills and a Japanese context for ja-text-communication.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
