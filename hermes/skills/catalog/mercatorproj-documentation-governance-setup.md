---
title: "Documentation Governance - Docs Skill for Agents Setup"
description: "mercatorproj/documentation-governance: 0.2K combined installs across 1 listing; docs governance: inventory, drift detection and VitePress delivery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mercatorproj-documentation-governance-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "documentation", "governance", "vitepress"]
---

# Documentation Governance - Setup Guide

**Source:** [mercatorproj/documentation-governance](https://www.skills.sh/mercatorproj/documentation-governance) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-10-10, a root SKILL.md with references/, workflows/, scripts/ and templates/, 25 files.
**Category:** Documentation governance (inventory, drift detection, validation, VitePress delivery)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Documentation Governance is a reusable skill for treating project documentation as an engineering asset. It inventories and organizes docs, maps them to authoritative code and spec sources, detects drift between code and prose, validates links and frontmatter, and delivers a VitePress site for local viewing and offline distribution.

The default operating policy is conservative: directory restructuring is allowed only when planned, major file moves and overwrites require confirmation, and checks run manually with no Git hooks, CI/CD or scheduled automation unless separately requested.

## Installation

The README carries no `npx skills add` line; it says to install or copy the skill directory into your agent environment's skill discovery location. The skills.sh listing command is:

```bash
npx skills add mercatorproj/documentation-governance
```

The skill ships four Python scripts (inventory_docs.py, check_doc_links.py, check_frontmatter.py, check_governance_map.py) that use only the standard library. Run them manually from the repository root; the link checker focuses on local Markdown links and assets rather than being a full renderer.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| documentation-governance | 196 | Inventory, drift detection, validation and VitePress delivery for project docs, with traceability and a review workflow. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Documentation rots faster than code because nothing forces it to stay in sync, and an agent that edits code without touching the docs widens that gap silently. This skill makes the gap visible: it inventories what exists, maps each doc to its authoritative source, detects drift and proposes changes, with semantic updates gated behind review.

The conservative defaults matter for builders handing an agent a docs task: major moves, deletions and overwrites require confirmation, and there is no automatic publication, so the agent cannot quietly rewrite a site or lose work. The VitePress delivery path produces local preview and offline static output rather than assuming a live site.

For Hermes agents, the practical win is a documented, verifiable docs workflow that separates mechanical validation (links, frontmatter, drift) from the product decisions it deliberately refuses to make.

## Usage

| You say | What happens |
|---|---|
| "Inventory the current docs" | runs inventory_docs.py and writes a docs-inventory.csv. |
| "Plan a documentation restructure" | the migration workflow proposes a path map with reasons, risks and a rollback approach. |
| "Compare docs with code changes" | the code-sync workflow detects drift and proposes updates. |
| "Check for broken doc links" | check_doc_links.py flags local Markdown links and assets. |
| "Build an offline VitePress site" | the site-delivery workflow builds static output for local viewing. |

## Verification

Confirm the skill and one of its scripts exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mercatorproj/documentation-governance/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/mercatorproj/documentation-governance/main/scripts/inventory_docs.py | head -8
```

After installing, confirm documentation-governance is present in the agent's skills directory and read the SKILL.md for the operating policy.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| documentation-governance | Pass | Pass | Pass |

The single listing was sampled and passes all three scanners (3 Pass), so there is no automated security signal to worry about; still audit the Python scripts before use, as with any skill.

## Limitations

- Snapshot data, verified 2026-12-24: 196 combined installs across 1 indexed listing; 0 GitHub stars; MIT; last pushed 2026-10-10. Counts drift over time.
- The skill does not make product decisions, approve requirements or guarantee semantic equivalence between code and prose; it provides traceability and mechanical validation.
- Scripts run manually by default; there are no Git hooks, CI/CD, scheduled automation or online publication.
- VitePress output needs HTTP serving or a base-path configuration; opening index.html via file:// may not work.

## Related

- [Cloudinary Skills - Media API for Agents](/hermes/skills/catalog/cloudinary-dev-skills-setup)
- [Marcio Altoe Skills - Agent Workflow Suite Setup](/hermes/skills/catalog/marcioaltoe-skills-setup)
- [Oh My ClaudeCode - Agent Workflow Suite Setup](/hermes/skills/catalog/oh-my-claudecode-setup)
- [Power BI Agentic Development - Skills and Agents Suite](/hermes/skills/catalog/power-bi-agentic-dev-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the onboarding workflow first for a new project; it inspects the repository and only asks for decisions it cannot infer.
- Confirm before major file moves, deletions, overwrites or site-config replacement; the default policy requires it.
- Use scripts/inventory_docs.py to get the lay of the land before any migration.
- Treat runtime code as evidence of current behavior, not the authority for intended product behavior; report conflicts instead of adjudicating them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
