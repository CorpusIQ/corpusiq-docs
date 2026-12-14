---
title: "XGENT Skills - Product and Engineering Workflow Setup"
description: "Setup guide for xgent-ai/skills: 12.4K combined installs across 83 listings; PRD, dev-plan, test-plan and delivery workflow skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xgent-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "prd", "dev plan", "test plan", "engineering workflow"]
---

# XGENT Skills - Product and Engineering Workflow Setup

**Source:** [xgent-ai/skills](https://www.skills.sh/xgent-ai/skills) via skills.sh - 12.4K combined installs across 83 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-14. Skills sit under `skills/<name>/SKILL.md`; the repo also carries `.claude/` and `.agents/` config, a `bin/` CLI and `dist/` Phoenix UI and Diagram bundles.

**Category:** Product and engineering workflow

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 48 Pass, 8 Warn, 4 Fail.

xgent-ai/skills is an 83-skill collection covering a product and engineering delivery workflow from idea to shipped release. Its Chinese-language README organizes skills by stage: requirements, planning and review (prd, dev-plan, test-plan, story-points and a chain of review/apply skills), a development, debugging and quality group (rust, react, tdd, security-audit, sql-optimization), and a set for XGENT Portal app integration and release (portal-dev-setup, xgent-image-push, xgent-app-release).

Two skills stand out as notable: a full "AI Native SDLC" pipeline that chains PRD through phased development, review and UI acceptance into delivery, and the Phoenix UI and Phoenix Diagram design tools that ship via a separate npm installer rather than the skills CLI. The repo is early (one GitHub star at snapshot time) but actively pushed, and it is MIT licensed.

## Installation

Install skills through the skills CLI:

```bash
npx skills add XGENT-ai/skills
```

Or a single skill:

```bash
npx skills add XGENT-ai/skills --skill dev-plan
```

The npm package `@xgent-ai/skills` additionally installs Claude Code hooks, the `agi-agent`, and the Phoenix UI and Diagram tools into a project:

```bash
npx @xgent-ai/skills install
```

The `phoenix-ui` and `phoenix-diagram` skills are excluded from the default skills CLI list and are installed and updated only by the npm installer, which keeps each skill matched to its engine version.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dev-plan | 273 | Draft, revise or review dev plans and technical designs grounded in repo evidence. |
| test-plan | 269 | Design E2E scenarios and test plans from acceptance criteria, without running tests. |
| prd | 268 | Write or optimize PRDs with goals, FR/NFR, UAT, phases and acceptance, optionally filed to SPMS. |
| story-points | 264 | Estimate Fibonacci story points for SPMS requirements and review sprint capacity. |
| portal-external-app | 244 | Develop, onboard or troubleshoot XGENT Portal Apps: manifest, auth, iframe, cross-app exchange. |
| xgent-image-push | 242 | Build and push App images to the private Harbor registry with link, arch, tag and retention checks. |
| xgent-app-release | 239 | Publish XGENT portal versions via release-cli: frontend dist, images, manifest and post-release fixes. |
| portal-dev-setup | 235 | Local dev and debugging of standalone apps in the shared Portal onebox; test accounts and upgrades. |
| elintp | 234 | Rewrite technical topics, PRDs or dev plans into plain HTML explanations with illustrations. |
| pardon | 223 | Re-explain a previous answer in plainer terms when the reader did not follow it. |
| summarize | 211 | Summarize material into an HTML report and file it under the target SPMS project's Reports tab. |
| working-with-mise | 207 | Add, configure or troubleshoot mise-managed tools, PATH and shell activation. |
| swarm | 205 | Choose and orchestrate a multi-agent collaboration mechanism for complex, multi-person tasks. |
| rust | 203 | Write, review, refactor, test and debug Rust code, including ownership, errors and Tokio async. |
| working-with-mbx | 201 | Install, activate or troubleshoot mbx, the shared Cargo compiler cache. |
| react | 199 | Write, review, debug or optimize React code, including migration to React 19. |
| review-dev-plan | 195 | Review an existing dev plan against code facts: architecture, roadmap and delivery readiness. |
| portal-app-exchange | 191 | Configure and troubleshoot cross-app OAuth Token Exchange, whitelists and scopes. |
| documentation-writer | 191 | Write or update README, API/OpenAPI/SDK, architecture and user docs in sync with code. |

The remaining 64 indexed listings range from 16 to 190 installs.

## Why This Matters for Hermes Agents

Planning and review work is where agent output drifts most without structure, because it lives in prose rather than code. These skills pin down the artifacts (PRD, dev plan, test plan) and the handoffs between them, so an agent produces a reviewable plan instead of a stream of intentions, and a review skill checks it against repo facts rather than vibes.

The review/apply pairs are the real value for operators: review-prd, review-dev-plan, review-code, review-ui each have a matching apply skill that fixes findings and records disposition, closing the loop instead of leaving a report in the chat. A `disable-model-invocation` flag keeps these review and apply entries explicitly user-invoked, so the model does not silently self-trigger its own review chain.

For builders, the Portal group covers a concrete release path: develop an app in a shared onebox, push an image to Harbor, and cut a release through release-cli. The Phoenix UI and Diagram tools add design and diagram generation on top of the workflow, installed separately to keep engine and skill versions aligned.

## Usage

| You say | What happens |
|---|---|
| "Write a PRD for this feature" | prd drafts goals, FR/NFR, UAT and acceptance criteria, optionally filed to SPMS. |
| "Turn this PRD into a dev plan" | dev-plan produces an implementable plan grounded in repo evidence for the phased SDLC flow. |
| "Review this dev plan before we start" | review-dev-plan checks the plan against code facts, architecture and delivery readiness. |
| "Estimate story points for this sprint" | story-points outputs reproducible Fibonacci estimates and reviews sprint capacity. |
| "Push our app image to the registry" | xgent-image-push builds and pushes to Harbor after link, architecture and tag checks. |
| "Release this app version" | xgent-app-release submits the frontend dist, image and manifest via release-cli and handles review. |
| "Explain this PRD to a non-engineer" | elintp rewrites the doc as an illustrated plain HTML explanation. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/xgent-ai/skills/main/skills/dev-plan/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dev-plan | Pass | Pass | Warn |
| test-plan | Pass | Pass | Pass |
| prd | Pass | Pass | Pass |
| story-points | Pass | Pass | Warn |
| portal-external-app | Pass | Pass | Fail |
| xgent-image-push | Pass | Pass | Pass |
| xgent-app-release | Pass | Pass | Fail |
| portal-dev-setup | Pass | Warn | Fail |
| elintp | Pass | Warn | Warn |
| pardon | Pass | Pass | Pass |
| summarize | Pass | Pass | Warn |
| working-with-mise | Pass | Pass | Pass |
| swarm | Pass | Pass | Pass |
| rust | Pass | Pass | Pass |
| working-with-mbx | Pass | Pass | Pass |
| react | Pass | Pass | Pass |
| review-dev-plan | Fail | Pass | Warn |
| portal-app-exchange | Pass | Pass | Pass |
| documentation-writer | Pass | Pass | Warn |
| humanize-writing | Pass | Pass | Pass |

The sample covers 20 of 83 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 12,386 combined installs across 83 indexed listings; 1 GitHub star; MIT; last pushed 2026-12-14. Counts drift over time.
- Security verdicts cover only 20 of 83 indexed listings; the other 63 are unverified by this snapshot. review-dev-plan carries a Gen Agent Trust Hub Fail, portal-external-app, xgent-app-release and portal-dev-setup each carry a Snyk Fail (portal-dev-setup also a Socket Warn), portal-dev-setup and elintp carry Socket Warns, and dev-plan, story-points, elintp, summarize, review-dev-plan and documentation-writer each carry a Snyk Warn.
- The repo has a single GitHub star and is very early; most skills carry install counts under 200, so individual community signal is thin.
- The `skills/software-copyright-docs/` directory is a modified fork distributed under GNU AGPLv3, not the repo's MIT license, so license scope differs for that skill.
- The README and many skill bodies are in Chinese; English skills (dev-plan, test-plan, react, rust and others) are present, but a subset of prose guidance is Chinese-only.
- Phoenix UI and Diagram are not in the default skills list and must be installed through the npm installer; they support macOS Apple Silicon, Linux x64 and Linux ARM64 only.

## Related

- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup)
- [PM Prompt Skills - Product Management Suite Setup](/hermes/skills/catalog/claude-plugin-product-management-setup)
- [Spec Kit Skills - Specify, Plan, Implement](/hermes/skills/catalog/speckit-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a single planning skill (for example dev-plan) to start, then pull prd, test-plan and review-dev-plan as the workflow takes shape.
- Review and apply skills are `disable-model-invocation`; invoke them explicitly via `/skill` (Claude Code) or `$skill` (Codex) rather than expecting the model to self-trigger.
- Run the npm installer (`npx @xgent-ai/skills install`) if you want the Phoenix UI and Diagram tools; they are not in the skills CLI default list.
- The `agi-mode` skill is the entry point for the self-evolving loop and SDLC guidance; install it when you want state tracking across the pipeline.
- Check target platform before installing Phoenix UI: only macOS Apple Silicon, Linux x64 and Linux ARM64 are supported.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
