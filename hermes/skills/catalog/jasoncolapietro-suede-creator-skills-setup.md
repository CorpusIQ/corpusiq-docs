---
title: "Suede Skills - SEO, AI Search and Code Review Setup"
description: "jasoncolapietro/suede-creator-skills: 2.4K combined installs across 96 listings; skills for SEO, AI search, marketing, code review and app delivery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jasoncolapietro-suede-creator-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "ai search", "code review", "marketing"]
---

# Suede Skills - Setup Guide

**Source:** [jasoncolapietro/suede-creator-skills](https://www.skills.sh/jasoncolapietro/suede-creator-skills) via skills.sh - 2.4K combined installs across 96 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 123 stars, MIT license, `main` branch, last pushed 2026-12-27, one skill per folder under `skills/<name>/SKILL.md` plus a Claude Code plugin, a Codex plugin, an MCP server under `mcp/` and a PyPI installer, 16,752 files.
**Category:** SEO, AI search (GEO and AEO), marketing, code review and app delivery for Claude Code and Codex
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 43 Pass, 11 Warn, 6 Fail.

Suede Skills is an open-source suite of agent skills by Jason Colapietro and Suede, the same skills the team uses for 6-figure contracts. The README counts 84 skills across six specialties (Ship, Craft, Get found, Demand channels, Revenue and retention, Strategy and rights); skills.sh indexes 96 listings. Every skill is a folder with a readable `SKILL.md` whose NOT FOR clause routes a request to exactly one specialist, so the suite loads broadly without the skills colliding.

The suite ships a Claude Code plugin, a Codex plugin, a dependency-free stdio MCP server (12 tools over JSON-RPC) and a PyPI installer. Original work is MIT licensed; adapted components keep their upstream licenses in NOTICE.md.

## Installation

Claude Code:

```bash
claude plugin marketplace add JasonColapietro/suede-creator-skills && claude plugin install suede-skills@suede
```

Codex:

```bash
codex plugin marketplace add JasonColapietro/suede-creator-skills --ref main && codex plugin add suede-skills@suede-codex
```

Any agent (Cursor, Copilot, Windsurf):

```bash
npx skills add JasonColapietro/suede-creator-skills --all
```

Focused subsets exist: `suede-marketing@suede` (marketing and growth), `suede-agent-workflows@suede` (shipping and orchestration) and `suede-code@suede` (review and grade).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| suede-agent-teams | 40 | Retired from the public suite (the multi-agent coordination lane referenced by other skills' NOT FOR clauses); no SKILL.md ships in the current tree. |
| suede-code | 38 | Review a PR or diff and return evidence-backed P0-P3 findings with an A-F ship grade across seven lanes. |
| suede-ai-eval | 38 | Write evals (AI-SPEC, failure rubric, executable cases) for an LLM, RAG, agent or classifier. |
| suede-workflow-skills | 35 | Route a request to the narrowest Suede specialist and preserve the request verbatim. |
| suede-social | 34 | Plan, audit and draft organic social for founder and brand accounts across platforms. |
| suede-seo-audit | 34 | Audit a site for technical access, intent, metadata, links, schema, copy and E-E-A-T with A-F lanes and exact fixes. |
| suede-revops | 34 | Define lifecycle stages, scoring, routing SLAs and pipeline hygiene for revenue operations. |
| suede-design | 34 | Review or rebuild a screen in your colors and type, on desktop and phone. |
| suede-campaign-in-a-box | 34 | Roll out a song, show or catalog from first tease to follow-up with the posts drafted. |
| site-to-ios-app | 34 | Retired from the public suite; no SKILL.md ships in the current tree. |

The remaining 86 indexed listings range from 4 to 33 installs.

## Why This Matters for Hermes Agents

Suede Skills is a worked example of breadth done safely. The README's own essay makes the point: an agent reads almost none of a 71-skill collection, so each skill stays a short name and description until a request matches, then loads its references on demand. The NOT FOR clause is the routing mechanism that keeps 84 skills from colliding, and the umbrella skill (suede-workflow-skills) routes to the narrowest specialist when the caller does not know which one to pick.

The code review lane is the most directly reusable pattern for builders: suede-code runs a findings pass over TypeScript, React, Next.js, OWASP and database checklists, grades seven lanes A-F, and lets the weakest lane cap the grade so a hardcoded secret locks the result to F regardless of everything else. suede-ai-eval turns the vague "write evals for this AI feature" into a spec, a failure rubric and executable cases.

For Hermes agents, the suite also demonstrates packaging: the same skills ship as Claude and Codex plugins, a read-only MCP server and a PyPI package, and there is a Hermes skills tap route (`hermes skills tap add JasonColapietro/suede-creator-skills`) that installs a single skill after a security scan.

## Usage

| You say | What happens |
|---|---|
| "Audit this site for SEO" | suede-seo-audit returns A-F lanes with exact copy fixes. |
| "Review this PR" | suede-code runs a findings pass and returns an A-F ship grade with the file and line behind each finding. |
| "Write evals for this AI feature" | suede-ai-eval produces an AI-SPEC, a failure rubric and executable cases. |
| "Which Suede skill should I use?" | suede-workflow-skills routes to the narrowest specialist and keeps the request verbatim. |
| "Fix our lead routing" | suede-revops returns implementation-ready rules with owners and measurement. |
| "Audit our Instagram growth" | suede-social plans the next month from the last 30 posts. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jasoncolapietro/suede-creator-skills/main/skills/suede-seo-audit/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jasoncolapietro/suede-creator-skills/main/skills/suede-code/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the NOT FOR routing clause.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| suede-agent-teams | Pass | Pass | Fail |
| suede-code | Pass | Pass | Warn |
| suede-ai-eval | Pass | Pass | Warn |
| suede-workflow-skills | Pass | Pass | Warn |
| suede-social | Pass | Pass | Warn |
| suede-seo-audit | Pass | Pass | Warn |
| suede-revops | Pass | Pass | Fail |
| suede-design | Pass | Pass | Warn |
| suede-campaign-in-a-box | Pass | Pass | Fail |
| site-to-ios-app | Pass | Pass | Warn |
| suede-visibility-grader | Pass | Pass | Fail |
| suede-video | Pass | Pass | Warn |
| suede-sync-packaging | Pass | Pass | Pass |
| suede-site-alchemy | Pass | Pass | Fail |
| suede-rights-passport | Pass | Pass | Pass |
| suede-release-linter | Pass | Pass | Pass |
| suede-public-relations | Pass | Pass | Warn |
| suede-marketing-plan | Pass | Pass | Warn |
| suede-launch-packaging | Warn | Pass | Fail |
| suede-deslop | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings with 43 Pass, 11 Warn and 6 Fail across the three scanners. The six Fail cells land in suede-agent-teams, suede-revops, suede-campaign-in-a-box, suede-visibility-grader, suede-site-alchemy and suede-launch-packaging (Snyk), and suede-launch-packaging also carries the only Gen Agent Trust Hub Warn.

## Limitations

- Snapshot data, verified 2026-12-26: 2,379 combined installs across 96 indexed listings; 123 GitHub stars; MIT; last pushed 2026-12-27. Counts drift over time.
- suede-agent-teams and site-to-ios-app were retired from the public suite; their install counts persist but no SKILL.md ships in the current tree.
- Only 20 of the 96 indexed listings carry a sampled security verdict; the rest are unreviewed here.
- The README counts 84 skills while skills.sh indexes 96 listings, so the exact catalog size differs by source.
- The suede-graph-flo-xr runner is Claude Code on macOS only and needs its agent profiles under `~/.claude/agents`.
- Original work is MIT; adapted components keep their upstream licenses listed in NOTICE.md.

## Related

- [Marketing Skills - Conversion, Copy, SEO and Growth Setup](/hermes/skills/catalog/mysticaltech-marketingskills-setup)
- [GTM Engineer Skills - AEO and GEO Toolkit Setup](/hermes/skills/catalog/onvoyage-ai-gtm-engineer-skills-setup)
- [DataForSEO Toolkit - SEO Intelligence Skill for Agents](/hermes/skills/catalog/dataforseo-dataforseo-toolkit-skill-setup)
- [Ahrefs API Skills - SEO Data Integration Setup](/hermes/skills/catalog/ahrefs-ahrefs-api-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the business task, not the skill name; the NOT FOR clauses route it to exactly one specialist.
- Install a focused subset (`suede-marketing@suede` or `suede-code@suede`) instead of all 84 if you only need one lane.
- Read the lane breakdown on a low ship grade; suede-code's weakest lane caps the result.
- The MCP server exposes read-only search, audit and grading tools over JSON-RPC for agents that prefer tools over skill folders.
- Review and redact creator drafts before publishing; reports can contain names, payment notes and file names.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
