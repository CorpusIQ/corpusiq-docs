---
title: "Thienan Awesome AI Agent Skills - Laravel and Dev Setup"
description: "Setup guide for thienanblog/awesome-ai-agent-skills: 1.7K combined installs across 20 listings; Laravel guidelines, Docker dev and project skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thienanblog-awesome-ai-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "laravel", "docker", "project development"]
---

# Thienan Awesome AI Agent Skills - Laravel and Dev Setup

**Source:** [thienanblog/awesome-ai-agent-skills](https://www.skills.sh/thienanblog/awesome-ai-agent-skills) via skills.sh - 1.7K combined installs across 20 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 69 stars, Apache-2.0 license, `main` branch, last pushed 2026-10-01. Canonical skills live under `skills/<skill-name>/SKILL.md`; `plugins/**` are generated plugin bundles (Claude Code and Codex) built from the `skills/` folder.

**Category:** Software development workflows (Laravel, Docker, project skills)

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

thienanblog/awesome-ai-agent-skills is a community-shared collection of reusable skills for AI coding agents, with bundled installs for Claude Code, OpenAI Codex and the skills CLI. Canonical skills live under `skills/<skill-name>/` and are grouped into plugins (Laravel app guidelines, local Docker development, office web UI, project development workflows).

The project focuses on task-specific decisions, evidence and real operating constraints, and several skills run only when invoked by name. It is distinct from seb1n/awesome-ai-agent-skills, a different collection already in the catalog.

## Installation

Claude Code:

```
/plugin marketplace add thienanblog/awesome-ai-agent-skills
/plugin install project-development-skills@awesome-ai-agent-skills
/plugin install laravel-app-skills@awesome-ai-agent-skills
/plugin install devops-skills@awesome-ai-agent-skills
/plugin install office-web-ui-skills@awesome-ai-agent-skills
```

OpenAI Codex:

```bash
codex plugin marketplace add thienanblog/awesome-ai-agent-skills
```

Or the skills CLI:

```bash
npx skills add thienanblog/awesome-ai-agent-skills --list
npx skills add thienanblog/awesome-ai-agent-skills --skill project-development-mindset
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| laravel-11-12-app-guidelines | 993 | Implement Laravel 11 or 12 changes using the installed framework, frontend and command runner. |
| docker-local-dev | 214 | Create or repair local Docker Compose services, Dockerfiles, mounts, networking and readiness checks. |
| agents-md-generator | 79 | Create, audit or compact AGENTS.md repository instructions and tool compatibility files. |
| office-web-ui-system | 66 | Build operational dashboards, admin tools, CRM/ERP, CRUD and record-management interfaces. |
| documentation-guidelines | 63 | Create, audit or consolidate durable project documentation and runbooks. |
| design-system-generator | 62 | Create or revise a project design system covering tokens, components, accessibility and motion. |
| vps-docker-traefik-deploy | 40 | Prepare or operate production Docker Compose deployments on a VPS with Traefik. |
| ask-questions-if-underspecified | 28 | Indexed on skills.sh; no counterpart in the current skills/ tree. |
| project-development-mindset | 25 | Plan and carry repository changes through implementation, verification and handoff; invoked by name only. |
| testing-verification | 21 | Design or assess tests, acceptance checks, CI coverage and browser verification. |
| ui-ux-concept-implementation | 19 | Implement a selected mockup or visual reference and compare the rendered result. |
| performance-optimization | 16 | Measure and improve latency, resource use, queries, rendering and build throughput. |
| debugging-workflow | 16 | Reproduce, isolate and fix unexplained failures, regressions or flaky behavior. |
| laravel-13-app-guidelines | 15 | Implement Laravel 13 changes or upgrade Laravel 12 to 13 with verified dependency versions. |
| run-reviewable-subtask-loop | 12 | Deliver a multi-subtask plan as sequential reviewed commits and one aggregate PR; invoked by name only. |
| ui-mockup-visualizer | 8 | Indexed on skills.sh; no counterpart in the current skills/ tree. |
| noizai-voice-workflow | 8 | Indexed on skills.sh; no counterpart in the current skills/ tree. |
| find-scene | 8 | Indexed on skills.sh; no counterpart in the current skills/ tree. |
| brainstorm-first | 8 | Compare practical options and recommend one before implementation. |

The remaining 1 indexed listing is symcli-skill (7 installs).

## Why This Matters for Hermes Agents

The design stance of this collection maps directly onto good agent behavior: skills focus on task-specific decisions, evidence and real operating constraints, avoid fixed questionnaires and invented confidence scores, and scale verification to the changed behavior rather than a blanket full-suite pass.

For a Hermes agent working in Laravel, Docker or an office-style web UI, these skills encode version-specific conventions (Laravel 11/12 versus 13, composer evidence for framework selection) that keep the agent from guessing at the stack it is actually in.

The by-name invocation policy for the coordination skills is a deliberate scope decision: project-development-mindset and run-reviewable-subtask-loop do not run unless invoked, which keeps routine work from being slowed by process overhead.

## Usage

| You say | What happens |
|---|---|
| "Implement this Laravel 12 change" | laravel-11-12-app-guidelines selects the installed framework, frontend and command runner. |
| "Upgrade Laravel 12 to 13" | laravel-13-app-guidelines uses verified dependency versions and project conventions. |
| "Compare three checkout redesign concepts" | brainstorm-first compares the options and waits for your selection. |
| "Isolate this intermittent checkout failure" | debugging-workflow reproduces, isolates and fixes the cause. |
| "Set up local Docker for this PHP app" | docker-local-dev creates Dockerfiles, mounts, networking and readiness checks. |
| "Deliver this migration as reviewed commits and one PR" | run-reviewable-subtask-loop (invoked by name) does sequential reviewed commits. |

## Verification

Confirm the plugin landed, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
/plugin list
curl -fsSL -o /dev/null -w "%{http_code}" https://raw.githubusercontent.com/thienanblog/awesome-ai-agent-skills/main/skills/laravel-11-12-app-guidelines/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| laravel-11-12-app-guidelines | Pass | Pass | Pass |
| docker-local-dev | Pass | Pass | Pass |
| agents-md-generator | Pass | Pass | Pass |
| office-web-ui-system | Pass | Pass | Pass |
| documentation-guidelines | Pass | Pass | Pass |
| design-system-generator | Pass | Pass | Pass |
| vps-docker-traefik-deploy | Pass | Pass | Pass |
| ask-questions-if-underspecified | Pass | Pass | Pass |
| project-development-mindset | Pass | Pass | Pass |
| testing-verification | Pass | Pass | Pass |
| ui-ux-concept-implementation | Pass | Pass | Warn |
| performance-optimization | Pass | Pass | Pass |
| debugging-workflow | Pass | Pass | Pass |
| laravel-13-app-guidelines | Warn | Pass | Pass |
| run-reviewable-subtask-loop | Pass | Pass | Pass |
| ui-mockup-visualizer | Pass | Warn | Warn |
| noizai-voice-workflow | Warn | Pass | Pass |
| find-scene | Pass | Pass | Fail |
| brainstorm-first | Pass | Pass | Pass |
| symcli-skill | Pass | Warn | Pass |

The sample covers 20 of 20 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,708 combined installs across 20 indexed listings; 69 GitHub stars; Apache-2.0; last pushed 2026-10-01. Counts drift over time.
- Community-shared collection; not the same as seb1n/awesome-ai-agent-skills, which is already catalogued.
- Five indexed listings (ask-questions-if-underspecified, ui-mockup-visualizer, noizai-voice-workflow, find-scene, symcli-skill) have no counterpart in the current skills/ tree; the repository was narrowed in a cleanup of community skills.
- Verdicts show a Snyk Fail on find-scene, Gen Agent Trust Hub Warn on laravel-13-app-guidelines and noizai-voice-workflow, and a Warn on ui-mockup-visualizer across all three scanners.
- plugins/** are generated bundles (Claude Code and Codex); edit skills/<name>/ and run npm run sync rather than editing the plugin bundles directly.

## Related

- [Laravel Agent Skills - Official Laravel Collection](/hermes/skills/catalog/laravel-agent-skills-setup)
- [Docker Agent Skills - Container Workflow Suite](/hermes/skills/catalog/docker-agent-skills-setup)
- [Callicrate Skills - AGENTS.md & Documentation Authoring](/hermes/skills/catalog/callicrate-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Author skills only under skills/<skill-name>/; plugins/** are generated bundles, so edit the canonical folder and run npm run sync.
- project-development-mindset and run-reviewable-subtask-loop run only when invoked by name; do not expect them to fire automatically.
- Install by domain with the plugin bundles: laravel-app-skills, devops-skills, office-web-ui-skills and project-development-skills.
- Run npm run sync then npm run validate before pushing a contribution, and npm run test:agent-context for framework discovery coverage.
- If a marketplace command fails with JSON Parse error: Unexpected EOF, delete ~/.claude/plugins/known_marketplaces.json and retry.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
