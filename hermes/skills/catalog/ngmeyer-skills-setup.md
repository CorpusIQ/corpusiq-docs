---
title: "Ngmeyer Skills - Thinking and Process Suite Setup"
description: "ngmeyer/skills: 3.8K combined installs across 12 indexed listings; composable agent skills for deciding, writing, remembering and improving work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ngmeyer-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "writing", "decision making", "seo"]
---

# Ngmeyer Skills - Setup Guide

**Source:** [ngmeyer/skills](https://www.skills.sh/ngmeyer/skills) via skills.sh - 3.8K combined installs across 12 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-12-13, twelve skills under `skills/engineering/` and `skills/productivity/` (90 files).
**Category:** Agent skills for thinking, decision, writing and process
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 27 Pass, 8 Warn, 1 Fail.

Ngmeyer/skills is a set of twelve small, composable, model-agnostic agent skills built by Neal Meyer for deciding, writing, remembering and improving, rather than generating code. Each skill is a single self-contained directory that can be read in a minute and forked, and the suite works in Claude Code, Codex, Cursor, Grok and any agent that reads a SKILL.md.

The collection targets the failure modes the author kept hitting with coding agents: the agent agrees when it should push back, the big decision gets made in a chat window, the setup quietly rots, session context vanishes at close, and prose comes out sounding like a machine. Engineering skills cover adversarial review, CLAUDE.md hygiene, rigorous whole-codebase audit, UX review, SEO audit and session recovery; productivity skills cover multi-agent council debate, six-page memos, session close, weekly setup improvements, skill forging and voice-driven prose.

## Installation

The recommended path is the skills.sh installer, which auto-detects your agents and copies skills into place:

```bash
npx skills@latest add ngmeyer/skills
```

Name the agent with `-a` to target one harness: `npx skills add ngmeyer/skills -a claude-code` (or `cursor`, `codex`, `grok`, `universal`). Each skill is self-contained with no per-repo setup step. In agents with slash commands, invoke them directly; elsewhere, name the skill in your prompt.

An optional Claude Code plugin marketplace channel is also available:

```text
/plugin marketplace add ngmeyer/skills
/plugin install six-pager@ngmeyer-skills
```

Marketplace-installed skills are namespaced, so they invoke as `/ngmeyer-skills:six-pager` and similar. For manual install, clone the repo and symlink the skills you want into your agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| council-review | 524 | Run a question, plan or PR through a five-advisor Diverse Multi-Agent Debate (DMAD) with anonymous peer review and a chairman synthesis. |
| adversarial-review | 395 | Single-critic stress test of a finished artifact: edge cases, hidden assumptions, failure modes. |
| six-pager | 384 | Generate an Amazon-style narrative decision memo or PR/FAQ with a required premortem. |
| session-close | 368 | Reconcile a session's outcomes into persistent project memory files with section-aware merges. |
| claude-md | 368 | Audit CLAUDE.md files for drift, secrets and bloat, or rewrite one against the Anthropic best-practice rubric. |
| weekly-setup-improvements | 361 | Audit a week of work and write a forward-looking self-improvement report. |
| session-recover | 359 | Merge duplicate project directories that split session memory across two namespaces. |
| skillforge | 355 | Forge a new skill, or optimize an existing one to a measurably better V2. |
| write-well | 341 | Draft or edit prose with a real voice, from a craft canon and the full AI-tell catalog. |
| rigorous-review | 320 | Whole-codebase security, performance, correctness and refactoring audit that never changes outward behavior. |
| ux-review | 36 | Grade a page or app against 30 Laws of UX, Nielsen heuristics, WCAG 2.2 AA and anti-slop passes. |
| seo-audit | 4 | Audit a site for search visibility in consultant order, ending in one ranked fix list. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

The premise behind this suite is that most agent failures are not coding failures, and the skills are engineered for the moments around the code: disagreeing before committing, forcing prose before deciding, maintaining context files, closing sessions into memory, and giving writing a voice. A builder wiring review and decision gates into an agent loop can lift council-review and adversarial-review almost as-is.

The review tier is layered and worth studying. adversarial-review stress-tests a single finished artifact, rigorous-review widens that to a whole codebase with a severity times confidence scoring model and an independent validation wave, and council-review synthesizes five distinct reasoning methods for open questions. Together they form a decide-then-stress-then-audit sequence the README spells out explicitly.

The memory and maintenance skills close a loop most agent setups leave open. session-close merges outcomes into persistent files rather than dumping a transcript, session-recover repairs split memory namespaces after a folder move, and weekly-setup-improvements turns a week of work into a forward-looking report. Those are the pieces that keep an agent's context honest over time.

## Usage

| You say | What happens |
|---|---|
| "Council this plan" | Runs the decision through five advisors with anonymous peer review and a chairman verdict. |
| "Red-team this PR before we merge" | adversarial-review actively tries to break the diff and lists failure modes. |
| "Write a six-pager for this launch" | six-pager produces a narrative memo or PR/FAQ with a required premortem. |
| "Audit my CLAUDE.md files" | claude-md finds drift, leaked secrets, duplicates and budget bloat across projects. |
| "Harden this codebase" | rigorous-review fans out read-only reviewers and reports before changing a line. |
| "This page looks AI-generated" | ux-review runs the anti-slop and keyhole passes and returns a letter grade. |
| "Close out this session" | session-close merges outcomes into project state, backlog and status files. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ngmeyer/skills/main/skills/productivity/council-review/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ngmeyer/skills/main/skills/engineering/seo-audit/SKILL.md | head -12
```

After installing, confirm the skills land under `.claude/skills/`, `.agents/skills/` or the agent-specific path the installer picked, and check each SKILL.md for its references and scripts.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| council-review | Pass | Pass | Warn |
| adversarial-review | Pass | Pass | Warn |
| six-pager | Pass | Pass | Pass |
| session-close | Pass | Pass | Pass |
| claude-md | Pass | Pass | Warn |
| weekly-setup-improvements | Pass | Pass | Pass |
| session-recover | Pass | Pass | Pass |
| skillforge | Pass | Pass | Warn |
| write-well | Pass | Pass | Warn |
| rigorous-review | Pass | Pass | Fail |
| ux-review | Pass | Pass | Warn |
| seo-audit | Pass | Warn | Warn |

The sample covers all 12 indexed listings. Across the three scanners it returns 27 Pass, 8 Warn and 1 Fail verdict. The single Fail is rigorous-review on Snyk; seo-audit also carries a Socket Warn, and the remaining Warns sit on Snyk. Review rigorous-review and seo-audit before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 3,815 combined installs across 12 indexed listings; 5 GitHub stars; MIT license; last pushed 2026-12-13. Counts drift over time.
- The skills are opinionated personal tooling; the author describes them as skills to read and fork, not a framework that owns your workflow.
- The install spread is steep: ten skills sit above 300 installs while ux-review (36) and seo-audit (4) trail far behind.
- Grok Bot is not a named installer target; install into `.agents/skills/` (universal) or the `grok` path, whichever your Grok Bot setup reads.
- rigorous-review carries a Snyk Fail and seo-audit a Socket Warn; review both before relying on them.

## Related

- [Dotneet Claude Code Marketplace - Plugin Collection Setup](/hermes/skills/catalog/dotneet-claude-code-marketplace-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Decide with council-review, stress-test the finished thing with adversarial-review, then audit the codebase with rigorous-review, in that order.
- Schedule weekly-setup-improvements weekly; it is built to run unattended and catch setup rot early.
- Use the `audit` mode of claude-md as a quarterly hygiene check, not just when something breaks.
- For write-well, pass `--voice` or `--like` a sample to clone a real voice instead of only scrubbing tells.
- Fork a single skill directory when you only want one; there is no per-repo setup or framework dependency.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
