---
title: "Flutter Claude Skills - Testing and Security Setup"
description: "harishwarrior/flutter-claude-skills: 1.1K combined installs across 3 indexed listings; Flutter testing and OWASP mobile security skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/harishwarrior-flutter-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "testing", "security"]
---

# Flutter Claude Skills - Setup Guide

**Source:** [harishwarrior/flutter-claude-skills](https://www.skills.sh/harishwarrior/flutter-claude-skills) via skills.sh - 1.1K combined installs across 3 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [harishwarrior/flutter-claude-skills](https://github.com/harishwarrior/flutter-claude-skills), 72 stars, MIT license, branch main, last pushed 2026-10-31, not archived. Three skills live at the repository root as <name>/SKILL.md with per-skill reference files and four Python scanner scripts under owasp-mobile-security-checker/scripts/.

**Category:** Flutter testing and OWASP mobile security for Claude Code and compatible agents.

**Quality Tier:** 🟢 Green. 9 Pass, 0 Warn, 0 Fail across 3 sampled skills; every sampled listing passes all three auditors.

harishwarrior/flutter-claude-skills is a collection of three model-invoked Claude Code skills for Flutter development, focused on testing and security. flutter-tester covers unit, widget, and integration tests with Riverpod, Mockito, and Given-When-Then patterns; owasp-mobile-security-checker maps the OWASP Mobile Top 10 (2024) to four Python scanners and manual analysis guidance; mobile-toolchain-unifier audits and unifies Android, Flutter, and iOS toolchains to reclaim disk and slim emulators.

The skills are model-invoked rather than explicitly called, so an agent activates the relevant one when the request matches its description.

## Installation

Install globally across projects:

```bash
npx skills add Harishwarrior/flutter-claude-skills
```

Install for the current project only:

```bash
npx skills add Harishwarrior/flutter-claude-skills --agent claude-code
```

Manual install to the personal skills directory:

```bash
cd ~/.claude/skills/
git clone https://github.com/Harishwarrior/flutter-claude-skills.git
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| owasp-mobile-security-checker | 549 | OWASP Mobile Top 10 (2024) security audits with four Python scanners and remediation guidance. |
| flutter-tester | 470 | Unit, widget, integration, Riverpod, and Mockito testing guidance for Flutter projects. |

The remaining 1 indexed listing is mobile-toolchain-unifier (39 installs), auditing and unifying Android, Flutter, and iOS toolchains to reclaim disk and slim emulators.

## Why This Matters for Hermes Agents

Flutter testing is easy to get wrong in the details: widget tests need screen-size setup and key usage, async and stream tests need deterministic patterns, and Riverpod state needs its own harness. This collection gives an agent those patterns as reference-backed guidance instead of model memory, with a quick-reference table mapping scenarios to patterns and a common-mistakes guide.

The OWASP skill turns a security request into runnable work: four Python scripts scan for hardcoded secrets, dependency issues, network misconfiguration, and insecure storage, while the manual checklist covers the six categories that cannot be automated. Severity-based reporting keeps the output prioritized.

The toolchain unifier is the niche entry: it consolidates fragmented NDKs, SDK platforms, Gradle distributions, Flutter SDKs, and Java daemons onto modern LTS targets and trims emulator bloatware, reclaiming tens of gigabytes of disk. All three skills are model-invoked, so an agent routes to the right one from a natural-language request.

## Usage

| You say | What happens |
|---|---|
| Help me write widget tests for my LoginScreen | flutter-tester loads widget testing patterns for interaction and keys. |
| Create unit tests for my UserRepository | flutter-tester applies repository layer patterns and Mockito mocking. |
| How should I test Riverpod providers | flutter-tester provides Riverpod testing patterns. |
| Check my Flutter app for hardcoded secrets | owasp-mobile-security-checker runs scan_hardcoded_secrets.py. |
| Scan my dependencies for vulnerabilities | owasp-mobile-security-checker runs check_dependencies.py. |
| Verify my app uses HTTPS and certificate pinning | owasp-mobile-security-checker runs check_network_security.py. |
| Clean up my Android SDKs and emulators | mobile-toolchain-unifier audits and unifies the toolchain and slims emulators. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/harishwarrior/flutter-claude-skills/main/owasp-mobile-security-checker/SKILL.md | head -20
```

The SKILL.md path resolves (HTTP 200). After installing, confirm the skills landed in the personal skills directory:

```bash
ls ~/.claude/skills/flutter-claude-skills
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| owasp-mobile-security-checker | Pass | Pass | Pass |
| flutter-tester | Pass | Pass | Pass |
| mobile-toolchain-unifier | Pass | Pass | Pass |

All 3 sampled listings carry real verdicts and pass all three auditors.

## Limitations

- Snapshot data, verified 2026-12-10: 1,058 combined installs across 3 indexed listings; 72 GitHub stars; MIT license; last pushed 2026-10-31. Counts drift over time.
- The OWASP scanner scripts require Python 3.7+ and run locally against your project; the skill is scoped to Flutter and mobile apps, not web or backend work, and is not a substitute for professional pentesting.
- mobile-toolchain-unifier is the lightest listing and makes destructive toolchain changes, uninstalling NDKs and slimming emulators; review before running unattended.
- The collection is documented and tested for Claude Code specifically; other agents need the skills.sh installer path or a manual clone.
- Security verdicts are sampled on 3 of 3 listings; re-check the security pages on skills.sh before production use.

## Related

- [Flutter Skills - Complete Flutter and Dart Delivery Setup](/hermes/skills/catalog/thienqo-flutter-skills-setup)
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)
- [Android Agent Skills - Kotlin and Compose Setup](/hermes/skills/catalog/krutikjain-android-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the OWASP scanners from the project root so they scan the right tree, and read the JSON results they write back.
- Keep the personal skills install if you want the skills available across every project; use the project-scoped install for team sharing.
- Let model-invoked routing work: describe the problem naturally and the agent picks flutter-tester or owasp-mobile-security-checker on its own.
- Treat mobile-toolchain-unifier as a supervised maintenance skill, not a background job, since it uninstalls and reconfigures toolchains.
- Commit the .claude/skills directory to git for team use so members get the skills on pull.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
