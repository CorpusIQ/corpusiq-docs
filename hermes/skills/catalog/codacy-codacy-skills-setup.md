---
title: "Codacy Skills - Code Quality and Coverage Setup"
description: "codacy/codacy-skills: 0.7K combined installs across 6 listings; teach agents the Codacy CLIs for code quality, security and coverage."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/codacy-codacy-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "code quality", "static analysis", "coverage"]
---

# Codacy Skills - Setup Guide

**Source:** [codacy/codacy-skills](https://www.skills.sh/codacy/codacy-skills) via skills.sh - 0.7K combined installs across 6 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 17 stars, MIT license, `master` branch, last pushed 2026-12-15, six skills under `skills/<name>/SKILL.md` with 30 files.
**Category:** Code quality, static analysis and coverage
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 13 Pass, 2 Warn, 3 Fail.

Codacy Skills teaches an AI coding assistant to drive the Codacy CLIs for code quality workflows. Six skills cover querying Codacy Cloud, running local static analysis, enriching pull request reviews with Codacy data, tuning configuration (locally or on the cloud), and setting up test coverage reporting.

The repo follows the Agent Skills standard and is compatible with Claude Code, OpenAI Codex, GitHub Copilot, Gemini CLI and any agent that supports it. The `.agents/skills/` directory symlinks each skill for Codex discovery, so a git clone is enough for that client.

## Installation

The repo README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add codacy/codacy-skills
```

The README's recommended install is the Claude Code plugin:

```bash
claude plugin marketplace add codacy/codacy-skills
claude plugin install codacy-skills@codacy
```

For Codex, clone and symlink the skills directory; for Copilot, fetch the AGENTS.md file; for Gemini CLI, run `gemini extensions install https://github.com/codacy/codacy-skills.git --consent`. The skills also need the CLIs installed (`npm install -g @codacy/codacy-cloud-cli` and `npm install -g @codacy/analysis-cli`) plus a `CODACY_API_TOKEN` or an interactive `codacy login`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| codacy-cloud-cli | 128 | Query Codacy Cloud for repositories, issues, findings, pull requests, tools and patterns. |
| configure-codacy | 124 | Tailor Codacy configuration to a project, reduce noise and fix false positives. |
| codacy-code-review | 123 | Enrich pull request reviews with Codacy issues, coverage, security and duplication data. |
| codacy-analysis-cli | 123 | Run local static analysis with the Codacy Analysis CLI, including ESLint, Ruff and Semgrep. |
| configure-codacy-cloud | 119 | Tune Codacy Cloud configuration directly on the cloud for a repo already analyzed there. |
| setup-coverage | 118 | Set up test coverage reporting and configure upload to Codacy from CI. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Static analysis is one of the highest-leverage tools an agent can run on its own output, but the CLIs have enough surface area that an agent needs a map to use them correctly. These skills supply that map: which command queries issues, which one runs analysis locally, and how to read the results without pushing to Codacy.

The coverage skill closes a common gap, since coverage reports are where agent-written code is most often untested. Having the agent configure upload and then verify the data landed turns coverage from a box-ticking step into a real signal.

The configuration skills encode a noise-reduction loop that is easy to skip but hard to do well: enable the right tools, tune thresholds, exclude irrelevant files, and re-analyze until the signal is clean.

## Usage

| You say | What happens |
|---|---|
| "Analyze this repo locally for bugs and security issues" | Uses codacy-analysis-cli to run supported tools and return JSON output. |
| "What issues does this repo have on Codacy?" | Uses codacy-cloud-cli to query issues, findings and patterns. |
| "Review PR 42" | Uses codacy-code-review to layer Codacy quality and coverage data onto the review. |
| "There are too many false positives" | Uses configure-codacy to disable noisy patterns and tune thresholds. |
| "Set up coverage for this repo" | Uses setup-coverage to detect the test framework and configure CI upload. |
| "Tune our cloud config without local analysis" | Uses configure-codacy-cloud to import config and reduce noise across two passes. |
| "Scan this container image" | Uses the analysis CLI to upload the image SBOM and results to Codacy. |

## Verification

Confirm a skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/codacy/codacy-skills/master/skills/codacy-cloud-cli/SKILL.md | head -12
```

After installing, confirm the CLIs are present with `codacy --version` and that `CODACY_API_TOKEN` is set (read the variable name only), then run a local analysis on a small repo before wiring coverage upload.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| codacy-cloud-cli | Pass | Pass | Fail |
| configure-codacy | Pass | Pass | Fail |
| codacy-code-review | Pass | Pass | Warn |
| codacy-analysis-cli | Pass | Pass | Fail |
| configure-codacy-cloud | Pass | Pass | Warn |
| setup-coverage | Pass | Pass | Pass |

The sample covers 6 of 6 indexed listings. Three skills carry a Snyk Fail, two carry a Snyk Warn, and setup-coverage passes all three scanners; the Gen Agent Trust Hub and Socket pass everything. The skills shell out to the Codacy CLIs and read a repo token, so review the token handling before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 735 combined installs across 6 indexed listings; 17 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The branch is `master`, not `main`; keep `master` in any raw URLs and clone commands.
- The skills require the Codacy Cloud CLI and Codacy Analysis CLI binaries, plus a `CODACY_API_TOKEN`, before they can do anything.
- Three of six sampled skills carry a Snyk Fail; re-check the security pages before production use.
- The skills drive Codacy's hosted cloud, so remote queries and reanalysis depend on the Codacy service and account permissions.

## Related

- [Managed Code Dotnet Skills - .NET Skill Catalog Setup](/hermes/skills/catalog/managedcode-dotnet-skills-setup)
- [OXC Project Skills - Linter & Formatter Migration Setup](/hermes/skills/catalog/oxc-project-skills-setup)
- [Vercel Open Agents - Cloud Agent Skills Setup Guide](/hermes/skills/catalog/vercel-labs-open-agents-setup)
- [Ketch - Stateless Web Research CLI Setup](/hermes/skills/catalog/1broseidon-ketch-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run codacy-analysis-cli locally before pushing, so the agent catches issues without waiting on a cloud reanalysis.
- Keep `CODACY_API_TOKEN` in the environment and use `codacy login` for interactive shells, never paste the token into a prompt.
- Use codacy-code-review alongside another review skill; it layers Codacy data on top rather than replacing the review.
- For a repo already on Codacy, prefer configure-codacy-cloud over local analysis for noise reduction.
- Use `claude --plugin-dir .` to test local skill edits against the repo working copy instead of the marketplace version.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
