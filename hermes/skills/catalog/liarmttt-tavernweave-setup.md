---
title: "TavernWeave - SillyTavern Rolecard Engineering Setup"
description: "liarmttt/tavernweave: 1.0K combined installs across 24 listings; SillyTavern rolecard engineering skills for card building, embedded UI and debugging."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/liarmttt-tavernweave-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "sillytavern", "roleplay", "character cards"]
---

# TavernWeave - Setup Guide

**Source:** [liarmttt/tavernweave](https://www.skills.sh/liarmttt/tavernweave) via skills.sh - 1.0K combined installs across 24 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 290 stars, NOASSERTION license, `main` branch, last pushed 2026-12-30, skills under `skills/<skill>/SKILL.md` with Simplified Chinese and English locale copies under `locales/`, 830 files.
**Category:** SillyTavern rolecard engineering, including card building, embedded UI, runtime debugging and security review.
**Quality Tier:** 🟠 Orange. 20 of 24 sampled skills, 3 scanners each: 49 Pass, 6 Warn, 5 Fail.

TavernWeave is a noncommercial skill suite for engineering SillyTavern rolecards: the JSON and PNG character cards that drive roleplay sessions in the SillyTavern frontend. The skills span the whole card lifecycle, from authoring text, MVU and hybrid cards (tavern-card-builder) through component disassembly, embedded interface work, packaging and release (sillytavern-card-pipeline) to real-runtime debugging and security review.

The project is maintained in Simplified Chinese and English, ships both locale trees, and includes an optional persona overlay (the TavernWeave Soul) that changes how guidance is delivered without changing review ownership or permissions. A companion extension, ST-UniPhone, adds a play-side layer, but TavernWeave itself is the card-building half.

## Installation

Install as a Claude Code plugin, the primary path:

```bash
/plugin marketplace add LiarMTTT/TavernWeave
/plugin install tavernweave-agent-skills@tavernweave
```

The repository also ships PowerShell install scripts (`scripts/install-tavernweave.ps1`) that install to a chosen skills root, with a default Simplified Chinese locale, and a `scripts/verify-install.ps1` that checks the actual install location. The skills.sh listing command is `npx skills add liarmttt/tavernweave`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sillytavern-api-reference | 72 | Verifies SillyTavern, Tavern Helper, STScript and macro API signatures and version limits before writing rolecard automation. |
| sillytavern-embedded-ui | 66 | Designs and reviews framework-neutral embedded interfaces for rolecards: message pages, status bars and control centers. |
| tavern-card-builder | 64 | Plans and authors SillyTavern text, MVU Zod and hybrid cards with greetings, worldbooks and variables. |
| sillytavern-card-components | 64 | Disassembles SillyTavern cards into sandboxed, reviewable components and maintains shared component libraries. |
| sillytavern-runtime-debug | 61 | Reproduces and diagnoses rolecard failures inside a real SillyTavern runtime with a browser driver. |
| sillytavern-card-pipeline | 61 | Orchestrates rolecard builds, unpacking, JSON/PNG packaging, release auditing and delivery via tw_card.py. |
| shadcn-tailwind-ui | 57 | Builds and reviews accessible React interfaces with shadcn/ui, Radix primitives and Tailwind CSS. |
| rolecard-workshop-ops | 55 | Diagnoses, reviews and operates a rolecard workshop, starting read-only, with deployment only on explicit authorization. |
| code-quality-workflow | 55 | Runs evidence-backed code review, full and architecture reviews, and authorized minimal fixes with coverage gaps kept. |
| sillytavern-extension-dev | 39 | Scaffolds and validates browser-side SillyTavern UI extensions from manifest to install smoke plan. |
| sillytavern-rolecard-performance | 38 | Measures and gates large rolecards with deterministic size, prompt and runtime budgets. |
| sillytavern-render-regex-pipeline | 38 | Validates and traces SillyTavern regex behavior with deterministic fixtures across render stages. |
| sillytavern-rolecard-security | 37 | Audits rolecard JSON, embedded HTML and scripts for injection, remote code and permission risks, read-only. |
| sillytavern-component-update | 37 | Builds the smallest single-component rolecard update and keeps the delivery boundary explicit. |
| sillytavern-media-live2d-runtime | 36 | Plans and reviews rolecard audio, image, video and Live2D assets with provenance and lifecycle contracts. |
| sillytavern-database-rolecards | 36 | Designs structured in-card data models with schemas, stable keys and deterministic migrations. |

The remaining 8 indexed listings range from 3 to 33 installs.

## Why This Matters for Hermes Agents

Rolecards are data-heavy artifacts that mix JSON, embedded HTML, regex, scripts and media, and they break in ways that only a real SillyTavern runtime can reveal. This suite packages that expertise as bounded skills, so a Hermes agent can build, review and debug cards without carrying SillyTavern internals in its general knowledge.

The read-only discipline is the notable design choice for builders: the security, workshop-ops and audit skills default to read-only and refuse to mutate or deploy until the user explicitly authorizes a specific action and target. That is a useful safety default when an agent is handed third-party cards of unknown provenance.

The packaging pipeline closes the loop that most hand-built cards miss: it unpacks legacy cards, watches a live build, embeds the PNG payload, and audits the release, so a card that imports cleanly is reproducible from source.

## Usage

| You say | What happens |
|---|---|
| "Build me a character card" | Loads tavern-card-builder and authors a text, MVU or hybrid card with greetings and worldbooks. |
| "Check this card before I import it" | Loads sillytavern-rolecard-security and returns a read-only risk audit. |
| "Why does my card break in SillyTavern?" | Loads sillytavern-runtime-debug and reproduces the failure in a live runtime. |
| "Split this card into reusable parts" | Loads sillytavern-card-components and disassembles it into sandboxed components. |
| "Package my card for release" | Loads sillytavern-card-pipeline and produces validated JSON and PNG payloads. |
| "Audit this regex pipeline" | Loads sillytavern-render-regex-pipeline and traces rule behavior across render stages. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/LiarMTTT/TavernWeave/main/skills/sillytavern-api-reference/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/LiarMTTT/TavernWeave/main/skills/tavern-card-builder/SKILL.md | head -8
```

After installing, run the repository's verify script against the real install location, or check the skill folders directly. The GitHub repository name is LiarMTTT/TavernWeave while the skills.sh source is lowercased.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sillytavern-api-reference | Pass | Pass | Warn |
| sillytavern-embedded-ui | Pass | Pass | Fail |
| tavern-card-builder | Pass | Pass | Fail |
| sillytavern-card-components | Pass | Pass | Warn |
| sillytavern-runtime-debug | Pass | Pass | Fail |
| sillytavern-card-pipeline | Pass | Pass | Fail |
| shadcn-tailwind-ui | Pass | Pass | Pass |
| rolecard-workshop-ops | Pass | Pass | Pass |
| code-quality-workflow | Pass | Pass | Pass |
| sillytavern-extension-dev | Pass | Pass | Pass |
| sillytavern-rolecard-performance | Pass | Pass | Pass |
| sillytavern-render-regex-pipeline | Pass | Pass | Pass |
| sillytavern-rolecard-security | Pass | Pass | Pass |
| sillytavern-component-update | Pass | Pass | Pass |
| sillytavern-media-live2d-runtime | Pass | Pass | Pass |
| sillytavern-database-rolecards | Pass | Pass | Warn |
| consult-tavernweave-library | Fail | Pass | Warn |
| activate-tavernweave-soul | Pass | Pass | Warn |
| orchestrate-project-blueprint | Pass | Pass | Pass |
| reflect-on-vibe-code-growth | Pass | Pass | Warn |

The sample covers 20 of 24 indexed listings, with 49 Pass, 6 Warn and 5 Fail across the three scanners. Four Snyk Fail cells land on the embedded-ui, card-builder, runtime-debug and card-pipeline skills, and one Gen Agent Trust Hub Fail lands on consult-tavernweave-library. The other 4 listings were not sampled.

## Limitations

- Snapshot data, verified 2027-01-02: 1,013 combined installs across 24 indexed listings; 290 GitHub stars; NOASSERTION; last pushed 2026-12-30. Counts drift over time.
- The NOASSERTION license and the repository's own noncommercial framing mean commercial reuse rights are unclear; review the repository terms before adopting it.
- Primary documentation is Simplified Chinese; the English skill descriptions are available, but some guidance and changelog content is Chinese-only.
- The Soul persona overlay is an optional teaching lens, not an independent agent, and does not change review ownership or permissions.
- Only 20 of the 24 indexed listings carry a sampled security verdict above; the rest are unreviewed here.

## Related

- [Story Skills - End-to-End Fiction Writing](/hermes/skills/catalog/story-skills-setup)
- [Novel Writer Skills - Chinese Fiction Writing Suite Setup](/hermes/skills/catalog/novel-writer-skills-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)
- [Author Toolkit - Fiction and Nonfiction Writing Setup](/hermes/skills/catalog/author-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with tavern-card-builder for new cards and route packaging to sillytavern-card-pipeline rather than repacking by hand.
- Run sillytavern-rolecard-security on any third-party card before importing it; it stays read-only unless you authorize a fix.
- Static previews cannot prove a card works; always close acceptance with sillytavern-runtime-debug in a live runtime.
- The default install locale is Simplified Chinese; pass an explicit language flag if you want English.
- Keep the Soul overlay off unless a task genuinely benefits from guided, persona-voiced review.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
