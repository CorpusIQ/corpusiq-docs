---
title: "GPC Skills - Google Play Console Agent Skills Setup"
description: "yasserstudio/gpc-skills: 0.9K combined installs across 19 listings; Google Play CLI skills for releases, metadata, vitals, monetization and CI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yasserstudio-gpc-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "google play", "android release", "gpc cli", "monetization"]
---

# GPC Skills - Setup Guide

**Source:** [yasserstudio/gpc-skills](https://www.skills.sh/yasserstudio/gpc-skills) via skills.sh - 0.9K combined installs across 19 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-12-10, one skill per `gpc-<name>/SKILL.md` folder with evals, references and a detect script, 96 files.
**Category:** Google Play Console automation (releases, metadata, vitals, monetization, CI/CD)
**Quality Tier:** 🟠 Orange. 19 of 19 sampled skills, 3 scanners each: 44 Pass, 7 Warn, 6 Fail.

yasserstudio/gpc-skills teaches Claude Code how to drive GPC, the Google Play Console CLI. The 19 skills map to Play workflows: uploading and promoting releases, syncing store listings, monitoring vitals, managing subscriptions and IAP, running CI/CD, and securing the service account. Each skill follows the same layout (SKILL.md plus evals, references and a shared `detect_gpc.mjs` environment check).

The skills are procedural guides over the GPC CLI, not the CLI itself. They expect GPC to be installed separately and require a Google Play Developer API service account, so most skills only work with a real Play developer account and credentials in place.

## Installation

```bash
npx skills add yasserstudio/gpc-skills
```

Install the GPC CLI the skills drive, then confirm the version:

```bash
npm install -g @gpc-cli/cli
gpc --version
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gpc-release-flow | 58 | Upload AAB/APK, create and draft releases, promote tracks and run staged rollouts. |
| gpc-metadata-sync | 56 | Sync store listings, screenshots and images with dedup and Fastlane metadata compatibility. |
| gpc-vitals-monitoring | 54 | Watch crash and ANR rates, reviews and reports with rollout gating and webhook alerts. |
| gpc-setup | 53 | Authentication (service account, ADC), configuration, profiles and the setup wizard. |
| gpc-security | 52 | Credential storage, key rotation, audit logging, supply chain protection and Play App Signing. |
| gpc-preflight | 52 | Offline AAB/APK compliance scanning (9 scanners) and signing key consistency checks. |
| gpc-troubleshooting | 51 | Exit codes, a 40+ code error catalog, debug mode and common fixes. |
| gpc-multi-app | 51 | Manage multiple apps with profiles, batch operations and monorepo patterns. |
| gpc-monetization | 50 | Subscriptions, IAP, one-time products, RTDN notifications, pricing and regional conversion. |
| gpc-user-management | 49 | Developer account users, permissions, grants, testers and CSV import. |
| gpc-sdk-usage | 48 | Use @gpc-cli/api and @gpc-cli/auth as a standalone TypeScript SDK with rate limiting. |
| gpc-ci-integration | 47 | Run GPC in GitHub Actions, GitLab CI, Bitbucket and CircleCI with JSON output and exit codes. |
| gpc-migrate-fastlane | 45 | Migrate from Fastlane supply with command mapping and CI migration. |
| gpc-train | 44 | Automate a staged rollout pipeline with crash/ANR gates and time gates. |
| gpc-plugin-development | 43 | Build GPC plugins with the Plugin SDK, lifecycle hooks, permissions and custom commands. |
| gpc-android-cli-interop | 43 | Route between Google's Android CLI (build and dev) and GPC (publishing). |

The remaining 3 indexed listings range from 27 to 42 installs.

## Why This Matters for Hermes Agents

Play Console work is a wall of web forms and API scopes, and the failure modes are concrete: a staged rollout that should have been halted, a metadata push that clobbers screenshots, a service account key checked into CI. GPC Skills give a Hermes agent a procedural path for each of these so the agent acts on the CLI instead of describing a manual checklist.

The preflight and vitals skills close the loop: gpc-preflight scans an AAB or APK for policy violations before upload, and gpc-vitals-monitoring gates a rollout on crash and ANR thresholds so a bad release can auto-halt. That is the kind of fail-closed guardrail that fits a Hermes agent running unattended.

Builders shipping Android apps get a second benefit in gpc-android-cli-interop, which hands off from Google's Android build CLI to GPC publishing, so a single build-to-store workflow stays coherent. The suite is MIT licensed and free to use.

## Usage

| You say | What happens |
|---|---|
| "Ship my AAB to the Play Store" | Loads gpc-release-flow and walks upload, release creation and track promotion. |
| "Sync our store listings from local files" | Loads gpc-metadata-sync and pushes listings with screenshot dedup. |
| "Auto-halt the rollout if crashes spike" | Loads gpc-vitals-monitoring and gates the rollout on crash and ANR thresholds. |
| "Set up GPC in GitHub Actions" | Loads gpc-ci-integration and returns workflow templates with JSON output. |
| "Create a subscription with a free trial" | Loads gpc-monetization and manages base plans and introductory offers. |
| "Rotate our service account key" | Loads gpc-security and walks the key rotation procedure. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yasserstudio/gpc-skills/main/gpc-release-flow/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/yasserstudio/gpc-skills/main/gpc-metadata-sync/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and that `gpc --version` reports a supported release.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gpc-release-flow | Pass | Pass | Fail |
| gpc-metadata-sync | Pass | Pass | Pass |
| gpc-vitals-monitoring | Pass | Pass | Warn |
| gpc-setup | Pass | Pass | Warn |
| gpc-security | Pass | Pass | Warn |
| gpc-preflight | Pass | Pass | Warn |
| gpc-troubleshooting | Pass | Pass | Warn |
| gpc-multi-app | Pass | Pass | Fail |
| gpc-monetization | Pass | Pass | Fail |
| gpc-user-management | Pass | Pass | Warn |
| gpc-sdk-usage | Pass | Pass | Pass |
| gpc-ci-integration | Fail | Pass | Fail |
| gpc-migrate-fastlane | Pass | Pass | Fail |
| gpc-train | Pass | Pass | Pass |
| gpc-plugin-development | Pass | Pass | Pass |
| gpc-android-cli-interop | Pass | Pass | Warn |
| gpc-onboarding | Pass | Pass | Pass |
| gpc-enterprise | Pass | Pass | Pass |
| gpc-games | Pass | Pass | Pass |

The sample covers all 19 indexed listings with 44 Pass, 7 Warn and 6 Fail. The Fail cells land on gpc-release-flow, gpc-multi-app, gpc-monetization and gpc-migrate-fastlane (Snyk), and gpc-ci-integration (Gen Agent Trust Hub and Snyk). The seven Warn cells sit on gpc-vitals-monitoring, gpc-setup, gpc-security, gpc-preflight, gpc-troubleshooting, gpc-user-management and gpc-android-cli-interop. Re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-25: 902 combined installs across 19 indexed listings; 3 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- The skills require the GPC CLI and a Google Play Developer API service account; they are guides over the CLI, not a replacement for it.
- Six Fail cells and seven Warn cells across the sampled skills mean the suite needs a security review before production use.
- Some skills require newer GPC versions (for example gpc-enterprise needs v0.9.56+ and gpc-games needs v0.9.86+), so an old CLI install will not run every skill.
- Install counts are low relative to the repo, so the suite is young and may change shape quickly.

## Related

- [Google Play CLI Skills - Android Release Automation Setup](/hermes/skills/catalog/tamtom-gplay-cli-skills-setup)
- [Claude Android Ninja - Kotlin and Jetpack Compose Setup](/hermes/skills/catalog/drjacky-claude-android-ninja-setup)
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)
- [Android Agent Skills - Kotlin and Compose Setup](/hermes/skills/catalog/krutikjain-android-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the GPC CLI first and pin the version the skills reference before running any skill.
- Use gpc-preflight before every upload so policy violations are caught offline.
- Keep gpc-vitals-monitoring in CI so a bad rollout halts on crash and ANR thresholds.
- Rotate service account keys through gpc-security instead of hand-editing credentials.
- Scope the service account to the minimum Play permissions each workflow needs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
