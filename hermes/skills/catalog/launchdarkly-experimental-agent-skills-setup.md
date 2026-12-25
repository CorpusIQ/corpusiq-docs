---
title: "LaunchDarkly Agent Skills - Onboarding Prototypes Setup"
description: "launchdarkly/experimental-agent-skills: 0.2K combined installs across 1 listing; a LaunchDarkly onboarding skill prototyped before stable release."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/launchdarkly-experimental-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "launchdarkly", "onboarding", "feature flags"]
---

# LaunchDarkly Agent Skills - Setup Guide

**Source:** [launchdarkly/experimental-agent-skills](https://www.skills.sh/launchdarkly/experimental-agent-skills) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 1 star, license NOASSERTION, `main` branch, last pushed 2026-12-15, one nested skill tree under `skills/onboardingV2/` (SKILL.md plus mcp-configure and sdk-install sub-skills), 81 files.
**Category:** LaunchDarkly onboarding and SDK installation for coding agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

launchdarkly/experimental-agent-skills is a publicly available collection of experimental Cursor Agent Skills maintained by LaunchDarkly, used to prototype, test and iterate on new skills before promoting them to stable channels. The one indexed listing, onboardingV2, walks a user through setting up LaunchDarkly from scratch with a fixed, step-gated sequence.

The repository is notable as a testing ground: it bundles an evals directory with promptfoo configurations, mock tool responses and per-variant SKILL files, so each iteration of the onboarding skill is measured before it ships. Stable, production-ready skills are published in the separate launchdarkly/ai-tooling repository.

## Installation

```bash
npx skills add launchdarkly/experimental-agent-skills --skill onboarding -y
npx skills add launchdarkly/experimental-agent-skills -y
```

The first line installs the onboarding skill by name; the second installs everything in the repository. The README's example uses `--skill onboarding`, but the current skill name in the tree and on skills.sh is onboardingV2, so match the name field in the SKILL.md frontmatter. Add `-a cursor` (or another supported agent) to target a specific agent, or omit it to be prompted.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| onboardingV2 | 178 | Scripted, branded LaunchDarkly onboarding with a fixed sequence that enforces step completion before advancing. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

LaunchDarkly onboarding is a multi-step, brand-sensitive flow: account setup, MCP configuration and SDK installation each have their own order and failure modes. A generic agent tends to skip steps or drift from the LaunchDarkly voice. This skill enforces a fixed sequence, redirects drift and only advances when a step completes, so the result is a correctly configured account rather than a partial one.

The nested sub-skills matter for Hermes agents because they decompose the work: mcp-configure handles the hosted MCP server with OAuth (no API keys), and sdk-install runs detect, plan and apply in order so the right SDK lands in the right stack. That structure keeps a long onboarding task from ballooning into a single unmanageable prompt.

The honest caveat is that everything here is experimental: skills may change, be renamed or be removed, which is exactly why the repository exists.

## Usage

| You say | What happens |
|---|---|
| "Set up LaunchDarkly from scratch" | Loads onboardingV2 and runs the step-gated onboarding sequence. |
| "Configure the LaunchDarkly MCP server" | Loads the mcp-configure sub-skill and wires OAuth for Cursor, Claude Code and others. |
| "Install the LaunchDarkly SDK in this repo" | Loads sdk-install, which detects the stack, plans and applies the right SDK. |
| "What SDK should this project use?" | Loads sdk-install's detect step and reports languages, frameworks and package managers. |
| "Take me to the first flag" | Advances the onboarding sequence to Step 6 (first flag). |

## Verification

Confirm the onboarding skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/launchdarkly/experimental-agent-skills/main/skills/onboardingV2/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| onboardingV2 | Pass | Warn | Warn |

The sample covers the single indexed listing, with 1 Pass and 2 Warn across the three scanners. The two Warn cells land on Socket and Snyk, so review those pages before production use.

## Limitations

- Snapshot data, verified 2026-12-24: 178 combined installs across 1 indexed listing; 1 GitHub star; NOASSERTION; last pushed 2026-12-15. Counts drift over time.
- Skills in this repository are experimental and may change, be renamed or be removed as they are refined.
- GitHub reports the license as NOASSERTION, while the LICENSE file text states Apache-2.0; review the file before relying on either.
- The README's install example uses the older `onboarding` name; the current listing and tree use onboardingV2.
- OAuth authentication for the hosted MCP server means no API keys, but you still grant an account-level connection.

## Related

- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [KIVA Agent Skills - KIVACORE Platform Skill Library](/hermes/skills/catalog/kivacore-agent-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Qodex AI Agent Skills - 81 Skill Starter Library](/hermes/skills/catalog/qodex-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Match the `--skill` value to the SKILL.md frontmatter name; the README's `onboarding` example predates the current onboardingV2 name.
- Run the onboarding in a fresh project so the sdk-install detection sees a clean stack.
- Read the evals directory before contributing; each variant is measured with promptfoo, and that is where iteration happens.
- Expect churn: check the repository before relying on a step or sub-skill name in a saved workflow.
- Prefer launchdarkly/ai-tooling when you need stable, production-ready skills rather than a prototype.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
