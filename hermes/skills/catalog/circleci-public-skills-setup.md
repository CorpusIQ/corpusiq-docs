---
title: "CircleCI Public Skills - CI/CD Plugin Setup"
description: "circleci-public/skills: 1,497 installs across 16 listings; CircleCI-managed plugins for building, debugging, optimizing pipelines and Chunk sidecars."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/circleci-public-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "cicd", "circleci", "pipeline"]
---

# CircleCI Public Skills - Setup Guide

**Source:** [circleci-public/skills](https://www.skills.sh/circleci-public/skills) via skills.sh - 1.5K combined installs across 16 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [CircleCI-Public/skills](https://github.com/CircleCI-Public/skills), 9 stars, no license declared, branch main, last pushed 2026-12-02, not archived. Two plugins live under plugins/: circleci (skills in plugins/circleci/skills/) and chunk (plugins/chunk/skills/), with eval scripts under evals/circleci/.

**Category:** CI/CD and Pipeline Skills - building, debugging and optimizing CircleCI pipelines plus Chunk sidecars and Smarter Testing.

**Quality Tier:** 🟠 Orange - Snyk flags circleci-cli with a Fail cell and the Gen Agent Trust Hub flags chunk-review with a Fail cell; every other sampled skill carries only Pass and Warn cells.

circleci-public/skills ships two CircleCI-managed plugins for AI agents. The circleci plugin covers the full pipeline lifecycle: the day-to-day CLI loop, config authoring, build diagnosis, onboarding, deploy setup and Smarter Testing. The chunk plugin covers CircleCI Chunk: driving the chunk CLI, standing up and operating a sidecar, reviewing diffs and finding test coverage gaps. The circleci plugin also runs the CircleCI YAML language server, so an agent sees config errors after each edit and can look up jobs, commands and orbs by name. The skills are plain markdown under plugins/<plugin>/skills/<skill>/SKILL.md with no plugin runtime required, so any agent that reads SKILL.md can use them. Nine GitHub stars and a 2026-12-02 push mark a small but actively maintained publisher.

## Installation

```bash
# Claude Code: register the marketplace, then install each plugin (two separate steps)
/plugin marketplace add CircleCI-Public/skills
/plugin install circleci@circleci-public-skills
/plugin install chunk@circleci-public-skills

# Codex
codex plugin marketplace add CircleCI-Public/skills
codex plugin add circleci@circleci-skills

# npx skills (Node 22.20+); --skill names one or more skills, -g installs user-wide
npx skills add CircleCI-Public/skills -a cursor --skill circleci-cli
npx skills add CircleCI-Public/skills -a cursor
```

Most of these skills drive the circleci CLI, so install it too and run `circleci auth login` once. `circleci help agents` prints these install steps from the CLI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| circleci-cli | 198 | The day-to-day loop: validate, push, run watch, read failing logs and tests, rerun. |
| circleci-config | 163 | Writing and optimizing .circleci/config.yml for speed, cost and reliability. |
| circleci-builds | 135 | Diagnosing failing builds and flaky pipelines down to a root cause. |
| onboarding | 97 | Connecting a new repo end to end, including org and pipeline types. |
| debug-ci-failures | 97 | Working through a red pipeline, test results and flaky tests. |
| chunk | 92 | Installing and driving the chunk CLI, including cloud mode. |
| circleci-deploy-setup | 91 | Deploy markers, deploy and rollback pipelines, release validation, monitoring webhooks. |
| chunk-testing-gaps | 85 | Mutation testing to find the gaps in a project's test coverage. |

The remaining 8 indexed listings range from 19 to 83 installs: chunk-review (83), chunk-sidecar and chunk-sidecar-setup (81 each), circleci-smarter-testing-onboarding (80), circleci-smarter-testing-debugging (75), circleci-smarter-testing-run (72), circleci-smarter-testing (48), and circleci-testsuite (19).

## Why This Matters for Hermes Agents

CircleCI is a common default for CI, and this suite covers the whole pipeline lifecycle. The circleci plugin gives an agent a language server for config edits, so mistakes surface immediately instead of after a push. The debug skills turn "why is the build red" into a structured diagnosis down to a root cause or a flaky test. The chunk plugin adds a testing workflow that is stronger than a green pipeline: sidecars to validate changes remotely and mutation testing to find coverage gaps. The Smarter Testing skills cover onboarding, running tests locally and explaining test selection and results. The tradeoff is adoption: these skills assume the circleci CLI and, for the chunk plugin, the chunk CLI.

## Usage

| You say | What happens |
|---|---|
| "Why is CI failing?" | debug-ci-failures works through the red pipeline, test results and flaky tests. |
| "Optimize our config" | circleci-config rewrites .circleci/config.yml for speed, cost and reliability. |
| "Validate and push this change" | circleci-cli runs validate, push and the run watch loop. |
| "Onboard this repo to CircleCI" | onboarding connects the repo end to end, including org and pipeline types. |
| "Find testing gaps" | chunk-testing-gaps runs the mutation testing discovery and validation stages. |
| "Review my diff" | chunk-review applies the team review prompt to a GitHub PR or local diff. |

## Verification

```bash
# Confirm the skills are present in the agent skills directory
ls ~/.claude/skills/ | grep -E 'circleci-cli|circleci-config'
# Read the circleci-cli skill contract before installing
curl -s https://raw.githubusercontent.com/CircleCI-Public/skills/main/plugins/circleci/skills/cli/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-06) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| circleci-cli | Pass | Pass | Fail |
| circleci-config | Pass | Pass | Warn |
| circleci-builds | Pass | Pass | Warn |
| onboarding | Pass | Pass | Warn |
| debug-ci-failures | Pass | Pass | Warn |
| chunk | Pass | Pass | Warn |
| circleci-deploy-setup | Pass | Pass | Pass |
| chunk-testing-gaps | Pass | Pass | Pass |
| chunk-review | Fail | Pass | Warn |
| chunk-sidecar | Pass | Pass | Pass |
| chunk-sidecar-setup | Pass | Pass | Warn |
| circleci-smarter-testing-onboarding | Pass | Pass | Pass |
| circleci-smarter-testing-debugging | Pass | Pass | Pass |
| circleci-smarter-testing-run | Pass | Pass | Pass |
| circleci-smarter-testing | Pass | Pass | Pass |
| circleci-testsuite | Pass | Pass | Pass |

Of the 48 sampled cells, 39 are Pass, 7 are Warn, and 2 are Fail (circleci-cli on Snyk, chunk-review on the Gen Agent Trust Hub).

## Limitations

- Snapshot data, verified 2026-12-06: 1,497 combined installs across 16 indexed listings; 9 GitHub stars; no license declared; last pushed 2026-12-02. Counts drift over time.
- No license is declared in the repository metadata, so confirm the actual redistribution terms in the repository before commercial deployment.
- Indexed names differ from directory names: the circleci-cli listing lives at plugins/circleci/skills/cli/SKILL.md and onboarding at plugins/circleci/skills/onboard/SKILL.md; the SKILL.md name field is what installs and resolves.
- Most skills drive the circleci CLI, so they assume the CLI is installed and authenticated (circleci auth login).
- The chunk plugin and Smarter Testing skills assume the chunk CLI and a CircleCI Smarter Testing setup respectively.

## Related

- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)
- [Code Review Graph - Local Code Intelligence Setup](/hermes/skills/catalog/code-review-graph-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the CLI first and run `circleci auth login` once; most skills call the CLI and fail without it.
- Register the marketplace and install the plugin as separate steps; skipping the install is why /reload-plugins reports no skills.
- Let the YAML language server catch config errors as you edit; it also looks up jobs, commands and orbs by name.
- Pin CIRCLECI_YAML_LSP_VERSION to keep the language server version stable across agents.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
