---
title: "ScanAISlop Skills - Code Quality Gate Setup"
description: "scanaislop/skills: 0.1K combined installs across 1 listing; the aislop code-quality gate that scans and fixes AI slop before handoff."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/scanaislop-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "code quality", "linting", "ai slop", "guardrail"]
---

# ScanAISlop Skills - Setup Guide

**Source:** [scanaislop/skills](https://www.skills.sh/scanaislop/skills) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 7 stars, MIT license, `main` branch, last pushed 2026-11-13, one skill at `skills/aislop/SKILL.md` with examples, evals and references, 13 files.
**Category:** Code quality gate and coding guardrail (scan, fix and report AI slop)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

scanaislop/skills is the agent skill for aislop, a code-quality CLI that scans an agent's output for "slop" (low-quality, repetitive or incorrect AI-written code) and fixes it. The single skill (aislop) is designed to fire automatically when an agent finishes editing and prepares to hand control back, and it also triggers on commit, push, PR or phrases like "remove slop" or "score my code".

The skill scans with aislop, fixes the mechanical findings, addresses the rest in-session in the project's own style, then reports what changed. It ships example runbooks, a fix guide and prevention notes, and is installable across every skills.sh-compatible agent.

## Installation

Install the skill, with flags to pick a single skill, a specific agent, or user scope:

```bash
npx skills add scanaislop/skills
```

```bash
npx skills add scanaislop/skills -s aislop -g
```

The underlying aislop CLI is a separate package (github.com/scanaislop/aislop); the skill drives it. Run `npx skills add --help` to see the full flag list.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| aislop | 126 | Code-quality gate: scan with aislop, fix mechanical findings, address the rest in-session. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

AI-written code has a recognizable failure mode: plausible-looking but redundant, over-commented or subtly wrong output that passes a glance and fails a review. aislop turns that into a mechanical gate: scan before handoff, fix what is mechanical, and address the rest in the project's own style, then report what changed.

For a Hermes agent, the value is a clean handoff boundary. The skill fires at the exact moment the agent would otherwise stop, which means the slop check is not something the user has to remember to request. Its examples include a before-commit run, a CI gate and a manual-pass green scan, so the same skill serves a quick check and a pipeline guardrail.

## Usage

| You say | What happens |
|---|---|
| "Review my code for slop" | aislop scans the edits and lists findings. |
| "Fix the slop before commit" | aislop fixes mechanical findings and addresses the rest in the project style. |
| "Score my code" | aislop runs the quality gate and reports a score. |
| "Run aislop on my PR" | aislop checks the changed files and reports what changed. |
| "Set up a CI gate" | aislop applies the ci-gate example to block slop in the pipeline. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/scanaislop/skills/main/skills/aislop/SKILL.md | head -8
```

After installing, run `npx skills add scanaislop/skills --list` to preview the skill, then ask the agent to run aislop on a recent change.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| aislop | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2027-01-02: 126 combined installs across 1 indexed listing; 7 GitHub stars; MIT; last pushed 2026-11-13. Counts drift over time.
- The skill drives the aislop CLI, so the CLI must be installed and reachable for scans to run.
- The skill's auto-invocation depends on it being in context at handoff time; it is not a guaranteed pre-commit hook by itself.
- With a single listing, the coverage of this guide is narrow; the skill has no sibling skills to fall back on.

## Related

- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)
- [Code Humanizer - AI Code Slop Removal Setup](/hermes/skills/catalog/leonardnju-code-humanizer-setup)
- [AntiSlopUI Skills - AI Slop Filter Setup](/hermes/skills/catalog/vanszs-antislopui-setup)
- [Unslop - De-AI Writing Skill for Agents](/hermes/skills/catalog/unslop-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the skill fire at handoff rather than calling it only when asked, so the check is automatic.
- Use the CI gate example to make slop a pipeline blocker, not a manual review step.
- Read the fix guide first so the agent distinguishes mechanical fixes from in-session style changes.
- Keep the aislop CLI up to date separately from the skill, since the skill drives it.
- Run `--list` before installing to confirm the skill name and scope flags.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
