---
title: "Agent Skills Standard - Coding Standards Suite Setup"
description: "hoangnguyen0403/agent-skills-standard: 1.2K combined installs across 96 listings; coding standards for NestJS, Flutter, TypeScript and Android."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hoangnguyen0403-agent-skills-standard-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "coding standards", "nestjs", "flutter", "typescript"]
---

# Agent Skills Standard - Setup Guide

**Source:** [hoangnguyen0403/agent-skills-standard](https://www.skills.sh/hoangnguyen0403/agent-skills-standard) via skills.sh - 1.2K combined installs across 96 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 604 stars, MIT license, `develop` branch, last pushed 2026-12-29, skills under `skills/<category>/<name>/SKILL.md` (android, flutter, nestjs, nextjs, typescript, common) with mirrored copies under `.agents/`, `.claude/`, `.codex/` and `.github/`, 11,711 files.
**Category:** Coding standards and SDLC workflows for NestJS, Flutter, TypeScript, Next.js, Android and other languages and frameworks
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 53 Pass, 2 Warn, 2 Fail.

agent-skills-standard is a portable coding-standards and workflow layer for AI coding agents, distributed through an `ags` CLI and an optional MCP server. It compiles native configurations for Cursor, Claude Code, GitHub Copilot, Gemini CLI, OpenAI Codex, Windsurf, Trae, Kiro, Roo Code, OpenCode, Antigravity and OMP. Skills load hierarchically: an AGENTS.md router table, per-category _INDEX.md trigger tables, and focused SKILL.md files designed to stay under 100 lines.

The repository is far larger than the sampled set: skills.sh indexes 96 listings while the tree holds many more skill directories plus benchmark and eval data. The GitHub README positions it as a replacement for monolithic system prompts and static .cursorrules files, loading only the rules that match the files and tasks at hand.

## Installation

The GitHub README distributes skills through the `ags` CLI rather than the skills CLI:

```bash
npm install -g agent-skills-standard@latest
ags init
ags sync
```

`npx skills add hoangnguyen0403/agent-skills-standard` is the skills.sh listing command; the GitHub README carries none. Alternatively run via npx without a global install (`npx agent-skills-standard@latest init` then `npx agent-skills-standard@latest sync`). The `.skillsrc` manifest controls which agents and categories sync.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| Skill Creator | 193 | Standardizing the writing and auditing of high-density agent skills (SKILL.md) for activation and implementation quality. |
| nestjs-security | 33 | JWT auth, RBAC guards, Helmet hardening and Argon2 hashing in NestJS. |
| flutter-getx-state-management | 21 | Reactive state with GetX controllers, bindings and observables in Flutter. |
| flutter-design-system | 20 | Enforcing a design language system: tokens, with no hardcoded colors or spacing. |
| nestjs-architecture | 19 | Module boundaries and provider ownership in NestJS. |
| common-mobile-animation | 19 | Motion design for mobile apps: timing curves, transitions and gesture-driven interactions. |
| android-xml-views | 17 | ViewBinding, RecyclerView and XML layouts on Android. |
| flutter-performance | 15 | Rebuild, memory and scrolling performance in Flutter. |
| flutter-bloc-state-management | 15 | BLoC and Cubit state, events, transitions and async concurrency in Flutter. |
| typescript-language | 14 | Modern TypeScript standards for type safety and maintainability. |
| nestjs-testing | 14 | Jest unit and E2E tests with mocking and database isolation in NestJS. |
| flutter-feature-based-clean-architecture | 14 | Modular feature-based clean architecture in Flutter. |
| nestjs-real-time | 13 | WebSocket gateways with Socket.io and Server-Sent Events in NestJS. |
| flutter-testing | 13 | Unit, widget and integration tests with robot patterns and Patrol in Flutter. |
| flutter-cicd | 13 | CI/CD pipelines for Flutter with GitHub Actions or Fastlane. |
| android-performance | 13 | Startup, rendering and frame-stability optimization on Android. |

The remaining 80 indexed listings range from 7 to 12 installs.

## Why This Matters for Hermes Agents

A Hermes agent working across many languages gets one consistent ruleset instead of per-tool drift. The suite loads standards on demand through a router table and category indexes, so only the rules that match the active files and task reach the context window, keeping prompts small while keeping conventions enforced.

The catalog is deep on mobile and backend stacks: Flutter (state management, testing, CI/CD, performance), NestJS (security, architecture, testing, real-time), Android and TypeScript all have dedicated skill directories. For a builder, the value is that every agent in a team pulls the same architectural boundaries and security checks from one manifest rather than re-deriving them.

The optional MCP server adds runtime delivery with consultation receipts, and the CLI verifies git blob SHAs on sync, so the supply chain is auditable rather than a blind copy.

## Usage

| You say | What happens |
|---|---|
| "Sync my coding standards" | Runs ags sync and loads the configured standards into the active agent. |
| "Add JWT auth to my NestJS API" | Loads nestjs-security for auth strategies, RBAC guards and Argon2 hashing. |
| "Fix jank in my Flutter app" | Loads flutter-performance to diagnose rebuilds and scrolling. |
| "Write unit tests for this NestJS service" | Loads nestjs-testing for Jest, mocking and database isolation. |
| "Set up CI for my Flutter project" | Loads flutter-cicd with GitHub Actions or Fastlane. |
| "Structure my Flutter features" | Loads flutter-feature-based-clean-architecture. |
| "Audit this skill file" | Loads Skill Creator and checks activation and implementation quality. |

## Verification

Confirm skill files exist on the `develop` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hoangnguyen0403/agent-skills-standard/develop/skills/nestjs/nestjs-security/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/hoangnguyen0403/agent-skills-standard/develop/skills/typescript/typescript-language/SKILL.md | head -8
```

Note the branch is `develop`, not `main`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| Skill Creator | not parsed | not parsed | not parsed |
| nestjs-security | Pass | Pass | Pass |
| flutter-getx-state-management | Pass | Pass | Pass |
| flutter-design-system | Pass | Pass | Pass |
| nestjs-architecture | Pass | Pass | Pass |
| common-mobile-animation | Pass | Pass | Pass |
| android-xml-views | Pass | Pass | Pass |
| flutter-performance | Pass | Pass | Pass |
| flutter-bloc-state-management | Pass | Pass | Pass |
| typescript-language | Pass | Pass | Pass |
| nestjs-testing | Pass | Pass | Warn |
| flutter-feature-based-clean-architecture | Pass | Pass | Pass |
| nestjs-real-time | Pass | Pass | Pass |
| flutter-testing | Pass | Pass | Fail |
| flutter-cicd | Pass | Pass | Warn |
| android-performance | Pass | Pass | Pass |
| nextjs-security | Pass | Pass | Pass |
| nestjs-database | Pass | Pass | Pass |
| flutter-widgets | Pass | Pass | Pass |
| flutter-security | Pass | Pass | Fail |

The 20-listing sample returns 53 Pass, 2 Warn and 2 Fail across the three scanners. Both Fail cells are Snyk findings on flutter-testing and flutter-security; the two Warn cells are Snyk on nestjs-testing and flutter-cicd. The Skill Creator row came back not parsed for all three scanners, so treat that one as unreviewed here. The other 76 indexed listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-29: 1,151 combined installs across 96 indexed listings; 604 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The repository uses the `develop` branch as its default; keep `develop` in any raw or install path.
- The Skill Creator listing name has a space and maps to the common-skill-creator directory in the tree.
- The tree holds 11,711 files, far more than the 96 indexed listings, including benchmark, eval and mirrored agent directories.
- Installation is CLI-first via ags and npm; the skills CLI listing command is not documented in the GitHub README.

## Related

- [NestJS Agent Skills - Nest Framework Agent Setup](/hermes/skills/catalog/nestjs-agent-skills-setup)
- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)
- [Flutter Agent Skills - CTS Flutter Development Setup](/hermes/skills/catalog/chunkytofustudios-flutter-skills-setup)
- [Flutter Skills - Complete Flutter and Dart Delivery Setup](/hermes/skills/catalog/thienqo-flutter-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `ags init` and `ags sync`, then add categories through `.skillsrc` rather than syncing everything.
- Keep the C# / .NET category opt-in; pin a reviewed commit SHA until a published tag exists.
- Run `ags verify` after sync to check blob SHAs against tampering.
- Use the MCP server (agent-skills-standard-mcp) to serve matched skills at runtime with consultation receipts.
- Remember the `develop` branch is the default; do not rewrite raw paths to `main`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
