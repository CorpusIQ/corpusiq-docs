---
title: "Cerbos Skills - Authorization Policy Agent Suite Setup"
description: "cerbos/skills: 0.2K combined installs across 8 listings; author, distribute and enforce Cerbos authorization policies across apps and agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cerbos-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "authorization", "access control", "policy"]
---

# Cerbos Skills - Setup Guide

**Source:** [cerbos/skills](https://www.skills.sh/cerbos/skills) via skills.sh - 0.2K combined installs across 8 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 5 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-18, 8 skills at `skills/<name>/SKILL.md` plus `.agents/skills/`, `.claude/skills/` and `.hermes/skills/` copies and a large `evals/` suite (1,009 files).
**Category:** Authorization / access control
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 22 Pass, 2 Warn, 0 Fail.

Cerbos is an authorization management platform that decouples access control from application code: you define policies as code, and Cerbos evaluates them at runtime to answer whether a principal can perform an action on a resource. These skills take an agent through the whole lifecycle, from recognizing an authorization problem to writing, distributing, enforcing and auditing the policies.

The `cerbos` skill is the router: it maps a described need onto the right component and hands off to the implementing skill, even when Cerbos is not named. The repo is also a plugin marketplace whose single plugin is the repository itself.

## Installation

Install the skills:

```bash
npx skills add cerbos/skills
```

List, select, target or install globally:

```bash
npx skills add cerbos/skills --list
npx skills add cerbos/skills --skill cerbos-policy
npx skills add cerbos/skills -a cursor -a claude-code
npx skills add cerbos/skills -g
```

As a Claude Code plugin:

```bash
claude plugin marketplace add cerbos/skills
claude plugin install cerbos-skills@cerbos-skills
```

Codex and GitHub Copilot CLI follow the same marketplace-add then plugin-install pattern. The plugin contains skills only, with no hooks, MCP servers or background processes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cerbos-policy | 128 | Write and modify policies: resource and role policies, derived roles, CEL and test suites. |
| cerbos-synapse-extension | 35 | Synapse extensions in YAML/CEL, Starlark or WASM. |
| cerbos | 8 | Authorization design: which component solves an access-control need. |
| cerbos-pep-integration | 8 | Call the PDP from application code with the SDKs and query plans. |
| cerbos-embedded-pdp | 7 | Browser, edge and serverless authorization via WebAssembly. |
| cerbos-authz-migration | 7 | Migrate off hand-rolled checks or another authorization system. |
| cerbos-audit-insights | 7 | Decision logs, masking and Cerbos Hub Insights. |
| cerbos-hub-setup | 6 | Stand up and operate Cerbos Hub and its policy store. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Authorization is a classic agent trap: a model happily reimplements a role check inline, scattering permission logic across services and drifting from policy. This suite teaches the inverse, routing every access-control question through one policy engine and giving the agent the specific skill for authoring, enforcing, distributing or auditing the result.

The router-skill pattern is the transferable idea. `cerbos` recognizes an authorization problem described in the user's own words and hands off to the right component, which keeps the other seven skills narrowly scoped and predictable. The README also documents exactly what each skill is pre-approved to run, a transparency practice worth adopting for any agent skill that touches infrastructure.

## Usage

| You say | What happens |
|---|---|
| "Who may view or edit these records?" | cerbos maps the need onto a component and hands off to the implementing skill. |
| "Write a policy for this spec" | cerbos-policy writes resource and role policies with tests, then compiles them. |
| "Add a permission check to this handler" | cerbos-pep-integration picks the SDK and adds the check call. |
| "Enforce authz in the browser" | cerbos-embedded-pdp wires up the WebAssembly client and an ePDP rule. |
| "Move off our hand-rolled role checks" | cerbos-authz-migration audits and maps the existing checks into policies. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cerbos/skills/main/skills/cerbos-policy/SKILL.md | head -20
```

After installing, run `npx skills add cerbos/skills --list` to confirm the skills registered, then ask an authorization question and confirm the router skill loads.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cerbos-policy | Pass | Pass | Pass |
| cerbos-synapse-extension | Pass | Pass | Warn |
| cerbos | Pass | Pass | Pass |
| cerbos-pep-integration | Pass | Pass | Pass |
| cerbos-embedded-pdp | Pass | Pass | Pass |
| cerbos-authz-migration | Pass | Pass | Pass |
| cerbos-audit-insights | Pass | Pass | Pass |
| cerbos-hub-setup | Pass | Pass | Warn |

The sample covers all 8 indexed listings. Every skill carries a Pass on the Gen Agent Trust Hub and Socket; Snyk returns 6 Pass and 2 Warn (cerbos-synapse-extension and cerbos-hub-setup) with no Fails. Review the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 206 combined installs across 8 indexed listings; 5 GitHub stars; Apache-2.0 license; last pushed 2026-12-18. Counts drift over time.
- The repo ships many more skills under `.agents/skills/`, `.claude/skills/` and `.hermes/skills/` (build-review-interface, error-discovery, writing-great-skills and others) that are not in the skills.sh index.
- Several skills run local `cerbos`, `cerbosctl` and Docker commands in your project, and only some are pre-approved under allowed-tools.
- Cerbos Hub is a managed service on top of the open-source PDP; the PDP itself runs standalone with no account.

## Related

- [Elastic Integration Skills - Agent Workflows Setup](/hermes/skills/catalog/elastic-integration-skills-setup)
- [Bailian CLI - Alibaba Model Studio Agent Skills Setup](/hermes/skills/catalog/modelstudio-cli-setup)
- [AG-UI Skills - Agent-User Interaction Protocol Setup](/hermes/skills/catalog/ag-ui-protocol-ag-ui-setup)
- [Amazon Devices Agent Skills - Fire TV and Vega Setup](/hermes/skills/catalog/amazon-devices-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `cerbos` and let it route to the implementing skill, even when Cerbos is not named.
- Compile and test policies with the `cerbos` CLI or the container image before deploying them.
- Prefer the embedded PDP for browser and edge checks and the PEP SDKs for server-side enforcement.
- Review the allowed-tools list per skill so the agent only runs what you have approved.
- Once set up, let `cerbos` add the one-line pointer to your AGENTS.md so later sessions know where authorization lives.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
