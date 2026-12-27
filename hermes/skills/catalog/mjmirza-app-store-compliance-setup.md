---
title: "App Store Compliance - Rejection Prevention Playbook Setup"
description: "mjmirza/app-store-compliance: 0.3K combined installs across 2 listings; pre-submission App Store and Google Play rejection guard for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mjmirza-app-store-compliance-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "app store", "google play", "compliance", "rejection"]
---

# App Store Compliance - Setup Guide

**Source:** [mjmirza/app-store-compliance](https://www.skills.sh/mjmirza/app-store-compliance) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 12,351 stars, NOASSERTION license (README states OpenRoots Agent License 2.3), `main` branch, last pushed 2026-12-26, plugin marketplace with skills under `skills/<skill>/SKILL.md` plus a standalone guard hook and scripts, 206 files.
**Category:** App Store and Google Play rejection prevention and compliance
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

mjmirza/app-store-compliance is an open playbook and pre-submission guard that catches Apple App Store and Google Play rejection causes before the reviewer does. It documents 128 rejection patterns with fixes, runs privacy manifest and Data Safety checks, and tracks 122 regulatory deadlines including the EU AI Act, DSA, COPPA and state age laws. Two agent skills sit on top: app-store-compliance for the full audit and app-store-audit for a focused pre-submission check.

The repo is plain about what a scan can prove and what still needs a person, and it ships a guard hook that blocks submit commands when a critical rejection risk stands. It does not guarantee approval.

## Installation

The README carries no `npx skills add` command. The skills.sh listing command is:

```bash
npx skills add mjmirza/app-store-compliance
```

The README's own install paths are a git clone plus a one-time scan, an installer for AI coding tools, or a plugin marketplace:

```bash
git clone https://github.com/mjmirza/app-store-compliance ~/repositories/app-store-compliance
bash ~/repositories/app-store-compliance/agent-os/hooks/app-store-compliance-guard.sh "/path/to/your/app"
bash ~/repositories/app-store-compliance/scripts/install.sh --tool all
```

In Claude Code the plugin installs in one step:

```bash
/plugin install app-store-compliance --marketplace mjmirza/app-store-compliance
```

install.sh supports Claude Code, Codex, Gemini CLI, Cursor, Copilot, OpenCode, Grok, Qwen, Kimi, Kiro and more, and ends with "Install verified." only after it has fed a submit command to the hook and seen it blocked. The first command scans a project once without installing or changing anything; the installer wires the guard in front of every submit command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| app-store-compliance | 242 | Enterprise pre-submission compliance audit before uploading an iOS or Android app. |
| app-store-audit | 104 | Focused pre-submission audit, the same workflow as the app-store-audit command. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

A rejection costs about a week: submit, wait days in review, get a one-line rejection, guess at the fix, resubmit and wait again. This playbook turns that loop into a check a Hermes agent runs before a submit command ever fires, and it stops the upload when a critical rejection risk stands.

The two skills encode the audit as a loadable workflow, so an agent that is about to ship an iOS or Android app can name the exact guideline and the exact fix instead of guessing. The guard hook adds enforcement: it watches submit commands such as fastlane, eas submit, gradle bundleRelease and xcrun altool, and blocks them on a critical finding.

For builders, the value is that the claims trace to live Apple and Google sources rather than invented rules, and the scan is honest about the gap between what it can prove and what still needs a person, such as account state and store listing checks.

## Usage

| You say | What happens |
|---|---|
| "Audit my app before I submit" | Loads app-store-compliance and scans against rejection patterns, naming the guideline and fix. |
| "Will Apple reject this?" | Loads app-store-audit and returns a ranked findings table with a submit verdict. |
| "Check my privacy manifest" | Runs the guard's privacy manifest and Data Safety checks against the app. |
| "What deadlines apply to my markets?" | Reads the regulatory deadline database for the regions the app ships to. |
| "Wire this into my submit flow" | Installs the guard hook so submit commands block on critical rejection risks. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mjmirza/app-store-compliance/main/skills/app-store-compliance/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/mjmirza/app-store-compliance/main/skills/app-store-audit/SKILL.md | head -8
```

To prove the install works, run the installer's doctor check, which feeds a submit command to the hook and confirms it blocks:

```bash
bash ~/repositories/app-store-compliance/scripts/install.sh doctor
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| app-store-compliance | Pass | Pass | Warn |
| app-store-audit | Pass | Pass | Warn |

Both sampled skills carry Pass from Gen Agent Trust Hub and Socket, with 2 Warn verdicts from Snyk and no Fail.

## Limitations

- Snapshot data, verified 2026-12-27: 346 combined installs across 2 indexed listings; 12,351 GitHub stars; NOASSERTION license (README: OpenRoots Agent License 2.3); last pushed 2026-12-26. Counts drift over time.
- GitHub reports NOASSERTION while the README states the OpenRoots Agent License 2.3; treat the README's license terms as authoritative.
- A scan cannot see account state, accepted agreements or Play package registration; those still need a person.
- The installer wires many tools, but Cline, Amp, Goose, Crush, Roo Code, Continue, Aider and Copilot for Xcode are not automatically wired; run the guard by hand for those.
- The repo has two install surfaces, a plugin marketplace and a classic installer; use one, not both, or the guard runs twice.

## Related

- [Android Skills - Play Policy and App Quality Setup](/hermes/skills/catalog/android-skills-setup)
- [App Store Screenshots - Store Assets Skill](/hermes/skills/catalog/app-store-screenshots-setup)
- [ASO Skills - App Store Optimization Suite Setup](/hermes/skills/catalog/aso-skills-setup)
- [Privacy and Data Protection Skills - 282 Procedures](/hermes/skills/catalog/privacy-data-protection-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the one-time guard before every submit, even with the hook installed; a clean scan is not an approval.
- For a rejected app, open the appeal playbook in docs/MISTAKE-PATTERNS.md before resubmitting.
- Keep a working demo account and a privacy declaration that matches runtime, the two checks that cause most rejections.
- Pick one install path and skip the other so the guard does not run twice on every shell command.
- Add `--dry-run` to install.sh to see what would be written before it changes any config.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
