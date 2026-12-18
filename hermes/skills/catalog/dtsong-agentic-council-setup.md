---
title: "Agentic Council - Multi-Agent Deliberation Setup"
description: "dtsong/agentic-council: 3.2K combined installs. Convene 20 agentic specialists across 66 skills to deliberate on hard engineering problems."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dtsong-agentic-council-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "orchestration", "architecture"]
---

# Agentic Council - Setup Guide

**Source:** [dtsong/agentic-council](https://www.skills.sh/dtsong/agentic-council) via skills.sh - 3.2K combined installs across 66 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** [dtsong/agentic-council](https://github.com/dtsong/agentic-council) (6 stars; Apache-2.0; pushed 2026-07-16; branch main; 66 skills in `skills/<agent>-<name>/SKILL.md`, 38 `agents/*.md` personas, 9 `commands/*.md`, plus docs and references, 142 files total)
**Category:** Multi-Agent Orchestration / Software Architecture
**Quality Tier:** 🟢 Green. 20 of 66 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

agentic-council convenes a roster of specialist agents to work a hard engineering problem from every angle. An architect reasons about boundaries, a skeptic names what could break, a tuner argues about cost at scale, a guardian flags the privacy footprint, and a steward turns the resulting positions into a unified design and a phased plan ready to hand to `/ship`. The README frames it as a fix for the fact that hard problems rarely have one right answer.

Every phase writes to `.claude/council/sessions/<slug>/` as it happens, so nothing is lost to a context window. Sessions can be resumed days later, listed across projects, archived to a GitHub issue, or replayed to answer "why did we do it this way?". It is Claude Code only: deliberation runs on Claude Code's dynamic-workflows runtime, with the experimental agent-teams flag as an optional enhancement.

## Installation

The README has no `npx skills add` line; it installs as a Claude Code plugin. The skills.sh listing command is:

```bash
npx skills add dtsong/agentic-council
```

README install, run inside Claude Code:

```
/plugin marketplace add https://github.com/dtsong/agentic-council
/plugin install agentic-council
```

Optionally enable agent teams for live panel steering in `--meet` and team-based execution:

```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pqc-readiness | 51 | Assess post-quantum cryptography migration readiness and plan phased replacements |
| finance-reconciliation | 51 | Reconcile a balance-sheet account during close with sub-ledger to GL ties |
| finance-journal-entries | 51 | Construct a GAAP/IFRS journal entry with debit/credit and account coding |
| embedded-architecture | 51 | Design firmware architecture for embedded or IoT devices |
| hw-sw-boundary | 50 | Review the hardware/software security interface and DMA protection config |
| edge-case-enumeration | 50 | Systematically discover edge cases via structured enumeration |
| threat-model | 49 | Apply STRIDE threat modeling to proposed features |
| rag-architecture | 49 | Design a RAG pipeline from chunking through retrieval optimization |
| monetization-design | 49 | Design pricing tiers, paywalls and subscription infrastructure |
| i18n-review | 49 | Review internationalization readiness, RTL and string externalization |
| fleet-management | 49 | Design IoT fleet provisioning, OTA updates and telemetry |
| finance-variance-analysis | 49 | Explain actual-vs-plan variance with volume/price/mix decomposition |
| finance-tax-research | 49 | Answer tax questions with authoritative IRC and Treasury research |
| failure-mode-analysis | 49 | Identify failure scenarios and cascade analysis for infrastructure changes |
| enterprise-search-strategy | 49 | Surface organizational knowledge buried across internal sources |
| device-integration | 49 | Design integration for device APIs like camera, sensors and Bluetooth |
| crypto-review | 49 | Review cryptographic implementations for soundness and key management |
| compliance-review | 49 | Review features against GDPR, CCPA and HIPAA data-flow requirements |
| a11y-audit | 49 | Audit WCAG 2.2 AA accessibility and keyboard navigation |

The remaining 47 indexed listings range from 48 to 48 installs.

## Why This Matters for Hermes Agents

Single-agent reasoning has a blind spot: one model, one set of priors, and no one to argue back. agentic-council makes adversarial review structural by seating a skeptic, a guardian, a cipher and a warden against an architect, a strategist and an operator, then running three rounds of position, challenge and synthesis. The result is a design that has already survived a hostile reader, which is the part most solo agents skip.

The second gain is the on-disk record. Every round, position and decision lands in `.claude/council/sessions/<slug>/`, and subsequent agents read prior rounds from disk so context flows agent-to-agent without bloating the parent window. A 9-agent, 3-round deliberation stays lean because each agent only loads what it needs, and the whole trail is replayable weeks later.

The third is domain depth. The 66 skills pair each council agent with 2 to 4 first-class capabilities, from `cipher-pqc-readiness` for post-quantum migration to `finance-reconciliation` for close-cycle work, which means the council can be pointed at security, finance, embedded or product problems and actually have the vocabulary for them rather than improvising.

## Usage

| You say | What happens |
|---|---|
| "Should we migrate from Node to Bun?" | /council --brainstorm seats three agents for a fast gut check |
| "Add a tournament coach feature to our chess app" | /council runs interview, assembly, three rounds and a phased plan |
| "Audit our authentication stack" | /council --audit seats Cipher, Warden, Guardian and Skeptic for an adversarial review |
| "Re-architect the billing stack" | /council --meet runs a cross-examination with no action plan |
| "Why did we choose AWS?" | /council --resume <slug> replays the archived deliberation |
| "Threat-model this feature" | threat-model applies STRIDE and returns rated risks with mitigations |

## Verification

Read a flagship skill and the install doc before adopting. The URLs below returned HTTP 200 when checked with curl on Dec 18, 2026:

```bash
curl -sL https://raw.githubusercontent.com/dtsong/agentic-council/main/skills/architect-api-design/SKILL.md
curl -sL https://raw.githubusercontent.com/dtsong/agentic-council/main/INSTALL.md
```

Then confirm the plugin installed and inspect the shipped commands:

```bash
/council --help
/council --list
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pqc-readiness | Pass | Pass | Pass |
| finance-reconciliation | Pass | Pass | Pass |
| finance-journal-entries | Pass | Pass | Pass |
| embedded-architecture | Pass | Pass | Pass |
| hw-sw-boundary | Pass | Pass | Pass |
| edge-case-enumeration | Pass | Pass | Pass |
| threat-model | Pass | Pass | Pass |
| rag-architecture | Pass | Pass | Pass |
| monetization-design | Pass | Pass | Pass |
| i18n-review | Pass | Pass | Pass |
| fleet-management | Pass | Pass | Pass |
| finance-variance-analysis | Pass | Pass | Pass |
| finance-tax-research | Pass | Pass | Pass |
| failure-mode-analysis | Pass | Pass | Pass |
| enterprise-search-strategy | Pass | Pass | Pass |
| device-integration | Pass | Pass | Pass |
| crypto-review | Pass | Pass | Pass |
| compliance-review | Pass | Pass | Pass |
| a11y-audit | Pass | Pass | Pass |
| visual-audit | Pass | Pass | Pass |

The 20 sampled skills are all Pass across Gen Agent Trust Hub, Socket and Snyk, and the remaining 46 listings carry no parsed verdicts yet. The README states no telemetry and no network calls outside the agent runtime itself, and `scripts/validate.py` runs 7 structural checks including frontmatter completeness and no hardcoded user paths.

## Limitations

- Claude Code only. Deliberation depends on Claude Code's dynamic-workflows runtime, so Codex, Cursor and Gemini agents cannot run the council engine today, though the persona and SKILL.md frontmatter are deliberately portable.
- Real token cost. A 5-agent standard session runs roughly 80 to 120K tokens on `lean` and 180 to 270K on `max`; the engine prints an estimate before anything spawns, but it is a paid deliberation, not a free chat.
- The index and the tree differ in naming. Indexed listings use bare names (`api-design`) while the tree prefixes them by council member (`skills/architect-api-design/SKILL.md`), so map a listing to its directory before fetching.
- Only 20 of 66 listings carry parsed skills.sh verdicts; the other 46 are unverdictied at snapshot time.
- The install index also outruns the README's own count: the README says "Skills bundled (60)" while the tree holds 66 skill directories.
- Snapshot data, verified 2026-12-18: 3,197 combined installs across 66 indexed listings; 6 GitHub stars; Apache-2.0; last pushed 2026-07-16. Counts drift over time.

## Related

- [Synapse A2A Skills - Multi-Agent Orchestration Setup](/hermes/skills/catalog/s-hiraoku-synapse-a2a-setup)
- [The Claude Protocol - Multi-Agent Orchestration Setup](/hermes/skills/catalog/avivk5498-the-claude-protocol-setup)
- [AG2 Skills - Multi-Agent Framework Developer Setup](/hermes/skills/catalog/ag2ai-ag2-skills-setup)
- [Alethe Orchestrate - Multi-Agent Orchestration Skill Setup](/hermes/skills/catalog/alethe-orchestrate-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the roster gate before anything spawns: the engine shows a token estimate there, and that is your only cheap moment to swap `max` for `lean`.
- Set `/model` to opus or fable before a big session; the conductor runs on your model, and that is the single biggest quality lever.
- Use `--brainstorm` for gut checks and reserve `--deep` for max rigor; the cost difference is an order of magnitude.
- Archive finished sessions to a GitHub issue with `/council --archive <slug>` so decisions survive the workspace.
- Run the audit mode first against an existing system before trusting the council on a greenfield design; it is the fastest way to see the roster in action.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
