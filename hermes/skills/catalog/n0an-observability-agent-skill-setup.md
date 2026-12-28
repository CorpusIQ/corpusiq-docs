---
title: "Observability Agent Skill - Swift Telemetry Setup"
description: "n0an/observability-agent-skill: 0.1K combined installs across 1 listing; Swift observability for logging, signposts, MetricKit and symbolication."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/n0an-observability-agent-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "swift", "observability", "metrickit", "ios"]
---

# Observability Agent Skill - Setup Guide

**Source:** [n0an/observability-agent-skill](https://www.skills.sh/n0an/observability-agent-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 10 stars, MIT license, `main` branch, last pushed 2026-12-05, single skill in `observability/SKILL.md` with 13 references, 20 files.
**Category:** Apple platform observability (unified logging, signposts, MetricKit, crash reporting, symbolication, production telemetry)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

n0an/observability-agent-skill is a single agent skill that helps coding agents write correct Swift observability code on Apple platforms. It covers unified logging that respects privacy and persistence, signpost instrumentation that shows up in Instruments, MetricKit metrics and diagnostics, crash reporting you can symbolicate, and production telemetry that does not misreport.

The skill targets a gap in model training data: many agents ship print statements, mark PII public, or break launch measurement because the Apple APIs changed across iOS versions. It distills Apple documentation, WWDC material and community practice into rules, decision trees and anti-pattern catches.

## Installation

Install the skill with npx:

```bash
npx skills add https://github.com/n0an/Observability-Agent-Skill --skill observability
```

skills.sh indexes the same skill as `npx skills add n0an/observability-agent-skill`. As a Claude Code plugin, run `/plugin install n0an/Observability-Agent-Skill`; for Gemini, use `gemini extensions install https://github.com/n0an/Observability-Agent-Skill.git --consent`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| observability | 100 | Write and review Swift observability: Logger and OSLog, signposts, MetricKit metrics and diagnostics, crash reports and symbolication. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Observability on Apple platforms is spread across frameworks that changed repeatedly: Logger replaced os_log, OSSignposter replaced os_signpost, OSLogStore opened the log store to apps, and MetricKit was rewritten as a Swift-native async API in iOS 27. Most model training data reflects the older shapes, so agents routinely generate code that fails in production.

This skill catches the anti-patterns before they ship: print statements instead of Logger, PII marked public, durations measured with log lines instead of signposts, MetricKit subscribed lazily or tested in the simulator, and a second crash reporter installed next to an existing one.

For a Hermes agent, the value is a decision tree that routes work to the right signal (log versus signpost versus field histogram versus diagnostic versus SDK) plus a symbolication reference so a crash report is actually readable, not just collected.

## Usage

| You say | What happens |
|---|---|
| "Replace print statements in SyncManager.swift with proper logging" | Loads observability and rewrites the file with Logger calls and privacy rules. |
| "Wire up MetricKit and export launch histograms" | Loads observability for MXMetricManager setup and payload handling. |
| "Why do my MetricKit payloads never arrive?" | Loads observability and diagnoses subscription timing and simulator testing. |
| "Add signposts to this slow function" | Loads observability for OSSignposter intervals that show up in Instruments. |
| "Symbolicate this crash report" | Loads observability for atos and dSYM or UUID matching recipes. |
| "Export logs for support" | Loads observability for a privacy-safe OSLogStore export. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/n0an/observability-agent-skill/main/observability/SKILL.md | head -8
```

After installing, trigger the skill with `/observability` in Claude Code or `$observability` in Codex, then check the SKILL.md frontmatter for the exact trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| observability | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 1 Warn and 0 Fail across the three scanners. The Warn cell lands on Snyk.

## Limitations

- Snapshot data, verified 2026-12-27: 100 combined installs across 1 indexed listing; 10 GitHub stars; MIT; last pushed 2026-12-05. Counts drift over time.
- It is a single skill, so the scope is Apple platform observability only; it carries nothing for server-side or non-Swift telemetry.
- The skill is documentation-only: it teaches correct patterns and catches anti-patterns but ships no SDK or instrumentation code.
- It targets iOS 14+ and Swift 5.9+; the iOS 27 MetricManager guidance may lag future SDK changes.

## Related

- [bitdrift Skills - Mobile Observability Agent Skills Setup](/hermes/skills/catalog/bitdriftlabs-bd-skills-setup)
- [Traceway - OpenTelemetry Observability Setup](/hermes/skills/catalog/tracewayapp-traceway-setup)
- [Oodle Agent Skills - Observability for Agents Setup](/hermes/skills/catalog/oodle-ai-agent-skills-setup)
- [Coralogix cx CLI - Observability Agent Skills Setup](/hermes/skills/catalog/coralogix-cx-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Trigger with `/observability` (Claude Code) or `$observability` (Codex) for a full or partial review.
- Name the signal: use signposts for durations, not timestamped log lines.
- Keep PII private by default and make only user-facing exports public.
- The skill is documentation-only; pair it with the current SDK docs before shipping new telemetry.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
