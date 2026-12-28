---
title: "ONE store Web SDK - HTML5 Game Integration Setup"
description: "one-store/onestore_web_sdk_skills: 0.1K combined installs across 1 listing; integrate the ONE store H5 Game SDK into HTML5 web games."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/one-store-onestore-web-sdk-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "html5 games", "web sdk", "in-app purchase", "mobile games"]
---

# ONE store Web SDK - Setup Guide

**Source:** [one-store/onestore_web_sdk_skills](https://www.skills.sh/one-store/onestore_web_sdk_skills) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 2 stars, NOASSERTION license (a custom ONE store H5 Game SDK License Agreement), `main` branch, last pushed 2026-11-18, single skill at `skills/onestore-web-sdk/SKILL.md` with `references/` files, 12 files.
**Category:** Mobile game SDK integration (ONE store H5 Game SDK for HTML5 web games)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

one-store/onestore_web_sdk_skills is the official ONE store skill for integrating the H5 Game SDK into HTML5 web games distributed through the ONE store Android app. It walks an agent from loading the SDK and wiring the boot flow (init, loading, start) through lifecycle handling, in-app purchase and ad code, iframe embedding requirements, error diagnosis and pre-release checks.

The skill body is written in English but instructs the agent to answer in the user's language, and the repository README is in Korean. Command words (`doctor`, `integrate`, `iap`, `ads`, `embed`, `fix`, `check`) let an agent jump straight to one procedure.

## Installation

```bash
npx skills add ONE-store/onestore_web_sdk_skills
```

The skills CLI finds the project's agent (Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot) and installs for it; use `-a claude-code` to target one agent. Node.js 22+ is required. On hosts without Node, `./install.sh <game-project-path>` copies the skill into the agent's skill folder directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| onestore-web-sdk | 100 | Integrate the ONE store H5 Game SDK into an HTML5 web game, from SDK load and boot flow to pre-release checks. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Store SDK integration is a rules-heavy task where a wrong guess costs a release review: reward grants must come from the server postback, `requestId` must be server-issued, and the SDK has to load at the top level of the game document. This skill encodes those rules with reference code and a diagnose path, so a Hermes agent wiring a ONE store game produces code that matches the official sample instead of improvising from general web knowledge.

The command-word structure is the reusable pattern. Each procedure is a named, bounded task with a plain-language trigger, so an agent can be told "add a rewarded ad" or "the screen is blank" and route to the right procedure without a long prompt. The status check (`doctor`) runs read-only and reports present versus missing before any edit.

The pre-release check is what keeps the skill honest: it lists only what needs fixing, and it draws a hard boundary around what is outside the game client (server postback, ONE store registration), which an agent must hand back to the user rather than pretend to do.

## Usage

| You say | What happens |
|---|---|
| "Add the ONE store SDK to my game" | Loads the SDK and wires the boot flow and lifecycle listeners. |
| "/onestore-web-sdk doctor" | Runs the read-only status check and reports what is present and missing. |
| "Add a rewarded ad" | Places ad code with requestId and the reward policy, and flags the server postback as the user's job. |
| "Add in-app purchase" | Places purchase and product lookup code with the server-side verification hook. |
| "The screen is blank" | Diagnoses the reason string and returns cause, reproduction, fix and what to verify. |
| "/onestore-web-sdk check" | Runs the pre-release checklist and lists only what needs fixing. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ONE-store/onestore_web_sdk_skills/main/skills/onestore-web-sdk/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording and the four values the user must supply.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| onestore-web-sdk | Pass | Pass | Pass |

The single sampled skill passes all three scanners with no Warn or Fail cells. It is a prompt-and-instructions skill with reference files and no bundled executable beyond the optional `install.sh` copy script.

## Limitations

- Snapshot data, verified 2026-12-28: 100 combined installs across 1 indexed listing; 2 GitHub stars; NOASSERTION license; last pushed 2026-11-18. Counts drift over time.
- The license is a custom ONE store H5 Game SDK License Agreement rather than a standard OSI license, so review its terms before redistributing or modifying the skill.
- The README is in Korean and the skill body in English; the agent is expected to answer in the user's language, which adds a localization step.
- Ad integration is not yet verified end to end on a device, so reward and interstitial flows must be tested on real hardware before release.
- The skill covers only the game client code; server postback handling, purchase verification and ONE store registration are outside its scope.
- The skill targets ONE store H5 Game SDK v1.2.0 and the integration guide revised 2026-11-18; later SDK versions may diverge.

## Related

- [App Store Connect CLI Skills - Mobile Release](/hermes/skills/catalog/app-store-connect-cli-skills-setup)
- [App Store Compliance - Rejection Prevention Playbook Setup](/hermes/skills/catalog/mjmirza-app-store-compliance-setup)
- [ASO Skills - App Store Optimization Suite Setup](/hermes/skills/catalog/aso-skills-setup)
- [App Store Screenshots - Store Assets Skill](/hermes/skills/catalog/app-store-screenshots-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/onestore-web-sdk doctor` first on any open-ended request; it reports present versus missing before anything is edited.
- Keep reward grants on the server: never grant an item from the client-side `rewarded` result alone.
- Place the SDK import at the top level of the game entry HTML, before the game scripts, or initialization fails inside the game's own iframe.
- Test ads on a real device before release; the README notes ad flows are not yet verified end to end.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
