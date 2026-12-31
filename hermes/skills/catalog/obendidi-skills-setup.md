---
title: "Obendidi Skills - Coding Agent Workflow Suite Setup"
description: "obendidi/skills: 1.6K combined installs across 14 listings; coding-agent skills for a 3-tier loop, review, council, PRs, local-llm and UI work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/obendidi-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "coding workflow", "local llm", "pull requests"]
---

# Obendidi Skills - Setup Guide

**Source:** [obendidi/skills](https://www.skills.sh/obendidi/skills) via skills.sh - 1.6K combined installs across 14 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-29, one SKILL.md per skill under `skills/` with a `scripts/lint_skills.py` linter and tests, 20 files.
**Category:** Coding agent workflows (planning, review, council, pull requests, writing, local models, UI)
**Quality Tier:** 🟡 Yellow. 14 of 14 sampled skills, 3 scanners each: 33 Pass, 8 Warn, 0 Fail.

obendidi/skills is a small set of coding-agent skills built around a three-tier workflow loop: quick for a fast first pass, feature for involved changes, and lab for deep empirical research. Around it sit review, council, pr, local-llm, ui-workbench and two writing skills (plain-writing and editorial-writing).

The skills.sh index lists 14 skills, but the repository has moved on: five of those listings (quick, editorial-writing, onnx-vision-deploy, design, deep) no longer have a SKILL.md in the current tree. quick was retired, editorial-writing was merged into plain-writing, design and deep were renamed to feature and lab, and onnx-vision-deploy moved to the obendidi/trackflow repo.

## Installation

Use Node.js 22.20 or later and the skills CLI. To try one workflow, run this in the project where you need it:

```bash
npx --yes skills@1.10.1 add obendidi/skills --skill feature
```

Choose your agent when prompted. Repeat `--skill` to select more skills, omit it to browse the collection, and add `-g` to make your selection available across projects. For Antigravity, pass `-a antigravity` explicitly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pr | 155 | Open, create, comment on and babysit pull requests through CI and review. |
| council | 154 | Independent multi-provider code review or plan critique with fast-tier fallbacks. |
| feature | 153 | Tier 2 work: involved features, multi-file refactors, schema or API changes, plan mode. |
| lab | 151 | Tier 3 empirical research, hard-bug diagnosis and autonomous optimization loops. |
| local-llm | 147 | Local OCR/vision, bulk classification and JSON extraction at zero API cost. |
| plain-writing | 146 | Clear, understated technical prose for PRs, RFCs, READMEs and launch posts. |
| review | 143 | Code review of diffs, commits and PRs across correctness, security, value and bloat. |
| ui-workbench | 141 | Design, build and audit clean utilitarian web apps, dashboards and data tools. |
| quick | 138 | Tier 1 fast first pass; retired in the repository and no longer in the tree. |
| ambition | 134 | Turn a rough or narrow ask into a researched, ambitious recommendation. |
| editorial-writing | 121 | Editorial prose; merged into plain-writing and no longer in the tree. |
| onnx-vision-deploy | 4 | Local ONNX vision deployment; moved to the obendidi/trackflow repo. |
| design | 4 | Former design tier; renamed to feature and no longer in the tree. |
| deep | 4 | Deep-lab tier 3 variant; renamed to lab and no longer in the tree. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

The suite encodes a workflow an agent would otherwise improvise: pick the tier by how much is still unknown, agree on a design before editing, reproduce the bug before fixing it. For a Hermes agent that is a repeatable loop instead of an ad hoc guess per task.

Review, council and pr close the loop on quality: review checks a diff for bugs and bloat, council adds independent multi-provider critique of a plan, and pr files, comments and babysits the pull request through CI. That is a code-review pipeline an agent can run end to end.

local-llm matters for private work: OCR, vision and classification run against a local model at zero API cost, which keeps receipts, PDFs and screenshots off third-party APIs. plain-writing keeps the prose concrete and AI-free, which matters for the PRs and changelogs an agent authors.

## Usage

| You say | What happens |
|---|---|
| "Plan the schema change and migrate all callers" | Loads feature and asks for approval on a short plan before editing. |
| "Review my PR" | Loads review and checks correctness, spec, security, value and bloat. |
| "Get independent critiques of this plan" | Loads council and runs a multi-provider review with fast-tier fallbacks. |
| "Open a PR and watch CI" | Loads pr and files, comments and babysits the pull request through checks. |
| "OCR this batch of receipts locally" | Loads local-llm and runs private OCR and classification at zero API cost. |
| "Turn my rough idea into a recommendation" | Loads ambition and researches across fields to sharpen the ask. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/obendidi/skills/main/skills/pr/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/obendidi/skills/main/skills/council/SKILL.md | head -8
```

The five stale listings (quick, editorial-writing, onnx-vision-deploy, design, deep) have no SKILL.md in the current tree, so those raw URLs return 404.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pr | Pass | Pass | Warn |
| council | Pass | Pass | Warn |
| feature | Pass | Pass | Warn |
| lab | Pass | Pass | Warn |
| local-llm | Pass | Pass | Warn |
| plain-writing | Pass | Pass | Pass |
| review | Pass | Pass | Warn |
| ui-workbench | Pass | Pass | Pass |
| quick | Pass | Pass | Pass |
| ambition | Pass | Pass | Warn |
| editorial-writing | Pass | Pass | Warn |
| onnx-vision-deploy | Pass | Pass | Pass |
| design | Pass | Pass | Pass |
| deep | Pass | Pass | None |

The sample covers 14 of 14 indexed listings, with 33 Pass and 8 Warn across the three scanners and no Fail cells. All eight Warn cells are Snyk, and deep shows None for Snyk (no verdict recorded).

## Limitations

- Snapshot data, verified 2026-12-31: 1,595 combined installs across 14 indexed listings; 1 GitHub star; MIT; last pushed 2026-12-29. Counts drift over time.
- The install index outruns the tree: quick, editorial-writing, onnx-vision-deploy, design and deep carry install counts but have no SKILL.md in the current repository. quick was retired, editorial-writing was merged into plain-writing, design and deep were renamed to feature and lab, and onnx-vision-deploy moved to the obendidi/trackflow repo.
- deep carries a None Snyk verdict (no verdict recorded); the other thirteen listings show Pass or Warn only.
- The suite has 1 star and is maintained by a single author; council adapts t3dotgg/tstack under its own license.

## Related

- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)
- [Agent Council - Multi-Agent Development Workflow Setup](/hermes/skills/catalog/andrewvaughan-agent-council-setup)
- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup)
- [Claude Code Toolkit - SQLAlchemy, PRD and Hooks Setup](/hermes/skills/catalog/cfircoo-claude-code-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick the tier by uncertainty: quick when the change is clear, feature when callers or schema are involved, lab when the root cause is unknown.
- Ask for the result, not the skill name; the agent picks the workflow from the skill descriptions.
- Run council after review on risky changes so a second provider checks the plan.
- Use local-llm for OCR and classification you would rather not send to a third-party API.
- Remember the five stale listings are indexed but absent from the tree; use their renamed or merged successors instead.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
