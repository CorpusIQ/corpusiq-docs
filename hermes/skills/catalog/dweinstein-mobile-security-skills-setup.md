---
title: "Mobile Security Skills - MASTG Audit Suite Setup"
description: "dweinstein/mobile-security-skills: 0.7K combined installs across 13 listings; MASVS/MASTG mobile app security testing skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dweinstein-mobile-security-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "mobile security", "masvs", "penetration testing"]
---

# Mobile Security Skills - Setup Guide

**Source:** [dweinstein/mobile-security-skills](https://www.skills.sh/dweinstein/mobile-security-skills) via skills.sh - 0.7K combined installs across 13 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 67 stars, no LICENSE file, `main` branch, last pushed 2026-11-29, `skills/<skill-name>/SKILL.md` layout with 14 files.
**Category:** Mobile application security testing
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 36 Pass, 1 Warn, 2 Fail.

Mobile Security Skills (MASTG Skills) is a shareable collection of Claude Code and Codex agent skills for mobile application security testing, built on OWASP MASVS v2, the OWASP MASTG testing guide and NowSecure secure development best practices. Eight audit skills map one-to-one to the MASVS control groups (storage, crypto, auth, network, platform, code, resilience and privacy), and four planning and compliance skills generate threat models, checklists, pentest plans and development guidance.

The top listings are the network and storage audits and the MASVS checklist builder (64 to 65 installs each), followed by the auth and development guidance skills. The full suite covers all 8 MASVS control groups with 24 individual controls, and applies NowSecure's three-tier risk policy to scope how deep an audit should go.

## Installation

The README carries no `npx skills add` line and offers three manual routes. As a project plugin, add the path to your project's `.claude/settings.json`:

```json
{
  "plugins": [
    "/path/to/mastg-skills"
  ]
}
```

Or copy the skills into a project or your personal directory:

```bash
cp -r skills/* /path/to/your-project/.claude/skills/
cp -r skills/* ~/.claude/skills/
```

The skills.sh listing command for the collection is `npx skills add dweinstein/mobile-security-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| network-security-check | 65 | Check TLS configuration, certificate pinning, cleartext traffic and API security against MASVS-NETWORK. |
| masvs-checklist | 65 | Generate a MASVS v2 compliance checklist with MASTG test mappings and a gap analysis. |
| secure-storage-audit | 64 | Audit how an app stores sensitive data locally against MASVS-STORAGE. |
| auth-assessment | 60 | Assess login flows, biometric auth, session management and MFA against MASVS-AUTH. |
| secure-mobile-dev-guide | 57 | Provide secure development guidance with code examples for Android and iOS. |
| privacy-audit | 56 | Audit data minimization, tracking, consent and user data control against MASVS-PRIVACY. |
| platform-interaction-review | 56 | Review IPC, WebViews, deep links, URL schemes and permissions against MASVS-PLATFORM. |
| mobile-threat-model | 55 | Create a STRIDE threat model mapped to MASVS controls with NowSecure risk tiering. |
| crypto-review | 54 | Review encryption, key management, hashing and RNG against MASVS-CRYPTO. |
| resilience-assessment | 53 | Assess anti-tampering, root or jailbreak detection and obfuscation against MASVS-RESILIENCE. |
| code-quality-scan | 49 | Scan dependencies, input validation, injection flaws and platform versions against MASVS-CODE. |
| mobile-pentest-plan | 48 | Generate a penetration testing plan based on MASTG methodology and NowSecure practices. |
| maswe-mapper | 7 | Map security findings from a report or audit to MASWE weakness enumeration IDs. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Mobile security reviews are checklist-heavy work where the standard itself is the deliverable, and these skills encode the OWASP standards as reusable instructions. An agent can run a per-category audit that checks the right MASVS controls and maps findings to the right MASTG tests without holding the whole standard in context.

The skills also normalize findings across engagements: maswe-mapper converts free-text findings to MASWE identifiers, and masvs-checklist produces a compliance document a team can track. That turns a one-off review into comparable, repeatable artifacts.

The NowSecure risk tiering is the practical hook: an app with no sensitive data needs basic checks, while a flagship app needs resilience and advanced privacy controls, so the skills let an agent scale audit depth to the app instead of running everything everywhere.

## Usage

| You say | What happens |
|---|---|
| "Audit how this app stores sensitive data" | Runs secure-storage-audit against local storage, logs, backups and clipboard. |
| "Check this app's TLS and certificate pinning" | Runs network-security-check against MASVS-NETWORK controls. |
| "Review this app's encryption and key management" | Runs crypto-review against MASVS-CRYPTO controls. |
| "Generate a MASVS checklist for my app" | Builds a MASVS v2 compliance checklist with MASTG test mappings. |
| "Threat model my mobile app before launch" | Creates a STRIDE threat model mapped to MASVS controls. |
| "Plan a mobile app pentest" | Generates a MASTG-based penetration testing plan. |
| "Map these findings to MASWE IDs" | Standardizes free-text findings to MASWE weakness identifiers. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dweinstein/mobile-security-skills/main/skills/masvs-checklist/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/dweinstein/mobile-security-skills/main/skills/network-security-check/SKILL.md | head -12
```

After installing, confirm the skills appear under `.claude/skills/` or `~/.claude/skills/`, then read one `SKILL.md` to confirm it names its MASVS category and MASTG test references.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| network-security-check | Pass | Pass | Pass |
| masvs-checklist | Pass | Pass | Pass |
| secure-storage-audit | Pass | Pass | Fail |
| auth-assessment | Pass | Pass | Pass |
| secure-mobile-dev-guide | Pass | Pass | Pass |
| privacy-audit | Pass | Pass | Pass |
| platform-interaction-review | Pass | Pass | Pass |
| mobile-threat-model | Pass | Pass | Pass |
| crypto-review | Pass | Pass | Fail |
| resilience-assessment | Pass | Pass | Pass |
| code-quality-scan | Pass | Pass | Warn |
| mobile-pentest-plan | Pass | Pass | Pass |
| maswe-mapper | Pass | Pass | Pass |

The sample covers all 13 indexed listings with 36 Pass, 1 Warn and 2 Fail verdicts. The two Fail results are Snyk verdicts on secure-storage-audit and crypto-review, and the one Warn sits on code-quality-scan. The skills are instruction markdown rather than bundled scanners, so the Fail findings reflect dependency analysis more than runtime behavior.

## Limitations

- Snapshot data, verified 2026-12-22: 689 combined installs across 13 indexed listings; 67 GitHub stars; no LICENSE file; last pushed 2026-11-29. Counts drift over time.
- The repo has no LICENSE file and GitHub reports no license, so confirm redistribution terms with the author before embedding the skills.
- The skills are markdown guidance keyed to OWASP MASVS/MASTG and NowSecure; they do not bundle or run scanners themselves, so an agent still needs the target app's source and its own tooling.
- Two sampled skills carry a Snyk Fail and one a Warn; re-check the security pages before production use.
- The audit depth depends on the app's NowSecure tier, so a generic run may over-check or under-check without the tiering step.

## Related

- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Chalk AI Plugins - Claude Code & Codex Marketplace Setup](/hermes/skills/catalog/chalk-ai-chalk-ai-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the tiering step first so the audit matches the app's NowSecure risk tier instead of checking everything.
- Pair an audit skill with maswe-mapper to normalize findings into MASWE IDs for a compliance report.
- Keep masvs-checklist as the closing artifact so every audit ends in a trackable compliance document.
- Read the target `SKILL.md` frontmatter before running, since each names its MASVS category and test references.
- Use secure-mobile-dev-guide when a developer asks how to implement something securely, not just when you need an audit.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
