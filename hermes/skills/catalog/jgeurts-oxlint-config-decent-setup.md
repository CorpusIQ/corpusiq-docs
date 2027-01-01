---
title: "oxlint-config-decent - TypeScript Lint Standards Setup"
description: "jgeurts/oxlint-config-decent: 0.2K combined installs across 1 listing; an oxlint TypeScript config plus an agent skill enforcing those standards."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jgeurts-oxlint-config-decent-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "typescript", "oxlint", "linting"]
---

# oxlint-config-decent - Setup Guide

**Source:** [jgeurts/oxlint-config-decent](https://www.skills.sh/jgeurts/oxlint-config-decent) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2027-01-01, skill at `skills/enforcing-typescript-standards/SKILL.md`, 35 files.
**Category:** TypeScript lint configuration (oxlint rules plus an agent skill for AI-assisted development)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

oxlint-config-decent is a decent oxlint configuration for TypeScript projects, the successor to eslint-config-decent, with roughly 95 percent coverage of the original ESLint rule set. It uses native oxlint rules where available, compatibility JS plugins for gap rules, and standalone JS plugins for the rest, and it ships two auto-fixable custom rules for import and directory index extensions.

The repository also bundles one agent skill, enforcing-typescript-standards, that teaches coding assistants the same TypeScript standards the lint rules enforce: explicit typing, import organization, member ordering and code safety. The skill is copied into a project and applied automatically when creating, modifying or reviewing `.ts` and `.tsx` files.

## Installation

Install the package and its peer dependencies with npm (or pnpm 8+):

```bash
npm install -D oxlint-config-decent oxlint oxlint-tsgolint eslint
```

Add the config to `oxlint.config.ts`:

```ts
import { defineConfig } from 'oxlint';
import { oxlintConfig } from 'oxlint-config-decent';

export default defineConfig({
  extends: [oxlintConfig({ enableNextJs: true, nextJsRootDir: '.' })],
});
```

Then install the agent skill:

```bash
npx skills add jgeurts/oxlint-config-decent
```

Or copy it manually into a project:

```bash
mkdir -p .claude/skills
cp -r node_modules/oxlint-config-decent/skills/enforcing-typescript-standards .claude/skills/
```

Requires oxlint 1.53.0 or newer for TypeScript config support.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| enforcing-typescript-standards | 185 | Enforce explicit typing, import organization, member ordering and code safety in TypeScript files. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A lint config and an agent skill that express the same rules means the machine check and the coding assistant agree: what oxlint flags, the agent is told to avoid up front. For a Hermes agent writing TypeScript, the enforcing-typescript-standards skill turns lint rules into instructions it applies while creating and modifying files, and it tells the agent to run the project's lint command before completing work. The config also handles the messy parts of modern TypeScript, including a TypeScript 7 compatibility path and type-aware linting through oxlint-tsgolint, so an agent that installs it does not have to re-derive those choices. Because every scanned verdict is Pass, this is the cleanest-signal skill in the batch.

## Usage

| You say | What happens |
|---|---|
| "Set up oxlint for my TypeScript project" | Installs the config and its peers and wires it into oxlint.config.ts. |
| "Review my TypeScript file" | Loads enforcing-typescript-standards and checks types, imports and member ordering. |
| "Make my imports consistent" | Applies the require-extension and require-index rules. |
| "Disable the React rules" | Toggles enableReact off when React is not in use. |
| "Run the lint check" | Runs the project's lint command and reports failures. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jgeurts/oxlint-config-decent/main/skills/enforcing-typescript-standards/SKILL.md | head -8
```

After installing, confirm the skill folder is present and re-run the install command after upgrading the package, since the copied skill does not update automatically.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| enforcing-typescript-standards | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners. This is the only skill in the batch with a fully clean verdict on all scanners.

## Limitations

- Snapshot data, verified 2027-01-01: 185 combined installs across 1 indexed listing; 1 GitHub star; MIT; last pushed 2027-01-01. Counts drift over time.
- The repository is a single-skill, single-maintainer project with 1 star, so it is early and lightly adopted.
- The agent skill is copied into a project and does not update automatically; re-run the install after upgrading the package.
- The pushed date of 2027-01-01 reflects a UTC timestamp on the snapshot day and should be read as current-day activity.

## Related

- [OXC Project Skills - Linter & Formatter Migration Setup](/hermes/skills/catalog/oxc-project-skills-setup)
- [Biome Skills - Toolchain Contributor Setup](/hermes/skills/catalog/biomejs-biome-setup)
- [testbud Skills - Agent Harness Testing Setup](/hermes/skills/catalog/zernie-testbud-setup)
- [Agent Skills Standard - Coding Standards Suite Setup](/hermes/skills/catalog/hoangnguyen0403-agent-skills-standard-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Disable optional peer-backed features (React, Vitest, Testing Library) when they are not installed to avoid missing-plugin errors.
- Keep eslint as an explicit peer so npm resolves compatible versions for the compat plugins.
- Use the TypeScript 7 side-by-side alias when you need the native compiler alongside typescript-eslint.
- Treat the skill and the config as a pair, since they enforce the same rules from two directions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
