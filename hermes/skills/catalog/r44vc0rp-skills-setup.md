---
title: "r44vc0rp Skills - Agent Memory and Internal Apps Setup"
description: "r44vc0rp/skills: 0.1K combined installs across 4 listings; OpenCode skills for agent memory, NASA-style docs and Cloudflare internal apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/r44vc0rp-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "agent memory", "opencode", "cloudflare", "documentation"]
---

# r44vc0rp Skills - Setup Guide

**Source:** [r44vc0rp/skills](https://www.skills.sh/r44vc0rp/skills) via skills.sh - 0.1K combined installs across 4 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 165 stars, no LICENSE file, `main` branch, last pushed 2026-11-01, one skill per folder under `skills/<name>/SKILL.md`, 25 files.
**Category:** OpenCode memory and learning loops, NASA-style technical documents, git pull summaries and Cloudflare internal apps
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 11 Pass, 1 Warn, 0 Fail.

r44vc0rp/skills is a small OpenCode-focused suite of four skills. nasa-handbook renders printable Apollo-era NASA technical documents, opencode-memory adds long-term memory and a nightly dreaming loop to an OpenCode setup, pulsum pulls and summarizes incoming git changes, and cloudflare-internal-app scaffolds quick internal apps on Cloudflare Workers. The repository has no README or LICENSE file.

The cloudflare-internal-app listing ships under the folder `skills/internal-app/` even though its skill name is cloudflare-internal-app, so the listing name and the folder differ.

## Installation

The repository README carries no install instructions. The skills.sh listing command is:

```bash
npx skills add r44vc0rp/skills
```

Individual skills can be installed by name through the same CLI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nasa-handbook | 120 | Make printable Apollo-era NASA-style technical documents (numbered paragraphs, line drawings, NOTE/CAUTION/WARNING notices, checklists) as A4 or US Letter PDF. |
| pulsum | 13 | Pull the latest git changes and summarize what changed, who changed it, and why they likely did. |
| opencode-memory | 9 | Give an OpenCode setup long-term memory and a nightly dreaming loop that reviews past sessions and proposes rule changes. |
| cloudflare-internal-app | 7 | Build quick internal apps with Cloudflare Workers, D1, Wrangler, cron triggers and secrets. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

The suite is small but demonstrates two patterns that travel well. opencode-memory is the interesting one: it follows Anthropic's context-engineering practice by putting the global config under git, slimming the always-loaded AGENTS.md into on-demand skills, and scheduling a nightly dreaming job that reviews past sessions, updates memory and proposes rule changes for approval. That is a concrete answer to the "make my agent remember things across sessions" problem, and the append-only inbox plus nightly review loop is portable to other agent frameworks.

cloudflare-internal-app encodes a useful default: when a user wants a small internal app with a database, scheduled jobs and secrets, the answer is Cloudflare Workers plus D1 rather than standing up a server or Kubernetes. pulsum is a one-task quality-of-life skill that turns a git pull into a brief. nasa-handbook is niche but shows how far a document-formatting skill can go with a precise visual model.

The caveats are licensing (no LICENSE file) and that nasa-handbook declares compatibility with opencode only.

## Usage

| You say | What happens |
|---|---|
| "Make this spec look like Apollo-era NASA paperwork" | nasa-handbook renders a typed, numbered A4 or US Letter PDF. |
| "What did everyone do since I last pulled?" | pulsum pulls and summarizes the incoming changes. |
| "Make my agent remember things across sessions" | opencode-memory adds a markdown memory folder, slims AGENTS.md and schedules nightly dreaming. |
| "What did last night's dream find?" | opencode-memory reviews the dream and applies the proposed rule changes. |
| "Build me a small internal dashboard" | cloudflare-internal-app scaffolds Workers, D1 and cron triggers. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/r44vc0rp/skills/main/skills/nasa-handbook/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/r44vc0rp/skills/main/skills/pulsum/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nasa-handbook | Pass | Pass | Pass |
| pulsum | Pass | Pass | Warn |
| opencode-memory | Pass | Pass | Pass |
| cloudflare-internal-app | Pass | Pass | Pass |

The sample covers all 4 indexed listings with 11 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn is pulsum on Snyk.

## Limitations

- Snapshot data, verified 2026-12-26: 149 combined installs across 4 indexed listings; 165 GitHub stars; no LICENSE file; last pushed 2026-11-01. Counts drift over time.
- The repository has no README or LICENSE file.
- The cloudflare-internal-app listing ships as `skills/internal-app/`, so the listing name and the folder name differ.
- nasa-handbook declares compatibility with opencode only.
- Only 4 skills total, so the surface is small even though the whole suite is sampled.

## Related

- [ai-memory - Cross-Agent Long-Term Memory Setup](/hermes/skills/catalog/akitaonrails-ai-memory-setup)
- [Cloudflare Skills - Workers Platform Agent Skills Setup](/hermes/skills/catalog/null-shot-cloudflare-skills-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [OpenCode Engineering Skills - Backend and Frontend Setup](/hermes/skills/catalog/sayem7456-opencode-engineering-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Put the OpenCode config under git before enabling the dream loop so rule changes are reviewable.
- nasa-handbook works for product or codebase one-pagers, not just aerospace.
- cloudflare-internal-app is the right default when you need a database and cron without Kubernetes.
- pulsum scopes to the current branch; run it where you want the summary.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
