---
title: "unslop-ui - De-AI Interface Copy and Chart Cleaner"
description: "felipebasurto/unslop-ui on skills.sh: 2.9K combined installs. Agent skill that strips AI tells from UI copy, charts and dashboards."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/unslop-ui-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "ui", "design", "copy", "charts"]
---

# unslop-ui - Setup Guide

**Source:** [felipebasurto/unslop-ui](https://www.skills.sh/felipebasurto/unslop-ui) via skills.sh - 2.9K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui) - 956 stars, MIT license, branch main, last pushed 2026-11-25; one skill under skills/unslop-ui/SKILL.md with references/ (examples, surface, taste) and an agents/openai.yaml file, plus plugin manifests for Claude Code (.claude-plugin/) and Cursor (.cursor-plugin/) and a Gemini extension.

**Category:** Design - stripping AI tells from interface copy, charts and dashboards

**Quality Tier:** 🟢 Green - all three auditors pass on the single sampled listing (Gen Agent Trust Hub, Socket and Snyk).

unslop-ui is a UI-focused agent skill that removes the AI look from interface copy, charts and dashboards: eyebrow labels, decorative numbering, subtitle reflexes, botsplaining, status strings, decorative badges and status dots, and chart clutter such as self-describing titles, reading instructions, legends and heavy gridlines. An opt-in surface mode extends the pass to gradients, spacing, weights, motion and edge alignment. It is a separate, UI-focused publisher from the prose-focused unslop skills that share the name: this skill edits what a screen shows, not documents, emails or blog posts.

The skill is a single SKILL.md with three reference files, a per-project taste file for project-specific bans and keeps, an evals/ fixture suite that runs claude -p over small screens and checks the result, and plugin manifests for Claude Code, Cursor, Gemini and OpenAI. It deletes first and writes little: it never invents a number, feature or claim the code does not show, and it returns a report of what it cut, what it kept and what it left as a task.

## Installation

No install is required to use it: paste the repository link to an agent together with the file or screen to clean, and add "fix the visual surface too" for the surface rules or "show me the plan first" to approve changes before anything is touched.

For frequent use, install it. It follows the Agent Skills standard, so any supporting agent (Claude Code, Codex, Cursor, Copilot, Gemini CLI and more) can add it:

```bash
npx skills add felipebasurto/unslop-ui -g
```

Then run it with a target, plus --surface or --plan as needed:

```
/unslop-ui src/pages/landing.tsx
```

As a Claude Code plugin:

```
claude plugin marketplace add felipebasurto/unslop-ui
claude plugin install unslop-ui@unslop-ui
```

The plugin runs as /unslop-ui:unslop-ui and uses the same SKILL.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unslop-ui | 2,924 | Strip AI-generated UI copy, decorative chrome (eyebrows, numbering, badges, dots, arrows, edge stripes) and chart clutter (titles, legends, gridlines) from web pages, apps, dashboards and charts. |

All 1 indexed listing clears the 500-install threshold and appears in the table above.

## Why This Matters for Hermes Agents

Agents decorate everything they build, and the decoration has become a recognizable signature: a tiny uppercase label over every heading, a numbering prefix before each feature, a subtitle that repeats the title, a caption explaining the button you are looking at, a green Live dot wired to nothing. unslop-ui encodes that recognition as twenty-five rules (U1 to U25), each with a deletion-first default and a precise exception for real state. For a Hermes builder that generates or restyles screens, this is a ready-made final pass: run it after the build and it tightens the copy without touching layout, data, colors or logic.

The design of the skill is worth copying. Rules are cited by id in the report, so a human can audit every change. A per-project .unslop-ui/taste.md file layers project-specific bans, keeps and rule switches on top of the defaults without editing the skill. The evals/ suite pins the behavior: a clean screen stays byte-identical, real state survives, form labels stay, nothing gets invented, and the same rules hold in Spanish, German, Japanese and Arabic. That fixture-driven contract is the pattern a Hermes builder can reuse to keep an editing skill honest as it grows.

## Usage

| You say | What happens |
|---|---|
| "Clean up the copy in src/pages/landing.tsx" | Applies the interface-copy rules (U1 to U16, U21 to U24) to the named file and reports what it cut, kept and left as a task. |
| "Fix the visual surface too" | Adds the surface rules (U17 to U20, U25): gradients, spacing, weights, motion and edge alignment. |
| "Show me the plan first" | Changes nothing: works up to the verdict and shows the plan for approval before any file is touched. |
| "Cut the em dashes out of this screen" | Applies the unslop writing rules on top of the UI rules, so em dashes and filler words are removed. |
| "Never remove the Beta badge in the header" | A Keep entry in .unslop-ui/taste.md preserves it; a rule id under Off skips that rule. |
| "This chart has a legend and reading instructions" | Removes the legend in favor of direct labels and deletes the how-to-read caption (U13, U16). |

## Verification

The skill lives under skills/unslop-ui/SKILL.md on branch main. Fetch it directly to review the rules before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/felipebasurto/unslop-ui/main/skills/unslop-ui/SKILL.md
```

The reference files sit at skills/unslop-ui/references/ (surface.md, taste.md, examples.md). After a clone, list the skill directory to confirm the layout:

```bash
git clone --depth 1 https://github.com/felipebasurto/unslop-ui.git /tmp/unslop-ui
ls /tmp/unslop-ui/skills/unslop-ui/
```

Expect SKILL.md, agents/ and references/. The eval runner at evals/run.py calls claude -p on every fixture and checks the result, so it spends tokens and needs the Claude CLI; run it after changing SKILL.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unslop-ui | Pass | Pass | Pass |

All three auditors pass on the single sampled listing. The skill is markdown with no executable payload of its own; the eval runner drives claude -p over fixtures, so verification needs the Claude CLI installed. Review SKILL.md and the reference files before wiring the skill into a pipeline that edits files, and prefer the --plan mode, which changes nothing until approved, for the first run.

## Limitations

- Snapshot data, verified 2026-11-29: 2,924 combined installs across 1 indexed listing; 956 GitHub stars; MIT license; last pushed 2026-11-25. Counts drift over time.
- The skill is a cleanup pass, not a builder: it does not redesign layout, add features, change chart types or data, or refactor logic, and it leaves claims it cannot verify as tasks rather than cutting them.
- Interface copy and visual surface only. It is not for non-UI prose (docs, emails, blog posts), which other skills cover.
- The eval suite calls claude -p over every fixture, so verification requires the Claude CLI and spends tokens.
- The report lists every rewritten string as the part you must check; the skill deletes first and writes little, but the final judgment stays with the reader.

## Related

- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [Stop Slop - AI-Prose Pattern Cleaner Setup](/hermes/skills/catalog/stop-slop-setup)
- [Avoid AI Writing - AI-Pattern Audit & Rewrite Setup](/hermes/skills/catalog/avoid-ai-writing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run with --plan first: it changes nothing and shows the verdict before any file is touched.
- Put a .unslop-ui/taste.md at the project root to encode project bans, keeps and rule switches, so the skill follows house rules on every run.
- Read references/surface.md before asking for the visual surface, so you know which surface rules will fire.
- Keep the AGENTS.md interface-copy block from the README in your repo to stop most tells from being written in the first place.
- Review every rewritten string in the report; the skill deletes first and writes little, and the report is where its judgment needs a human eye.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
