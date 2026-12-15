---
title: "Mmontes11 Skills - Knowledge Base and Contributions Setup"
description: "Setup guide for mmontes11/skills: 1.7K combined installs across 9 listings; Kubeseal, Mermaid diagrams, knowledge-base and contribution skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mmontes11-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "knowledge base", "kubernetes", "open source"]
---

# Mmontes11 Skills - Knowledge Base and Contributions Setup

**Source:** [mmontes11/skills](https://www.skills.sh/mmontes11/skills) via skills.sh - 1.7K combined installs across 9 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-10-28. Each skill is a single `<name>/SKILL.md` at the repository root.

**Category:** Knowledge base management and open-source contribution workflows

**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 22 Pass, 5 Warn, 0 Fail.

mmontes11/skills is a personal set of nine agentic skills by mmontes11, each a single `<name>/SKILL.md` at the repository root. It covers sealing Kubernetes Secrets with kubeseal, authoring and verifying mermaid diagrams, maintaining a personal knowledge base (books, projects and queries), and a four-skill open-source contribution pipeline.

The contributions skills (scout, rank, implement and update) operate on Multica issues and the mmontes11/contributions repository, while the knowledge-base skills manage the mmontes11/knowledge-base repository.

## Installation

The README documents no install command; skills are plain `<name>/SKILL.md` folders at the repository root. Copy the folders you want into your agent's skills directory, or add the source through the skills CLI (the source is indexed on skills.sh):

```bash
npx skills add mmontes11/skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kubeseal | 490 | Seal or reseal Kubernetes Secrets into SealedSecrets for secure GitOps storage. |
| mermaid-diagrams | 186 | Author and render/verify mermaid diagrams (flowchart, sequence, state, class, ER, C4, gantt). |
| knowledge-base-add-book | 159 | Add a book to the knowledge-base books/ section as a faithful chapter-by-chapter study. |
| knowledge-base-query | 158 | Answer questions from the knowledge base by following its index tables. |
| knowledge-base-add-project | 158 | Add or update a tracked project or category in the knowledge-base projects/ section. |
| contributions-update | 139 | Keep the contributions project tables current by scraping star lists and scoring the delta. |
| contributions-scout | 139 | Scout one open-source project for contributions likely to be merged and post a plan. |
| contributions-rank | 139 | Rank scouted contributions against the contribution-scoring rubric and post the table. |
| contributions-implement | 138 | Implement a chosen contribution in a fork following upstream conventions and CI checks. |

All 9 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The contributions pipeline is the notable piece: scout, rank, implement and update form a closed loop for turning open-source contribution opportunities into mergeable pull requests, with a hard gate that the fork exists and the upstream conventions are followed before any code is written.

For a Hermes agent, the knowledge-base skills show a clean separation: add-book and add-project write faithful, attributed entries, while query reads them back through the index tables, so the agent answers from the knowledge base rather than from general knowledge.

The kubeseal skill carries an explicit never-leak rule for plaintext credentials and seal keys, which is exactly the guardrail an agent should have when handling secrets in GitOps.

## Usage

| You say | What happens |
|---|---|
| "Seal this secret for GitOps" | kubeseal seals or reseals a Kubernetes Secret into a SealedSecret. |
| "Add this book to the knowledge base" | knowledge-base-add-book creates the chapter-by-chapter study and registers it. |
| "What does the knowledge base track?" | knowledge-base-query follows the index tables and answers from the KB. |
| "Scout this repo for contributions" | contributions-scout investigates likely-merged candidates and posts a plan. |
| "Rank the scouted contributions" | contributions-rank scores and ranks them against the contribution-scoring rubric. |
| "Render this mermaid diagram" | mermaid-diagrams authors and verifies it with mermaid-cli. |

## Verification

Confirm the skills landed, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}" https://raw.githubusercontent.com/mmontes11/skills/main/kubeseal/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kubeseal | Pass | Pass | Pass |
| mermaid-diagrams | Pass | Pass | Pass |
| knowledge-base-add-book | Pass | Pass | Pass |
| knowledge-base-query | Pass | Pass | Pass |
| knowledge-base-add-project | Pass | Pass | Warn |
| contributions-update | Pass | Pass | Warn |
| contributions-scout | Pass | Pass | Warn |
| contributions-rank | Pass | Pass | Warn |
| contributions-implement | Pass | Pass | Warn |

The sample covers 9 of 9 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,706 combined installs across 9 indexed listings; 1 GitHub star; MIT; last pushed 2026-10-28. Counts drift over time.
- Snyk verdicts are Warn on knowledge-base-add-project and the four contributions-* skills; the rest are Pass across all three scanners.
- A personal project: 1 star and a single maintainer, so the skills are tuned to mmontes11's own repositories and issue workflow (Multica issues).
- The contributions-* skills post pasteable PR bodies and comments on Multica issues rather than opening pull requests directly, and leave PR discussion to the humans.

## Related

- [Kubernetes Skill - KubeShark K8s Best Practices Setup](/hermes/skills/catalog/kubernetes-skill-setup)
- [Design Doc Mermaid Skill - Diagram & Documentation Setup](/hermes/skills/catalog/design-doc-mermaid-setup)
- [Drawio Skills - Diagram Authoring for Agents](/hermes/skills/catalog/drawio-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use kubeseal for any seal, reseal or migration of Kubernetes Secrets; it refuses to leak plaintext credentials or seal keys.
- Run the contributions pipeline in order: scout, then rank, then implement, with contributions-update keeping the tracking tables fresh.
- Let knowledge-base-query answer from the index tables in the knowledge base's root README rather than from general knowledge.
- mermaid-diagrams covers flowchart through C4 and gantt, with the turnkey mermaid-render wrapper and headless-Chromium no-sandbox config.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
