---
title: "Developer Tools Skills - Israeli Dev Utilities Setup"
description: "skills-il/developer-tools: 1.2K combined installs across 31 listings; Israeli developer utilities for CI/CD, Hebrew NLP, payments and DevOps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skills-il-developer-tools-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "israel", "hebrew", "devops", "developer tools"]
---

# Developer Tools Skills - Setup Guide

**Source:** [skills-il/developer-tools](https://www.skills.sh/skills-il/developer-tools) via skills.sh - 1.2K combined installs across 31 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 13 stars, MIT license, `master` branch, last pushed 2026-11-27, skills at the repo root as `<name>/SKILL.md` with a Hebrew companion file and references (429 files).
**Category:** Developer utilities with Israeli adaptations
**Quality Tier:** 🟡 Yellow. 20 of 31 sampled skills, 3 scanners each: 51 Pass, 9 Warn, 0 Fail.

Developer Tools Skills is a collection of AI agent skills for Israeli developer utilities, DevOps and startup operations, part of the Skills IL organization. The 31 indexed listings span Hebrew NLP and chatbots, Israeli ID and phone validation, n8n and GitHub Actions workflows, cloud cost comparison and startup tooling.

Every skill ships a SKILL.md plus a SKILL_HE.md Hebrew companion and follows Skills IL conventions (kebab-case names, bilingual metadata, a validate-skill.sh check). The branch is `master`, not `main`, which matters for raw fetches.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add skills-il/developer-tools
```

The README's own install paths are:

```bash
claude install github:skills-il/developer-tools/israeli-id-validator
git clone https://github.com/skills-il/developer-tools.git
```

Manual install: copy the skill folder (for example `israeli-id-validator/`) to your agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| skills-il-skill-creator | 180 | Interactive workflow for creating new skills for the skills-il organization. |
| israeli-id-validator | 176 | Validate and format Israeli ID numbers (Teudat Zehut, company, amuta). |
| n8n-hebrew-workflows | 168 | Build n8n 2.x automations with Israeli APIs and payment gateways. |
| idf-date-converter | 159 | Convert Hebrew and Gregorian dates and look up Israeli holidays. |
| hebrew-chatbot-builder | 150 | Build Hebrew chatbots with WhatsApp, Telegram and RTL UI support. |
| remotion-best-practices | 25 | Remotion video creation in React with Hebrew RTL support. |
| israeli-phone-formatter | 21 | Validate and format Israeli phone numbers to E.164. |
| hyperframes-best-practices | 21 | Programmatic HTML video creation with GSAP and Hebrew RTL. |
| israeli-product-price-comparator | 16 | Compare prices across Israeli retailers and e-commerce platforms. |
| hebrew-voice-bot-builder | 16 | Build Hebrew voice bots and IVR systems with STT, TTS and telephony. |
| israeli-postgres-toolkit | 15 | PostgreSQL patterns for Hebrew text, NIS currency and RLS. |
| israeli-cloud-cost-comparator | 15 | Compare cloud hosting costs with Israel-specific pricing and residency. |
| israeli-chatbot-analytics | 15 | Analyze Hebrew chatbot performance and sentiment. |
| hebrew-llm-eval-suite | 14 | Benchmark LLMs on Hebrew reasoning, sentiment and translation. |
| github-actions-il | 14 | CI/CD templates with Shabbat-aware schedules and Israeli compliance. |
| cloudinary-assets | 14 | Manage media through Cloudinary's REST API. |

The remaining 15 indexed listings range from 1 to 13 installs.

## Why This Matters for Hermes Agents

Hebrew and Israeli data break generic tooling in specific ways: RTL text, gender inflection, the Israeli work week (Sunday to Thursday), Shabbat-aware cron schedules, and NIS amounts. These skills encode those rules once, so an agent does not rediscover them per task.

The bilingual pattern (SKILL.md plus SKILL_HE.md) and the org-level validate-skill.sh check are a transferable convention for shipping skills to a non-English audience without losing the canonical English instructions.

The suite also covers concrete Israeli integrations - Morning (Green Invoice), Cardcom, Tranzila, data.gov.il - which makes it a practical starting point for builders serving Israeli users rather than a generic tutorial set.

## Usage

| You say | What happens |
|---|---|
| "Validate this Israeli ID number" | Runs israeli-id-validator to check the digit and format. |
| "Set up CI/CD with a Shabbat deploy freeze" | Runs github-actions-il to add a Shabbat-aware schedule and Hebrew notifications. |
| "Connect Morning to n8n" | Runs n8n-hebrew-workflows to build the automation with the Israeli invoice API. |
| "Build a Hebrew WhatsApp chatbot" | Runs hebrew-chatbot-builder with RTL UI and Hebrew intent detection. |
| "Compare cloud costs with Israel data residency" | Runs israeli-cloud-cost-comparator across AWS, Azure, GCP and Oracle Israel regions. |
| "Which LLM is best for Hebrew?" | Runs hebrew-llm-eval-suite to produce a per-task comparison scorecard. |

## Verification

Confirm a sample skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/skills-il/developer-tools/master/israeli-id-validator/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/skills-il/developer-tools/master/skills-il-skill-creator/SKILL.md | head -12
```

Note the branch is `master`; raw URLs must not be rewritten to `main`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| skills-il-skill-creator | Pass | Pass | Warn |
| israeli-id-validator | Pass | Pass | Pass |
| n8n-hebrew-workflows | Pass | Pass | Warn |
| idf-date-converter | Pass | Pass | Pass |
| hebrew-chatbot-builder | Pass | Pass | Warn |
| remotion-best-practices | Pass | Pass | Pass |
| israeli-phone-formatter | Pass | Pass | Warn |
| hyperframes-best-practices | Pass | Pass | Warn |
| israeli-product-price-comparator | Pass | Pass | Warn |
| hebrew-voice-bot-builder | Pass | Pass | Pass |
| israeli-postgres-toolkit | Pass | Pass | Pass |
| israeli-cloud-cost-comparator | Pass | Pass | Pass |
| israeli-chatbot-analytics | Pass | Pass | Pass |
| hebrew-llm-eval-suite | Pass | Pass | Warn |
| github-actions-il | Pass | Pass | Warn |
| cloudinary-assets | Pass | Pass | Pass |
| israeli-agritech-advisor | Pass | Pass | Pass |
| hebrew-ml-datasets-navigator | Pass | Pass | Pass |
| jfrog-devops | Pass | Pass | Pass |
| israeli-startup-toolkit | Pass | Pass | Warn |

The sample covers 20 of 31 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; nine carry a Snyk Warn and none carry a Fail. The scripts are mostly Python utilities and workflow templates, but review them before running them against production systems.

## Limitations

- Snapshot data, verified 2026-12-20: 1,161 combined installs across 31 indexed listings; 13 GitHub stars; MIT license; last pushed 2026-11-27. Counts drift over time.
- The repo uses the `master` branch, not `main`; keep that in every raw fetch and clone.
- 15 of the 31 indexed listings fall below 14 installs, including israeli-app-code-review at 1 install.
- Some skills reference external services (Cloudinary, JFrog, Israeli payment gateways) that need their own accounts and keys.
- The hebrew-* skills assume Hebrew-language data and RTL handling; they are not general NLP toolkits.

## Related

- [Agentara Skills - AI Builder Skill Suite Setup](/hermes/skills/catalog/agentara-skills-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [Frappe Skills - ERP Development and Review](/hermes/skills/catalog/frappe-skills-setup)
- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Remember the branch is `master`; raw GitHub URLs for this repo must use `master`.
- Run `scripts/validate-skill.sh` before contributing a new skill to match the org conventions.
- Use the Hebrew companion (SKILL_HE.md) when the request arrives in Hebrew; the English SKILL.md stays canonical.
- Treat the israeli-startup-toolkit as guidance, not legal or tax advice; it says so itself and points to lawyers and accountants.
- For payment integrations, the n8n skill pins n8n 2.x and Israeli invoice reform details; check the current version before deploying.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
