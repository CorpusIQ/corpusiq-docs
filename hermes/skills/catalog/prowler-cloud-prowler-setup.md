---
title: "Prowler AI Skills - Cloud Security Dev Suite Setup"
description: "Setup guide for prowler-cloud/prowler: 6.4K combined installs across 40 indexed listings; AI dev skills for Prowler's cloud security platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/prowler-cloud-prowler-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "cloud security", "prowler", "dev skills"]
---

# Prowler AI Skills - Setup Guide

**Source:** [prowler-cloud/prowler](https://www.skills.sh/prowler-cloud/prowler) via skills.sh - 6.4K combined installs across 40 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 15,442 stars, Apache-2.0 license, `master` branch, last pushed 2026-12-11. Skills live under `skills/<name>/SKILL.md`, with `claude_plugins/prowler/skills/framework-compliance-triage/SKILL.md` as a separate plugin entry; `./skills/setup.sh` wires them into Claude Code, OpenCode, Codex, GitHub Copilot and Gemini CLI.

**Category:** In-repo AI dev skills for a cloud security platform (AWS, Azure, GCP, Kubernetes; Django REST API, Next.js UI, Prowler CLI)

**Quality Tier:** 🟡 Yellow. 20 of 40 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

prowler-cloud/prowler is the world's most widely used open-source cloud security platform, automating security and compliance across any cloud environment. Alongside the CLI, API and dashboard, the repo ships a suite of AI skills that teach coding assistants the exact patterns and conventions the Prowler team expects contributors to follow.

The skills.sh index lists 40 skills from this repo. The top of the list is a set of generic web-dev skills (zod-4, zustand-5, react-19, tailwind-4) that apply to any repo, followed by Prowler-specific skills covering the API (RLS/RBAC), the UI, PR and commit workflows, and CI gates.

## Installation

Clone the repo and run the skills setup script:

```bash
git clone https://github.com/prowler-cloud/prowler
cd prowler
./skills/setup.sh
```

The script configures skills for AI coding assistants following the agentskills.io standard, symlinking into `.claude/skills/` (Claude Code and OpenCode), `.codex/skills/` (Codex), `.github/skills/` (GitHub Copilot) and `.gemini/skills/` (Gemini CLI). Restart your assistant after running setup to load the skills; Gemini CLI additionally needs `experimental.skills` enabled.

The Prowler CLI itself installs separately from PyPI:

```bash
pip install prowler
prowler -v
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| zod-4 | 1,290 | Zod 4 schema validation patterns: forms, request payloads and adapters, including v3 to v4 migration. |
| zustand-5 | 917 | Zustand 5 client-side state: stores, selectors, persist middleware and slices. |
| react-19 | 675 | React 19 components and hooks in .tsx, with React Compiler rules and hook patterns. |
| tailwind-4 | 618 | Tailwind CSS 4 styling: className, variants and cn(), including dynamic styling and CSS variables. |
| django-drf | 487 | Generic Django REST Framework APIs: ViewSets, serializers, routers, permissions and filtersets. |
| typescript | 255 | Strict TypeScript patterns: types, interfaces, generics, const maps, type guards and unknown tightening. |
| jsonapi | 126 | Strict JSON:API v1.1 compliance for API endpoints and responses. |
| playwright | 119 | Playwright E2E testing: Page Object Model, selectors and the MCP exploration workflow. |
| skill-sync | 95 | Sync skill metadata to the AGENTS.md Auto-invoke sections via the sync script. |
| nextjs-15 | 94 | Next.js App Router and Server Actions patterns (README Generic list; the current tree ships nextjs-16). |
| ai-sdk-5 | 87 | Vercel AI SDK chat and streaming patterns (useChat, DefaultChatTransport, UIMessage parts). |
| skill-creator | 84 | Create new AI agent skills following the Agent Skills spec and Prowler house conventions. |

The remaining 28 indexed listings range from 1 to 83 installs.

## Why This Matters for Hermes Agents

Prowler ships these skills inside a real, production cloud security monorepo, so each one encodes the patterns the maintainers actually enforce: tenant isolation (RLS), RBAC, Celery tasks and SSE on the API side, plus conventional-commits, changelog gates and PR templates on the contribution side. A Hermes agent working in this repo, or in any Django DRF or Next.js codebase, can read these SKILL.md files as reference material for how a mature team structures frontend, API and testing work.

The generic web-dev skills are the most broadly reusable: zod-4, zustand-5, react-19, tailwind-4, typescript and playwright are library-specific playbooks that apply to any project, not just Prowler. The Prowler-specific skills add the layer on top: prowler is the entry point for project navigation, prowler-api and prowler-ui hold component conventions, and prowler-pr, prowler-commit, prowler-ci and prowler-compliance-review cover the contribution lifecycle.

## Usage

| You say | What happens |
|---|---|
| "Create a Zod v4 schema for this request payload" | zod-4 guides schema validation and parsing, including v3 to v4 migration. |
| "Add client-side state to this component" | zustand-5 guides stores, selectors, persist middleware and slices. |
| "Write React 19 components for the UI" | react-19 applies React Compiler rules and hook patterns. |
| "Implement a DRF API endpoint" | django-drf guides ViewSets, serializers, routers, permissions and filtersets. |
| "Review this PR's compliance framework changes" | prowler-compliance-review reviews CIS/NIST/PCI-DSS additions and compliance JSON. |
| "Commit my changes" | prowler-commit creates a conventional-commits commit with pre-commit hooks. |
| "Why did this CI check fail?" | prowler-ci investigates GitHub Actions workflow failures and PR gates. |

## Verification

After running setup.sh, confirm the skills are symlinked into the assistant directory, then fetch one SKILL.md from the `master` branch to review before use (returns 200):

```bash
ls -la .claude/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/prowler-cloud/prowler/master/skills/zod-4/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| zod-4 | Pass | Pass | Pass |
| zustand-5 | Pass | Pass | Pass |
| react-19 | Pass | Pass | Pass |
| tailwind-4 | Pass | Pass | Pass |
| django-drf | Pass | Pass | Pass |
| typescript | Pass | Pass | Pass |
| jsonapi | Pass | Pass | Warn |
| playwright | Pass | Pass | Pass |
| skill-sync | Pass | Pass | Pass |
| nextjs-15 | Pass | Pass | Pass |
| ai-sdk-5 | Pass | Pass | Pass |
| skill-creator | Pass | Pass | Pass |
| pytest | Pass | Pass | Pass |
| prowler-ui | Pass | Pass | Pass |
| prowler-api | Pass | Warn | Warn |
| prowler | Pass | Pass | Pass |
| prowler-pr | Pass | Pass | Pass |
| prowler-commit | Pass | Pass | Pass |
| prowler-ci | Pass | Pass | Pass |
| prowler-compliance-review | Pass | Pass | Warn |

The sample covers 20 of the 40 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 6,373 combined installs across 40 indexed listings; 15,442 GitHub stars; Apache-2.0; last pushed 2026-12-11. Counts drift over time.
- The security verdicts cover only 20 of the 40 indexed listings; the other 20 have no published verdicts here.
- The install index outruns the tree in one place: nextjs-15 carries 94 installs but the current tree ships skills/nextjs-16/SKILL.md (the README's Generic list still names nextjs-15).
- The skills are in-repo, not a standalone package: you install them by cloning the Prowler monorepo and running ./skills/setup.sh, not via a marketplace add.
- Most skills assume you are working inside the Prowler codebase; only the generic library skills (zod-4, react-19, tailwind-4, typescript, playwright) transfer cleanly to other repos.

## Related

- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)
- [Build MCP Server - Anthropic Official Setup Guide](/hermes/skills/catalog/build-mcp-server-setup)
- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run ./skills/setup.sh then restart your assistant; the script symlinks the same skills into five different assistants.
- Start with the prowler skill for a project overview and component navigation before diving into component-specific skills.
- Pair django-drf (generic DRF) with prowler-api (RLS, RBAC, provider and Celery specifics) when working in api/.
- Run skill-sync after editing skill metadata to regenerate the AGENTS.md Auto-invoke tables.
- The generic library skills transfer to any repo: react-19, tailwind-4, zod-4, zustand-5, typescript and playwright.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
