---
title: "Juparave Dotfiles - Flutter Riverpod Expert Setup"
description: "juparave/dotfiles: 1.3K combined installs across 7 listings; a personal dotfiles repo whose top skill is Flutter Riverpod expert guidance."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/juparave-dotfiles-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "riverpod", "dotfiles"]
---

# Juparave Dotfiles - Setup Guide

**Source:** [juparave/dotfiles](https://www.skills.sh/juparave/dotfiles) via skills.sh - 1.3K combined installs across 7 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 1 star, no LICENSE file (GitHub API reports None), `main` branch, last pushed 2026-10-25, a personal dotfiles repo whose skills live under `.claude/skills/<name>/SKILL.md`
**Category:** Flutter state management / personal dotfiles
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 18 Pass, 3 Warn, 0 Fail.

`juparave/dotfiles` is a personal dotfiles repository whose indexed skills center on a single standout: flutter-riverpod-expert, which carries 1,214 of the suite's 1,276 installs. The rest of the indexed skills (12 to 10 installs each) are a small collection of general-purpose helpers: Karpathy-style coding guidelines, Stripe integration, skill creation, GitHub issue viewing, frontend design, and diagram rendering.

The repo has no README and no LICENSE file, and only one star, so treat it as a personal collection rather than a maintained suite. Facts below come from the pack metadata and the skill descriptions; there is no README install section.

## Installation

The repo ships no README install section. The skills CLI generic install pulls from the skills.sh index:

```bash
npx skills add juparave/dotfiles
```

Or clone the repo and copy the skill you want into your Claude Code skills directory (skills live at `.claude/skills/<name>/`):

```bash
git clone https://github.com/juparave/dotfiles.git
cp -r dotfiles/.claude/skills/flutter-riverpod-expert ~/.claude/skills/
```

Note that this is a dotfiles repo, so the skills sit alongside editor and shell config rather than in a dedicated skills tree.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| flutter-riverpod-expert | 1,214 | Expert Flutter Riverpod guidance: AsyncNotifier patterns, codegen, provider types and anti-patterns. |
| karpathy-guidelines | 12 | Behavioral guidelines to reduce common LLM coding mistakes. |
| stripe-integration | 10 | Implement Stripe checkout, subscriptions and webhooks with PCI-compliant flows. |
| skill-creator | 10 | Create, modify and benchmark skills with eval tooling. |
| gh-issue-view | 10 | Read GitHub issues and PRs via the gh CLI, avoiding a Projects deprecation error. |
| frontend-design | 10 | Build distinctive, production-grade frontend interfaces that avoid generic AI aesthetics. |
| diagram | 10 | Render a visual diagram or HTML preview using Snip. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

The suite is really one skill: flutter-riverpod-expert is a dense, opinionated reference for Riverpod state management in 2025, covering codegen with `@riverpod`, AsyncNotifierProvider, repository architecture, autoDispose, and the anti-patterns to avoid. For a Hermes agent doing Flutter work, that is a shortcut to convention-correct state management without re-deriving the patterns.

The skill is grounded in concrete examples, including pubspec dependency sets for Riverpod 3.x versus 2.x, the `riverpod_lint` plugin wiring, and a full three-layer repository architecture, which makes it actionable rather than abstract.

The remaining skills are small but useful: karpathy-guidelines applies well-known behavioral rules for surgical code changes, and gh-issue-view wraps the gh CLI to dodge a GitHub Projects deprecation failure that causes exit code 1.

## Usage

| You say | What happens |
|---|---|
| "Set up Riverpod state management" | flutter-riverpod-expert recommends codegen with @riverpod and AsyncNotifierProvider. |
| "My provider rebuilds too much" | The skill suggests ref.select() to scope rebuilds to the fields you need. |
| "Add Stripe subscriptions" | stripe-integration covers checkout, subscriptions and webhooks. |
| "Look at issue 18" | gh-issue-view reads the issue via the gh CLI, avoiding the Projects deprecation error. |
| "Create a new skill" | skill-creator scaffolds the skill and can benchmark it with its eval tooling. |
| "Draw an architecture diagram" | diagram renders a visual or HTML preview via Snip. |

## Verification

Probe the skills before installing. The flutter-riverpod-expert and diagram skills both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/juparave/dotfiles/main/.claude/skills/flutter-riverpod-expert/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/juparave/dotfiles/main/.claude/skills/diagram/SKILL.md | head -12
```

Skills live under `.claude/skills/<name>/SKILL.md`. There is no README to fetch, so confirm each skill exists in the current tree before copying it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| flutter-riverpod-expert | Pass | Pass | Pass |
| karpathy-guidelines | Pass | Pass | Pass |
| stripe-integration | Pass | Pass | Warn |
| skill-creator | Pass | Warn | Pass |
| gh-issue-view | Pass | Pass | Warn |
| frontend-design | Pass | Pass | Pass |
| diagram | Pass | Pass | Pass |

The sample covers 7 of 7 indexed listings. Three Warns appear across the sample: stripe-integration and gh-issue-view carry a Snyk Warn, and skill-creator a Socket Warn; nothing fails.

## Limitations

- Snapshot data, verified 2026-12-15: 1,276 combined installs across 7 indexed listings; 1 GitHub star; no LICENSE file; last pushed 2026-10-25. Counts drift over time.
- The repo has no README and no LICENSE file, so licensing is unclear and there is no documented install or usage guidance.
- One skill, flutter-riverpod-expert, accounts for 1,214 of the 1,276 installs; the other six are small helpers.
- The repo is a personal dotfiles collection, not a maintained suite, so behavior may change or drift without notice.
- The skills sit inside a dotfiles tree alongside shell and editor config, so installing them clones a lot of unrelated personal configuration.

## Related

- [Flutter Skills - Reusable Flutter Engineering Skills](/hermes/skills/catalog/flutter-skills-setup)
- [VGV AI Flutter Plugin - Flutter and Dart Skills Setup](/hermes/skills/catalog/vgv-ai-flutter-plugin-setup)
- [Flutter Skills - Complete Flutter and Dart Delivery Setup](/hermes/skills/catalog/thienqo-flutter-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- This is a dotfiles repo, so copy only the `.claude/skills/<name>/` directory you want rather than the whole clone.
- For Flutter work, the flutter-riverpod-expert skill alone justifies the install; the other six are incidental helpers.
- Prefer Riverpod 3.x codegen (`@riverpod`, riverpod_generator) and AsyncNotifierProvider over FutureProvider/StreamProvider.
- Register `riverpod_lint` in analysis_options.yaml rather than adding custom_lint, since riverpod_lint 3.x dropped that dependency.
- There is no LICENSE file, so do not redistribute the skill contents without checking with the author first.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
