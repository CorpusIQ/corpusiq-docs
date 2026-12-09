---
title: "Lingui Skills - i18n Workflows for JavaScript Agents"
description: "lingui/skills: 2.4K combined installs across 6 indexed listings; six skills for adding and maintaining Lingui i18n in React, Vue, and JavaScript apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lingui-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "i18n", "internationalization", "localization"]
---

# Lingui Skills - Setup Guide

**Source:** [lingui/skills](https://www.skills.sh/lingui/skills) via skills.sh - 2.4K combined installs across 6 indexed listings; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [lingui/skills](https://github.com/lingui/skills), 12 stars, MIT license, branch main, last pushed 2026-11-17, not archived. Six skills live under skills/<name>/SKILL.md, most with references/ support files; the repo also ships evals/ fixtures for each skill, a Claude Code plugin manifest, and a Gemini CLI extension.

**Category:** Internationalization (i18n) skills for the Lingui framework in JavaScript and TypeScript apps.

**Quality Tier:** 🟢 Green. 18 Pass, 0 Warn, 0 Fail across 6 sampled skills.

lingui/skills is the official skill set for Lingui, the lightweight JavaScript and TypeScript i18n framework. Six skills cover the full lifecycle: framework setup across the major React and Vue stacks, day-to-day best practices, translator comment context, i18next migration, unwrapped-string audits, and SWC plugin compatibility troubleshooting.

Each skill is backed by an evals/ fixture directory that exercises it against a small reference app, so the guidance is tested rather than just written. The repo is installable as a skills package, a Claude Code plugin, a Gemini CLI extension, and via the GitHub CLI.

## Installation

Install all six skills with one command:

```bash
npx skills add lingui/skills
```

The Claude Code plugin path:

```
/plugin marketplace add lingui/skills
/plugin install lingui@lingui-skills
```

Other install paths documented in the README: the Gemini CLI (`gemini extensions install https://github.com/lingui/skills`), the plugins CLI (`npx plugins add lingui/skills`), and the GitHub CLI (`gh skill install lingui/skills --all`). Individual skills install with `npx skills add lingui/skills --skill lingui-best-practices`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lingui-best-practices | 842 | Implement Lingui i18n in React, Vue and JavaScript apps: macros, Plural, message extraction, and catalog hygiene. |
| enhanced-message-context | 658 | Add translator comments to Lingui messages so short or ambiguous strings translate accurately. |
| swc-plugin-compatibility | 317 | Diagnose and fix Lingui SWC plugin compatibility errors with Next.js, Vite, Rspack, and other SWC runtimes. |
| migrate-i18next-to-lingui | 204 | Migrate i18next/react-i18next projects to Lingui: config, code transforms, and plural and namespace migration. |
| find-unwrapped-strings | 192 | Audit a Lingui project for hardcoded user-facing strings that were never wrapped in macros. |
| lingui-framework-setup | 177 | Set up Lingui in React or Vue frameworks: Next.js App Router, Vite, React Router 7, Remix, TanStack Start, and Vue 3. |

All 6 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

i18n is easy to get subtly wrong: an unwrapped string renders in the source language after the catalogs look complete, a macro silently stops transforming after a build-tool upgrade, or a short string like "Post" gets mistranslated for lack of context. These six skills encode Lingui's own guidance as procedural knowledge, so an agent adding or debugging i18n follows the framework's rules instead of improvising.

For builders, the suite is a worked example of pairing each skill with an evals/ fixture: the repo tests every skill against a small app before shipping, which is a discipline worth copying. The coverage also spans the full lifecycle, from framework setup through migration and audit, so one package handles greenfield, migration, and maintenance work.

## Usage

| You say | What happens |
|---|---|
| Add internationalization to my React app | lingui-best-practices walks macro choice, I18nProvider setup, message extraction, and catalog hygiene. |
| Set up Lingui in my Next.js project | lingui-framework-setup applies the Next.js App Router recipe with SSR locale resolution. |
| My strings show untranslated even though catalogs are complete | find-unwrapped-strings audits for hardcoded strings a green build hides. |
| Migrate this i18next project to Lingui | migrate-i18next-to-lingui converts config, code, plural and namespace usage, then recalls for leftovers. |
| Add translator comments to my messages | enhanced-message-context adds comment fields so short or ambiguous strings translate correctly. |
| My build fails with an SWC plugin error | swc-plugin-compatibility diagnoses the version mismatch and pins a compatible plugin. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/lingui/skills/main/skills/lingui-best-practices/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/lingui/skills/main/skills/lingui-framework-setup/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/lingui/skills
```

The lingui-best-practices SKILL.md, the lingui-framework-setup SKILL.md, and the skills.sh source page all resolve (all three paths return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lingui-best-practices | Pass | Pass | Pass |
| enhanced-message-context | Pass | Pass | Pass |
| swc-plugin-compatibility | Pass | Pass | Pass |
| migrate-i18next-to-lingui | Pass | Pass | Pass |
| find-unwrapped-strings | Pass | Pass | Pass |
| lingui-framework-setup | Pass | Pass | Pass |

All 6 of 6 sampled listings are clean across Gen Agent Trust Hub, Socket, and Snyk.

## Limitations

- Snapshot data, verified December 8, 2026: 2,390 combined installs across 6 indexed listings; 12 GitHub stars; MIT license; last pushed 2026-11-17. Counts drift over time.
- A small publisher (12 stars) whose guidance reflects Lingui 6; earlier Lingui majors are not the focus.
- The skills target JavaScript and TypeScript projects on Lingui; they are explicitly not for i18next, react-intl, or next-intl unless you are migrating to Lingui.
- The swc-plugin-compatibility skill documents Next.js 16 and current build-tool behavior, which can shift as those tools release.

## Related

- [Skills IL Localization - Hebrew and RTL Skills Setup](/hermes/skills/catalog/skills-il-localization-setup)
- [CometChat Skills - Chat and Calling Integration Setup](/hermes/skills/catalog/cometchat-skills-setup)
- [Flutter Skills - Reusable Flutter Engineering Skills](/hermes/skills/catalog/flutter-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the full set once (`npx skills add lingui/skills`); the skills trigger on terms like "i18n", "internationalization", and "Lingui" automatically.
- Prefer lingui-framework-setup for new projects and lingui-best-practices for ongoing translation work.
- Run find-unwrapped-strings after any migration or new feature to catch display copy a green build hides.
- Keep the Claude Code plugin on auto-update: every commit to main is a new plugin version, so new skills arrive with `/reload-plugins`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
