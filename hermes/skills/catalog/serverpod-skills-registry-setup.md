---
title: "Serverpod Skills Registry - Riverpod and shadcn/ui Setup"
description: "serverpod/skills-registry on skills.sh: 3.0K combined installs across 61 listings; Riverpod and shadcn/ui skills for Dart and Flutter coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/serverpod-skills-registry-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "dart", "riverpod", "shadcn-ui"]
---

# Serverpod Skills Registry - Setup Guide

**Source:** [serverpod/skills-registry](https://www.skills.sh/serverpod/skills-registry) via skills.sh - 3.0K combined installs across 61 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [serverpod/skills-registry](https://github.com/serverpod/skills-registry), 10 stars, BSD-3-Clause license, branch main, last pushed 2026-03-07, not archived. Skills live one directory per Dart package under skills/riverpod/<name>/SKILL.md and skills/shadcn_ui/<name>/SKILL.md, plus a .cursor/skills/skill-creator scaffold.

**Category:** Riverpod and shadcn/ui skills for Dart and Flutter agents.

**Quality Tier:** 🟢 Green. All 8 sampled skills pass all three auditors (8 of 61 listings sampled).

serverpod/skills-registry is a curated collection of agent skills for popular Dart and Flutter packages that do not ship their own skills. It exists to complement the skills CLI from pub.dev, which installs skills from your pub dependencies: many widely used packages, such as Riverpod and flutter-shadcn-ui, do not bundle skills, so this registry fills the gap with context-aware guidance.

The collection splits into three groups: 23 Riverpod skills covering state management from first setup through testing, 37 shadcn_ui skills with one listing per component of the shadcn/ui port for Flutter, and a skill-creator scaffold for authoring new skills. Skills are placed in directories named after the Dart package, with each skill name prefixed by its package.

## Installation

The repository README documents the skills CLI from pub.dev, which installs skills from your pub dependencies:

```bash
skills get
```

It does not document a per-skill install path for this registry. To install the skills through skills.sh, use the generic skills.sh installer form:

```bash
npx skills add serverpod/skills-registry --all -g
```

Or add selected skills only:

```bash
npx skills add serverpod/skills-registry --skill riverpod-providers
npx skills add serverpod/skills-registry --skill shadcn_ui-getting-started
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| riverpod-providers | 139 | Declaring and using Riverpod providers: Provider, FutureProvider, StreamProvider and NotifierProvider. |
| riverpod-codegen-and-hooks | 130 | Riverpod code generation with @riverpod and riverpod_generator, plus flutter_hooks integration. |
| riverpod-testing | 117 | Testing Riverpod providers and widgets with ProviderContainer, overrides and widget tests. |
| riverpod-consumers | 116 | Reading and watching providers in widgets via Consumer, ConsumerWidget and ConsumerStatefulWidget. |
| riverpod-getting-started | 101 | Installing Riverpod, wrapping the app in ProviderScope and running a first provider. |

The remaining 56 indexed listings range from 10 to 99 installs.

## Why This Matters for Hermes Agents

The collection solves a real routing problem for Flutter work: Riverpod state management spans providers, code generation, testing and widget consumption, and each topic lives in its own skill with its own references. An agent pointed at a Flutter project gets framework-specific skills rather than a single oversized one, so it can switch between declaring a provider and testing it without losing context. The shadcn_ui group mirrors the component library one directory per component, which gives an agent a deterministic reference for any widget it is asked to build. Because each skill is prefixed by its package name, an agent can also disambiguate between Riverpod and shadcn_ui guidance unambiguously. The skill-creator scaffold documents the authoring loop, so teams can extend the registry for their own Dart packages. The main caveat is low traffic on the shadcn_ui tail, so the component skills are worth reviewing before production reliance.

## Usage

| You say | What happens |
|---|---|
| Set up Riverpod in my Flutter app | riverpod-getting-started loads the install, ProviderScope and first-provider steps. |
| Add a provider for my data | riverpod-providers loads the provider types and Notifier patterns. |
| Read this provider in a widget | riverpod-consumers loads the Consumer and ConsumerWidget patterns. |
| Use codegen instead of hand-written providers | riverpod-codegen-and-hooks loads the @riverpod and hooks_riverpod guidance. |
| Test my Riverpod logic | riverpod-testing loads ProviderContainer, overrides and widget-test patterns. |
| Build a shadcn/ui card for my app | shadcn_ui-card and the other component skills load the per-component reference. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/serverpod/skills-registry/main/skills/riverpod/riverpod-providers/SKILL.md | head -20
```

The SKILL.md fetch returned HTTP 200. After install, confirm the skills landed with:

```bash
ls ~/.claude/skills | grep -E "riverpod|shadcn"
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| riverpod-providers | Pass | Pass | Pass |
| riverpod-codegen-and-hooks | Pass | Pass | Pass |
| riverpod-testing | Pass | Pass | Pass |
| riverpod-consumers | Pass | Pass | Pass |
| riverpod-getting-started | Pass | Pass | Pass |
| riverpod-auto-dispose | Pass | Pass | Pass |
| riverpod-faq-and-practices | Pass | Pass | Pass |
| riverpod-family | Pass | Pass | Pass |

All 8 sampled listings carry real verdicts and pass all three auditors. 8 of 61 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-10: 2,963 combined installs across 61 indexed listings; 10 GitHub stars; BSD-3-Clause; last pushed 2026-03-07. Counts drift over time.
- The five above-threshold listings are all Riverpod skills; the 37 shadcn_ui component skills each sit between 22 and 26 installs, so the component coverage is broad but low traffic.
- The README frames the repo around the pub.dev skills CLI, not a per-skill install path, so skills.sh installation uses the generic npx form.
- Security verdicts are sampled on 8 of 61 listings; re-check the security pages on skills.sh before production use.

## Related

- [Flutter Skills - Complete Flutter and Dart Delivery Setup](/hermes/skills/catalog/thienqo-flutter-skills-setup)
- [Flutter Agent Plugins - Official Flutter Skills Setup](/hermes/skills/catalog/flutter-agent-plugins-setup)
- [Noartem Skills - shadcn-vue and Laravel Setup](/hermes/skills/catalog/noartem-skills-setup)
- [shadcn-lar - Shadcn UI Admin Dashboard for Laravel](/hermes/skills/catalog/shadcn-lar-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with --all -g to get the full Riverpod and shadcn_ui set in one command.
- Start with riverpod-getting-started, then load riverpod-providers and riverpod-consumers for day-to-day work.
- Load riverpod-testing whenever you mock providers or write widget tests.
- The shadcn_ui skills are one per component, so install only the components your project uses to keep context lean.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
