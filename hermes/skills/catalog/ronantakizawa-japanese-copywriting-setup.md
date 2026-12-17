---
title: "Japanese Copywriting - Transcreation Marketing Copy Setup"
description: "ronantakizawa/japanese-copywriting: 0.3K combined installs across 1 listing; Japanese marketing copy and transcreation skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ronantakizawa-japanese-copywriting-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "copywriting", "japanese", "marketing", "transcreation"]
---

# Japanese Copywriting - Setup Guide

**Source:** [ronantakizawa/japanese-copywriting](https://www.skills.sh/ronantakizawa/japanese-copywriting) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 2 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-01-23, a single SKILL.md at the repo root (skill name japanese-copywriting).
**Category:** Copywriting / Japanese marketing transcreation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

ronantakizawa/japanese-copywriting ships a single skill that writes Japanese marketing copy by transcreation rather than translation: adapting content so it keeps its emotional impact while respecting cultural nuances. It covers catchphrases, e-commerce product descriptions, landing pages, ad copy, and B2B/SaaS content.

The skill pairs cultural principles (soft CTAs instead of aggressive Western style, trust signals, and seasonal awareness) with two reference files: famous Japanese slogan examples with analysis, and ready-to-use industry templates.

## Installation

```bash
npx skills add ronantakizawa/japanese-copywriting
```

Or via Claude Code:

```bash
claude mcp add --from-github ronantakizawa/japanese-copywriting
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| japanese-copywriting | 332 | Write Japanese marketing copy by transcreation: catchphrases, product descriptions, landing pages, and ad copy with cultural nuances. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Japanese marketing copy fails when it is translated instead of transcreated: word-for-word output loses the emotional register that Japanese consumers respond to. This skill bakes in the cultural principles an agent needs to bridge that gap, from soft invitations replacing aggressive Western CTAs to trust signals and seasonal awareness. For Hermes agents, the reference files are the practical payload: analyzed examples of famous Japanese slogans and ready-to-use templates for e-commerce, landing pages, and ads. The skill also positions copy as strategy rather than decoration, including a copy-first approach where the tagline is written before the product. It is narrow by design, aimed at Japanese-language marketing rather than general copywriting.

## Usage

| You say | What happens |
|---|---|
| "Write a tagline for this product in Japanese" | The agent drafts a catchphrase using Japanese conventions and soft CTAs. |
| "Localize this product page for Japan" | The agent adapts the copy for Japanese trust signals instead of direct translation. |
| "Make this ad copy less aggressive for Japan" | The agent replaces direct commands with soft invitations and specific numbers. |
| "Draft a landing page for a Japanese SaaS audience" | The agent applies B2B/SaaS conventions and seasonal awareness. |
| "Give me a famous Japanese slogan reference" | The agent pulls an example with analysis from the catchphrase reference file. |

## Verification

Probe the skill before installing. The SKILL.md at the repo root returns 200 on the `main` branch and carries the `japanese-copywriting` name:

```bash
curl -fsSL https://raw.githubusercontent.com/ronantakizawa/japanese-copywriting/main/SKILL.md | head -8
```

The repo also ships two reference files: reference/catchcopy-examples.md and reference/industry-templates.md, plus a marketplace.json listing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| japanese-copywriting | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. japanese-copywriting carries Pass on all three scanners (Gen Agent Trust Hub, Socket, and Snyk).

## Limitations

- Snapshot data, verified 2026-12-16: 332 combined installs across 1 indexed listing; 2 GitHub stars; no LICENSE file; last pushed 2026-01-23. Counts drift over time.
- License is unclear: GitHub metadata reports no license, while the README's License section states MIT.
- Built for Japanese-language audiences only; it does not cover other languages or general copywriting.
- The reference material is examples and templates, not a live model or translation engine.
- The agent still needs to handle Japanese text; the skill guides style and culture rather than generating copy from nothing.

## Related

- [Coji Natural Japanese - Japanese Business Writing Setup](/hermes/skills/catalog/coji-natural-japanese-setup)
- [Yomiyasu - Japanese AI Prose Refinement Setup](/hermes/skills/catalog/yomiyasu-setup)
- [Genshijin Skills - Japanese Concise-Reply Framework Setup](/hermes/skills/catalog/genshijin-skills-setup)
- [Copywriting Skills - Direct Response Ads and Pages Setup](/hermes/skills/catalog/robpalmer99-claude-code-copywriting-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer transcreation over literal translation to keep the copy's emotional impact.
- Use soft invitations and specific numbers instead of Western hyperbole and FOMO.
- Load reference/industry-templates.md for e-commerce, landing-page, and ad templates.
- Lean on trust signals and seasonal awareness, which Japanese consumers expect.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
