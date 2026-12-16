---
title: "c15t Consent Management - Inth CLI Setup"
description: "c15t/skills: 0.6K combined installs across 1 listing; agent skill for hosted c15t consent setup and upgrades with the Inth CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/c15t-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "consent management", "privacy", "inth cli"]
---

# c15t Consent Management - Setup Guide

**Source:** [c15t/skills](https://www.skills.sh/c15t/skills) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-10-12, skill at `c15t/SKILL.md` with a `package.json` validation script.
**Category:** Consent management / privacy compliance skill
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

c15t/skills ships one agent skill, c15t, that sets up hosted c15t consent management through the Inth CLI. It targets the c15t v3 release on the latest npm dist-tag and covers creating an Inth account and project, installing or upgrading c15t, replacing another consent banner, and moving analytics, pixels and embeds behind consent.

The skill mirrors the hosted skill at c15t.com/SKILL.md; only the skill name differs (it stays c15t so existing installs keep working). A package.json carries a local validation script for the skill definition.

## Installation

The README documents no skills CLI install command. The skills.sh listing shows:

```bash
npx skills add c15t/skills
```

(this command is from the listing, not the README). To validate the local skill definition:

```bash
npm run validate
```

The skill targets the c15t release on the latest npm dist-tag (v3).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| c15t | 634 | Set up hosted c15t consent management with the Inth CLI: create an Inth account and project, install or upgrade c15t, replace a consent banner, and move analytics, pixels and embeds behind consent. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Consent management is easy to get wrong manually: the Inth CLI, c15t version drift, and moving analytics, pixels and embeds behind consent are all fiddly, version-sensitive steps. A skill that walks eight steps and points at version-matched docs removes that error surface.

For builders shipping apps that must respect consent, having an agent reliably install or upgrade c15t and move optional tools behind consent is a concrete compliance win. The skill points at the docs bundled inside the installed package (node_modules/c15t) with a live-docs fallback, so the agent reads the docs for the exact version it just installed.

## Usage

| You say | What happens |
|---|---|
| "Set up c15t consent management for this app" | The skill walks through creating an Inth account and project, then installs c15t. |
| "Upgrade my existing c15t install" | The skill upgrades the c15t dependency on the latest npm dist-tag. |
| "Replace my current consent banner with c15t" | The skill swaps the existing banner for hosted c15t. |
| "Move my analytics and pixels behind consent" | The skill relocates analytics, pixels and embeds so they load only after consent. |
| "Verify consent in the browser" | The skill checks the consent flow in a browser and hands back. |
| "I have a question about a c15t API" | The skill points at the docs bundled in node_modules/c15t with c15t.com/docs as fallback. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/c15t/skills/main/c15t/SKILL.md | head -12
```

The repo is three files: README.md, c15t/SKILL.md (the setup steps) and package.json (the local validation script). The skill mirrors the hosted copy at c15t.com/SKILL.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| c15t | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. The single listing passes all three scanners.

## Limitations

- Snapshot data, verified 2026-12-16: 634 combined installs across 1 indexed listing; 5 GitHub stars; no LICENSE file; last pushed 2026-10-12. Counts drift over time.
- No LICENSE file, so treat it as source-available rather than under a stated open-source license.
- The README documents no skills CLI install command; the `npx skills add c15t/skills` command in Installation comes from the skills.sh listing.
- Targets c15t v3 on the latest npm dist-tag; behavior may shift as c15t publishes new releases.
- The skill mirrors the hosted skill at c15t.com/SKILL.md, so it is largely a pointer to upstream c15t guidance.

## Related

- [Privacy and Data Protection Skills - 282 Procedures](/hermes/skills/catalog/privacy-data-protection-skills-setup)
- [LGPD Skills - Brazil Privacy Compliance Setup](/hermes/skills/catalog/lgpd-skills-setup)
- [Wookstar Claude Plugins - Analytics and Dev Tooling Setup](/hermes/skills/catalog/henkisdabro-wookstar-claude-plugins-setup)
- [Amplitude Agent Skills - Product Analytics Setup](/hermes/skills/catalog/amplitude-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run npm run validate after editing the local skill definition to confirm it still passes the repo's validator.
- Read the bundled node_modules/c15t docs first; fall back to c15t.com/docs only when the installed version lacks them.
- Keep the skill name c15t if you already have installs, since the hosted skill differs only by name.
- Confirm the target is c15t v3 on the latest npm dist-tag before starting an upgrade from v2.
- There is no README install line; use the listing's npx skills add c15t/skills command.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
