---
title: "AG Kit - Antigravity Agent Engineering Kit Setup"
description: "vudovn/ag-kit: 10,257 combined installs across 63 indexed listings, an Antigravity-first agent engineering kit with skills and rules."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ag-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "antigravity", "agent engineering", "orchestration"]
---

# AG Kit - Setup Guide

**Source:** [vudovn/ag-kit](https://www.skills.sh/vudovn/ag-kit) via skills.sh - 10,257 combined installs across 63 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [vudovn/ag-kit](https://github.com/vudovn/ag-kit), 8,251 stars, MIT license, branch main, last pushed 2026-10-18, not archived. 58 SKILL.md files in the tree, all under `.agents/skills/<name>/`.

**Category:** Agent Engineering - an Antigravity-first workspace of rules, skills, agents, workflows, memory, and a safety hook.

**Quality Tier:** 🟡 Yellow. 10 of 63 skills sampled: 28 Pass, 2 Warn, 0 Fail verdicts across the three scanners. The only Warns are Snyk on webapp-testing and Gen Agent Trust Hub on clean-code.

AG Kit is an Antigravity-first agent engineering kit. It installs a complete `.agents/` workspace contract with rules, skills, specialist agents, workflows, persistent memory, MCP guidance, orchestration, and a native safety hook. The README counts 20 agents, 47 skills, 13 workflows, 6 rules, and 4 required memory topics, while skills.sh indexes 63 listings for the repo with 10,257 combined installs.

The primary runtime is Google Antigravity. What makes the kit credible is the narrow native PreToolUse safety hook, which blocks root-filesystem deletion, drive formatting, and raw-disk overwrite patterns while still allowing normal project cleanup such as deleting `dist/` or `node_modules/`. A SHA-256 content inventory and SemVer contracts across every component make the managed toolkit reproducible and drift-detectable.

## Installation

```bash
# Primary install (Antigravity workspace init)
npx @vudovn/ag-kit init

# Or install the CLI globally
npm install -g @vudovn/ag-kit
ag-kit init

# Individual skills are also indexed on skills.sh
npx skills add vudovn/ag-kit --skill frontend-design
```

Repository-level Antigravity tooling requires Node.js 22 or newer and Python 3.10 or newer. Do not add `.agents/` to `.gitignore` when Antigravity needs to index rules, skills, or workflows; use `.git/info/exclude` to keep it local instead.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-design | 495 | Anti-slop frontend design for web UI: landing pages, portfolios, and marketing sites. |
| powershell-windows | 429 | PowerShell Windows patterns, operator syntax, and error handling. |
| mobile-design | 427 | Mobile-first design for iOS and Android; React Native, Flutter, or native apps. |
| code-review-checklist | 341 | Code review guidelines covering quality, security, and best practices. |
| webapp-testing | 336 | Web app testing principles; E2E, Playwright, and deep audit strategies. |
| clean-code | 323 | Pragmatic coding standards, concise and direct. |
| systematic-debugging | 300 | 4-phase debugging with root-cause analysis and evidence-based verification. |
| game-development | 284 | Game development orchestrator that routes to platform-specific skills. |
| intelligent-routing | 277 | Automatic agent selection and task routing without explicit mentions. |
| database-design | 275 | Database design principles: schema, indexing, ORM selection, serverless. |

This table lists the 10 skills skills.sh sampled for security. The remaining 53 indexed skills cover game sub-skills (2d, 3d, mobile, vr-ar, web), app-builder, mcp-builder, red-team-tactics, testing patterns, and platform-specific guides.

## Why This Matters for Hermes Agents

For a Hermes agent, AG Kit is a structured workspace contract rather than a loose pile of prompts. The intelligent-routing skill removes the guess of which specialist to invoke, selecting the best agent for a task without explicit mentions. The systematic-debugging skill supplies a four-phase methodology with evidence-based verification, which matches how a Hermes agent proves a fix before calling it done. The native PreToolUse safety hook blocks destructive commands at the tool boundary, so a Hermes agent cannot format a drive while still cleaning `dist/` or `node_modules/`. The `.agents/memory/` directory plus context-compression guidance give long sessions a durable place for conventions, decisions, and feedback. Because every component carries a SemVer contract and a SHA-256 content inventory, drift is detectable and results stay reproducible and grounded.

## Usage

| You say | What happens |
|---|---|
| "Initialize AG Kit in this project" | `npx @vudovn/ag-kit init` installs the `.agents/` workspace contract. |
| "Coordinate three research tasks in parallel" | The `/coordinate` workflow runs separable tasks in parallel, then synthesizes. |
| "Route this to the right specialist" | intelligent-routing selects the best agent(s) without explicit mentions. |
| "Debug this failure from first principles" | systematic-debugging runs the four-phase root-cause method. |
| "Remember this decision for the project" | The `/remember` command saves durable project info to `.agents/memory/`. |

## Verification

```bash
# Confirm the workspace contract is installed
ls .agents/skills/frontend-design/SKILL.md
ls .agents/hooks.json

# Run the read-only Antigravity doctor
npm run check:antigravity

# Verify the safety hook blocks a destructive command
printf '%s' '{"tool_args":{"CommandLine":"rm -rf /"}}' | node .agents/hooks/validate-tool-call.mjs
```

The last command must exit non-zero and print `BLOCKED by AG Kit`.

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-design | Pass | Pass | Pass |
| powershell-windows | Pass | Pass | Pass |
| mobile-design | Pass | Pass | Pass |
| code-review-checklist | Pass | Pass | Pass |
| webapp-testing | Pass | Pass | Warn |
| clean-code | Warn | Pass | Pass |
| systematic-debugging | Pass | Pass | Pass |
| game-development | Pass | Pass | Pass |
| intelligent-routing | Pass | Pass | Pass |
| database-design | Pass | Pass | Pass |

Of the 30 sampled cells, 28 are Pass and 2 are Warn (Snyk on webapp-testing, Gen Agent Trust Hub on clean-code); no Fail cells, so this is a low-risk set with two skills worth a second look.

## Limitations

- Snapshot data, verified 2026-12-04: 10,257 combined installs across 63 indexed listings; 8,251 GitHub stars; MIT license; last pushed 2026-10-18. Counts drift over time.
- The primary runtime is Google Antigravity; other tools may read the Markdown components, but runtime behavior outside Antigravity is not a production compatibility guarantee.
- Repository-level Antigravity tooling requires Node.js 22 or newer and Python 3.10 or newer.
- The default MCP example contains a `YOUR_API_KEY` placeholder, so the doctor reports a warning until it is configured.
- The native hook is deliberately narrow and does not replace Antigravity permissions, workspace trust, sandboxing, or human approval.

## Related

- [Google Antigravity SDK Skills - Setup Guide](/hermes/skills/catalog/google-antigravity-sdk-setup) - the Google Antigravity SDK this kit targets as its primary runtime.
- [Antigravity Skill Vault - 300+ Skills Setup](/hermes/skills/catalog/antigravity-skill-vault-setup) - a larger Antigravity skills collection to pair with this kit.
- [Multi-Agent Orchestration - PM-style parallel worker](/hermes/skills/catalog/multi-agent-orchestration-setup) - the parallel-worker orchestration this kit's `/coordinate` workflow mirrors.
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx @vudovn/ag-kit init` inside a trusted workspace, then open it in Antigravity before running the checks.
- Cheapest verification is `npm run check:antigravity` (read-only) plus the mocked safety-hook test.
- Keep `.agents/` out of `.gitignore` when Antigravity must index it; use `.git/info/exclude` to keep it local without breaking discovery.
- Verify the safety hook with the mocked `rm -rf /` payload rather than a real destructive command.
- Run `ag-kit update --dry-run` before merging updates so the exact plan is visible first.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
