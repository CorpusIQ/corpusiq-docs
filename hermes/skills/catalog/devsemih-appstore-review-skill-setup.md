---
title: "App Store Review Skill - iOS and Android Compliance Setup"
description: "devsemih/appstore-review-skill: 0.2K combined installs across 4 listings; audits iOS and Android apps against Apple and Google Play rules."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/devsemih-appstore-review-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "app store review", "google play", "app review", "compliance"]
---

# App Store Review Skill - Setup Guide

**Source:** [devsemih/appstore-review-skill](https://www.skills.sh/devsemih/appstore-review-skill) via skills.sh - 0.2K combined installs across 4 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 122 stars, MIT license, `main` branch, last pushed 2026-11-27, four skills under `skills/` (SKILL.md plus checks/ subfolders), guideline text under `references/`, evals fixtures and a `.claude-plugin/` manifest, 158 files.
**Category:** App Store and Google Play review compliance
**Quality Tier:** 🟢 Green. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

devsemih/appstore-review-skill is a Claude Code plugin that checks iOS and Android apps against Apple's App Review Guidelines and Google Play's Developer Program Policies before submission. When a review comes back rejected, it finds the cause in the code and drafts the reply.

The plugin carries the guideline text split by section under `references/`, so it quotes the actual rule instead of recalling it from memory. The Apple guidelines are the October 16, 2026 revision and the Google Play policies include the October 29, 2026 update.

## Installation

With the plugin manager (recommended), run inside Claude Code:

```text
/plugin marketplace add devsemih/appstore-review-skill
/plugin install appstore-review-skill
```

Or clone it into the skills folder and restart Claude Code:

```bash
git clone https://github.com/devsemih/appstore-review-skill ~/.claude/skills/appstore-review-skill
```

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add devsemih/appstore-review-skill`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| playstore-review | 86 | Audit an Android project against Google Play policies, optionally the merged .aab or .apk manifest. |
| appstore-review | 64 | Audit an iOS/iPadOS/macOS project against the App Store Review Guidelines, optionally a built .ipa. |
| playstore-rejection | 21 | Diagnose a Google Play rejection and draft the appeal or declaration text. |
| appstore-rejection | 20 | Diagnose an App Store rejection and draft the Resolution Center reply or board appeal. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

App review is a compliance gate with measurable costs: a rejection delays a release, and the fix cycle repeats if the root cause was never found. This plugin turns the audit into a mechanical pass over the actual Apple and Google rules, quoting the guideline text instead of recalling it from memory.

For a Hermes agent the value is the file:line evidence. Every finding lands on a specific location with a confidence level, and every critical finding is re-checked before it is reported, which makes the report actionable instead of a list of guesses.

The built-binary inspection matters because the store reviews the .ipa or .aab, not the source tree. Privacy-manifest problems like ITMS-91053 only appear in the merged binary, so the plugin reads what the store actually sees.

## Usage

| You say | What happens |
|---|---|
| "/appstore-review" | Audits the project against the App Store Review Guidelines and returns a report. |
| "/appstore-review --fix" | Audits and applies safe mechanical fixes like purpose strings and privacy manifest entries. |
| "/playstore-review --build app-release.aab" | Audits the merged manifest against Google Play policies. |
| "/appstore-rejection Guideline 5.1.1(v)..." | Finds the root cause with file:line, proposes a fix and drafts a Resolution Center reply. |
| "/playstore-rejection path/to/policy-email.txt" | Parses the policy email, decides fix versus appeal and drafts the appeal text. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/devsemih/appstore-review-skill/main/skills/appstore-review/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/devsemih/appstore-review-skill/main/skills/playstore-review/SKILL.md | head -8
```

The playstore-rejection and appstore-rejection skills sit at the same `skills/<name>/SKILL.md` path.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| playstore-review | Pass | Pass | Pass |
| appstore-review | Pass | Pass | Pass |
| playstore-rejection | Pass | Pass | Pass |
| appstore-rejection | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings, with 12 Pass and no Warn or Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-31: 191 combined installs across 4 indexed listings; 122 GitHub stars; MIT; last pushed 2026-11-27. Counts drift over time.
- The plugin checks against Apple and Google policies but cannot guarantee approval; the guidelines themselves revise several times a year.
- `--fix` applies only safe, mechanical fixes; larger changes are planned first and wait for approval.
- Binary inspection needs a built .ipa or .aab; the source-only audit cannot see SDK-added manifest entries.

## Related

- [App Store Compliance - Rejection Prevention Playbook Setup](/hermes/skills/catalog/mjmirza-app-store-compliance-setup)
- [Apple Skills - iOS and macOS Development Suite Setup](/hermes/skills/catalog/apple-skills-setup)
- [Android Skills - Play Policy and App Quality Setup](/hermes/skills/catalog/android-skills-setup)
- [ASO Skills - App Store Optimization Suite Setup](/hermes/skills/catalog/aso-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the audit before submission, not after a rejection; the report lists what to fix first.
- Pass `--build` to inspect the actual .ipa or .aab, since that is what the store reviews.
- Use `--fix` for the safe mechanical fixes and approve the larger changes it plans separately.
- Paste the full rejection message into the rejection command so it maps every cited guideline to the rule.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
