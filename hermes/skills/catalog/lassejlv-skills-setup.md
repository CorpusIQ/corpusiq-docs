---
title: "Lasse JLV Skills - Personal Developer Skill Suite"
description: "lassejlv/skills: 0.7K combined installs across 30 listings; personal developer skills for Rust/GPUI apps, AWS cleanup, design and API hygiene."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lassejlv-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "rust", "gpui", "aws", "design"]
---

# Lasse JLV Skills - Setup Guide

**Source:** [lassejlv/skills](https://www.skills.sh/lassejlv/skills) via skills.sh - 0.7K combined installs across 30 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 80 stars, no LICENSE file, `main` branch, last pushed 2026-12-24, one skill per folder under `skills/` with a `SKILL.md` plus `agents/openai.yaml` metadata, 545 files.
**Category:** Personal developer skills (Rust/GPUI and Rune apps, AWS and GCP cleanup, frontend design, API and codebase hygiene)
**Quality Tier:** 🟠 Orange. 20 of 30 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

lassejlv/skills is a personal multi-skill repository that packages one developer's working habits as a catalog. The 30 indexed listings span Rust desktop apps (build-gpui-apps, build-rune-apps, paper-to-gpui), cloud cleanup (aws-account-cleanup, gcp-account-cleanup), design (plain-design-engineer, no-vibe-code, build-planetscale-landing-pages), API discipline (minimize-api-responses) and workflow hygiene (no-yak-shaving, project-orientation-sweep, gitty).

Each skill ships a SKILL.md with YAML frontmatter plus an `agents/openai.yaml` interface file, and several carry scripts or references. The README documents install via the skills CLI, a validation script (`scripts/validate_skills.py`) and per-skill test fixtures.

## Installation

List, install everything, or install one skill by name:

```bash
npx skills add lassejlv/skills --list
npx skills add lassejlv/skills --skill '*'
npx skills add lassejlv/skills --skill build-gpui-apps
```

The README also documents installing from the full GitHub URL (`npx skills add https://github.com/lassejlv/skills --skill aws-account-cleanup`) and local checkout installs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| build-gpui-apps | 159 | Build, scaffold, refactor and validate native Rust desktop apps with GPUI, GPUI Kit recommended. |
| legal-policy-drafter | 40 | Draft Terms of Service and Privacy Policy markdown from a real codebase. |
| backend-security-audit | 40 | Review backend code, auth, data access, secrets and deployment settings for confirmed findings. |
| paper-to-gpui | 30 | Translate selected Paper.design frames into faithful native Rust/GPUI views. |
| clean-codebase | 30 | Coordinate eight evidence-first cleanup agents across duplication, types, dead code and cycles. |
| plain-design-engineer | 29 | Create, restyle or review frontend interfaces with a plain infrastructure-product direction. |
| no-vibe-code | 26 | Review frontend source and rendered UI for generic design with a zero-dependency Node linter. |
| no-yak-shaving | 24 | Keep implementation direct and proportionate, rejecting speculative abstractions. |
| aws-account-cleanup | 24 | Dry-run AWS account inventory and guarded resource deletion with confirmation gates. |
| use-aws | 23 | Operate and investigate AWS accounts with read-only discovery first and explicit safety gates. |
| project-orientation-sweep | 22 | Map an unfamiliar checkout, classify its scale and choose proportionate validation before editing. |
| gitty | 21 | Inspect changes and generate, copy, commit or push repository-aware commit messages. |
| build-planetscale-landing-pages | 21 | Design technical, proof-heavy landing pages with monospace type and ruled grids. |
| libtermy-implementation | 19 | Implement and optimize libtermy hosts across the Rust core, C FFI and macOS Swift rendering. |
| tcut-terminal-video | 17 | Create polished terminal demos with tcut, from scripted recordings to guarded publishing. |
| minimize-api-responses | 17 | Build API endpoints so each caller gets only the fields it needs and is allowed to access. |

The remaining 14 indexed listings range from 3 to 16 installs.

## Why This Matters for Hermes Agents

The highest-value skills here are the guardrails rather than the generators. no-yak-shaving and just-fucking-do-it encode the discipline that keeps an agent from over-engineering or stalling on routine decisions, and aws-account-cleanup encodes the dry-run-first pattern that prevents destructive cloud mistakes. A Hermes agent gets these as loadable rules instead of hoping the model remembers them.

The Rust desktop skills are substantial: build-gpui-apps and build-rune-apps merge upstream documentation and pinned compile fixtures, so an agent can validate a native app against a real reference instead of trusting an unverified snippet. The design skills pair well with the API and codebase skills for a full build-then-review loop.

## Usage

| You say | What happens |
|---|---|
| "Build a native Rust app" | Loads build-gpui-apps and scaffolds the GPUI app with GPUI Kit. |
| "Clean up my AWS account safely" | Loads aws-account-cleanup and runs a dry-run inventory before any deletion. |
| "Audit my backend for security issues" | Loads backend-security-audit and reports findings before making fixes. |
| "Stop the scope creep on this task" | Loads no-yak-shaving and keeps the implementation direct and proportionate. |
| "Write my Terms of Service" | Loads legal-policy-drafter and drafts the policy from the real codebase. |
| "Make this landing page feel credible" | Loads build-planetscale-landing-pages and applies the technical editorial style. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lassejlv/skills/main/skills/build-gpui-apps/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/lassejlv/skills/main/skills/legal-policy-drafter/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| build-gpui-apps | Pass | Pass | Warn |
| legal-policy-drafter | Pass | Pass | Warn |
| backend-security-audit | Pass | Pass | Fail |
| paper-to-gpui | Pass | Pass | Warn |
| clean-codebase | Pass | Pass | Pass |
| plain-design-engineer | Pass | Pass | Pass |
| no-vibe-code | Pass | Pass | Pass |
| no-yak-shaving | Pass | Pass | Pass |
| aws-account-cleanup | Pass | Pass | Pass |
| use-aws | Pass | Pass | Pass |
| project-orientation-sweep | Pass | Pass | Pass |
| gitty | Pass | Pass | Warn |
| build-planetscale-landing-pages | Pass | Pass | Pass |
| libtermy-implementation | Pass | Pass | Pass |
| tcut-terminal-video | Pass | Pass | Pass |
| minimize-api-responses | Pass | Pass | Pass |
| project-roadmap | Pass | Pass | Pass |
| codex-image-generation | Pass | Pass | Pass |
| use-goal | Pass | Pass | Pass |
| the-cloudflare-stack | Pass | Pass | Warn |

The sample covers 20 of the 30 indexed listings, with 54 Pass, 5 Warn and 1 Fail across the three scanners. The single Fail lands in backend-security-audit (Snyk); the Warn cells are build-gpui-apps, legal-policy-drafter, paper-to-gpui, gitty and the-cloudflare-stack (all Snyk). The other 10 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 663 combined installs across 30 indexed listings; 80 GitHub stars; no LICENSE file; last pushed 2026-12-24. Counts drift over time.
- Only 20 of the 30 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The repo has no LICENSE file at the root, so licensing terms are unstated (a LICENSE appears only inside the mentor-mode skill folder).
- These are personal skills tuned to one developer's setup; several assume macOS or a specific CLI (gitty, tcut, sign-macos-for-github).
- The README lists a few skills not present in the skills.sh index (mentor-mode, clean-macos, bloodbath), so the catalog size differs by source.

## Related

- [AI Design Components - Full-Stack Skill Suite Setup](/hermes/skills/catalog/ai-design-components-setup)
- [Meitu Skills - AI Image and Video Suite Setup](/hermes/skills/catalog/meitu-skills-setup)
- [AIBlueprint Skills - Claude Code Configuration Setup](/hermes/skills/catalog/melvynx-aiblueprint-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run a dry-run before any destructive cloud operation; aws-account-cleanup and gcp-account-cleanup are built for that pattern.
- Validate the repo with `python scripts/validate_skills.py` after a checkout to catch broken metadata early.
- Use build-gpui-apps for general GPUI work and paper-to-gpui only when Paper fidelity is the primary task.
- Pair backend-security-audit with minimize-api-responses to harden both the code and the data exposure.
- Install skills individually with `--skill <name>`; the full catalog is large and mixes unrelated domains.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
