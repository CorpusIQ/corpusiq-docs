---
title: "Upwork Skills - Freelancer Agent Suite Setup"
description: "abullaisi/upwork-skills: 1.4K combined installs across 5 listings; free agent skills that run an Upwork freelance business end to end."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/abullaisi-upwork-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "freelancing", "upwork", "proposals"]
---

# Upwork Skills - Setup Guide

**Source:** [abullaisi/upwork-skills](https://www.skills.sh/abullaisi/upwork-skills) via skills.sh - 1.4K combined installs across 5 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 136 stars, MIT license, `main` branch, last pushed 2026-12-15, one skill directory per skill at the repository root, 19 files.
**Category:** Freelancing / Upwork operations (job qualification, proposals, profile optimization, client messaging)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 12 Pass, 3 Warn, 0 Fail.

upwork-skills turns a SKILL.md-compatible agent into a working freelance operator, built from two sources: Upwork's own published guidance and the documented playbook of a Top Rated Plus freelancer. Where official advice and field results disagree, the skills say so and tell you which one wins.

Five skills cover the full loop: qualify jobs before you spend Connects, write proposals that beat the AI flood, answer invitations fast, optimize your profile, and handle the hard client conversations. It is MIT-licensed, community-written, and not affiliated with Upwork.

## Installation

Install all five skills with the skills CLI:

```bash
npx skills add abullaisi/upwork-skills --all
```

Or manually copy any skill folder into your agent's skills directory (`.claude/skills/` for Claude Code, `.agents/skills/` for Codex) and it loads on the next session.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| upwork-profile-optimizer | 314 | Audit and improve your Upwork profile with a prioritized fix list, biggest lever first. |
| upwork-proposal-writer | 309 | Draft or review a proposal using the five-move method from winning field proposals. |
| upwork-job-qualifier | 276 | Decide whether a job post is worth applying to before you spend Connects. |
| upwork-client-messenger | 241 | Draft mid-contract messages for delays, scope creep, rate increases and review asks. |
| upwork-invitation-responder | 236 | Accept, decline, or decline-and-refer an Invitation to Interview fast and well. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Upwork's built-in AI drafts proposals for every freelancer on the platform for free, so generic AI output is now the baseline clients scroll past. These skills encode the parts a platform tool cannot: judgment about which jobs to skip, a proposal method with field corrections that won real contracts, and client-conversation moves tested in real threads.

Each skill is grounded in cited sources, which matters for a Hermes agent because the reasoning is auditable: the agent can show why it skipped a job or phrased a proposal a certain way instead of emitting plausible-sounding advice.

For builders, this is a clean example of a small, focused skill pack where every skill shares one optional context file (`upwork-profile.md`), so the suite stops re-asking for identity and rate once you store it.

## Usage

| You say | What happens |
|---|---|
| "Is this Upwork job worth my Connects?" | Loads upwork-job-qualifier and returns an apply, skip, or apply-with-caution verdict. |
| "Write a proposal for this job" | Loads upwork-proposal-writer and drafts a five-move proposal for the posted job. |
| "A client invited me, help me reply" | Loads upwork-invitation-responder and drafts an accept, decline, or decline-and-refer reply. |
| "Why am I not getting invites?" | Loads upwork-profile-optimizer and scores the profile, returning fixes biggest lever first. |
| "The client keeps adding scope" | Loads upwork-client-messenger and drafts a pushback in a working-professional voice. |
| "Review my proposal draft" | Loads upwork-proposal-writer and reviews the existing draft against the method. |
| "I need to raise my rate" | Loads upwork-client-messenger and drafts the rate-increase message. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/abullaisi/upwork-skills/main/upwork-proposal-writer/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/abullaisi/upwork-skills/main/upwork-job-qualifier/SKILL.md | head -12
```

After installing, confirm each skill directory sits at the repository root and read its SKILL.md frontmatter `description` for the trigger phrases.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| upwork-profile-optimizer | Pass | Pass | Pass |
| upwork-proposal-writer | Pass | Pass | Warn |
| upwork-job-qualifier | Pass | Pass | Warn |
| upwork-client-messenger | Pass | Pass | Pass |
| upwork-invitation-responder | Pass | Pass | Warn |

The sample covers all 5 indexed listings. No skill carries a Fail; three carry a single Snyk Warn (proposal-writer, job-qualifier, invitation-responder). These are prompt-only skills with no installable dependencies, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,376 combined installs across 5 indexed listings; 136 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The README states the guidance was verified as of July 2026, and Upwork mechanics (Connects pricing, badge rules, search behavior) change regularly; each skill flags where official guidance and field results disagree.
- The skills target Upwork specifically and are not affiliated with or endorsed by Upwork.
- Every skill reads an optional `upwork-profile.md` from the working directory or `~/.claude/`; without it, they prompt for your identity and rate each time.

## Related

- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup)
- [Apollo GraphQL Skills - GraphQL and Rust Setup](/hermes/skills/catalog/apollographql-skills-setup)
- [BrowserOS - Agent-First Browser Setup](/hermes/skills/catalog/browseros-setup)
- [Gog CLI - Google Workspace Terminal Skills Setup](/hermes/skills/catalog/gogcli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Create an `upwork-profile.md` once so all five skills stop asking for your identity, niche, portfolio and rate.
- Run the job-qualifier before spending Connects on any post; skipping bad jobs is the highest-leverage move.
- Use the five-move proposal method on design, dev, and adjacent creative or tech jobs.
- Keep proposals in a plain human voice with cited sources, matching the repo's own house rules.
- Pair proposal-writer with profile-optimizer: the proposal earns the profile visit, and the profile closes it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
