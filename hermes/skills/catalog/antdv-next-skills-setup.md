---
title: "Antdv Next Skills - Vue 3 Component Library Setup"
description: "antdv-next/skills: 1.5K combined installs across 2 listings; generated Antdv Next Vue 3 and mobile component reference skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/antdv-next-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "vue", "component library", "ant design"]
---

# Antdv Next Skills - Setup Guide

**Source:** [antdv-next/skills](https://www.skills.sh/antdv-next/skills) via skills.sh - 1.5K combined installs across 2 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 12 stars, MIT license, `main` branch, last pushed 2026-12-10, skills generated under `skills/` with deep `references/` component-demo trees
**Category:** Vue 3 component library skills
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

`antdv-next/skills` is a small, generated suite of agent skills for Antdv Next, the community Vue 3 component library. Both skills are built from the Antdv Next playground docs and demos, so each one ships its component API reference and demos offline under `references/` rather than relying on external links.

The top indexed skill, antdv-next, carries 1,526 installs and covers the PC component library. antdv-next-mobile follows at 21 installs and covers the `@antdv-next/mobile` `am-*` component set. A sync workflow regenerates both skills from upstream releases every 6 hours, and the generator supports English and Chinese output.

## Installation

The README installs through the skills.sh CLI and updates in place:

```bash
npx skills add antdv-next/skills

# Update skills
npx skills update antdv-next
```

Prefix prompts with `use antdv-next skill` so the skill triggers reliably. To regenerate the skills yourself, the repo exposes `pnpm run generate:en`, `generate:zh`, `generate:mobile`, and `generate:mobile:zh` (one language per run to keep references small).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| antdv-next | 1,526 | Locate Antdv Next Vue 3 component API docs, props/events/slots, playground demos and theme token definitions. |
| antdv-next-mobile | 21 | Build mobile / H5 pages with @antdv-next/mobile am-* components, or locate their props, events, slots, demos, CSS variable theme tokens and PC-vs-mobile differences. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Antdv Next is a large component API, and these skills turn it into offline-reference knowledge an agent can load on demand. Instead of re-deriving prop names, event signatures, or theme token spellings, a Hermes agent can open the skill and read the exact API from the bundled references.

The mobile skill is the more valuable of the two: `am-*` components differ from their PC counterparts, and the skill explicitly tracks those differences plus the CSS variable theme tokens, which is the kind of detail that is easy to get wrong from memory.

For builders, the notable pattern is the generator plus sync workflow: the repo ships the tooling that regenerates both skills from upstream playground docs every 6 hours, so the reference stays current without hand-editing.

## Usage

| You say | What happens |
|---|---|
| "Find the API for the DatePicker component" | antdv-next locates the props, events and slots for the component from its bundled reference. |
| "Build a mobile H5 page with a tab bar" | antdv-next-mobile locates the am-* component API and demos for the mobile components. |
| "What theme tokens control this component?" | The skill surfaces the theme token definitions from its references. |
| "Show me a working demo of the modal" | The skill returns the playground demo converted to Markdown. |
| "What changed between the PC and mobile API?" | antdv-next-mobile lists the differences from the PC antdv-next API. |

## Verification

Probe the skills before installing. Both SKILL.md files and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/antdv-next/skills/main/skills/antdv-next/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/antdv-next/skills/main/skills/antdv-next-mobile/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/antdv-next/skills/main/README.md | head -20
```

Skills live under `skills/<name>/SKILL.md` with a `references/` tree of component demos and docs. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| antdv-next | Pass | Pass | Pass |
| antdv-next-mobile | Pass | Pass | Pass |

The sample covers 2 of 2 indexed listings. Both skills pass all three scanners, so there are no flags in the sample.

## Limitations

- Snapshot data, verified 2026-12-15: 1,547 combined installs across 2 indexed listings; 12 GitHub stars; MIT license; last pushed 2026-12-10. Counts drift over time.
- The README flags the repo as an early experiment / community project, so coverage and accuracy are still maturing.
- Skills are generated from the upstream playground, so the reference reflects whatever the generator captured, not a hand-curated API spec.
- Skill triggering is unreliable without the `use antdv-next skill` prefix, per the README.
- The generator produces one language per run (English or Chinese), so references ship in a single language.

## Related

- [Ant Design Skills - Official antd Agent Suite Setup](/hermes/skills/catalog/ant-design-skills-setup)
- [VueJS AI Skills - Vue Best Practices Suite Setup](/hermes/skills/catalog/vuejs-ai-skills-setup)
- [HeroUI Skills - React & React Native UI Component Setup](/hermes/skills/catalog/heroui-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefix prompts with `use antdv-next skill` for reliable triggering; keyword matching alone is inconsistent.
- Run `npx skills update antdv-next` after upstream releases to keep the reference in step with the library.
- Use antdv-next-mobile for `am-*` work specifically; its reference tracks the PC-vs-mobile differences.
- The skills are generated artifacts, so treat them as a reference index and double-check unusual props against the official docs.
- The sync workflow runs every 6 hours, so installed skills can drift between your install and the next upstream release.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
