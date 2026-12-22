---
title: "MegaLinter Skills - Code Quality Agent Skills Setup"
description: "oxsecurity/megalinter: 0.5K combined installs across 21 listings; MegaLinter skills to lint, fix and set up code quality across 66 languages."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/oxsecurity-megalinter-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "linting", "code quality", "ci", "security"]
---

# MegaLinter Skills - Setup Guide

**Source:** [oxsecurity/megalinter](https://www.skills.sh/oxsecurity/megalinter) via skills.sh - 0.5K combined installs across 21 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 2,681 stars, AGPL-3.0 license, `main` branch, last pushed 2026-12-22, four user-facing skills under `skills/<name>/SKILL.md` plus contributor workflow skills under `.claude/skills/<name>/SKILL.md` (3,217 files).
**Category:** Code quality / linting and CI
**Quality Tier:** 🟠 Orange. 20 of 21 sampled skills, 3 scanners each: 51 Pass, 6 Warn, 3 Fail.

MegaLinter Skills is the agent layer for MegaLinter, the open-source CI/CD linter that analyzes 66 languages, 22 formats and 20 tooling formats. Four user-facing skills orchestrate the core loop: megalinter-setup installs and upgrades it, megalinter-check collects lint errors, megalinter-fix applies fixes, and megalinter is the entry point that runs the loop until the repository is clean.

The remaining listings are the project's own contributor workflow: analyze, design, implement and test as a staged contribution pipeline, plus issue fixing, release prep, Renovate rebasing and PR watching. These encode how the MegaLinter team itself ships the tool.

## Installation

The README's coding-agent path uses the Claude plugin marketplace:

```bash
claude plugin marketplace add oxsecurity/megalinter
claude plugin install megalinter@megalinter
```

Then ask the agent to "setup megalinter". The `npx skills add oxsecurity/megalinter` line is the skills.sh listing command; the README carries none. For CI rather than an agent, use `npx mega-linter-runner --install` (Docker) or `npx mega-linter-runner@beta --native-setup` (native mode).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| megalinter-fix | 126 | Fix the errors reported by MegaLinter with auto-fix and guided manual fixes. |
| megalinter-setup | 125 | Install or upgrade MegaLinter on a repo, in CI, natively or both. |
| megalinter | 124 | Entry point that orchestrates setup, check and fix in a loop until the repo is clean. |
| megalinter-check | 121 | Collect lint errors: watch a CI job or run MegaLinter locally. |
| fix-issue | 4 | End-to-end workflow to fix a GitHub issue, from context to PR to pr-watch-fix. |
| analyze | 4 | Gather requirements for a change by asking clarifying questions (contribution step one). |
| test | 3 | Build the Docker image and run targeted linter tests (contribution step four). |
| review-descriptor | 3 | Audit a linter descriptor YAML against the full schema. |
| renovate-rebase | 3 | Tick the Renovate Dashboard checkboxes to force rate-limited PRs and rebase. |
| prepare-release | 3 | Prepare a release: CHANGELOG, build, commit, tag and GitHub release. |
| pr-watch-fix | 3 | Watch CI on the current branch and autonomously fix failing jobs. |
| pr-watch-fix-renovate | 3 | Run the pr-watch-fix loop across every open Renovate PR in parallel. |
| implement | 3 | Implement a feature, bug fix or code change. |
| fix-security-issue | 3 | Handle CVE reports: upgrade first, ignore only when safe and justified. |
| fix-linter-test | 3 | Debug and fix a failing MegaLinter linter test. |
| diagnose-config | 3 | Diagnose .mega-linter.yml configuration issues. |
| design | 3 | Design a solution and write a technical spec (contribution step two). |
| add-reporter | 3 | Add a new output reporter for a CI system or format. |
| add-linter | 3 | Add a new linter through the guided workflow. |
| add-flavor | 3 | Add a new MegaLinter flavor (language-specific Docker image). |

The remaining 1 indexed listing is sync-dashboards (1 install), which keeps the MegaLinter observability dashboards in sync with the ApiReporter v2 payload and metrics contract.

## Why This Matters for Hermes Agents

MegaLinter is one of the most widely deployed linters, and its agent skills turn the setup and fix loop into something an agent can drive end to end. The megalinter entry skill detects repository state and runs setup, check and fix in a loop until the code is clean, or green with accepted debt when you ask for it.

The four user-facing skills are well-scoped: setup never fixes, check never mutates, fix applies the narrowest exception, and the entry skill coordinates. That separation is exactly how a linting agent should be built, and it is a pattern worth copying for any code-quality tooling.

For a Hermes agent, the native mode matters: mega-linter-runner can lint in seconds without Docker, so a local agent can run the check-and-fix loop cheaply before CI.

## Usage

| You say | What happens |
|---|---|
| "Set up linting for this repository" | megalinter-setup runs mega-linter-runner install and refines .mega-linter.yml. |
| "Run MegaLinter and fix what it finds" | The megalinter entry skill loops setup, check and fix until the repo is clean. |
| "Why is the MegaLinter CI job failing?" | megalinter-check watches the job and parses its logs, or runs locally. |
| "Exclude this folder from linting" | megalinter-setup updates the exclude rules in .mega-linter.yml. |
| "Handle this CVE from trivy" | fix-security-issue tries an upgrade first and disables only when a fix does not exist. |
| "Fix this GitHub issue and open a PR" | fix-issue collects context, implements on a branch and hands off to pr-watch-fix. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/oxsecurity/megalinter/main/skills/megalinter/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/oxsecurity/megalinter/main/.claude/skills/sync-dashboards/SKILL.md | head -12
```

The user-facing skills live under `skills/` and the contributor workflow skills under `.claude/skills/`; confirm the layout before relying on either path.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| megalinter-fix | Pass | Pass | Fail |
| megalinter-setup | Pass | Pass | Fail |
| megalinter | Pass | Pass | Warn |
| megalinter-check | Pass | Pass | Fail |
| fix-issue | Pass | Pass | Warn |
| analyze | Pass | Pass | Pass |
| test | Pass | Pass | Pass |
| review-descriptor | Pass | Pass | Pass |
| renovate-rebase | Pass | Pass | Pass |
| prepare-release | Pass | Pass | Pass |
| pr-watch-fix | Pass | Pass | Warn |
| pr-watch-fix-renovate | Pass | Pass | Warn |
| implement | Pass | Pass | Pass |
| fix-security-issue | Pass | Pass | Warn |
| fix-linter-test | Pass | Pass | Pass |
| diagnose-config | Pass | Pass | Pass |
| design | Pass | Pass | Pass |
| add-reporter | Pass | Pass | Pass |
| add-linter | Pass | Pass | Warn |
| add-flavor | Pass | Pass | Pass |

The sample covers 20 of 21 indexed listings. All 20 pass the Gen Agent Trust Hub and Socket; Snyk is the outlier with 3 Fail (megalinter-fix, megalinter-setup, megalinter-check) and 6 Warn. The flagged skills are the ones that edit repository files and run linters, so review the Snyk pages before letting an agent run them unattended.

## Limitations

- Snapshot data, verified 2026-12-21: 547 combined installs across 21 indexed listings; 2,681 GitHub stars; AGPL-3.0 license; last pushed 2026-12-22. Counts drift over time.
- The pushed date reads one day ahead of the sweep date, a timezone artifact of the 2026-12-22 UTC timestamp; the snapshot was taken 2026-12-21.
- The AGPL-3.0 license applies to the tool and its skills; review it before redistributing or running a modified fork in a hosted product.
- The contributor-workflow skills assume the MegaLinter repo's own layout and PR conventions; they are not general-purpose.
- The three Snyk Fails land on the core lint-and-fix skills, which is the highest-impact surface in the suite.

## Related

- [GPT-Image-2 Style Library - Prompt and Style Templates](/hermes/skills/catalog/gpt-image-2-style-library-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [Open UX Tools - SAP Fiori Agent Skills Setup](/hermes/skills/catalog/sap-open-ux-tools-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the megalinter entry skill rather than driving setup, check and fix by hand; it coordinates the loop.
- Prefer native mode (`npx mega-linter-runner@beta --native`) for local agents so the check-and-fix loop runs in seconds.
- Never disable a security linter to get a pass; fix-security-issue only disables with confirmation when no fix exists.
- Keep the contributor skills on the MegaLinter repo itself; they encode that project's conventions.
- Review the Snyk pages for the three Fail-flagged skills before letting an agent fix code unattended.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
