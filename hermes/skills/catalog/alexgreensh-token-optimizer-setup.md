---
title: "Token Optimizer - Token-Cost Auditing Skills Setup"
description: "alexgreensh/token-optimizer: 3.0K combined installs across 6 listings; token-cost auditing, dashboard, and coaching skills that cut context waste."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alexgreensh-token-optimizer-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "token optimization", "claude code", "codex", "context", "cost"]
---

# Token Optimizer - Setup Guide

**Source:** [alexgreensh/token-optimizer](https://www.skills.sh/alexgreensh/token-optimizer) via skills.sh - 3.0K combined installs across 6 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [alexgreensh/token-optimizer](https://github.com/alexgreensh/token-optimizer), 3,308 stars, NOASSERTION (the repo ships LICENSE and LICENSE-SMALL-BUSINESS.md and the README carries a PolyForm Noncommercial badge), branch main, last pushed 2026-12-10, not archived. Skills live under skills/<name>/SKILL.md and are mirrored under cowork/, plugins/, and openclaw/, each with references and scripts.

**Category:** Token-cost auditing and context optimization for Claude Code, Codex, OpenCode, OpenClaw, Hermes, and other coding agents.

**Quality Tier:** 🟠 Community. All six listings sampled; token-dashboard carries a Gen Agent Trust Hub Fail, and token-optimizer, token-coach, and fleet-auditor each carry a Snyk Fail.

Token Optimizer cuts the tokens a coding assistant wastes and keeps work alive across sessions and compactions. It runs in the background through hooks: compression of command output and file re-reads, checkpoints before auto-compact, cross-session continuity hints, and a local SQLite audit trail, with a live dashboard that prices savings in API-equivalent dollars. The skills layer on top of that engine: token-optimizer runs the audit and guided fixes, token-dashboard answers what a past session cost, token-coach coaches a token-efficient setup, fleet-auditor covers a whole fleet of agent systems, and resume-checkpoint pulls a prior session's context forward.

For a builder running Claude Code or Codex, the value is that most of it needs no ongoing effort: install once, run the audit once, and the hooks do the rest. The suite is dependency-free, sends no telemetry, and keeps everything it measures in local SQLite files. The caveat is licensing: GitHub reports NOASSERTION and the README badges a PolyForm Noncommercial license, so commercial reuse needs a careful read of LICENSE and LICENSE-SMALL-BUSINESS.md.

## Installation

The recommended path is the Claude Code plugin, followed by a one-time audit:

```bash
/plugin marketplace add alexgreensh/token-optimizer
/plugin install token-optimizer@alexgreensh-token-optimizer
```

Then run /token-optimizer once to set up the hooks; everything else runs automatically. For Hermes, clone the repo and run the installer:

```bash
git clone https://github.com/alexgreensh/token-optimizer.git
token-optimizer/install.sh --hermes
```

After installing, enable auto-update in the plugin marketplace (it is off by default for third-party marketplaces) and run /token-optimizer once.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| token-optimizer | 1,287 | Auditing a Claude Code or Codex setup for context-window waste, fixing it with the user's approval, and measuring the saving. |
| token-dashboard | 518 | Answering what a past session cost with a priced number and opening the Token Optimizer dashboard. |
| token-coach | 477 | Coaching a token-efficient Claude Code or Codex setup from the user's own usage data. |
| fleet-auditor | 452 | Auditing token waste and cost across Claude Code, Codex, OpenClaw, Hermes, and OpenCode, with dollar savings. |
| resume-checkpoint | 175 | Pulling a prior session's checkpoint as fenced, scrubbed recovery context when continuing prior work. |

The remaining listing (token-optimizer-output at 105 installs) is not tabled here.

## Why This Matters for Hermes Agents

Context bloat is a silent cost driver for agent builds: unused skills, stale memory, verbose tool output, and file re-reads all burn tokens on every turn, and the waste compounds across long sessions and compactions. Token Optimizer attacks that waste deterministically with hooks instead of asking the model to try harder, so the savings do not depend on the agent remembering to be concise. For a builder running several agent systems, fleet-auditor and token-dashboard turn a guess about cost into a priced number per session and per system. The fact that the suite is dependency-free, telemetry-free, and local-only matters when the sessions contain proprietary context you would rather not ship anywhere. The trade-off is licensing: the NOASSERTION field and PolyForm Noncommercial badge mean commercial use should be vetted against the repo's two license files before you wire it into a product.

## Usage

| You say | What happens |
|---|---|
| Audit my Claude Code setup for context waste | token-optimizer scans the setup and proposes guided fixes, applied only with your approval. |
| What did yesterday's Garden session cost | token-dashboard prices the session and opens the dashboard. |
| Coach me on a token-efficient setup | token-coach builds a fix plan from your own usage data. |
| Audit token waste across my whole fleet | fleet-auditor reports cost and waste across each agent system in dollars. |
| Continue where I left off | resume-checkpoint pulls the prior session's checkpoint as fenced recovery context. |
| Show me the dashboard | Opens the Token Optimizer dashboard with per-turn tokens and dollar savings. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/alexgreensh/token-optimizer/main/skills/token-optimizer/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-11). After install, run /token-optimizer once; the skill's doctor command and the live dashboard confirm the hooks are wired and the session database is recording.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| token-optimizer | Pass | Warn | Fail |
| token-dashboard | Fail | Pass | Pass |
| token-coach | Pass | Pass | Fail |
| fleet-auditor | Pass | Pass | Fail |
| resume-checkpoint | Pass | Pass | Pass |
| token-optimizer-output | Pass | Pass | Pass |

All six listings carry a verdict. Three Snyk Fail cells (token-optimizer, token-coach, fleet-auditor) and one Gen Agent Trust Hub Fail (token-dashboard) drive the tier; review each before production use.

## Limitations

- Snapshot data, verified December 11, 2026: 3,014 combined installs across 6 indexed listings; 3,308 GitHub stars; NOASSERTION; last pushed 2026-12-10. Counts drift over time.
- GitHub reports NOASSERTION and the README badges a PolyForm Noncommercial license; the repo ships LICENSE and LICENSE-SMALL-BUSINESS.md, so commercial use needs an explicit license review.
- Three skills carry a Snyk Fail (token-optimizer, token-coach, fleet-auditor) and token-dashboard carries a Gen Agent Trust Hub Fail; treat these as unverified until you read the underlying reports.
- The dashboard prices some rows as estimates rather than metered savings; dollar figures are API-equivalent value on a flat plan, not cash back.
- Most of the value is Claude Code and Codex oriented; Hermes and other platforms install through install.sh and receive a subset of the features.

## Related

- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup/)
- [Coding Agent Session Search (cass) - Setup Guide](/hermes/skills/catalog/coding-agent-session-search-setup/)
- [Context7 Skill - Live Library Docs for Agents](/hermes/skills/catalog/lufox-digital-context7-skill-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /token-optimizer once after install; the audit is the only step that is not automatic, and it sets up the hooks everything else relies on.
- Enable auto-update in the plugin marketplace right after install; third-party marketplaces ship with it off by default.
- Read LICENSE and LICENSE-SMALL-BUSINESS.md before commercial use; NOASSERTION plus the PolyForm Noncommercial badge is not a permissive grant.
- Trust only the metered rows on the dashboard; estimated rows are labeled, and the subtotal mixes metered and estimated values.
- For a fleet, start with fleet-auditor to find the worst single system before tuning individual setups.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
