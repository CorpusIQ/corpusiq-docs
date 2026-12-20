---
title: "iOS Code Audit Skill - Swift Codebase Audit Setup"
description: "jazzychad/ios-code-audit: 0.5K combined installs across 1 listing; a read-only skill that emits a cited CODE_AUDIT.md for iOS and macOS Swift."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jazzychad-ios-code-audit-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "ios", "swift", "code audit"]
---

# iOS Code Audit Skill - Setup Guide

**Source:** [jazzychad/ios-code-audit](https://www.skills.sh/jazzychad/ios-code-audit) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 41 stars, MIT license, `main` branch, last pushed 2026-05-21, a single skill at the repo root (`SKILL.md` with `references/agent-prompts.md` and `references/report-template.md`, 7 files).
**Category:** Code audit / iOS and macOS
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

iOS Code Audit is a single read-only agent skill by jazzychad that produces a navigable CODE_AUDIT.md for an iOS or macOS Swift project. It covers bugs, dead code, Swift concurrency issues, deprecated APIs, security, performance, and SwiftUI quality, with every finding cited to `path/to/file.swift:LINE`.

The skill never modifies code. It runs a 6-step workflow: scope the codebase, capture compiler warnings through the Xcode MCP server, run three parallel explore agents, delegate SwiftUI review to a separate expert skill, verify every Critical claim against the cited line, and synthesize a section-numbered report you can reference as issue IDs.

## Installation

Install the skill:

```bash
npx skills add https://github.com/jazzychad/ios-code-audit --skill ios-code-audit
```

Manual install clones it into the Claude skills directory:

```bash
git clone https://github.com/jazzychad/ios-code-audit ~/.claude/skills/ios-code-audit
```

Set up the two dependencies before running: enable the Xcode native MCP server (Apple's guide at developer.apple.com), and for SwiftUI projects install the swiftui-expert-skill:

```bash
npx skills add https://github.com/AvdLee/SwiftUI-Agent-Skill --skill swiftui-expert-skill
```

Restart your agent (or run `/skills` to refresh) and the skill appears as `ios-code-audit`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ios-code-audit | 511 | Produce a severity-graded CODE_AUDIT.md for an iOS or macOS Swift project, every finding cited to file:LINE. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A severity-graded audit is exactly the review you want before a refactor sprint, a major release, or an acquisition. The value here is the discipline: every Critical or High finding must cite an exact line, and every Critical claim is spot-verified by opening the cited file before it lands in the report. "Throughout the codebase" is rejected.

The report is built for triage, with an executive summary, quick wins, and section-numbered findings that survive edits, so section 5.4 stays a stable reference across issues and PRs. Severity is conservative: Critical means crash, data loss, memory corruption, or security exposure.

For a Hermes agent, the read-only contract is the point. The skill produces one deliverable and changes nothing, so you can run it against a codebase you do not want touched and hand the report to a teammate.

## Usage

| You say | What happens |
|---|---|
| "Run a code audit" | Scopes the repo and captures compiler warnings as canonical input. |
| "Comprehensive review of this codebase" | Runs the full 6-step workflow and writes CODE_AUDIT.md to the repo root. |
| "Find tech debt" | The three explore agents surface dead code, duplication, and refactor candidates. |
| "What should I clean up?" | Returns the executive summary and quick wins first. |
| "/ios-code-audit" | Invokes the skill explicitly against the current project. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jazzychad/ios-code-audit/main/SKILL.md | head -10
```

After installing, run the skill on a Swift project and confirm CODE_AUDIT.md is written to the repo root with section numbers and file:LINE citations. If a CLAUDE.md lists "do not edit" directories, the skill reads and excludes them automatically.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ios-code-audit | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. All three scanners return Pass. The skill is read-only and produces a single report file, so its surface area is small.

## Limitations

- Snapshot data, verified 2026-12-20: 511 combined installs across 1 indexed listing; 41 GitHub stars; MIT license; last pushed 2026-05-21. Counts drift over time.
- The skill overwrites any existing CODE_AUDIT.md; `git mv` a prior audit first to keep it.
- SwiftUI projects need the separate swiftui-expert-skill dependency, which is not bundled.
- Domain-specific algorithmic correctness is out of scope; only obvious issues are caught.
- There is no runtime profiling; the skill flags potential hot paths but does not run traces.

## Related

- [Cloudflare Security Audit Skill - Agent Code Auditing Setup](/hermes/skills/catalog/cloudflare-security-audit-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Enable the Xcode MCP server first so the concurrency and deprecation sections use canonical compiler warnings instead of noisier xcodebuild output.
- `git mv` any existing CODE_AUDIT.md before re-running, since the skill overwrites it.
- List "do not edit" directories in CLAUDE.md and the skill excludes them automatically.
- Reference findings as section 5.4 in issues and PRs; the stable section numbering survives edits.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
