---
title: "iOS Performance Agent Skills - Review and Diagnose Setup"
description: "livsy90/ios-performance-agent-skills: 0.9K combined installs across 6 listings; review, diagnose and improve iOS app performance."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/livsy90-ios-performance-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "ios", "swift", "performance"]
---

# iOS Performance Agent Skills - Setup Guide

**Source:** [livsy90/ios-performance-agent-skills](https://www.skills.sh/livsy90/ios-performance-agent-skills) via skills.sh - 0.9K combined installs across 6 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 125 stars, MIT license, `main` branch, last pushed 2026-07-12, 6 skills each in a top-level directory with its own `references/` (65 files).
**Category:** iOS development / performance
**Quality Tier:** 🟢 Green. 6 of 6 sampled skills, 3 scanners each: 18 Pass, 0 Warn, 0 Fail.

livsy90/ios-performance-agent-skills is a collection of AI-agent skills for reviewing, diagnosing and improving performance in iOS applications. Each skill gives an agent a structured mental model for one performance concern: what to inspect, what to avoid assuming, which trade-offs matter, and when measurement is required.

The six skills partition the space cleanly: launch, perceived performance, profiling and measurement, Swift runtime costs, Swift Concurrency, and SwiftUI rendering. Each carries explicit scope boundaries telling the agent when not to use it, so the right skill gets picked instead of one skill overreaching.

## Installation

Install the whole bundle with one command:

```bash
npx skills add Livsy90/iOS-Performance-Agent-Skills --all
```

Or install only the skills you want:

```bash
npx skills add Livsy90/iOS-Performance-Agent-Skills --skill ios-launch-performance --skill swiftui-performance
```

Claude Code can install the bundle directly as a plugin:

```bash
/plugin install Livsy90/iOS-Performance-Agent-Skills
```

The CLI asks which agents to register with and whether to install per-project or globally. Note the README writes the source as `Livsy90/iOS-Performance-Agent-Skills`; the skills.sh listing is lowercase `livsy90/ios-performance-agent-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ios-launch-performance | 147 | App startup and launch-time regressions, pre-main work and first-frame readiness. |
| swiftui-performance | 144 | SwiftUI identity, state, body cost and update behavior. |
| ios-performance-profiling | 143 | Instruments, signposts, XCTest metrics and trace interpretation. |
| swift-runtime-performance | 140 | Runtime costs: allocation, ARC, dispatch, existentials and SIL. |
| swift-concurrency-performance | 140 | Task explosions, actor hopping, MainActor and cancellation. |
| ios-perceived-performance | 139 | Loading states, first feedback, progressive rendering and optimistic updates. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Performance work is exactly where an agent hallucinates fixes without data, and this suite is built to stop that: every skill is measurement-first, telling the agent when a profiler, signpost or MetricKit signal is required before a change. The six-way split also matters, because a launch regression, a SwiftUI render loop and a concurrency bottleneck are different problems with different tools.

For Hermes builders the transferable idea is the scope discipline. Each skill ends with an explicit "do not use this for" clause that routes the task to the right sibling, which keeps an agent from applying a general fix where a specialist is needed. The reference folders per skill give the agent citable, topic-specific detail instead of one flat prompt.

## Usage

| You say | What happens |
|---|---|
| "Why is my app slow to launch?" | ios-launch-performance analyzes dyld, pre-main work, SDK init and first frame. |
| "Find the SwiftUI render loop" | swiftui-performance checks identity, state scope and body cost. |
| "Profile this hang" | ios-performance-profiling selects Instruments, signposts and XCTest metrics. |
| "Reduce ARC and allocation churn" | swift-runtime-performance covers allocation, ownership and dispatch. |
| "Fix the MainActor bottleneck" | swift-concurrency-performance covers actor hopping, task groups and cancellation. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/livsy90/ios-performance-agent-skills/main/ios-launch-performance/SKILL.md | head -20
```

After installing, confirm the six skill directories are present in your agent's skills folder, then ask a performance question to confirm the matching skill loads.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ios-launch-performance | Pass | Pass | Pass |
| swiftui-performance | Pass | Pass | Pass |
| ios-performance-profiling | Pass | Pass | Pass |
| swift-runtime-performance | Pass | Pass | Pass |
| swift-concurrency-performance | Pass | Pass | Pass |
| ios-perceived-performance | Pass | Pass | Pass |

The sample covers all 6 indexed listings, and every skill carries a clean Pass across all three scanners. This is a strong starting posture, but re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 853 combined installs across 6 indexed listings; 125 GitHub stars; MIT license; last pushed 2026-07-12. Counts drift over time.
- The README writes the source name in mixed case (Livsy90/iOS-Performance-Agent-Skills) while skills.sh lists it lowercase.
- The skills are guidance files for code review and investigation; they do not include profiling tools themselves.
- Each skill has explicit scope boundaries and will refuse tasks outside its concern, routing them to a sibling instead.

## Related

- [Swift iOS Skills - iOS 26 and SwiftUI Suite Setup](/hermes/skills/catalog/dpearson-swift-ios-skills-setup)
- [MobileBuildMCP - iOS and macOS Build Suite Setup](/hermes/skills/catalog/mobilebuildmcp-setup)
- [Xcode Build Optimization - iOS Build Performance Setup](/hermes/skills/catalog/xcode-build-optimization-setup)
- [5dive Skills - Knowledge Compile and Dev Loop Setup](/hermes/skills/catalog/5dive-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you need with `--skill` to keep the agent's context lean.
- Let each skill's "do not use for" clause route the task instead of forcing one skill to cover everything.
- Use ios-performance-profiling to pick and interpret the tool before the domain skill digs in.
- Keep the measurement step: the skills assume a profiler or MetricKit signal exists before a fix is proposed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
