---
title: "Quota Axi - Agent Quota Window Setup"
description: "kunchenguid/quota-axi: 1.9K combined installs across 6 listings; lets your agents see LLM subscription quota windows before spending."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kunchenguid-quota-axi-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "quota", "llm costs", "cli"]
---

# Quota Axi - Setup Guide

**Source:** [kunchenguid/quota-axi](https://www.skills.sh/kunchenguid/quota-axi) via skills.sh - 1.9K combined installs across 6 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 189 stars, MIT license, `main` branch, last pushed 2026-12-12, six skills under `skills/` plus the quota-axi Node CLI (262 files).
**Category:** LLM quota and usage visibility
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 16 Pass, 1 Warn, 1 Fail.

Quota Axi lets agents see your LLM subscription quota windows before they decide where work can safely run. It reports local Claude, Codex, Cursor, GitHub Copilot, Grok, Kimi, Z.AI, Alibaba, OpenCode Go, Antigravity, Command Code, MiniMax, MiMo, DeepSeek, OpenRouter, ElevenLabs, Devin, Muse and Higgsfield quota in one AXI-shaped call, reading from local auth sources with no routing and no credential minting.

The project is deliberately data-only: it reports remaining usable runway, percentages, reset times and pace, and publishes one derived per-scope selection signal, but it never recommends a provider, model or route. The main skill is minimal, pointing the agent at the live CLI guidance through `npx -y quota-axi` so installed copies do not duplicate changing CLI instructions.

## Installation

The README recommends installing the Agent Skills format skill (requires Node.js 22.19 or newer):

```bash
npx skills add kunchenguid/quota-axi --skill quota-axi -g
```

Drop `-g` for a per-project install, or use the CLI directly:

```bash
npx -y quota-axi
npm install -g quota-axi
```

The `-g` flag installs for all projects (for example `~/.claude/skills/`); the CLI may report `PromptScript does not support global skill installation` even when the skill landed, so check the agent's skills directory for `quota-axi/SKILL.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| quota-axi | 1,578 | Reports local LLM quota windows via the quota-axi CLI with runway, pace and reset times. |
| quota-interpretation | 66 | Rules for quota interpretation, pace calculation and output tier rendering. |
| provider-onboarding | 66 | Rules and checklist for onboarding new quota providers or adapters. |
| provider-adapters | 66 | Provider-specific auth sources, quota windows, endpoint shapes and quirks. |
| cache-architecture | 66 | Cache storage locations, permissions, scoping and lifecycle management. |
| release-ci | 65 | Release automation, CI workflows and release-please configuration. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Agents spend quota as if it were free, and vendor dashboards are not shaped for shell automation. Quota Axi fixes the information gap: before a long run, the agent can check a provider's remaining runway and reset time and decide whether it is safe to keep spending, without a human tabbing through dashboards.

The data-only design is the part worth studying. The tool refuses to route, recommend, proxy, log in, import cookies or mint credentials, and it publishes its one comparative signal as computed data, leaving any ranking decision to the consumer. That separation between measurement and decision is a clean pattern for any agent-facing cost tool.

The minimal-skill pattern is also transferable: the installed skill is a thin pointer to `npx -y quota-axi`, so the repository stays the source of truth and skill copies never go stale.

## Usage

| You say | What happens |
|---|---|
| "How much Claude quota do I have left?" | Runs the quota report and returns runway, percentage and reset time. |
| "Is it safe to keep spending on this provider?" | Reads local auth sources and returns the pace-versus-reset signal. |
| "Compare my local provider headroom" | Reports per-scope selection signals across the configured providers. |
| "Give me the quota as JSON" | Returns the normalized output model instead of the compact TOON form. |
| "Which provider should I use right now?" | Returns the derived selection signal as data, leaving the routing choice to you. |
| "Show me the live CLI help" | Points the agent at `npx -y quota-axi` for current instructions. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kunchenguid/quota-axi/main/skills/quota-axi/SKILL.md | head -12
```

After installing, run `npx -y quota-axi` and confirm it prints a quota report; the skill needs no API key because it reads local provider auth sources you have already configured.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| quota-axi | Fail | Pass | Pass |
| quota-interpretation | Pass | Pass | Pass |
| provider-onboarding | Pass | Pass | Pass |
| provider-adapters | Pass | Pass | Warn |
| cache-architecture | Pass | Pass | Pass |
| release-ci | Pass | Pass | Pass |

The sample covers all 6 indexed listings. Five skills are clean or near-clean, but the main `quota-axi` skill carries a Fail on the Gen Agent Trust Hub, and `provider-adapters` carries a Snyk Warn. The CLI reads local credential stores and, for expired tokens with a refresh token, may delegate renewal to a vendor's own CLI, so read the Security Posture section of the README before relying on it.

## Limitations

- Snapshot data, verified 2026-12-19: 1,907 combined installs across 6 indexed listings; 189 GitHub stars; MIT license; last pushed 2026-12-12. Counts drift over time.
- The main skill carries a Gen Agent Trust Hub Fail; review the README's Security Posture notes before production use.
- Quota reads depend on local auth sources that you have already configured; providers whose credentials live in native secure stores can stay stale until permission is granted.
- The skill is a thin pointer to live CLI guidance, so its installed content is intentionally minimal.

## Related

- [Agent Desktop - Computer Use for Agents Setup](/hermes/skills/catalog/agent-desktop-setup)
- [BMAD Labs Skills - Architecture and Delivery Toolkit](/hermes/skills/catalog/bmad-labs-skills-setup)
- [Paseo Skills - A Fleet of Coding Agents](/hermes/skills/catalog/paseo-orchestration-skills-setup)
- [UX UI Agent Skills - Design Gates for Coding Agents](/hermes/skills/catalog/ux-ui-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the compact TOON output by default; agents spend fewer tokens parsing quota state.
- Keep the CLI out of your prompts as a tool call; it reads local state and needs no key pasted anywhere.
- Re-check the Gen Agent Trust Hub page on skills.sh for `quota-axi` before you trust it in a shared environment.
- Drop `-g` when you want the skill scoped to one project instead of every project.
- Remember the tool only measures; it never picks a provider, so pair it with your own routing policy.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
