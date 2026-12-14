---
title: "Fabricioctelles Skills - Agent Skills Collection Setup"
description: "Setup guide for fabricioctelles/skills: 4.3K combined installs across 29 listings; reusable agent skill modules for Kiro, Cursor and Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fabricioctelles-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "coding agent", "skill collection", "agent tooling"]
---

# Fabricioctelles Skills - Agent Skills Collection Setup

**Source:** [fabricioctelles/skills](https://www.skills.sh/fabricioctelles/skills) via skills.sh - 4.3K combined installs across 29 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 160 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-11. Skills sit under `skills/<name>/SKILL.md` with per-skill `references/`, `scripts/` and `steering/` files, and the Deslop Writing plugin bundles the human-ai and humanizar skills under `plugins/deslop-writing/`.

**Category:** Multi-purpose agent skill suite (engineering, security, infrastructure, design and writing)

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 46 Pass, 10 Warn, 4 Fail.

fabricioctelles/skills is a collection of production-ready agent skills for AI coding agents, indexed as 29 listings on skills.sh. Each skill is a reusable module that teaches an agent to perform a complex task with context, structure and best practices, and installs with a single command across Claude Code, Cursor, Kiro, Windsurf and OpenCode.

The suite spans rigorous engineering (pstack-skill), security auditing, Coolify and Astro infrastructure, design systems and DESIGN.md validation, GEO and Substack content, resume and LinkedIn optimization, and Portuguese and English text humanization. A Deslop Writing plugin additionally bundles the human-ai and humanizar skills as a portable plugin for ChatGPT and Codex.

## Installation

Any agent via the skills CLI:

```bash
npx skills add fabricioctelles/skills
```

Or a single skill:

```bash
npx skills add fabricioctelles/skills --skill okf-open-knowledge-format
```

The Agent Skills format is universal, so the same folders work with any compatible agent. Manual install works too: clone the repo and copy the skill folder into your agent's skills directory (for example `cp -r skills/geo-optimization .cursor/skills/`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| okf-open-knowledge-format | 659 | Creating and validating OKF knowledge bundles as agent-readable markdown with YAML frontmatter. |
| humanizar | 362 | Rewriting Brazilian Portuguese prose to sound human while keeping facts, meaning and intent. |
| design-md-validator | 315 | Linting DESIGN.md files against the Google design.md spec and checking WCAG contrast. |
| ultimate-design-system-master | 251 | Generating design systems, brand identities and UI component libraries via 10 role prompts. |
| pstack-skill | 249 | Rigorous engineering orchestration with 22 playbooks and 24 principles for coding tasks. |
| startup-idea | 194 | Pressure-testing a startup idea through Graham, Koe and Godin lenses. |
| human-ai | 193 | Editing English prose to remove AI phrasing and restore the author's voice. |
| resume-ats-beater | 148 | Rewriting resumes for ATS compatibility and auditing LinkedIn profiles. |
| geo-optimization | 145 | Optimizing content for citations in AI and LLM answers (GEO and AEO). |
| coolify-operator | 143 | Managing Coolify self-hosted deployments via the REST API or official CLI. |
| revenue-centric-design | 143 | Applying evidence-backed principles to convert, retain and monetize a SaaS product. |
| security-specialist | 142 | Running codebase security audits, threat models and vulnerability triage. |
| loop-architect | 137 | Designing agent loops with review gates and portable run artifacts. |
| auth-md | 132 | Generating and validating auth.md files for AI agent registration. |
| substack-expert | 131 | Creating, formatting and optimizing Substack newsletter content and SEO. |
| skill-evaluation | 130 | Scoring any agent skill against merged best-practice frameworks across 4 axes. |
| agent-ready-cloudflare | 128 | Auditing website readiness for AI agents with the Cloudflare scanner. |
| slop-eval | 126 | Scoring a UI design against the anti-slop law with an evidence-cited report. |

The remaining 11 indexed listings range from 3 to 125 installs.

## Why This Matters for Hermes Agents

fabricioctelles/skills collapses a wide set of repeat agent jobs into one installable source. An operator who adds the suite once gives a Hermes agent name-level routing into engineering rigor, security auditing, infrastructure, design validation, content and writing, so the agent reaches for the right module instead of improvising a process each time.

The suite is organized by job, not by tool. Asked to audit a repo, the agent reaches for security-specialist; asked to lint a design system, design-md-validator; asked to humanize a draft, human-ai or humanizar. That name-to-job mapping means the agent picks the right skill without re-reading a manual.

For operators, the Apache-2.0 base license and universal Agent Skills format matter: the same folders work across Claude Code, Cursor, Kiro, Windsurf and OpenCode, so a team can standardize on one skill source across several agents without per-tool rewrites.

## Usage

| You say | What happens |
|---|---|
| "Install the pstack skill" | pstack-skill reads the task and routes it to one of 22 playbooks with engineering principles and citations. |
| "Humanize this English draft" | human-ai strips AI phrasing, restores voice, and scores the rewrite iteratively. |
| "Rewrite my resume for ATS" | resume-ats-beater rewrites the CV for ATS compatibility and can audit the LinkedIn profile. |
| "Scan this repo for security issues" | security-specialist runs a full scan or diff review and tracks findings with severity. |
| "Validate my DESIGN.md" | design-md-validator lints the file against the Google spec and flags broken token references. |
| "Make our site discoverable by AI agents" | agent-ready-cloudflare runs the isitagentready scanner and returns fix prompts for failing checks. |
| "Turn this knowledge base into OKF" | okf-open-knowledge-format creates and validates OKF bundles for agent consumption. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/fabricioctelles/skills/main/skills/okf-open-knowledge-format/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| okf-open-knowledge-format | Pass | Pass | Warn |
| humanizar | Pass | Pass | Pass |
| design-md-validator | Pass | Pass | Warn |
| ultimate-design-system-master | Pass | Pass | Pass |
| pstack-skill | Pass | Warn | Fail |
| startup-idea | Pass | Pass | Pass |
| human-ai | Pass | Pass | Pass |
| resume-ats-beater | Pass | Pass | Pass |
| geo-optimization | Pass | Pass | Pass |
| coolify-operator | Fail | Pass | Fail |
| revenue-centric-design | Pass | Pass | Pass |
| security-specialist | Pass | Warn | Pass |
| loop-architect | Pass | Warn | Fail |
| auth-md | Pass | Pass | Warn |
| substack-expert | Pass | Pass | Pass |
| skill-evaluation | Pass | Pass | Pass |
| agent-ready-cloudflare | Pass | Pass | Warn |
| slop-eval | Pass | Pass | Warn |
| pier-cloud | Pass | Pass | Warn |
| astro-sites-manager | Pass | Pass | Warn |

The sample covers 20 of 29 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 4,305 combined installs across 29 indexed listings; 160 GitHub stars; Apache-2.0; last pushed 2026-12-11. Counts drift over time.
- Security verdicts cover only 20 of 29 listings; the other 9 are unverified by this snapshot. coolify-operator carries the only Gen Agent Trust Hub Fail plus a Snyk Fail, pstack-skill a Socket Fail, and loop-architect a Snyk Fail; ten Warn cells sit across okf-open-knowledge-format, design-md-validator, pstack-skill, security-specialist, loop-architect, auth-md, agent-ready-cloudflare, slop-eval, pier-cloud and astro-sites-manager.
- Install counts are thin per skill (most under 700), so individual skills carry modest community signal on their own.
- The repo is Apache-2.0 overall, but some skill directories carry their own license: revenue-centric-design is source-available with gambling use prohibited, and motion-ad is CC BY-NC 4.0, each overriding the repo license.
- Some skills (humanizar, resume-ats-beater) are documented in Brazilian Portuguese, so English-first agents may need the companion English skill for those workflows.

## Related

- [LLM Wiki - Local Knowledge API Client Setup](/hermes/skills/catalog/llm-wiki-skill-setup)
- [Inkeep Open Knowledge Skills - Agent Knowledge Base](/hermes/skills/catalog/inkeep-open-knowledge-skills-setup)
- [QMD Skills - Local Markdown Search Engine Setup](/hermes/skills/catalog/tobi-qmd-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with one skill (for example pstack-skill or geo-optimization) rather than pulling all 29 at once.
- Install the full suite via `npx skills add fabricioctelles/skills` to get name-level routing across engineering, security, content and design jobs.
- Check per-skill license exceptions before production use: revenue-centric-design and motion-ad carry their own terms.
- Pair skills by job: human-ai for English drafts and humanizar for Brazilian Portuguese.
- The Deslop Writing plugin bundles both humanizers for ChatGPT and Codex via the Codex plugin marketplace.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
