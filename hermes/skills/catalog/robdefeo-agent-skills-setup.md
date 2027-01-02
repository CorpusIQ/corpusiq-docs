---
title: "Agent Skills - Working Backwards and PR Workflow Setup"
description: "robdefeo/agent-skills: 1.0K combined installs across 7 listings; Working Backwards, PARA, PR workflow and documentation skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/robdefeo-agent-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "pr workflow", "working backwards", "para", "documentation"]
---

# Agent Skills - Setup Guide

**Source:** [robdefeo/agent-skills](https://www.skills.sh/robdefeo/agent-skills) via skills.sh - 1.0K combined installs across 7 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-06-20, skills under `skills/<name>/SKILL.md` with references and evals, 47 files.
**Category:** Product and PR workflow (Working Backwards, PARA second brain, PR creation and review, Diataxis documentation, skill scoping)
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 19 Pass, 2 Warn, 0 Fail.

robdefeo/agent-skills is a small collection of reusable skills for AI coding agents, published via skills.sh in the Agent Skills format. The seven skills cluster around two themes: shipping product work well (Amazon Working Backwards, PR creation and review feedback) and keeping knowledge organized (the PARA second brain, Diataxis documentation, skill scoping and a scratchpad for out-of-scope captures).

The two highest-installed skills (amazon-working-backwards and para-second-brain) carry reference files and validation tooling, while the PR skills depend on the gh CLI. The repository has no LICENSE file in the tree.

## Installation

Install the full collection, or one skill by name:

```bash
npx skills add https://github.com/robdefeo/agent-skills
```

```bash
npx skills add https://github.com/robdefeo/agent-skills --skill amazon-working-backwards
```

The pr-create and pr-address-feedback skills require the gh CLI. The scratchpad skill can run with explicit "park this" requests out of the box; auto-capture needs a pointer line added to a CLAUDE.md file.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| amazon-working-backwards | 525 | Guide the Amazon Working Backwards process from the 5 Questions through to a PR-FAQ document. |
| para-second-brain | 417 | Organize and maintain a PARA second brain with decision trees, workflows and validation. |
| diataxis-documentation-guidance | 13 | Classify, scope, split and draft documentation with the Diataxis framework. |
| pr-create | 5 | Open a GitHub PR from the current branch with a Conventional Commits title and summary. |
| pr-address-feedback | 5 | Address GitHub PR review feedback end-to-end: plan, commit, push and reply. |
| skill-scope | 4 | Decide how to scope a Claude skill before building or restructuring it. |
| scratchpad | 3 | Capture out-of-scope discoveries to a per-repo SCRATCHPAD.md, then retrieve or promote them. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Working Backwards is a forcing function for product thinking: it makes the team answer the five questions and write the PR-FAQ before any build work, which an agent can drive end-to-end. The skill turns a vague "write a proposal" into a structured, reviewable artifact, and the PR-FAQ template keeps the output consistent.

The PR skills are the practical half: pr-create and pr-address-feedback handle the mechanical parts of shipping (title, summary, issue linking, thread replies) with conventional-commit discipline. The scratchpad skill fills a gap many agents have: a durable, per-repo place to park out-of-scope discoveries so they are not lost when the session ends, without polluting durable memory.

## Usage

| You say | What happens |
|---|---|
| "Draft the Working Backwards 5 Questions" | amazon-working-backwards drives the five answers toward a PR-FAQ. |
| "Where should I file this note?" | para-second-brain classifies the item into Projects, Areas, Resources or Archive. |
| "Open a PR for this branch" | pr-create drafts a Conventional Commits title and summary, then pushes and opens it. |
| "Address the review comments" | pr-address-feedback fetches threads, plans fixes and replies with commit hashes. |
| "Park this for later" | scratchpad captures the item to SCRATCHPAD.md with a one-line notice. |
| "Should this be one skill or two?" | skill-scope returns a NEW/EXTEND/SPLIT/MERGE verdict before scaffolding. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/robdefeo/agent-skills/main/skills/amazon-working-backwards/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/robdefeo/agent-skills/main/skills/para-second-brain/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and check that the gh CLI is available before using the PR skills.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| amazon-working-backwards | Pass | Pass | Pass |
| para-second-brain | Pass | Pass | Pass |
| diataxis-documentation-guidance | Pass | Pass | Pass |
| pr-create | Pass | Pass | Warn |
| pr-address-feedback | Pass | Pass | Warn |
| skill-scope | Pass | Pass | Pass |
| scratchpad | Pass | Pass | Pass |

The sample covers all 7 indexed listings, with 19 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells sit in pr-create and pr-address-feedback (Snyk).

## Limitations

- Snapshot data, verified 2027-01-02: 972 combined installs across 7 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2026-06-20. Counts drift over time.
- The repository carries no LICENSE file, so treat the skills as all-rights-reserved by default before reusing their content.
- The PR skills require the gh CLI and assume commits already exist, so they do not stage or generate changes themselves.
- The scratchpad auto-capture only fires while the skill is in context; a CLAUDE.md pointer is needed to keep it active during unrelated work.
- The repository has not been pushed since June 2026, so the skills are stable but not actively maintained.

## Related

- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Agent Stuff - Agent Skill Toolkit for Builders](/hermes/skills/catalog/agent-stuff-setup)
- [01coder Agent Skills - Content, Publishing & Security](/hermes/skills/catalog/01coder-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run amazon-working-backwards before any build work so the PR-FAQ constrains scope up front.
- Route the scratchpad upstream of PARA and durable memory: park there, then graduate when an item outgrows it.
- Use skill-scope before skill-creator so the scope decision lands before any scaffolding.
- Keep Diataxis mode explicit when rewriting docs to avoid mixed-mode pages.
- Install only the skills a workflow needs; the PR skills are the only gh-CLI-dependent pair.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
