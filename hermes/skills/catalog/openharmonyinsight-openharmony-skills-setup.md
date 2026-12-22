---
title: "OpenHarmony Skills - C++ Dev and Build Workflow Setup"
description: "openharmonyinsight/openharmony-skills: 7.0K combined installs across 96 listings; C++/ArkTS dev, build, review and PR workflow skills for OpenHarmony."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openharmonyinsight-openharmony-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "openharmony", "harmonyos", "cpp", "arkts"]
---

# OpenHarmony Skills - Setup Guide

**Source:** [openharmonyinsight/openharmony-skills](https://www.skills.sh/openharmonyinsight/openharmony-skills) via skills.sh - 7.0K combined installs across 96 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 36 stars, no LICENSE file, `main` branch, last pushed 2026-12-08, flat `skills/<skill-name>/SKILL.md` layout with 1419 files.
**Category:** OpenHarmony / HarmonyOS C++ and ArkTS development
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 50 Pass, 8 Warn, 2 Fail.

OpenHarmony Skills is a centralized collection of reusable skills for OpenHarmony and HarmonyOS development, review, build, testing, issue analysis and PR workflows, published by OpenHarmonyInsight. The repo keeps a flat `skills/<skill-name>/` layout on `main`, where each skill carries a `SKILL.md` plus optional references, examples and evals. New skills must follow the `ohos-<stage>-<domain>-<capability>` naming convention inherited from the `release` branch.

Coverage spans C++ and ArkTS/ArkUI coding and review, security review of system services, unit and fuzz test generation, build and CI diagnosis, API design and documentation, PRD analysis, code scaffolding and the GitCode PR loop. The top listings are the OpenHarmony C++ coding guide (162 installs), the system-service security review skill (157) and the build skill (139), with a long tail of stage-specific helpers below them.

## Installation

Install the whole repository:

```bash
npx skills add openharmonyinsight/openharmony-skills
```

Or install a single skill, replacing `<skill_name>` with a directory under `skills/`:

```bash
npx skills add openharmonyinsight/openharmony-skills --skill <skill_name>
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openharmony-cpp | 162 | Expert C++ coding guide for OpenHarmony, enforcing naming, formatting, headers and memory-safety requirements. |
| openharmony-security-review | 157 | Review OpenHarmony C++ system service code for security vulnerabilities, especially IPC handlers and multithreaded components. |
| openharmony-build | 139 | OpenHarmony build execution and diagnosis, including full product builds, component and test builds, and build.log failure analysis. |
| cpp-core-guidelines-review | 137 | Parallel C++ Core Guidelines review using multiple sub-agents, with findings written to a review/ directory and a consolidated summary. |
| oh-ut-generator | 136 | Generate OpenHarmony C++ unit tests following HWTEST_F conventions, with Mock strategies and 75%+ coverage targets. |
| android-to-harmonyos-migration-workflow | 135 | Multi-agent Android to HarmonyOS migration: analyze, plan, translate, validate with build and device check, test, and compare. |
| arkui-api-design | 123 | Design and review ArkUI component APIs following OpenHarmony API design guidelines, including deprecation and JSDoc. |
| ai-generated-business-code-review | 118 | Score and review AI-generated business and application code quality with a risk level and a must-fix checklist. |
| openharmony-download | 116 | Interactive OpenHarmony source download with mirror selection (GitCode, Gitee, GitHub), branch choice and progress display. |
| openharmony-ut | 114 | Automate OpenHarmony unit and fuzz test workflows: generation, compilation, device deployment and execution. |
| code-checker | 113 | Scan C/C++ codebases for quality issues such as oversized files and functions and circular dependencies. |
| ohos-app-build-debug | 112 | Build, install, launch and debug HarmonyOS and OpenHarmony apps through the DevEco Studio toolchain. |
| compile-analysis | 112 | Analyze compilation efficiency and header dependencies, and save reusable per-file compile commands. |
| ai-generated-ut-code-review | 112 | Score and review AI-generated unit tests for coverage and assertion effectiveness with a risk level. |
| oh-pdd-code-generator | 108 | Generate HarmonyOS code scaffolds from design docs: IDL interfaces, headers, BUILD.gn and directory structure. |
| oh-pdd-prd-analysis | 107 | Analyze HM Desktop PRD documents, extract requirements and KEPs, and check chapter order and completeness. |
| gitcode-pr | 107 | Run the GitCode PR workflow for OpenHarmony: commit, push to fork, create an issue and open the PR. |
| cpp-include-sorter | 107 | Sort C/C++ include statements with full support for conditional compilation blocks. |
| arkts-sta-playground | 107 | Run ArkTS-Sta code snippets and files through the Playground HTTP API to test syntax and verify logic. |

The remaining 77 indexed listings range from 1 to 106 installs.

## Why This Matters for Hermes Agents

OpenHarmony is a large, stage-gated codebase where a single change touches C++ services, ArkTS UI, BUILD.gn config and a GitCode PR. These skills encode exactly that loop as reusable instructions, so an agent working on the platform does not relearn naming rules, build commands or review checklists from scratch.

The collection is organized by stage rather than by tool, which maps cleanly onto how an agent actually works: analyze requirements, design the API, write the code, generate tests, build, diagnose failures and open the PR. A Hermes agent can load only the skills a given task needs, because every skill is a standalone directory.

The security and review skills matter most. The C++ guide enforces input validation and memory-safety rules, and the security-review skill targets IPC handlers and multithreaded service code, the highest-risk surface in this codebase.

## Usage

| You say | What happens |
|---|---|
| "Review this OpenHarmony C++ service for security issues" | Loads the C++ and security-review skills and reports vulnerabilities in IPC handlers and sensitive-data paths. |
| "Migrate this Android app to HarmonyOS" | Runs the multi-agent migration workflow from analysis and planning through translation and build validation. |
| "Generate unit tests for this C++ file" | Uses the UT generator to emit HWTEST_F cases with BUILD.gn wiring and a coverage target. |
| "Why did my build fail?" | Reads last_error.log from the out/ directory and maps the failure to fix recommendations. |
| "Sort the includes in this file" | Rewrites the include block alphabetically while preserving conditional compilation blocks. |
| "Open a PR for my change" | Commits, pushes to the fork and creates the GitCode PR using the repo template. |
| "Download the OpenHarmony source" | Walks mirror, branch and environment checks, then clones with repo init. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/openharmonyinsight/openharmony-skills/main/skills/openharmony-cpp/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/openharmonyinsight/openharmony-skills/main/skills/openharmony-security-review/SKILL.md | head -12
```

After installing, check that the chosen skill directory exists under `skills/`, then read its `SKILL.md` frontmatter to confirm the `description` states its trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openharmony-cpp | Pass | Pass | Pass |
| openharmony-security-review | Pass | Pass | Pass |
| openharmony-build | Pass | Pass | Pass |
| cpp-core-guidelines-review | Pass | Pass | Pass |
| oh-ut-generator | Pass | Pass | Pass |
| android-to-harmonyos-migration-workflow | Pass | Warn | Pass |
| arkui-api-design | Pass | Pass | Pass |
| ai-generated-business-code-review | Pass | Pass | Pass |
| openharmony-download | Fail | Warn | Pass |
| openharmony-ut | Pass | Pass | Pass |
| code-checker | Pass | Pass | Pass |
| ohos-app-build-debug | Fail | Warn | Pass |
| compile-analysis | Warn | Warn | Pass |
| ai-generated-ut-code-review | Pass | Pass | Pass |
| oh-pdd-code-generator | Pass | Pass | Pass |
| oh-pdd-prd-analysis | Pass | Pass | Pass |
| gitcode-pr | Warn | Pass | Pass |
| cpp-include-sorter | Pass | Pass | Pass |
| arkts-sta-playground | Pass | Warn | Warn |
| build-error-analyzer | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. Two listings carry a Gen Agent Trust Hub Fail (openharmony-download and ohos-app-build-debug), and eight Warn verdicts sit on Socket or Snyk across six listings; everything else passes. The build, download and debug skills run build toolchains and device commands, so review those before giving them write access.

## Limitations

- Snapshot data, verified 2026-12-22: 6,988 combined installs across 96 indexed listings; 36 GitHub stars; no LICENSE file; last pushed 2026-12-08. Counts drift over time.
- The README is written in Chinese and references a LICENSE file, but the current `main` tree carries no LICENSE file and GitHub reports no license.
- The index-vs-tree shape is uneven: 96 listings are indexed, while the repo README lists its own roster and several listings sit at a single install, suggesting the catalog is broader than the actively maintained set.
- Several skills describe Claude Code conventions (sub-agents, tool calling); a Hermes agent can read the SKILL.md layer but should treat those as guidance, not as hard integration hooks.
- Two of the 20 sampled skills carry a Gen Agent Trust Hub Fail; read the security pages and the build scripts before production use.

## Related

- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Agentic QE Skills - Test Automation and Quality Engineering](/hermes/skills/catalog/agentic-qe-skills-setup)
- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills your current stage needs with `--skill <name>`; the full set spans 96 listings and most are stage-specific.
- Read the `SKILL.md` frontmatter `description` before relying on a skill, since the repo requires it to state the trigger scenario.
- For a PR, let `gitcode-pr` own the whole loop instead of hand-running git commands against the fork.
- For build failures, point the analyzer at `last_error.log` rather than pasting raw logs into the prompt.
- Keep generated tests in the repo's HWTEST_F style; the UT generator enforces naming and BUILD.gn conventions automatically.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
