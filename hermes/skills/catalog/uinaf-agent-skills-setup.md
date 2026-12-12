---
title: "uinaf Agent Skills - Per-Repository Setup"
description: "Setup guide for uinaf/agent-skills: 2.2K combined installs across 23 listings; stack skills for coding agents, installed per repository."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uinaf-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "coding agent", "react", "github", "code review"]
---

# uinaf Agent Skills - Setup Guide

**Source:** [uinaf/agent-skills](https://www.skills.sh/uinaf/agent-skills) via skills.sh - 2.2K combined installs across 23 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-08. One SKILL.md at `skills/react-ban-use-effect/` (with an `agents/openai.yaml` and an `evals/` tree), plus a `tools/skill-evals/` tree and an `AGENTS.md`/`CLAUDE.md`; the other 22 indexed listings have no directory in the current tree.

**Category:** Coding agent stack skills (GitHub, Vite, React, docs, review)

**Quality Tier:** 🟢 Green - 12 Pass, 0 Warn, 0 Fail across 4 parsed skills; the other 16 sampled listings returned not parsed on all three scanners.

uinaf/agent-skills ships stack skills for coding agents: install only the ones a repository actually uses, in that repository. The one skill the current tree actually contains, react-ban-use-effect, reviews or replaces direct React useEffect calls or enforces a no-direct-effect policy, while the skills.sh install index carries 23 listings spanning GitHub setup, Vite, documentation, review and agent-readiness work.

The drift is the story here: 23 listings are indexed, but only react-ban-use-effect has a directory in the current skills/ tree and the README documents only that one skill. The repository is MIT licensed, last pushed 2026-12-08, and carries 0 stars. Four of the 20 sampled listings pass all three skills.sh scanners; the other 16 returned not parsed.

## Installation

```sh
npx skills add uinaf/agent-skills --list
npx skills add uinaf/agent-skills --skill react-ban-use-effect
```

Install by skill name. The README documents only react-ban-use-effect, so that is the only skill with an installable directory in the current tree; the repo also points to `slopskills` in uinaf/ffss for picking skills by stack.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gh-setup | 412 | GitHub setup (name only; no matching skills/ directory in the current tree). |
| vite-plus | 373 | Vite setup (name only; no matching skills/ directory in the current tree). |
| react-ban-use-effect | 253 | Review or replace React useEffect calls, or enforce a no-direct-effect policy; use for effect implementation, refactoring, or lint policy. |
| docs | 202 | Documentation (name only; no matching skills/ directory in the current tree). |
| agent-readiness | 198 | Agent readiness (name only; no matching skills/ directory in the current tree). |
| skill-audit | 178 | Skill audit (name only; no matching skills/ directory in the current tree). |

The remaining 17 indexed listings range from 3 to 80 installs.

## Why This Matters for Hermes Agents

The model is install-per-repository rather than install-everything: you add only the stack skills a repo actually uses, which keeps the agent context small and the guidance relevant to the code in front of it. react-ban-use-effect is the concrete, documented skill: a Hermes agent that follows it reviews each useEffect, proposes clearer patterns, or enforces a no-direct-effect lint policy instead of letting effect chains accumulate.

The caveat matters for builders. Most of the 23 indexed listings have no directory in the current tree, so an agent can enumerate them on skills.sh but cannot install most of them from this repository today. Treat the index as a menu and verify what is actually shippable before wiring a workflow around it.

## Usage

| You say | What happens |
|---|---|
| "Review my component's useEffect calls" | react-ban-use-effect reviews each useEffect and proposes clearer patterns. |
| "Enforce a no-direct-effect policy in this repo" | react-ban-use-effect applies a lint policy that bans direct useEffect. |
| "Refactor this effect-heavy component" | react-ban-use-effect replaces direct useEffect calls with clearer patterns. |
| "What skills does this pack have?" | `npx skills add uinaf/agent-skills --list` lists the indexed skills. |
| "Install the effect guardrail skill" | `npx skills add uinaf/agent-skills --skill react-ban-use-effect` installs it. |
| "Set up a new repo with the right stack skills" | Install only the skills that repo uses; pick them per stack via slopskills in uinaf/ffss. |

## Verification

Confirm the skill landed in the agent skills directory, then probe the raw SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/uinaf/agent-skills/main/skills/react-ban-use-effect/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

Four of the 20 sampled listings pass all three scanners; the other 16 returned not parsed on every scanner, so skills.sh publishes no security signal for them.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gh-setup | Pass | Pass | Pass |
| vite-plus | Pass | Pass | Pass |
| react-ban-use-effect | Pass | Pass | Pass |
| docs | not parsed | not parsed | not parsed |
| agent-readiness | not parsed | not parsed | not parsed |
| skill-audit | Pass | Pass | Pass |
| verify | not parsed | not parsed | not parsed |
| autoreview | not parsed | not parsed | not parsed |
| planning | not parsed | not parsed | not parsed |
| review-gang | not parsed | not parsed | not parsed |
| review | not parsed | not parsed | not parsed |
| gh-release-pipeline | not parsed | not parsed | not parsed |
| effect-ts | not parsed | not parsed | not parsed |
| viteplus | not parsed | not parsed | not parsed |
| gh-deploy-pipeline | not parsed | not parsed | not parsed |
| uinaf-design-system | not parsed | not parsed | not parsed |
| docs-keeper | not parsed | not parsed | not parsed |
| codex-review | not parsed | not parsed | not parsed |
| papyrus-maximus | not parsed | not parsed | not parsed |
| harness | not parsed | not parsed | not parsed |

The sample covers 20 of the 23 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 2,198 combined installs across 23 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- The install index far outruns the tree: 23 listings are indexed, but only react-ban-use-effect has a matching skills/ directory, and the README documents only that one skill. The other 22 listings, including the five in the table above, have no installable counterpart in this repository.
- Sixteen of the 20 sampled listings returned not parsed on all three skills.sh scanners, so they carry no third-party security signal at snapshot time.
- 0 stars and a single-skill tree mean most of this catalog is not installable from this repository today; the README points to slopskills in uinaf/ffss as the place skills are picked per stack.

## Related

- [Factory Plugins - Official Plugin Marketplace Setup](/hermes/skills/catalog/factory-plugins-setup)
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install per repository: add only the skills that repo actually uses, not the whole indexed set.
- Start with react-ban-use-effect; it is the only skill with an installable directory in the current tree.
- Run `--list` first to see the indexed skills before installing by name.
- For the skills the tree does not ship, confirm availability on skills.sh before relying on them; they may be served via uinaf/ffss.
- Re-check the security pages on skills.sh before production use: most sampled listings returned not parsed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
