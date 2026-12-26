---
title: "PR Lens - Visual Code Understanding Skill Setup"
description: "coldteadotai/pr-lens: 4.2K combined installs across 2 listings; animated architecture and data-flow diagrams for code changes and pull requests."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/coldteadotai-pr-lens-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "pull requests", "architecture diagrams", "data flow"]
---

# PR Lens - Setup Guide

**Source:** [coldteadotai/pr-lens](https://www.skills.sh/coldteadotai/pr-lens) via skills.sh - 4.2K combined installs across 2 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 2,507 stars, MIT license, `main` branch, last pushed 2026-12-03, two skills at `skills/<name>/SKILL.md` plus a bundled `packages/agent-skill` package, 360 files.
**Category:** Code understanding and pull request visualization (architecture, data-flow and data-model diagrams)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

PR Lens, from Coldtea, draws animated architecture, data-flow and data-model diagrams for code changes and codebases. It maps what a pull request touches and how data flows through it, then flags what could break, before the reader opens a line of code. The repo ships two indexed skills, a CLI, a GitHub Action, a GitLab CI/CD component and a Bitbucket pipe.

The two skills share one renderer. pr-lens writes a single JSON graph document and PR Lens draws it as a self-contained animated SVG that GitHub shows inline. eli5 reuses the same canvas but builds the picture one step at a time, for readers who know nothing about the code.

## Installation

Install the agent skill with the skills CLI:

```bash
npx skills add coldteadotai/pr-lens
```

The SKILL.md is a discovery stub; after installing, run `npx @coldtea/pr-lens-cli@latest skill` to load the version-matched workflow content, then `npx @coldtea/pr-lens-cli@latest skill references` for the graph-document format. The same renderer also runs as a hosted GitHub App, a GitHub Action (`.github/workflows/pr-lens.yml` with your own model key), a GitLab CI/CD component and a Bitbucket pipe. The CLI walks each step locally with `npx @coldtea/pr-lens-cli analyze --base origin/main`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pr-lens | 2,938 | Draw a code change or part of a codebase as animated architecture, data-flow or data-model diagrams, on its own or inside a pull request. |
| eli5 | 1,242 | Explain a codebase, feature or pull request to a beginner as a PR Lens canvas whose walkthrough grows the picture one part at a time. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Pull requests are dense: a reviewer has to reconstruct architecture and data flow from a diff, which is exactly the cognitive load that makes review slow and error-prone. PR Lens moves that reconstruction into a diagram the agent writes and the renderer draws, so a Hermes agent can attach a visual map to the PR description instead of a wall of prose. The validate command names the exact field that is wrong, so the agent can fix its own graph document without a human in the loop. The eli5 skill extends the same tool to onboarding and handoffs, turning a codebase or feature into a walkthrough a new hire or non-engineer can follow. Because the SVG is self-contained, the map renders in GitHub with no scripts and no key when the agent writes the document itself.

## Usage

| You say | What happens |
|---|---|
| "Map this pull request with PR Lens" | The agent writes a graph document, validates and renders it, then attaches the SVG to the PR description. |
| "Explain this codebase to a new hire" | Loads eli5 and produces a growing walkthrough canvas that builds the picture one part at a time. |
| "Draw the data flow for this change" | The agent traces the path input takes to output and renders a data-flow map with the payloads on each arrow. |
| "What could break in this diff?" | The hosted app reviews the change and flags bugs and security holes with a fix and an agent prompt each. |
| "Render this change before I open the PR" | Runs the CLI locally, validates and renders the SVGs, then opens them beside the diff. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/coldteadotai/pr-lens/main/skills/pr-lens/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/coldteadotai/pr-lens/main/skills/eli5/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pr-lens | Pass | Pass | Pass |
| eli5 | Pass | Pass | Warn |

The sample covers both indexed listings, with 5 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn is eli5 under Snyk; neither skill carries a Fail. Both SKILL.md files are discovery stubs that pull the real workflow content from the PR Lens CLI, so re-check the skills.sh security page before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 4,180 combined installs across 2 indexed listings; 2,507 GitHub stars; MIT; last pushed 2026-12-03. Counts drift over time.
- The review feature (bug and security flags) runs only in the hosted GitHub App; the Action, CI components, pipe, CLI and skill produce the map without the review.
- Both SKILL.md files are stubs, and the actual workflow instructions are served from the CLI so they match the installed version.
- The two listings share one renderer, so installing the suite pulls the same PR Lens machinery via two entry points.

## Related

- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Qodo Skills - Code Review and Standards Suite](/hermes/skills/catalog/qodo-skills-setup)
- [CodeGraph - Semantic Code Knowledge Graph Setup](/hermes/skills/catalog/colbymchenry-codegraph-setup)
- [Graphite Skills - Stacked Pull Requests for Agents](/hermes/skills/catalog/graphite-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx @coldtea/pr-lens-cli@latest skill` after install; the stub points at the CLI so instructions never go stale.
- Ask the agent to validate before rendering; validate names the exact wrong field, so the agent fixes its own document.
- Map a change before opening the PR, so you can review the SVG next to the diff before anyone else sees it.
- Use eli5 for onboarding, not review; it is a walkthrough, not a file list or an architecture document.
- Commit only the exported map (`.github/pr-lens.map.json`); everything under `.pr-lens/` is scratch the CLI can rebuild.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
