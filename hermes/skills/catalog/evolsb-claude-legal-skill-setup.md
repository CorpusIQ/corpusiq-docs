---
title: "Contract Review Skill - Legal Analysis Setup"
description: "evolsb/claude-legal-skill: 0.1K combined installs across 1 listing; CUAD-based contract review with benchmarks and redlines."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/evolsb-claude-legal-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "legal", "contract review"]
---

# Contract Review Skill - Setup Guide

**Source:** [evolsb/claude-legal-skill](https://www.skills.sh/evolsb/claude-legal-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 538 stars, MIT license, `main` branch, last pushed 2026-07-23, one skill at `skill.md` plus example reviews (10 files).
**Category:** Legal contract review for AI coding agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Contract Review is a single Agent Skill for legal analysis that runs in Claude Code, Codex, Cursor and 26+ tools. It is grounded in the CUAD dataset (41 legal risk categories from 510 real contracts) and outputs position-aware review rather than a generic checklist: a risk assessment with severity ratings, a red-flags quick scan, a key-terms table with section references, market-standard benchmarks, negotiability ratings and actual replacement redline language.

The skill is document-type aware (NDA, SaaS/MSA, payment/merchant, M&A, finder/broker) and position-aware: you tell it which party you are, and it adjusts what it flags as risky. It pairs with the author's legal-redline-tools to turn structured JSON redlines into the tracked-changes Word docs and redline PDFs lawyers actually send.

## Installation

The repo's README carries no `npx skills` line; it installs by cloning into an agent's skills directory. The skills.sh listing command is:

```bash
npx skills add evolsb/claude-legal-skill
```

The README's documented install is a git clone into the skills directory:

```bash
# Claude Code
git clone https://github.com/evolsb/claude-legal-skill ~/.claude/skills/contract-review

# OpenAI Codex
git clone https://github.com/evolsb/claude-legal-skill ~/.codex/skills/contract-review
```

Note the skill file is lowercase `skill.md`, not `SKILL.md`. For tracked-changes deliverables, install the companion legal-redline-tools.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| contract-review | 148 | Analyzing contracts and outputting risk assessment, red flags, key terms, benchmarks, negotiability and redlines. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The author's premise is worth reading before the features: commercial legal AI is enterprise-only, open-source legal tooling was incomplete, and generic checklists give the same advice to buyers and sellers. The skill closes that gap by grounding review in a benchmarked dataset and making it position- and document-type-aware, then outputs the actual replacement language rather than a vague "negotiate this".

For a Hermes builder the deliverable contract is the transferable idea: the skill outputs structured JSON redlines, and a companion tool applies them to a document as tracked changes, a redline PDF and an internal memo. That separation of analysis from rendering is exactly how a review skill should hand off to a human, and it is why the author explicitly pairs the two.

The skill is also honest about its ceiling: it states it is not legal advice, defaults to US law, and cites a ContractEval F1 of about 0.62, positioning itself as first-pass review and issue flagging rather than a replacement for counsel on material deals.

## Usage

| You say | What happens |
|---|---|
| "Review this NDA - I'm the receiving party" | Flags confidentiality, non-solicitation and standstill risks from the receiving party's position. |
| "Analyze the indemnification in this MSA - I'm the vendor" | Checks the indemnity against vendor-side market benchmarks and negotiability. |
| "Review this acquisition agreement - I'm the seller" | Walks earnouts, escrow, rep survival and sandbagging from the seller's side. |
| "Check this merchant agreement - what's my chargeback exposure?" | Applies the payment/merchant checklist: reserves, chargebacks, network rules, auto-debit. |
| "Generate a redline PDF" | Outputs redlines.json, then legal-redline-tools applies them as tracked changes and a PDF. |

## Verification

Confirm the skill file exists on the `main` branch before installing (note the lowercase name):

```bash
curl -fsSL https://raw.githubusercontent.com/evolsb/claude-legal-skill/main/skill.md | head -12
```

The example reviews in examples/ show the full output shape. For deliverables, install legal-redline-tools and run legal-redline apply on the generated redlines.json.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| contract-review | Pass | Pass | Warn |

The sample covers the single indexed listing. It passes the Gen Agent Trust Hub and Socket with a Snyk Warn. The skill is a single markdown file with no executable code or hooks; the risk surface is sending contract text to whichever model runs it, so do not paste confidential terms into a shared account.

## Limitations

- Snapshot data, verified 2026-12-22: 148 combined installs across 1 indexed listing; 538 GitHub stars; MIT license; last pushed 2026-07-23. Counts drift over time.
- Not legal advice; the README says to have material terms reviewed by qualified counsel.
- US-law focused by default; provisions vary by jurisdiction.
- Very long contracts may exceed the context window and need section-by-section review.
- The skill outputs analysis and JSON redlines; tracked-changes Word docs and PDFs require the separate legal-redline-tools.

## Related

- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always state your party position (buyer, seller, receiving party); the skill adjusts what it flags as risky based on it.
- Use the red-flags quick scan first for instant danger signs (liability cap under six months, uncapped indemnification, perpetual obligations).
- Pair with legal-redline-tools when the audience is a lawyer; the JSON redlines alone do not render as tracked changes.
- Watch the jurisdiction: non-competes are void in some US states, which the skill flags as it goes.
- Keep the review in a local agent for confidential contracts rather than a shared web account.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
