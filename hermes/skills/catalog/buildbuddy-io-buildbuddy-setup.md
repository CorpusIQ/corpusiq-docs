---
title: "BuildBuddy Skills - Bazel Remote Build Setup"
description: "buildbuddy-io/buildbuddy: 1.2K combined installs across 3 listings; agent skills for running Bazel builds remotely and reading BuildBuddy logs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/buildbuddy-io-buildbuddy-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "bazel", "buildbuddy", "ci"]
---

# BuildBuddy Skills - Setup Guide

**Source:** [buildbuddy-io/buildbuddy](https://www.skills.sh/buildbuddy-io/buildbuddy) via skills.sh - 1.2K combined installs across 3 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 818 stars, MIT license (per README; the GitHub API reports NOASSERTION), `master` branch, last pushed 2026-12-23, skills under `docs/agent_skills/<name>/SKILL.md`, 3,779 files.
**Category:** Build tooling (Bazel build event viewer, remote cache and remote execution)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 3 Warn, 0 Fail.

buildbuddy-io/buildbuddy is an open source Bazel build event viewer, result store, remote cache and remote execution platform, written in Golang and React and deployable as a Docker image or via the hosted BuildBuddy Cloud. The repository ships three agent skills under `docs/agent_skills/` that run Bazel commands in a remote runner and fetch BuildBuddy invocation logs.

The three listings are small and focused: two remote-run skills for dispatching `bazel build`, `bazel test` and `bazel run` to a remote runner, and one for pulling BuildBuddy invocation logs by invocation ID or URL to inspect and debug a build.

## Installation

The GitHub README carries no skills install section and no `npx skills add` line, so the skills.sh listing command is:

```bash
npx skills add buildbuddy-io/buildbuddy
```

The README's own getting-started flow targets the BuildBuddy service rather than the skills: add a `--bes_results_url` and `--bes_backend` pair to `.bazelrc` so every Bazel invocation prints a BuildBuddy URL. That flow is separate from installing the three skills, which only add remote-run and log-fetching behavior to an agent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remote-run-curl | 768 | Run bazel build, test or run in a remote runner. |
| view-build-logs | 339 | Fetch BuildBuddy invocation logs by invocation ID or URL. |
| remote-run | 64 | Run bazel build, test or run in a remote runner. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Bazel builds produce a lot of machine-readable event data that is painful to read raw, and dispatching builds to a remote runner is a common but fiddly step in CI and local workflows. These skills give an agent two concrete capabilities: fire a Bazel command at a remote runner, and pull a specific invocation's logs back for inspection.

For a Hermes agent, the value is repeatability. Instead of paraphrasing how to run Bazel or how to reach BuildBuddy, the skill encodes the exact commands, so an agent asked to rerun a test or fetch a failing invocation's logs does the same thing every time.

The suite is small and narrow, which keeps routing simple: mention a Bazel build and the agent reaches for the remote-run skills; mention a failing invocation and it reaches for view-build-logs.

## Usage

| You say | What happens |
|---|---|
| "Run bazel test on this target" | Loads remote-run-curl or remote-run and dispatches the command to a remote runner. |
| "Run bazel build" | Loads a remote-run skill and runs the build remotely. |
| "Fetch the logs for invocation 123" | Loads view-build-logs and pulls the invocation logs by ID. |
| "Debug this BuildBuddy invocation URL" | Loads view-build-logs and inspects the linked invocation. |
| "Rerun bazel run for this service" | Loads a remote-run skill and reruns the target remotely. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/buildbuddy-io/buildbuddy/master/docs/agent_skills/remote-run-curl/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/buildbuddy-io/buildbuddy/master/docs/agent_skills/view-build-logs/SKILL.md | head -8
```

After installing, confirm the skill folder is present under the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remote-run-curl | Pass | Pass | Warn |
| view-build-logs | Pass | Pass | Warn |
| remote-run | Pass | Warn | Pass |

All three indexed listings were sampled, with 6 Pass and 3 Warn across the scanners and no Fail. The three Warn cells sit on remote-run-curl (Snyk), view-build-logs (Snyk) and remote-run (Socket). None of the skills is flagged as failing, and the warnings are typical of skills that shell out to run commands.

## Limitations

- Snapshot data, verified 2026-12-28: 1,171 combined installs across 3 indexed listings; 818 GitHub stars; MIT (per README; GitHub API reports NOASSERTION); last pushed 2026-12-23. Counts drift over time.
- remote-run-curl and remote-run carry identical descriptions in the repository; treat them as two paths to the same remote-run behavior rather than two distinct capabilities.
- The repository is primarily the BuildBuddy product, not a skills repo; the three skills live under `docs/agent_skills/` and are a small part of a 3,779-file tree.
- The `master` branch is the default, not `main`, so raw URLs must use `master`.
- Running Bazel remotely assumes a configured remote runner; the skills dispatch commands but do not provision one.

## Related

- [Depot Skills - Build and CI Agent Skills Setup](/hermes/skills/catalog/depot-skills-setup)
- [Docker Agent Skills - Container Workflow Suite](/hermes/skills/catalog/docker-agent-skills-setup)
- [CircleCI Public Skills - CI/CD Plugin Setup](/hermes/skills/catalog/circleci-public-skills-setup)
- [Namespace Agent Skills - Remote Devboxes Setup](/hermes/skills/catalog/namespacelabs-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use view-build-logs on a failing invocation before rerunning anything; the logs usually name the target.
- Keep remote-run for simple reruns and reach for the curl variant when you need the exact command spelled out.
- Add the two `.bazelrc` lines from the README if you want BuildBuddy URLs on every invocation.
- Remember the default branch is `master` when fetching skill files or checking the repo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
