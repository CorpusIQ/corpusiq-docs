---
title: "Claude Code Plugins by jschulte - Agent Skills Setup"
description: "jschulte/claude-plugins: 0.4K combined installs across 32 listings; Claude Code plugins and StackShift skills for codebase audit and spec work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jschulte-claude-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "codebase audit", "spec-driven development", "Claude Code"]
---

# Claude Code Plugins by jschulte - Setup Guide

**Source:** [jschulte/claude-plugins](https://www.skills.sh/jschulte/claude-plugins) via skills.sh - 0.4K combined installs across 32 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-11-25, skills under `<plugin>/skills/<skill>/SKILL.md`, 51 files.
**Category:** Codebase audit and spec-driven development workflows
**Quality Tier:** 🟠 Orange. 20 of 32 sampled skills, 3 scanners each: 47 Pass, 9 Warn, 4 Fail.

jschulte/claude-plugins ships Claude Code plugins for codebase audit, pull-request workflow, session triage and editor rescue, plus a set of StackShift workflow skills (a six-gear reverse-engineering pipeline) that skills.sh still indexes. The README describes four plugins and 18 skills; the current tree holds 19 skills across the plugin directories.

The install index is broader than the tree. The 18 highest-install listings are StackShift workflow skills (reverse-engineer, analyze, gap-analysis, create-specs, and the rest of the pipeline) that are no longer in the repository, while the current tree ships the plugin skills (health-audit, deliver-me, whats-left, editor-rescue, and their lens audits) at 1 to 2 installs each. Trust the tree for what actually installs.

## Installation

The README installs through the Claude Code plugin marketplace and carries no `npx skills add` line; the skills.sh listing installs with `npx skills add jschulte/claude-plugins`.

```text
/plugin marketplace add jschulte/claude-plugins
/plugin install codebase-audit@jschulte
/plugin install pr-workflow@jschulte
/plugin install whats-left@jschulte
/plugin install editor-rescue@jschulte
```

Installed this way, a skill is called with its plugin name in front, for example `/pr-workflow:deliver-me`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| reverse-engineer | 181 | Deep codebase analysis that generates 11 documentation files, with Greenfield and Brownfield routes. |
| analyze | 28 | Initial codebase analysis to detect tech stack, directory structure and completeness; gear 1 of 6. |
| gap-analysis | 27 | Route-aware gap analysis comparing specs against the existing implementation. |
| create-specs | 25 | Transform reverse-engineering documents into GitHub Spec Kit specs at three thoroughness levels. |
| complete-spec | 25 | Resolve NEEDS CLARIFICATION markers in specs through focused question-and-answer. |
| modernize | 20 | Upgrade dependencies to latest stable versions and fix breaking changes after gear 6. |
| cruise-control | 20 | Orchestrate all six StackShift gears automatically across seven execution paths. |
| spec-coverage-map | 18 | Generate a visual spec-to-code coverage map with ASCII diagrams and reverse indexes. |
| implement | 18 | Build missing features from specs with GitHub Spec Kit commands and acceptance criteria. |
| discover | 9 | Ecosystem discovery from one starting repo, scanning integration signals and config. |
| architect | 9 | Generate a full architecture document from reverse-engineering docs and constraints. |
| reimagine | 8 | Synthesize reverse-engineering docs from multiple repos into a unified capability map. |
| refresh-docs | 8 | Detect code changes and surgically update only the affected documentation files. |
| bmad-synthesize | 5 | Auto-generate BMAD artifacts (PRD, architecture, epics, UX) from reverse-engineering docs. |
| portable-transplant | 3 | Translate portable component specs into BMAD epics for a target project. |
| portable-extract | 3 | Extract tech-agnostic portable component specs from reverse-engineering docs. |
| logic-extract | 3 | Trace a business logic flow across repositories from user-provided starting points. |
| integration-analysis | 3 | Analyze integration surfaces across multi-system ecosystems. |

The remaining 14 indexed listings range from 1 to 2 installs.

## Why This Matters for Hermes Agents

The StackShift skills form a complete reverse-engineering pipeline: analyze a codebase, map its specs, fill the gaps, modernize it, and build what is missing, all driven from a single gear. That is a reusable recipe for any agent that has to onboard onto an unfamiliar codebase and produce a plan, not just a summary.

The current plugin skills are the more practical, maintained part: health-audit scores twelve categories and separates engineering grade from live harm, and deliver-me takes one request to a verified PR without check-ins. Those are behaviors a Hermes builder would want to borrow rather than re-derive.

The index-vs-tree drift is itself a lesson: the skills.sh listing still carries 18 StackShift names that the repository no longer ships, so anyone automating installs from the index will chase files that are gone.

For PR-heavy teams, pr-workflow (deliver-me, productionize, pr-resolver, bulletproof, issue-burndown) is a complete life-of-a-PR toolkit that assumes the gh CLI and reuses what the codebase already has.

## Usage

| You say | What happens |
|---|---|
| "Reverse-engineer this codebase into docs" | Loads reverse-engineer to generate the 11 documentation files. |
| "Turn these docs into Spec Kit specs" | Loads create-specs to write specs at the chosen thoroughness level. |
| "Run the whole pipeline on autopilot" | Loads cruise-control to step through all six gears without intervention. |
| "Audit this codebase's health" | Loads health-audit for the scored twelve-category review. |
| "Take this request to a verified PR" | Loads deliver-me to plan, build, review and land without check-ins. |
| "What is actually left to finish this session" | Loads whats-left to sweep the session and ledger the remaining steps. |
| "Rescue my unsaved editor tabs" | Loads editor-rescue to back up and dedupe the editor state. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jschulte/claude-plugins/main/codebase-audit/skills/health-audit/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/jschulte/claude-plugins/main/pr-workflow/skills/deliver-me/SKILL.md | head -12
```

After installing, run `/plugin marketplace add jschulte/claude-plugins` and check the plugin list, then confirm each plugin installs its skills with a test call such as `/whats-left`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| reverse-engineer | Pass | Pass | Pass |
| analyze | Pass | Warn | Pass |
| gap-analysis | Pass | Pass | Pass |
| create-specs | Pass | Pass | Warn |
| complete-spec | Pass | Pass | Pass |
| modernize | Pass | Pass | Warn |
| cruise-control | Pass | Warn | Pass |
| spec-coverage-map | Pass | Pass | Pass |
| implement | Pass | Warn | Pass |
| discover | Pass | Fail | Fail |
| architect | Pass | Fail | Pass |
| reimagine | Pass | Pass | Pass |
| refresh-docs | Pass | Fail | Pass |
| bmad-synthesize | Pass | Warn | Pass |
| portable-transplant | Pass | Pass | Pass |
| portable-extract | Pass | Pass | Pass |
| logic-extract | Pass | Pass | Warn |
| integration-analysis | Pass | Warn | Warn |
| widget-migrate | Pass | Pass | Pass |
| health-audit | Pass | Pass | Pass |

The sample covers 20 of 32 indexed listings. Every skill passes Gen Agent Trust Hub; the flags are Socket- or Snyk-only, with 4 Fail (discover has two, architect and refresh-docs one each) and 9 Warn. These are prompt-and-reference skills with a few helper scripts, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 429 combined installs across 32 indexed listings; 0 GitHub stars; MIT; last pushed 2026-11-25. Counts drift over time.
- The install index outruns the tree: 18 StackShift listings (reverse-engineer through integration-analysis) carry install counts but have no directories in the current repository, which now ships only the plugin skills.
- The StackShift skill descriptions come from the skills.sh skill pages, not the repository tree, since those files are no longer present in the repo.
- The repo has 0 stars, so this is early, low-adoption code; treat it as community code pending your own review.
- The pr-workflow skills assume the gh CLI is installed; editor-rescue supports Sublime Text, VS Code, Cursor, VSCodium and Windsurf on macOS and Linux.

## Related

- [DataForSEO Skill - SEO Data API for Claude Code Setup](/hermes/skills/catalog/nikhilbhansali-dataforseo-skill-claude-setup)
- [Ahrefs API Skills - SEO Data Integration Setup](/hermes/skills/catalog/ahrefs-ahrefs-api-skills-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Trust the plugin directories in the tree, not the install index, when deciding what is available.
- Install the StackShift skills separately if you need the reverse-engineering pipeline, since the current plugins do not ship them.
- Use health-audit for a scored review and health-sweep to merge the seven lens audits into one ranked plan.
- For PR work, install pr-workflow and keep the gh CLI authenticated before calling deliver-me or pr-resolver.
- Read each SKILL.md frontmatter `description` before relying on a trigger, since plugin skills are namespaced as `<plugin>:<skill>`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
