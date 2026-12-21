---
title: "Scandit Skills - Data Capture SDK Agent Setup"
description: "scandit/skills: 3.6K combined installs across 92 listings; integrate the Scandit Data Capture SDK for barcode, ID and label scanning."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/scandit-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "barcode scanning", "computer vision", "sdk integration"]
---

# Scandit Skills - Setup Guide

**Source:** [scandit/skills](https://www.skills.sh/scandit/skills) via skills.sh - 3.6K combined installs across 92 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 22 stars, Apache-2.0 license, `dist` branch, last pushed 2026-11-24, skills at `skills/<name>/SKILL.md` with a `references/` folder per skill (349 files).
**Category:** Barcode scanning / computer vision SDK integration
**Quality Tier:** 🟠 Orange. 20 of 92 sampled skills, 3 scanners each: 41 Pass, 1 Warn, 18 Fail.

Scandit publishes agent skills for integrating the Scandit Data Capture SDK. Each skill is specific to one product and one framework (SparkScan iOS, Barcode Capture web, MatrixScan AR Android, and so on), and bundles the recommended integration code, setup, permission and license-key wiring, customization recipes, and migration guidance, all grounded in Scandit's own documentation.

The 92 indexed listings span the full product line: SparkScan and Barcode Capture for single-barcode scanning, MatrixScan (AR, Batch, Count, Find and Pick) for multi-barcode workflows, Smart Label Capture, ID Capture, ID Bolt, Parser and the Linux SDK, across native (Android, iOS), cross-platform (.NET MAUI, Flutter, React Native, Kotlin Multiplatform) and web/hybrid (web, Cordova, Capacitor) targets. A product-selection advisor skill, data-capture-sdk, asks about your workflow and hands off to the matching implementation skill.

## Installation

The README's one-command install pulls every skill into whichever coding agents it detects:

```bash
npx plugins@1.3.4 add scandit/skills
```

Re-run the same command to pull updates. To install a single skill, copy just that one into your agent's skills directory from the project root:

```bash
npx --yes skills@1.7.0 add scandit/skills --skill barcode-capture-rn --agent claude-code --copy -y
```

The README carries no plain `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add scandit/skills
```

The skills write the integration but do not provision the license key by themselves. Connect the Scandit MCP server alongside the skills (over HTTP transport) so each implementation skill can fetch a trial key and write it into your app's license-key call, showing only a masked preview in chat. Keys provisioned this way are trials only, and the MCP auth is browser-based, so it does not work headless or in CI; every skill falls back to the dashboard flow.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| data-capture-sdk | 93 | Product-selection advisor that recommends the right Scandit product and hands off to the implementation skill. |
| barcode-capture-web | 68 | Low-level single-barcode scanning in web apps (BarcodeCapture plus DataCaptureView), without the SparkScan UI. |
| sparkscan-web | 62 | SparkScan pre-built scanning UI in web and React/Vite/Next.js apps. |
| sparkscan-ios | 62 | SparkScan pre-built scanning UI in native iOS (Swift) projects. |
| label-capture-web | 60 | Smart Label Capture in web apps: extract price, expiry, lot and weight fields from a label in one scan. |
| label-capture-rn | 60 | Smart Label Capture in React Native projects. |
| barcode-capture-rn | 60 | Low-level single-barcode scanning in React Native projects. |
| barcode-capture-android | 59 | Low-level single-barcode scanning in native Android (Kotlin/Java) projects. |
| sparkscan-android | 57 | SparkScan pre-built scanning UI in native Android projects. |
| matrixscan-ar-android | 57 | MatrixScan AR multi-barcode scanning with AR highlights and annotations in Android. |
| matrixscan-ar-web | 55 | MatrixScan AR multi-barcode scanning with AR overlays in web apps. |
| label-capture-android | 55 | Smart Label Capture in native Android projects. |
| matrixscan-batch-rn | 53 | MatrixScan Batch tracking and scanning of many barcodes at once in React Native. |
| matrixscan-batch-android | 53 | MatrixScan Batch tracking and scanning of many barcodes at once in Android. |
| matrixscan-ar-rn | 53 | MatrixScan AR multi-barcode scanning with AR highlights in React Native. |
| sparkscan-rn | 51 | SparkScan pre-built scanning UI in React Native projects. |
| matrixscan-batch-web | 51 | MatrixScan Batch tracking and scanning of many barcodes at once in web apps. |

The remaining 75 indexed listings range from 1 to 50 installs.

## Why This Matters for Hermes Agents

Barcode scanning integrations share the same failure points: framework-specific setup, permissions, license-key wiring, and version migrations that break silently. Scandit packages each of those as a product-plus-framework skill, so an agent no longer reconstructs integration code from memory or pastes docs snippets.

The advisor-plus-implementer split matters for routing. data-capture-sdk interviews the user about the workflow and recommends the right product, then hands off to the specific skill for the platform. An agent that starts there avoids building the wrong scanning mode for the job.

The migration coverage is a real time saver: Barcode Capture, SparkScan and MatrixScan Batch skills carry SDK version deltas (v6 to v8 for the web and native products) plus guidance for replacing third-party scanners such as ZXing, ML Kit and html5-qrcode. A single skill covers both first integration and later upgrade work.

## Usage

| You say | What happens |
|---|---|
| "I need to scan barcodes in a warehouse picking app, which product do I use?" | Loads data-capture-sdk, asks about the workflow, then hands off to the matching implementation skill. |
| "Add a barcode scanner to the home screen of my iOS app" | Loads sparkscan-ios and wires the pre-built SparkScan UI into the project. |
| "Capture the expiry date and lot number from these pharmacy labels" | Loads label-capture-web and configures barcode plus text fields with regex patterns. |
| "Migrate this Android app from the Scandit SDK v6 API to v8" | Loads barcode-capture-android and applies the version deltas. |
| "Replace our third-party barcode scanner with SparkScan" | Loads the SparkScan skill for the platform and swaps in the pre-built UI. |
| "Track and scan every barcode in this shelf image at once" | Loads a MatrixScan skill (Batch or AR) for the platform and configures multi-barcode tracking. |

## Verification

Confirm the advisor and one implementation skill exist on the `dist` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/scandit/skills/dist/skills/data-capture-sdk/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/scandit/skills/dist/skills/sparkscan-web/SKILL.md | head -8
```

After installing, ask the agent to describe your workflow and confirm data-capture-sdk routes to the right product before any integration code is written.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| data-capture-sdk | Pass | Pass | Warn |
| barcode-capture-web | Pass | Pass | Fail |
| sparkscan-web | Pass | Pass | Fail |
| sparkscan-ios | Pass | Pass | Fail |
| label-capture-web | Pass | Pass | Fail |
| label-capture-rn | Pass | Pass | Fail |
| barcode-capture-rn | Pass | Pass | Fail |
| barcode-capture-android | Pass | Pass | Fail |
| sparkscan-android | Pass | Pass | Fail |
| matrixscan-ar-android | Pass | Pass | Fail |
| matrixscan-ar-web | Pass | Pass | Fail |
| label-capture-android | Pass | Pass | Fail |
| matrixscan-batch-rn | Pass | Pass | Fail |
| matrixscan-batch-android | Pass | Pass | Fail |
| matrixscan-ar-rn | Pass | Pass | Fail |
| sparkscan-rn | Pass | Pass | Fail |
| matrixscan-batch-web | Pass | Pass | Fail |
| matrixscan-count-rn | Pass | Pass | Fail |
| label-capture-ios | Pass | Pass | Fail |
| matrixscan-ar-annotation-ios | Pass | Pass | Pass |

The sample covers 20 of 92 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket scanners; on Snyk, 18 carry a Fail, one a Warn (data-capture-sdk) and one a Pass (matrixscan-ar-annotation-ios). The Snyk Fails warrant a review of each skill's integration and migration references before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 3,562 combined installs across 92 indexed listings; 22 GitHub stars; Apache-2.0 license; last pushed 2026-11-24. Counts drift over time.
- The install index (92 listings) is larger than the README's stated roster of "all 87 skills"; the `skills/` tree is the source of truth for what actually ships.
- The quality tier sample covers 20 of 92 listings; the other 72 carry no skills.sh verdicts in this sample.
- The repo's default branch is `dist`, an install-only copy that CI regenerates from `main`; development and pull requests target `main`, not `dist`.
- License keys are trial-only when provisioned by the MCP server, and the MCP auth is browser-based, so it does not work headless or in CI.
- The skills are specific to the Scandit Data Capture SDK; they do not replace Scandit's own documentation, pricing decisions or product support.

## Related

- [Microsoft Aspire Skills - .NET AppHost Agent Setup](/hermes/skills/catalog/aspire-skills-setup)
- [Awesome Android Agent Skills - Compose and Kotlin Setup](/hermes/skills/catalog/awesome-android-agent-skills-setup)
- [Cloudflare Security Audit Skill - Agent Code Auditing Setup](/hermes/skills/catalog/cloudflare-security-audit-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with data-capture-sdk for any new workflow; it asks the questions and hands off to the right skill for the platform.
- Read the skill's `references/integration.md` before asking for changes; the skill treats it as the source of truth for setup and permissions.
- Use the migration skills before upgrading the SDK version; they carry the v6 to v8 deltas per product.
- Keep non-trial license keys out of version control; the key ends up as a literal in source code.
- Re-run `npx plugins@1.3.4 add scandit/skills` to pull the latest skills instead of editing the installed copies.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
