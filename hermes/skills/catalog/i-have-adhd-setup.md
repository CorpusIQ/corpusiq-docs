---
title: "I Have ADHD Skill - Action-First Output Setup"
description: "ayghri/i-have-adhd: 37.1K combined installs. A skill that stops a coding agent from burying the answer with ADHD-friendly output."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/i-have-adhd-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "adhd", "output formatting", "communication"]
---

# I Have ADHD Skill - Setup Guide

**Source:** [ayghri/i-have-adhd](https://www.skills.sh/ayghri/i-have-adhd) via skills.sh - 37.1K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) - 63,048 stars, MIT license, branch main, last pushed 2026-11-29; a 75-file tree centered on skills/i-have-adhd/SKILL.md (mirrored at .cursor/skills/i-have-adhd/SKILL.md) with plugin manifests for Claude, Codex, Cursor, Devin, Kimi and Qwen, an OpenCode plugin, always-on hooks, a test suite and an evals directory.

**Category:** Productivity - a single skill that reshapes agent output into action-first, ADHD-friendly form

**Quality Tier:** 🟢 Green - all three auditors (Gen Agent Trust Hub, Socket, Snyk) pass on the one sampled listing.

The repository ships a single skill, i-have-adhd, that stops a coding agent from burying the answer: action first, numbered steps, no preamble, recap or closers. skills.sh lists one listing at 37,077 installs, and the repo carries 63,048 GitHub stars. The same SKILL.md ships twice, at skills/i-have-adhd/SKILL.md and .cursor/skills/i-have-adhd/SKILL.md, and the skill ships plugin manifests for Claude, Codex, Cursor, Devin, Kimi and Qwen, plus an OpenCode plugin and always-on hooks.

## Installation

The README's install step is a prompt to paste into the CLI rather than a one-line command, and it points to AGENTS.md and INSTALL.md for the full instructions. The skills.sh page carries the standard command:

```bash
npx skills add ayghri/i-have-adhd
```

The skill also ships plugin manifests for Claude, Codex, Cursor, Devin, Kimi and Qwen, plus an OpenCode plugin, so you can install it through your IDE's plugin marketplace instead. After install, invoke /i-have-adhd; the mode stays on until you say "stop adhd mode".

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| i-have-adhd | 37,077 | Shape agent output for a reader with ADHD: lead with the next action, number multi-step work, restate state across turns, suppress tangents, give specific time estimates, make wins visible. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill is a copy-pasteable output contract. Its ten rules are short and concrete: lead with the next action, number multi-step tasks, end with one concrete next step, suppress tangents, restate state every turn, give specific time estimates in minutes, make wins visible, report errors matter-of-factly, cap lists at five items, and drop the preamble and recap. A Hermes agent can lift those rules straight into a system prompt for any task, not only ADHD-oriented ones.

The before/after contrast in the README shows exactly what changes: a meandering answer that opens with a greeting and trails into a well-wishing closer becomes an edit instruction with a numbered list and one concrete next step. The packaging is also worth copying: one SKILL.md delivered to six agent IDEs plus OpenCode through thin plugin manifests, with always-on hooks and a test and eval suite that verifies the rules stay effective.

## Usage

| You say | What happens |
|---|---|
| /i-have-adhd | The mode switches on and reshapes output until "stop adhd mode". |
| "Fix this auth bug" | A numbered list starting with the next action, ending with one concrete next step. |
| "How long will this take?" | A specific time estimate in minutes, not "a bit". |
| "Where were we?" | State restated each turn, with wins made visible. |

## Verification

The canonical skill body sits at skills/i-have-adhd/SKILL.md; a duplicate ships under .cursor/skills/i-have-adhd/SKILL.md. Fetch the canonical copy to review the ten rules before installing:

```bash
curl -sL https://raw.githubusercontent.com/ayghri/i-have-adhd/main/skills/i-have-adhd/SKILL.md
```

The README documents the ten rules and the before/after contrast:

```bash
curl -sL https://raw.githubusercontent.com/ayghri/i-have-adhd/main/README.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| i-have-adhd | Pass | Pass | Pass |

All three auditors pass on the single sampled listing, which is why the tier above is Green. There are no Warn or Fail cells to flag.

## Limitations

- Snapshot data, verified 2026-11-29: 37,077 combined installs across 1 indexed listing; 63,048 GitHub stars; MIT; last pushed 2026-11-29. Counts drift over time.
- The README's install step is a prompt to paste, not a command; the npx skills add command above comes from the skills.sh page.
- The skill ships twice (under skills/ and .cursor/skills/), so a fork must keep both copies in sync.
- The ten rules are opinionated: they forbid preamble, recap and closers, which flattens an agent's conversational style even where a recap would help.
- The mode stays on until "stop adhd mode", so an agent may keep applying the rules after the immediate task is done.

## Related

- [ADHD Skill - Divergent Thinking for Agents](/hermes/skills/catalog/adhd-skill-setup)
- [Avoid AI Writing - AI-Pattern Audit & Rewrite Setup](/hermes/skills/catalog/avoid-ai-writing-setup)
- [UX Writing Skill - Interface Copy Setup](/hermes/skills/catalog/ux-writing-skill-setup)
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read skills/i-have-adhd/SKILL.md before installing; the curl path above returns the whole skill.
- Prefer npx skills add ayghri/i-have-adhd for reproducibility.
- Fork and edit skills/i-have-adhd/SKILL.md to tune the ten rules, then swap your copy in following the README's Tune it steps.
- Lift the ten rules into a system prompt when you want the output style without the skill dependency.
- The always-on hooks (hooks/always-on.sh and its mjs and ps1 variants) can enforce the mode in shell contexts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
