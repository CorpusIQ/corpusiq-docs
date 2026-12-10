---
title: "Storybook Skills - Component Docs and UI Review Setup"
description: "storybookjs/skills: 19.8K combined installs across 7 listings; official Storybook skills for component docs, stories, upgrades, and UI review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/storybookjs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "storybook", "component docs", "ui review"]
---

# Storybook Skills - Setup Guide

**Source:** [storybookjs/skills](https://www.skills.sh/storybookjs/skills) via skills.sh - 19.8K combined installs across 7 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [storybookjs/skills](https://github.com/storybookjs/skills), 5 stars, no LICENSE file, branch main, last pushed 2026-12-07, not archived. Six skill directories under skills/<name>/SKILL.md; storybook-init is indexed but has no directory in the current tree.

**Category:** Storybook component development for coding agents: setup, upgrade, stories, docs, UI review, and story tests.

**Quality Tier:** 🟠 Community. 17 Pass, 1 Warn, 3 Fail across 7 sampled skills; Snyk reports Fail on storybook-setup, storybook-init, and test-stories, and no LICENSE file is present.

storybookjs/skills is the official Storybook skill suite for coding agents, mirroring the skills Storybook 11 ships with its CLI. It covers the whole component-development loop: initializing and upgrading Storybook, writing stories, documenting components, reviewing the rendered UI, and running story tests with accessibility checks.

The repo is a standalone mirror so non-Storybook agents can carry the same guidance through skills.sh. Each skill is driven by a `npx storybook skills <name>` command that prints the steps for that task, so the agent follows the CLI's live instructions rather than static prose. The repo is small, with six SKILL.md files, no README, and no LICENSE file; the storybook-init listing is indexed but has no counterpart directory in the current tree.

## Installation

The repository ships no README file (the tree holds only the skills directory), so installation goes through the generic skills.sh installer. The skills.sh listing page carries the command:

```bash
npx skills add storybookjs/skills
```

Install a single skill globally:

```bash
npx skills add storybookjs/skills --skill storybook-setup -g
```

The skills themselves are driven by the Storybook CLI rather than the skills runner: each SKILL.md instructs the agent to run `npx storybook skills <name>` (for example `npx storybook skills setup` and `npx storybook skills write-stories`) from the package where Storybook is installed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| storybook-setup | 3,256 | Set up Storybook in a project that already has it, with a working preview file and stories for its real components. |
| storybook-upgrade | 3,253 | Upgrade an existing Storybook install to 11.0 or later. |
| component-docs | 2,862 | Answer questions about a component's props, API, and usage, or reuse existing components instead of building duplicates. |
| storybook-init | 2,682 | Initialize Storybook in a project that does not have it yet; no counterpart directory in the current tree (referenced by the other skills). |
| write-stories | 2,591 | Rules for writing stories: which states get a story, imports, play functions, and mocks. |
| ui-review | 2,588 | Create a Storybook review page that shows rendered components, stories, and their states. |
| test-stories | 2,586 | Run a project's Storybook story tests with their accessibility checks. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

The suite collapses Storybook work into named skills an agent can route to, so a request to document or review a component lands on the right guidance instead of generic advice. Because every skill is driven by `npx storybook skills <name>`, the instructions stay pinned to the installed Storybook version rather than drifting with model memory. write-stories is explicit about which states get a story, imports, play functions, and mocks, which removes the most common source of flaky or incomplete story sets. ui-review returns a rendered review page, which catches visual regressions a text diff cannot. For a builder, the clean one-SKILL.md-per-topic layout with cross-references between skills is a small pattern worth copying. The main caveat is the missing LICENSE file and the three Snyk Fail verdicts, so audit before adopting in production.

## Usage

| You say | What happens |
|---|---|
| Set up Storybook for this project | storybook-setup runs npx storybook skills setup and follows its steps until the done-when list holds, including passing story tests. |
| Write stories for my Button component | write-stories loads the project's story rules for states, imports, play functions, and mocks. |
| What props does this component take? | component-docs looks up the component's props, API, and usage as Storybook documents them. |
| Review the UI changes I just made | ui-review builds a Storybook review page showing the affected stories rendered. |
| Run the story tests | test-stories runs the story tests with their accessibility checks. |
| Upgrade us to the latest Storybook | storybook-upgrade upgrades the existing install to 11.0 or later. |
| Initialize Storybook in this new repo | storybook-init sets up Storybook in a project that does not have it (no counterpart directory in the current tree). |

## Verification

```bash
ls ~/.claude/skills | grep storybook
curl -sL https://raw.githubusercontent.com/storybookjs/skills/main/skills/storybook-setup/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-10). To confirm the runtime, run `npx storybook skills setup` from the package where Storybook is installed.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| storybook-setup | Pass | Pass | Fail |
| storybook-upgrade | Pass | Pass | Warn |
| component-docs | Pass | Pass | Pass |
| storybook-init | Pass | Pass | Fail |
| write-stories | Pass | Pass | Pass |
| ui-review | Pass | Pass | Pass |
| test-stories | Pass | Pass | Fail |

All 7 sampled listings carry real verdicts (7 of 7 sampled).

## Limitations

- Snapshot data, verified 2026-12-10: 19,818 combined installs across 7 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2026-12-07. Counts drift over time.
- The install index outruns the tree: storybook-init (2,682 installs) has no counterpart directory in the current tree, which holds only six skill directories.
- The repository ships no README and no LICENSE file, so install commands come from the generic skills.sh installer and the license terms are unspecified.
- Snyk reports Fail on storybook-setup, storybook-init, and test-stories, and Warn on storybook-upgrade; review those security pages before production use.
- The skills assume Storybook 11.0 or later, so projects pinned to older majors must upgrade before the guidance applies.

## Related

- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [UX UI Agent Skills - Design Gates for Coding Agents](/hermes/skills/catalog/ux-ui-agent-skills-setup)
- [AI Agent Skills - TypeScript and SEO Workflow Suite](/hermes/skills/catalog/enderpuentes-ai-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with npx skills add storybookjs/skills to get all six skills at once, then invoke each with npx storybook skills <name>.
- Treat storybook-setup as a gate: if Storybook is missing or below 11.0, route to storybook-init or storybook-upgrade first.
- Let write-stories define which states get a story before writing any component, so the story set is consistent.
- Use ui-review for any change that touches components, so you see the rendered result rather than a text list.
- Keep story tests green as the done signal for setup and upgrade work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
