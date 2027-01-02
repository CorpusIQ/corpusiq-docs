---
title: "Sign-Off - Agent Decision Board Setup"
description: "umeranjum17/sign-off: 0.4K combined installs across 2 listings; ask coding agents questions and review their work from one board."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/umeranjum17-sign-off-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "agent approval", "decision board", "human in the loop", "work review"]
---

# Sign-Off - Setup Guide

**Source:** [umeranjum17/sign-off](https://www.skills.sh/umeranjum17/sign-off) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 0 stars, MIT license, main branch, last pushed 2026-11-16, the CLI skill under `skills/` and the verification skill under `.agents/skills/`, with a web board, docs and a ticket adapter, 545 files.
**Category:** Agent decision and sign-off board: ask yes/no, pick-one and design questions, then review plans and proof from one board
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 2 Fail.

sign-off collects the questions your coding agents ask you into one local board and saves each answer for the agent that asked it. When several agents need you at once, instead of hunting through terminals you open one board: answer a yes/no or pick-one question, comment on the part of a plan or report you want changed, and open screenshots and recordings as proof that work is done.

The suite is small: a CLI skill (`sign-off-axi`) that posts questions to the board, and a verification skill (`done-done-verify-sign-off`) that drives the CLI the way a user does and captures proof it works. The board runs on your machine and installs as an app; a phone needs a reachable address.

## Installation

Requires Node.js 22.5 or newer. The README carries no `npx skills add` command; the skills.sh listing command is `npx skills add umeranjum17/sign-off`. The README installs the CLI, which sets up the skill for your agent:

```sh
npm install -g sign-off-axi
sign-off-axi init --agent codex
sign-off-axi open
```

`sign-off-axi init --agent <agent>` installs the skill for the agent you choose (see `docs/commands.md` for other agents). Open the printed link and tell your agent to use the sign-off skill when it needs your answer. A live demo runs in the browser with no install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sign-off-axi | 409 | Ask yes/no, pick-one or A/B/C design questions on a local review board and read back answers with the sign-off-axi CLI. |
| done-done-verify-sign-off | 1 | Drive the sign-off CLI the way a user does and capture proof it works, keeping the feature map honest. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

The moment an agent needs a human decision is where most autonomous workflows break: the question lands in a terminal, the human misses it, and the agent either stalls or guesses. sign-off gives that decision a fixed home, so a Hermes agent can post a yes/no or design choice and keep working on everything that does not depend on the answer.

The proof path is the other half. Instead of an agent typing "done", sign-off attaches screenshots and recordings to a card, so the human verifies finished work before signing off. The verification skill closes the loop by exercising the CLI the way a user does and capturing evidence, which keeps the feature map honest rather than asserted.

For builders who run agents in parallel, the board collapses many agents' questions into one inbox with a delivery trail (Sent, Delivered, Read, Replied), so nothing waits in a forgotten terminal.

## Usage

| You say | What happens |
|---|---|
| "Ask me which logo design to use" | Loads sign-off-axi and posts a pick-one question with the mock options to the board. |
| "Confirm this plan before I build" | Loads sign-off-axi and posts the plan for approval, then reads back your answer. |
| "Show me proof this feature works" | The agent attaches screenshots or a recording to the card for you to inspect. |
| "Track this work as tickets I can follow" | The board links tickets and epics from your own ticket system through an adapter. |
| "Comment on this section of the report" | You comment on the part in view and the agent reads the change request. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/umeranjum17/sign-off/main/skills/sign-off-axi/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/umeranjum17/sign-off/main/.agents/skills/done-done-verify-sign-off/SKILL.md | head -8
```

After installing, run `sign-off-axi open` and confirm the board loads; then ask your agent to post a test question and verify it appears in Today.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sign-off-axi | Pass | Pass | Fail |
| done-done-verify-sign-off | Pass | None | Fail |

The sample covers both indexed listings, with 3 Pass, 0 Warn and 2 Fail across the three scanners. Both Snyk cells read Fail, and the Socket cell for done-done-verify-sign-off reads None, so there is no Socket result for that skill. The board runs locally on your machine; re-check the skills.sh security pages before production use.

## Limitations

- Snapshot data, verified 2027-01-02: 410 combined installs across 2 indexed listings; 0 GitHub stars; MIT; last pushed 2026-11-16. Counts drift over time.
- Both sampled skills carry a Snyk Fail, and done-done-verify-sign-off has no Socket result; treat the suite as community code pending your own review.
- The board runs on your machine; a phone needs a reachable address, and installing the app requires HTTPS or localhost.
- Offline mode shows the last update only; sends fail and are not queued when the device is offline.
- The CLI and skill work without a supervisor, but the optional Claude Code owner dispatcher is needed to resume the author for follow-up questions.

## Related

- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `sign-off-axi init --agent <agent>` for each agent you run, so each one posts to the same board.
- Use the leash setting so guarded asks always wait instead of letting the agent take a default.
- Approve screenshots and recordings before you sign off; the proof is the point of the board.
- Keep the board local by default; only open it to a network when you actually review from a phone.
- Discard an ask for a reason and use Undo; archived cards stay available to restore.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
