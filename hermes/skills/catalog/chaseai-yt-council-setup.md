---
title: "Council Skills - Multi-Model Code Review and Build Setup"
description: "chaseai-yt/council: 1.7K combined installs across 8 listings; bring Claude Code, Codex and Gemini together for second opinions and code review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chaseai-yt-council-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "multi-model", "claude code", "codex"]
---

# Council - Setup Guide

**Source:** [chaseai-yt/council](https://www.skills.sh/chaseai-yt/council) via skills.sh - 1.7K combined installs across 8 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 3,930 stars, NOASSERTION license, `main` branch, last pushed 2026-12-16, skills at `skills/` (council, claudex-loop, claudex-route, codex-build, codex-review, jury) plus legacy interview skills in `legacy/` (61 files).
**Category:** Multi-model code review and build orchestration
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 20 Pass, 4 Warn, 0 Fail.

Council (formerly Claudex Loop) brings Claude Code, Codex and Gemini (through Antigravity) together for blind second opinions, back-and-forth discussions, build hand-offs and independent code reviews. A model reviewing its own plan tends to agree with itself, so Council routes the outside view to a different model family and keeps the "whoever built it never grades it" rule.

The skill set layers four levels on top of plain words: Ask (one guest, one round), Back and forth, Hand-off (the guest builds in its own folder) and the full Loop (recon, requirements, plan review, build and cold check). Every result records what a guest actually could and could not do, and connectors stay off unless explicitly enabled.

## Installation

Claude Code plugin:

```text
/plugin marketplace add chaseai-yt/council
/plugin install claudex-loop@claudex-loop
```

Keep `claudex-loop@claudex-loop` in the install command (the marketplace and plugin keep their original names so existing installs still update), then use `/claudex-loop:council`.

Standalone ZIP or manual copy:

```bash
mkdir -p ~/.agents/skills ~/.claude/skills
cp -R skills/. ~/.agents/skills/
cp -R skills/. ~/.claude/skills/
```

Requires Python 3.10+ and at least one of `claude`, `codex` or `agy` signed in; no extra Python packages. Open a new session to pick up the skills (`/council` in Claude Code, `$council` in Codex).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| codex-review | 435 | Have Codex independently review an existing plan while Claude coordinates a bounded revision loop. |
| claudex-loop | 349 | The Council loop: harden a plan with independent review from another model family, then optionally build and cross-inspect. |
| claudex-route | 256 | Recommend a model and a scoped handoff for a task in Claude Code or Codex. |
| codex-build | 252 | Have Codex implement a work order while Claude independently inspects the final changes. |
| grill-me-codex | 197 | Legacy two-act plan hardening: Claude interviews, then Codex adversarially reviews the locked plan. |
| grill-with-docs-codex | 181 | Legacy docs-aware variant of the interview plus Codex review, updating CONTEXT.md and ADRs inline. |
| council | 18 | The main skill: bring a guest from another model family in for an Ask, back-and-forth, hand-off or full loop. |
| jury | 13 | Legacy /jury alias for Council; only for an explicit /jury request. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Second opinions only help when the second opinion is genuinely independent. Council encodes that as a hard rule: the reviewer comes from a family other than the host, the builder never grades its own work, and nothing is settled by vote. For an agent that plans and builds autonomously, that is a concrete answer to "how do I stop shipping my own blind spots".

The loop's structure is also a useful template: recon with an assumptions ledger, questions that only target decisions that change the outcome, a plan with observable acceptance criteria and proof commands, a structured review with verdicts (APPROVED/REVISE/BLOCKED) and evidence, and a cold check by a family that did not build. The plan and review log are append-only artifacts (PLAN.md and PLAN-REVIEW-LOG.md).

Because limits are set with each CLI's own switches rather than by asking the guest to behave, the sandboxing story is explicit and auditable: read rounds cannot write, write rounds are confined to one folder, and commits, pushes and publishing are never asked of a guest.

## Usage

| You say | What happens |
|---|---|
| "Get a second opinion from Codex on this migration plan" | A one-round Ask from a fresh Codex session, compared with your agent's answer. |
| "Council this feature" | The full loop: recon, requirements, a guest plan review, an optional build and a cold check. |
| "Have Codex build this while you do the docs" | A Hand-off: Codex builds in its own folder and your agent inspects before anything lands. |
| "Go back and forth with Codex on this plan" | A Back-and-forth capped at a round limit; unsettled disagreements are reported as such. |
| "Review this plan, mode=review, plan=docs/migration.md, rounds=3" | A review starting from an existing plan with a round cap. |
| "/council live" | Opens a live room where the host and guest exchange messages while you watch. |

## Verification

Confirm the main skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/chaseai-yt/council/main/skills/council/SKILL.md | head -20
```

After installing, run the seat and setup checks (no model quota needed):

```text
python skills/council/scripts/runner.py seats --host claude
python skills/council/scripts/ask.py --check --host claude
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| codex-review | Pass | Pass | Pass |
| claudex-loop | Pass | Pass | Pass |
| claudex-route | Pass | Pass | Pass |
| codex-build | Pass | Pass | Pass |
| grill-me-codex | Warn | Pass | Pass |
| grill-with-docs-codex | Warn | Pass | Pass |
| council | Pass | Pass | Warn |
| jury | Pass | Pass | Warn |

All 8 sampled listings pass Socket. Two legacy skills (grill-me-codex, grill-with-docs-codex) carry a Gen Agent Trust Hub Warn, and council and jury carry a Snyk Warn; none carries a Fail. Read rounds are read-only and guest connectors stay off for new users by default.

## Limitations

- Snapshot data, verified 2026-12-19: 1,701 combined installs across 8 indexed listings; 3,930 GitHub stars; NOASSERTION license; last pushed 2026-12-16. Counts drift over time.
- GitHub reports the license as NOASSERTION while the README badges MIT and the repo ships a LICENSE file; the authors treat the code as MIT.
- With only one model family installed, the guest is a fresh copy of the same tool, which is a second look, not an outside view.
- The folder boundary is enforced by each CLI's own switches and varies by family and setup; read each seat card for what was verified live.
- Council is not a substitute for your review: a clean structured result does not prove the model is right, and guests advise while your agent decides.

## Related

- [dancorreia-swe Skills - Autonomous PR Workflow Setup](/hermes/skills/catalog/dancorreia-swe-skills-setup)
- [difit - Local Diff Viewer and Review Skills](/hermes/skills/catalog/difit-diff-review-setup)
- [pstack Skills - CLI-Agnostic Community Port Setup](/hermes/skills/catalog/mdsmithaustin-pstack-setup)
- [Codex Plugin for Claude Code - Setup Guide](/hermes/skills/catalog/openai-codex-plugin-cc-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Name a guest explicitly to skip the automatic reviewer selection and its one-time connection-test quota use.
- Keep `claudex-loop@claudex-loop` in the plugin install line so existing installs can still update.
- Use `/council live` when you want to watch the exchange and jump in with a note.
- Set `mode=review` and point `plan=` at an existing plan to skip recon and requirements.
- Run the demo (`python skills/council/scripts/watch.py --demo`) with no model calls to learn the viewer first.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
