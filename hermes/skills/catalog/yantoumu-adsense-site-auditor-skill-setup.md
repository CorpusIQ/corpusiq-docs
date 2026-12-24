---
title: "AdSense Site Auditor - Readiness Audit Skill Setup"
description: "yantoumu/adsense-site-auditor-skill: 0.2K combined installs across 1 listing; a Codex skill for auditing Google AdSense application readiness."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yantoumu-adsense-site-auditor-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "adsense", "seo", "monetization", "audit"]
---

# AdSense Site Auditor - Setup Guide

**Source:** [yantoumu/adsense-site-auditor-skill](https://www.skills.sh/yantoumu/adsense-site-auditor-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 280 stars, no LICENSE file, `main` branch, last pushed 2026-06-16, a single skill under `adsense-site-auditor/SKILL.md` with references and a packaged zip, 7 files.
**Category:** Site monetization and compliance auditing (Google AdSense application readiness and ad-serving policy).
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

yantoumu/adsense-site-auditor-skill is a Codex skill that converts Google AdSense Help, the AdSense Program policies, Google Publisher Policies and Publisher Restrictions into an exhaustive site audit checklist. It checks whether a site is ready to apply for AdSense and whether it would pass review.

The current checklist contains 73 requirement IDs, and every audit must mark each one Pass, Fail, Unknown or N/A. The skill covers eligibility, site ownership, content quality, navigation, crawler access, ads.txt, privacy and consent, and the publisher policies.

## Installation

Copy the skill folder into the Codex skills directory:

```bash
cp -R adsense-site-auditor ~/.codex/skills/
```

Or unpack the packaged zip:

```bash
unzip dist/adsense-site-auditor-skill-2026-06-16.zip -d ~/.codex/skills/
```

Invoke it explicitly with `@adsense-site-auditor`, or `$adsense-site-auditor` on Codex surfaces that use dollar-style invocation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| adsense-site-auditor | 231 | Audit a site for AdSense application readiness across 73 requirement checks. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

AdSense rejections usually fail on discoverable, repeatable issues: thin content, missing privacy disclosure, crawl walls or a missing ads.txt. This skill turns the official policies into a numbered checklist, so a Hermes agent can audit a site against the same categories a reviewer checks instead of guessing.

The explicit Pass, Fail, Unknown, N/A marking is the durable discipline: it forces the agent to render a verdict per requirement rather than a vague "looks mostly fine". The skill also warns that it does not guarantee approval and that official Google documentation wins when it conflicts, which is the right posture for a compliance audit.

## Usage

| You say | What happens |
|---|---|
| "@adsense-site-auditor Audit example.com for AdSense readiness" | The skill checks every requirement and outputs a full Pass/Fail/Unknown/N/A table. |
| "Can my site apply for AdSense?" | The skill audits eligibility, ownership and content readiness. |
| "Why was my AdSense rejected?" | The skill maps the site against the policy checklist. |
| "Check my robots.txt and ads.txt" | The skill verifies crawler access and ads.txt presence. |
| "Is my privacy policy sufficient?" | The skill checks privacy, consent and personalized ads restrictions. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yantoumu/adsense-site-auditor-skill/main/adsense-site-auditor/SKILL.md | head -12
```

After installing, confirm the skill appears under `~/.codex/skills/adsense-site-auditor/`, and check the checklist lives in `references/adsense-requirements.md`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| adsense-site-auditor | Pass | Pass | Warn |

The sample covers the single indexed listing: 2 Pass and 1 Warn across the three scanners. The Snyk verdict is Warn, so read the skills.sh security page before relying on it.

## Limitations

- Snapshot data, verified 2026-12-24: 231 combined installs across 1 indexed listing; 280 GitHub stars; no LICENSE file; last pushed 2026-06-16. Counts drift over time.
- The repository has no LICENSE file, so confirm licensing before redistribution.
- The skill does not guarantee AdSense approval; official Google documentation wins when it conflicts.
- AdSense policies change over time, and the last push was June 2026, so refresh the checklist before a serious audit.
- One scanner returns a Warn verdict, so review it before production use.

## Related

- [UI/UX Agent Skill System - Vendor-Neutral Skill Suite Setup](/hermes/skills/catalog/ui-ux-agent-skill-system-setup)
- [Design Auditor - 19-Rule Design Audit Skill Setup](/hermes/skills/catalog/ashutos1997-claude-design-auditor-skill-setup)
- [web-quality-skills - Google-Grade Web Quality Audits](/hermes/skills/catalog/web-quality-skills-setup)
- [Agentara Skills - AI Builder Skill Suite Setup](/hermes/skills/catalog/agentara-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the explicit @adsense-site-auditor invocation so the skill loads deterministically.
- Demand the full Pass/Fail/Unknown/N/A table, not a summary, so no requirement is skipped.
- Refresh the official Google documentation before a serious audit.
- Run it before submitting an AdSense application, not after a rejection.
- Read references/usage-prompts.md for ready-to-copy prompts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
