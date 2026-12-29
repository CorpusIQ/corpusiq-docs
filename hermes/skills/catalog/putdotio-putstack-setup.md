---
title: "putstack Skills - put.io Development Suite Setup"
description: "putdotio/putstack: 0.5K combined installs across 2 listings; reusable skills for put.io frontend and SDK development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/putdotio-putstack-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "put.io", "frontend", "sdk"]
---

# putstack Skills - Setup Guide

**Source:** [putdotio/putstack](https://www.skills.sh/putdotio/putstack) via skills.sh - 0.5K combined installs across 2 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-28, four skills under skills/<name>/SKILL.md with references and scripts, 40 files.
**Category:** put.io development (frontend apps and shared packages, plus typed SDK and API clients)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 0 Warn, 2 Fail.

putdotio/putstack ships standalone skills for put.io development. Two are indexed on skills.sh: putio-frontend-dev for end-user apps, shared frontend packages, test harnesses and delivery, and putio-sdk-dev for typed API clients and SDK packages. The repository also carries putio-frontend-triage and putio-frontend-setup, which are not indexed.

The repository doubles as the putdotio marketplace with a single putstack plugin that bundles all skills, installable through the Claude Code, Codex and Agent Plugins clients.

## Installation

The README documents the skills CLI through pnpm; `npx skills add putdotio/putstack` is the equivalent listing command. Browse the catalog, then install one skill globally:

```bash
pnpm dlx skills add putdotio/putstack --list
pnpm dlx skills add putdotio/putstack -g -s putio-frontend-dev
```

Omit `-g` for a repository-local install. As a Claude Code plugin:

```text
claude plugin marketplace add putdotio/putstack
claude plugin install putstack@putdotio
```

Codex takes the same marketplace with `codex plugin marketplace add` and `codex plugin add`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| putio-frontend-dev | 258 | Plan, fix, build, review or ship a change in a put.io app or shared frontend package, covering playback, played state, UI, test harnesses, docs and delivery. |
| putio-sdk-dev | 253 | Build, review or release put.io SDK and API client packages in TypeScript, Swift, Kotlin and similar languages. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Frontend and SDK work have different invariants: playback and played-state logic versus typed client contracts and release conventions. Splitting them into separate skills lets a Hermes agent load the right rulebook for the repo it is in instead of a generic put.io prompt.

The frontend skill carries references for design, docs, test and delivery, and the SDK skill ships release conventions, so the agent follows the team's actual process rather than inventing one.

## Usage

| You say | What happens |
|---|---|
| "Fix the played state in the web app" | Loads putio-frontend-dev and applies the playback and played-state rules. |
| "Add a test harness to this frontend package" | Loads putio-frontend-dev and sets up the documented harness. |
| "Release a new version of the Swift SDK" | Loads putio-sdk-dev and follows the release conventions. |
| "Review this SDK PR" | Loads putio-sdk-dev with its SDK review rules. |
| "Which skills are available?" | Lists the catalog through the skills CLI browse command. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/putdotio/putstack/main/skills/putio-frontend-dev/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/putdotio/putstack/main/skills/putio-sdk-dev/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and that you are working in a put.io repository for the skill to apply.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| putio-frontend-dev | Pass | Pass | Fail |
| putio-sdk-dev | Pass | Pass | Fail |

The sample covers 2 of 2 indexed listings, with 4 Pass, 0 Warn and 2 Fail across the three scanners. Both Fail cells land on Snyk, so review the dependency scanner output before production use.

## Limitations

- Snapshot data, verified 2026-12-28: 511 combined installs across 2 indexed listings; 2 GitHub stars; MIT; last pushed 2026-12-28. Counts drift over time.
- Only 2 of the 4 in-repo skills are indexed on skills.sh; putio-frontend-triage and putio-frontend-setup carry no install counts.
- Both indexed skills carry a Snyk Fail in the sampled verdicts.
- The skills target put.io's own repositories and conventions; they do not cover SDKs for other services.

## Related

- [19 Matt Pocock TypeScript Skills for Hermes Agent](/hermes/skills/catalog/mattpocock-skills-setup)
- [Next.js Agent Skills - Official Vercel Skill Suite Setup](/hermes/skills/catalog/nextjs-agent-skills-setup)
- [Vercel AI SDK Skills - TypeScript AI Development Setup](/hermes/skills/catalog/vercel-ai-skills-setup)
- [Rhys Sullivan Skills - TypeScript Quality and UX Setup](/hermes/skills/catalog/rhyssullivan-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a single skill globally with `-g -s <name>` to keep the list short.
- Browse with the `--list` command before installing.
- Run putio-frontend-dev only in app or shared-package repos; use putio-sdk-dev in SDK repos.
- Omit `-g` for a repository-local install when the skill is project-specific.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
