---
title: "IBL AI Base - Vibe Coding App Skill Suite Setup"
description: "iblai/base: 3.2K combined installs across 96 listings; scaffold production-ready AI apps with SSO auth, chat, profiles, notifications and analytics."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iblai-base-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "ai app development", "nextjs", "vibe coding"]
---

# IBL AI Base - Setup Guide

**Source:** [iblai/base](https://www.skills.sh/iblai/base) via skills.sh - 3.2K combined installs across 96 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 218 stars, MIT license, `main` branch, last pushed 2026-12-21, 96 indexed skills spread across ten folders under `skills/<category>/<name>/SKILL.md` with `.claude/skills/` symlinks and Codex/Cursor adapters (1,705 files).
**Category:** AI app development / vibe coding platform
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 21 Pass, 4 Warn, 2 Fail.

ibl.ai/base is a developer toolkit from ibl.ai for building AI apps on the ibl.ai platform. It scaffolds a production-ready Next.js app with SSO sign-in, an AI chat agent, user profiles, notifications and analytics wired out of the box, backed by the hosted iblai.app environment.

The suite splits into two families: iblai-vibe-* skills mount a visual component in your app, and iblai-api-* skills do the same thing headlessly over REST. Every new app is built from a description with GitHub Spec Kit, which turns the description into a spec, plan and task list you approve before any code is written.

## Installation

The README installs the whole suite with one command:

```bash
npx skills add iblai/base --all
```

Claude Code users can install the plugin instead (the same skills plus an SDK-docs MCP server):

```text
/plugin marketplace add iblai/vibe
/plugin install iblai-vibe@iblai
```

Then start a new app with `/iblai-vibe-start`, which asks four questions before connecting your ibl.ai organization and building. `/iblai-vibe-spec-kit` builds the app from a description, `/iblai-vibe-ops-deploy` gives you a URL, and `/iblai-vibe-ops-build` produces macOS, Windows, iOS and Android builds.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| iblai-notification | 63 | In-app notifications. |
| iblai-account | 59 | User account settings and profile management. |
| iblai-auth | 58 | SSO sign-in and authentication. |
| iblai-analytics | 58 | Usage, transcripts and cost analytics. |
| iblai-profile | 57 | User profile with name, bio and image. |
| iblai-chat | 55 | The AI chat home surface. |
| iblai-invite | 51 | User invitations and roles. |
| iblai-workflow | 48 | Agent workflow configuration. |
| iblai-component | 48 | Pre-built UI components. |
| iblai-test | 38 | Starter app tests with Vitest and Playwright. |
| iblai-vibe-security-prompt-injection | 36 | Prompt injection and LLM security audit. |
| iblai-vibe-security-owasp-audit | 36 | OWASP Top 10 source code audit. |
| iblai-vibe-deslop | 35 | Harden AI-generated code for production. |
| iblai-onboard | 35 | Onboarding flow. |
| iblai-vibe-windows-msix | 34 | Windows MSIX packaging for Tauri apps. |
| iblai-vibe-security-recon | 34 | Recon and attack surface enumeration. |
| iblai-vibe-security-disk-forensics | 34 | Disk image forensics. |
| iblai-vibe-security-dependency-audit | 34 | Dependency and CVE audit. |
| iblai-vibe-security-cloud-audit | 34 | Cloud infrastructure audit. |
| iblai-vibe-local-llm | 34 | On-device LLM inference via Ollama. |
| iblai-vibe-invite | 34 | Invitation UI component. |
| iblai-vibe-iconography | 34 | Iconography guidance. |
| iblai-vibe-agent-task | 34 | Scheduled agent task UI. |
| iblai-vibe-agent-prompt | 34 | Agent prompt configuration UI. |
| iblai-vibe-agent-chat-sidebar | 34 | Chat sidebar UI component. |

The remaining 71 indexed listings range from 22 to 33 installs.

## Why This Matters for Hermes Agents

This suite shows what a mature platform-skill family looks like: every feature ships as a visual component skill plus a headless REST twin, so an agent can wire up SSO, chat, profiles, notifications and analytics without rebuilding the platform glue. The Spec Kit workflow is the notable part: each new app is built from a description into an approved spec, plan and task list before any code is written, with a constitution carrying the publisher's rules.

For builders of agent-native apps, the drift between the install index (96 listings) and the current tree (which uses iblai-vibe-* and iblai-api-* names) is a reminder to verify listing names against the repo before wiring a skill into a workflow. The security folder also doubles as a compact agent-security toolkit, covering prompt injection, OWASP, dependency, cloud, disk and recon audits, worth copying for any agent that touches user data.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new AI app" | `/iblai-vibe-start` asks four questions, connects your ibl.ai organization and builds a starter with SSO, chat, profiles and analytics. |
| "Add on-device LLM support" | iblai-vibe-local-llm documents the Tauri command and event contract for routing chat through Ollama. |
| "Audit my app for prompt injection" | iblai-vibe-security-prompt-injection walks the prompt injection and LLM permission-boundary review. |
| "Harden this AI-generated codebase" | iblai-vibe-deslop runs a multi-pass audit, then applies fixes in safety-tiered order. |
| "Ship a Windows desktop build" | iblai-vibe-windows-msix packages the Tauri app as a signed MSIX for sideloading or the Store. |

## Verification

Confirm the entry and security skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/iblai/base/main/skills/start/iblai-vibe-start/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/iblai/base/main/skills/security/iblai-vibe-security-prompt-injection/SKILL.md | head -12
```

After installing, confirm the skills are present in your agent's skills directory, then run `/iblai-vibe-start` and check it connects to your ibl.ai organization.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| iblai-notification | not parsed | not parsed | not parsed |
| iblai-account | not parsed | not parsed | not parsed |
| iblai-auth | not parsed | not parsed | not parsed |
| iblai-analytics | not parsed | not parsed | not parsed |
| iblai-profile | not parsed | not parsed | not parsed |
| iblai-chat | not parsed | not parsed | not parsed |
| iblai-invite | not parsed | not parsed | not parsed |
| iblai-workflow | not parsed | not parsed | not parsed |
| iblai-component | not parsed | not parsed | not parsed |
| iblai-test | not parsed | not parsed | not parsed |
| iblai-vibe-security-prompt-injection | Pass | Pass | Pass |
| iblai-vibe-security-owasp-audit | Pass | Pass | Pass |
| iblai-vibe-deslop | Pass | Pass | Pass |
| iblai-onboard | not parsed | not parsed | not parsed |
| iblai-vibe-windows-msix | Pass | Pass | Fail |
| iblai-vibe-security-recon | Pass | Warn | Warn |
| iblai-vibe-security-disk-forensics | Pass | Pass | Warn |
| iblai-vibe-security-dependency-audit | Pass | Pass | Warn |
| iblai-vibe-security-cloud-audit | Pass | Pass | Pass |
| iblai-vibe-local-llm | Pass | Pass | Fail |

The sample covers 20 of 96 indexed listings. Eleven listings return not parsed on all three scanners, and the remaining nine split into 21 Pass, 4 Warn and 2 Fail verdicts. Two skills carry a Snyk Fail (iblai-vibe-windows-msix and iblai-vibe-local-llm); review the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 3,189 combined installs across 96 indexed listings; 218 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- Ten indexed listings (iblai-notification, iblai-account, iblai-auth, iblai-analytics, iblai-profile, iblai-chat, iblai-invite, iblai-workflow, iblai-component, iblai-test) carry install counts but have no direct counterpart in the current tree, which uses iblai-vibe-* and iblai-api-* names.
- The toolkit targets the hosted iblai.app environment; running the full platform locally or self-hosting needs a separate license from ibl.ai.
- Eleven of the 20 sampled listings return not parsed verdicts on skills.sh, and two carry a Snyk Fail, so the security posture is only partially visible.
- The README counts 169 skills while skills.sh indexes 96 listings, so the install index is a partial view; the repo catalogue is the fuller source of truth.

## Related

- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [Base44 Skills - AI App Builder Platform Suite Setup](/hermes/skills/catalog/base44-skills-setup)
- [SFCC B2C Developer Tooling - Setup Guide](/hermes/skills/catalog/sfcc-b2c-dev-tooling-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/iblai-vibe-start` first; it is the entry skill that connects the organization and scaffolds the starter.
- Refresh installed skills with `npx skills add iblai/base --all` or `/iblai-vibe-ops-upgrade`; the repo changes often.
- Pick the iblai-vibe-* component skill when you need a screen and the iblai-api-* twin when you need the same thing over REST.
- For a new app, go through Spec Kit (iblai-vibe-spec-kit) rather than hand-coding the scaffold.
- Keep the ibl.ai token out of chat; connect the organization via the browser or two pasted values.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
