---
title: "Andreev Danila Skills - React Native Performance Setup"
description: "andreev-danila/skills: 1.0K combined installs across 2 listings; React Native Reanimated and Skia performance plus read-only subagent fan-out."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/andreev-danila-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "react native", "reanimated", "skia", "performance"]
---

# Andreev Danila Skills - Setup Guide

**Source:** [andreev-danila/skills](https://www.skills.sh/andreev-danila/skills) via skills.sh - 1.0K combined installs across 2 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 24 stars, no LICENSE file, `main` branch, last pushed 2026-12-29, two skill folders (`skills/fan-out/` and `skills/reanimated-skia-performance/`), 8 files.
**Category:** React Native performance and animation (Reanimated, Worklets, Skia v3 Graphite)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

andreev-danila/skills is a small repository of two agent skills: reanimated-skia-performance, for writing and reviewing high-performance React Native animations and 2D graphics, and fan-out, for exploring a question with parallel read-only subagents. skills.sh indexes two listings, but the second indexed name, ios-mcp-routing, has no matching directory in the current tree.

reanimated-skia-performance targets react-native-skia v3 (Graphite), react-native-reanimated 4.8+, and react-native-worklets 0.14+, with a short Skia v2 fallback note. The repository carries no LICENSE file.

## Installation

The GitHub README's quick install uses the `add-skill` CLI, and a manual option copies the desired skill folder:

```bash
npx add-skill https://github.com/andreev-danila/skills
```

For manual setup, copy the desired skill folder (for example `skills/reanimated-skia-performance/`) into your Codex or Claude skills directory. The skills.sh listing command is `npx skills add andreev-danila/skills`; the GitHub README carries no `npx skills add` line.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| reanimated-skia-performance | 1,044 | Write and review high-performance React Native animations and 2D graphics with reanimated, worklets and Skia v3 Graphite, and diagnose animation jank. |
| ios-mcp-routing | 5 | Indexed by skills.sh but has no matching directory in the current tree; the GitHub README does not describe it. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

React Native performance is easy to regress and hard to diagnose: JS/UI thread stalls, per-frame allocations, and GPU bottlenecks show up as jank users feel but agents rarely pin down. reanimated-skia-performance packages the tuning knowledge (shared value children, worklets bundle mode, Skia v3 Graphite threading, immutable PathBuilder) as reference-backed guidance an agent applies during code review, so a Hermes agent can flag a jank source and suggest the fix instead of just reformatting code.

fan-out is the complementary tool for unfamiliar territory: it dispatches cheap, read-only subagents across disjoint angles (bugs, planning, audits, performance questions) on the same provider, then synthesizes the result in the main thread. The repository is small, with no LICENSE file, so treat it as copyright-holder default and review the references before relying on it.

## Usage

| You say | What happens |
|---|---|
| "Why is my animation janky?" | reanimated-skia-performance diagnoses JS/UI thread stalls, New Architecture commits and GPU/Graphite bottlenecks. |
| "Write a spring transition" | reanimated-skia-performance applies the reanimated 4.8+ spring and timing transition patterns. |
| "Draw a Skia shader" | reanimated-skia-performance covers SkSL shaders and animated shader uniforms on Skia v3 Graphite. |
| "Explore this unfamiliar repo" | fan-out dispatches parallel read-only subagents along bugs, planning and audit tracks. |
| "Set up my skills directory" | follow the manual copy step to drop the desired skill folder into the Codex or Claude skills directory. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/andreev-danila/skills/main/skills/reanimated-skia-performance/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/andreev-danila/skills/main/skills/fan-out/SKILL.md | head -8
```

After installing, share the whole `skills/reanimated-skia-performance/` folder including `references/`, which carries the tuning and checklist details.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| reanimated-skia-performance | Pass | Pass | Pass |
| ios-mcp-routing | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings, with 5 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn sits on Snyk for ios-mcp-routing, a listing with no matching directory in the current tree.

## Limitations

- Snapshot data, verified 2026-12-31: 1,049 combined installs across 2 indexed listings; 24 GitHub stars; no LICENSE file; last pushed 2026-12-29. Counts drift over time.
- ios-mcp-routing is indexed by skills.sh but has no matching directory in the current tree; fan-out is in the tree but not indexed.
- The repository carries no LICENSE file, so reuse terms default to the copyright holder rather than a stated license.
- Only reanimated-skia-performance has a skill description in the index; fan-out is documented in the GitHub README.
- reanimated-skia-performance targets specific library versions (Skia v3 Graphite, reanimated 4.8+, worklets 0.14+), so older setups may need the Skia v2 fallback note.

## Related

- [Software Mansion Skills - React Native Suite Setup](/hermes/skills/catalog/software-mansion-skills-setup)
- [Margelo React Native Skills - Native Modules Setup](/hermes/skills/catalog/margelo-react-native-skills-setup)
- [Callstack Agent Skills - React Native Skill Suite Setup](/hermes/skills/catalog/callstackincubator-agent-skills-setup)
- [iOS Performance Agent Skills - Review and Diagnose Setup](/hermes/skills/catalog/livsy90-ios-performance-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Share the whole `skills/reanimated-skia-performance/` folder including `references/`; the references hold the tuning and checklist detail.
- For fan-out, stay on the current chat's provider and pick its cheaper capable model, not the flagship.
- Spot-check fan-out claims before reporting; the main agent must verify key findings.
- Use fan-out only when one or two direct reads or searches would not settle the question.
- Pin the versions the skill targets (Skia v3, reanimated 4.8+, worklets 0.14+) before adopting its guidance on older stacks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
