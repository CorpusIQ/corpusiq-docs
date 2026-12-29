---
title: "Yao Open Skills - Decision and Research Skills Setup"
description: "yaojingang/yao-open-skills: 0.9K combined installs across 24 listings; reusable skills for decision-making, business analysis and research reports."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yaojingang-yao-open-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "decision analysis", "research", "bayesian"]
---

# Yao Open Skills - Setup Guide

**Source:** [yaojingang/yao-open-skills](https://www.skills.sh/yaojingang/yao-open-skills) via skills.sh - 0.9K combined installs across 24 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 1,343 stars, MIT license, `main` branch, last pushed 2026-12-21, one skill per folder under `skills/` with SKILL.md, manifest.json, agents/ and references/ (registry/skills.json holds the collection manifest), 678 files.
**Category:** Decision-making, business analysis, research and document generation (Bayesian decisions, game theory, positioning, security review, tutorials)
**Quality Tier:** 🟠 Orange. 20 of 24 sampled skills, 3 scanners each: 47 Pass, 9 Warn, 4 Fail.

OpenYao is a public collection of reusable AI skills from the YAO (Yielding AI Outcomes) method line. The skills turn real work into deliverable results: uncertain decisions into auditable reports, business problems into structured analysis, and topics or reference packs into tutorial documents. The README is written in Chinese, and most skills export Markdown, HTML, DOCX and PDF reports.

The collection covers a broad method range, from Bayesian evidence-to-action reports and applied game theory to positioning, product demand analysis, website security review and skill-library auditing. A built-in management skill (yao-open-skills-sync) handles the open-source import, registry and GitHub sync workflow for the collection itself.

## Installation

The README carries no `npx skills add` line; `npx skills add yaojingang/yao-open-skills` is the skills.sh listing command. Alternatively, clone the repository and expose `skills/` to your agent, or browse the HTML navigation page on GitHub Pages before installing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| yao-tutorial-skill | 109 | Create standalone beginner tutorial packages from a topic or references, with research, course-style outline, chapter visuals and multi-format export. |
| yao-bayesian-skill | 76 | Convert uncertain real-world choices into an auditable Bayesian evidence-to-action report with priors, evidence grading and posterior update. |
| yao-weread-skill | 66 | Analyze WeChat Read reading history into reports with stats, notes, bookshelf, word clouds, heatmaps and radar charts, exported as HTML. |
| yao-expert-skill | 53 | Create expert-level learning reports and tutorials from any domain, with a keyword library, Feynman self-tests and DOCX/PDF/HTML export. |
| yao-business-skill | 50 | Design, diagnose and study business models from ideas, product websites or company names, with JSON plus HTML output. |
| yao-kelly-skill | 47 | Turn uncertain resource-allocation requests into practical action plans using Kelly sizing as a conservative allocation engine. |
| yao-gametheory-skill | 47 | Route competition, negotiation, pricing and platform problems through an applied game-theory framework router with strategy reports. |
| yao-open-skills-sync | 45 | Manage the public collection: evaluate, import, register and track GitHub sync status for yao-open-skills. |
| yao-crux-skill | 45 | Diagnose the principal and secondary contradictions of a complex situation with breakthrough actions, thresholds and probability projection. |
| yao-websecurity-skill | 41 | Audit authorized websites, SaaS, APIs, AI apps and code for security risks with a 275-item checklist and security reports. |
| yao-knowledge-hskill | 41 | Build and maintain a domain knowledge graph: concept relations, term definitions and knowledge systems across domains. |
| yao-copyright-skill | 41 | Add or audit Yao copyright comment headers in an agent skill package (SKILL.md, README, scripts, YAML, TOML). |
| yao-codereview-hskill | 41 | Professional code review covering code quality, security vulnerabilities, performance and best practices across languages. |
| yao-techselect-hskill | 40 | Technology-selection decisions: framework comparison, architecture assessment and best-practice recommendations. |

The remaining 10 indexed listings range from 5 to 32 installs.

## Why This Matters for Hermes Agents

The collection is built around one idea: a skill should produce a real deliverable, not just a better conversation. Each skill has an intake contract, an evidence or grading policy, and an export pipeline, so an agent follows a repeatable method and leaves a reviewable report rather than an opinion.

The decision and analysis skills are especially useful to builders who need defensible outputs: the Bayesian skill turns a choice into graded evidence and a posterior update, the game-theory skill routes CEO-facing strategy through payoff and equilibrium logic, and the positioning and demand skills ground recommendations in competitor and demand evidence.

The security-review skills (yao-websecurity-skill, yao-doctor-skill, yao-interpreter-skill) audit websites and skill libraries and emit scoring reports, which makes them a natural fit for gating third-party code before install.

## Usage

| You say | What happens |
|---|---|
| "Should we enter this market?" | Loads yao-bayesian-skill and builds an evidence-to-action decision report with thresholds. |
| "Diagnose this product's demand" | Loads yao-demand-skill and scores the demand triangle with a visual report. |
| "Position my course against competitors" | Loads yao-positioning-skill and produces a positioning report with competitor research. |
| "Audit this website for security risks" | Loads yao-websecurity-skill and runs a checklist-scored review with a report. |
| "Turn this topic into a beginner tutorial" | Loads yao-tutorial-skill and produces a chapter outline with visuals and exports. |
| "Review this skill library before install" | Loads yao-doctor-skill and flags unsafe behavior with an HTML report. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yaojingang/yao-open-skills/main/skills/yao-tutorial-skill/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/yaojingang/yao-open-skills/main/skills/yao-bayesian-skill/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| yao-tutorial-skill | Pass | Pass | Warn |
| yao-bayesian-skill | Pass | Pass | Pass |
| yao-weread-skill | Warn | Pass | Warn |
| yao-expert-skill | Pass | Pass | Warn |
| yao-business-skill | Pass | Pass | Pass |
| yao-kelly-skill | Pass | Pass | Pass |
| yao-gametheory-skill | Pass | Pass | Pass |
| yao-open-skills-sync | Warn | Pass | Pass |
| yao-crux-skill | Pass | Pass | Pass |
| yao-websecurity-skill | Pass | Warn | Fail |
| yao-knowledge-hskill | Pass | Pass | Pass |
| yao-copyright-skill | Pass | Pass | Pass |
| yao-codereview-hskill | Pass | Warn | Pass |
| yao-techselect-hskill | Pass | Pass | Pass |
| yao-interpreter-skill | Pass | Warn | Fail |
| yao-doctor-skill | Pass | Fail | Fail |
| yao-demand-skill | Pass | Pass | Warn |
| yao-positioning-skill | Pass | Pass | Pass |
| yao-cold-ledger-skill | Pass | Pass | Pass |
| learning-builder | Pass | Pass | Pass |

The sample covers 20 of 24 indexed listings, with 47 Pass, 9 Warn and 4 Fail across the three scanners. The four Fail cells are Snyk findings on yao-websecurity-skill and yao-interpreter-skill, plus two on yao-doctor-skill (Socket and Snyk). The other 4 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-28: 941 combined installs across 24 indexed listings; 1,343 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- Only 20 of the 24 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README and several skill descriptions are written in Chinese; the Use For cells above are English translations of the repository descriptions.
- Report generation for most skills needs a local Python environment (several skills ship scripts and a requirements.txt).
- The collection is designed around the YAO method line and the author's publishing rules, which may not match a generic skills workflow.

## Related

- [Startup Validation Skills - Design, Pitch and Positioning](/hermes/skills/catalog/startup-validation-skills-setup)
- [LLM Council - Multi-Agent Decision Review Setup](/hermes/skills/catalog/tenfoldmarc-llm-council-skill-setup)
- [Content Strategy - Full Planning Framework for Hermes](/hermes/skills/catalog/content-strategy-setup)
- [Management Consulting Plugin - Engagement Skills Setup](/hermes/skills/catalog/anotb-management-consulting-plugin-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills that match a real task; the collection mixes decision, research, writing and security skills.
- For a fresh topic, use yao-open-skills-sync to understand how the collection is imported and registered before contributing.
- Read the intake-contract and evidence-policy references before running the decision skills, since they shape the report.
- Prefer the exported HTML or PDF report over the raw Markdown for stakeholder-facing output.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
