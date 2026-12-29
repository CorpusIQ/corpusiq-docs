---
title: "Nerd Agent Skills - Focus, Memory and Fast Coding Setup"
description: "danangjoyoo/nerd: 4.9K combined installs across 18 listings; workflow skills for focus, context, memory and fast verified coding."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/danangjoyoo-nerd-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "coding agent", "workflow", "memory", "verification"]
---

# Nerd Agent Skills - Setup Guide

**Source:** [danangjoyoo/nerd](https://www.skills.sh/danangjoyoo/nerd) via skills.sh - 4.9K combined installs across 18 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `master` branch, last pushed 2026-10-26, one skill per top-level folder (`skills/<name>/SKILL.md` with agents, references and scripts), 620 files.
**Category:** Coding-agent workflow and process discipline (focus, context, memory, speed, verification)
**Quality Tier:** 🟢 Green. 18 of 18 sampled skills, 3 scanners each: 54 Pass, 0 Warn, 0 Fail.

Nerd is a skill ecosystem for coding agents built around focus, context discipline, memory and speed. The README frames it as a way to make each token count: focused workflows narrow what the agent reads, concise output preserves room for useful context, and memory reuses verified lessons from earlier work so nothing gets re-explained or rediscovered.

The suite spans 18 indexed listings and works with Codex, Claude Code and Cursor. The three headline powers are Gentle Intelligence (nerd-smart turns a broad request into a goal, scope and workflow), Golden Brain (nerd-memory carries verified lessons forward) and fast modes (nerd-fast and nerd-xfast trade accuracy for latency only when a request explicitly asks for it). The README reports measured gains of 49.2% faster and 38.6% fewer output tokens against its own benchmark sample.

## Installation

The README installs through a helper script rather than an `npx skills` line:

```bash
git clone --depth 1 https://github.com/Danangjoyoo/nerd.git
cd nerd

./scripts/install.sh codex
./scripts/install.sh claude
./scripts/install.sh cursor

# Configure all three supported agents in one run:
./scripts/install.sh all
```

The helper preserves existing hook configuration and is safe to rerun. Codex asks you to review and trust newly installed command hooks once through `/hooks` before they run. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add danangjoyoo/nerd`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nerd-smart | 944 | Align a broad request to a goal, scope and one endpoint route before work starts. |
| nerd-patrol | 943 | Examine code, PRs, modules or config scopes for vulnerabilities and unsafe behavior. |
| nerd-fast | 935 | Reduce wall-clock agent time under a concrete latency constraint without cutting accuracy. |
| nerd-review | 903 | Review code, docs, products, tests and hotfixes into severity-ranked findings without editing. |
| nerd-surgery | 120 | Diagnose, root-cause and repair broken code, integrations or runtime behavior. |
| nerd-silent | 120 | Deliver with no narration, final-only, code-only or findings-only output to cut cost. |
| nerd-execute | 120 | Implement an approved written plan or confirmed coding outcome in an existing repository. |
| nerd-xfast | 97 | Push to immediate output on explicit invocation, accepting less exploration and proof. |
| nerd-memory | 78 | Reuse verified lessons from earlier work as longitudinal behavioral advice. |
| nerd-loop | 78 | Iterate toward an explicit Definition of Done with a cost-proportional task controller. |

The remaining 8 indexed listings range from 4 to 76 installs.

## Why This Matters for Hermes Agents

Nerd packages the discipline a coding agent usually lacks by default: narrowing reads before working, staying silent when output is the only deliverable, and carrying verified lessons forward instead of rediscovering them. For a builder, the payoff is less repeated explanation, more attention on the task, and verification matched to the work.

The endpoint-routing design matters in practice. nerd-smart aligns a request to exactly one workflow route, so a vague ask does not fan out into parallel half-attempts, and nerd-loop iterates against an explicit Definition of Done with bounded stopping rules rather than looping until someone intervenes.

The fast modes are explicit trade-offs, not defaults. nerd-fast reuses trustworthy evidence and narrows checks to the task while keeping verification intact; nerd-xfast goes further into reduced exploration and proof breadth and only triggers on explicit invocation. Keeping both opt-in means latency is a deliberate choice rather than an accident.

## Usage

| You say | What happens |
|---|---|
| "Align this feature request before you build anything" | Loads nerd-smart and fixes the goal, scope and endpoint route first. |
| "Review this PR and list the issues, do not edit it" | Loads nerd-review and returns severity-ranked findings without changing files. |
| "Audit this module for vulnerabilities" | Loads nerd-patrol and checks the scope for unsafe or exploitable behavior. |
| "This is broken, find the root cause and fix it" | Loads nerd-surgery and runs diagnosis, root-cause analysis and repair. |
| "Do this with minimal output, just the code" | Loads nerd-silent and suppresses narration and intermediate findings. |
| "Run this as fast as possible, I accept less rigor" | Loads nerd-xfast and trades exploration and proof for latency. |
| "Apply what we learned last time" | Loads nerd-memory and reuses verified lessons from earlier sessions. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Danangjoyoo/nerd/master/skills/nerd-smart/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Danangjoyoo/nerd/master/skills/nerd-memory/SKILL.md | head -8
```

After cloning, verify locally with the README's own checks: `python3 -m unittest discover -s tests -v` and `python3 scripts/validate_skills.py`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nerd-smart | Pass | Pass | Pass |
| nerd-patrol | Pass | Pass | Pass |
| nerd-fast | Pass | Pass | Pass |
| nerd-review | Pass | Pass | Pass |
| nerd-surgery | Pass | Pass | Pass |
| nerd-silent | Pass | Pass | Pass |
| nerd-execute | Pass | Pass | Pass |
| nerd-xfast | Pass | Pass | Pass |
| nerd-memory | Pass | Pass | Pass |
| nerd-loop | Pass | Pass | Pass |
| nerd-spec | Pass | Pass | Pass |
| nerd-plan | Pass | Pass | Pass |
| nerd-monitor | Pass | Pass | Pass |
| nerd-explore | Pass | Pass | Pass |
| nerd-document | Pass | Pass | Pass |
| nerd-diagnose | Pass | Pass | Pass |
| nerd-brainstorm | Pass | Pass | Pass |
| nerd-context | Pass | Pass | Pass |

Every sampled skill passes all three scanners, so the sample shows 54 Pass cells and no Warn or Fail across the three engines. The sample covers all 18 indexed listings. Even a clean pass is a point-in-time check, so re-verify on skills.sh before production use.

## Limitations

- Snapshot data, verified 2026-12-29: 4,874 combined installs across 18 indexed listings; 1 GitHub star; MIT; last pushed 2026-10-26. Counts drift over time.
- nerd-context is retired from installation and automatic activation; its code and references remain under archived-skill/nerd-context for historical research only.
- The repository uses the `master` branch, not `main`; keep that in any raw URL or clone command.
- With 1 GitHub star the project is young, so treat the benchmark claims (49.2% faster, 38.6% fewer output tokens) as its own sample, not an independent audit.
- The suite includes condensed knowledge derived from Superpowers; see THIRD_PARTY_NOTICES.md, though no separate Superpowers install is required.

## Related

- [Neurofoo Agent Skills - Thinking Frameworks Setup](/hermes/skills/catalog/neurofoo-agent-skills-setup)
- [Claude Code Thinking Skills - Mental Models Setup](/hermes/skills/catalog/cc-thinking-skills-setup)
- [Lateral Thinking - Creative Ideation Skills Setup](/hermes/skills/catalog/lateral-thinking-setup)
- [Super Hermes Skills - Analytical Prompt Setup](/hermes/skills/catalog/cranot-super-hermes-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one agent at a time with `./scripts/install.sh <agent>`; the helper is idempotent and safe to rerun.
- Treat nerd-xfast as opt-in only; it reduces exploration, accuracy and proof breadth by design.
- Route ambiguous requests through nerd-smart first so work lands on exactly one endpoint route.
- Run `python3 scripts/validate_skills.py` after install to confirm the skill structure is intact.
- Pair nerd-memory with a long-running project so verified lessons survive across sessions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
