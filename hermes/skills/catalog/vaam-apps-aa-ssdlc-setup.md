---
title: "AA-SSDLC Skills - Secure SDLC Agent Skills Setup"
description: "vaam-apps/aa-ssdlc: 36.9K combined installs across 13 listings; agent skills for a secure SDLC: threat notes, guardrails, KPIs, ADRs and docs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vaam-apps-aa-ssdlc-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "secure sdlc", "threat modeling", "architecture"]
---

# AA-SSDLC Skills - Setup Guide

**Source:** [vaam-apps/aa-ssdlc](https://www.skills.sh/vaam-apps/aa-ssdlc) via skills.sh - 36.9K combined installs across 13 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 0 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-18, one skill per folder (`skills/<name>/SKILL.md` with references and assets), 43 files.
**Category:** Secure software development lifecycle and documentation standards (threat modeling, guardrails, KPIs, ADRs, architecture diagrams)
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 34 Pass, 5 Warn, 0 Fail.

vaam-apps/aa-ssdlc is a suite of thirteen agent skills implementing AA-SSDLC, the AI-Assisted Secure Software Development Life Cycle. People and agents agree on the intent, the KPIs and the guardrails; agents spike and build; people validate. The same suite also sets how a repository writes its documentation: Diataxis modes, plain language, arc42 with C4 diagrams, and MADR decisions.

The thirteen indexed listings all carry nearly identical install counts, so the suite ships as one package rather than a pick-and-mix catalog. The README installs every skill with a single command and points to a how-to guide for adopting the workflow in a repository.

## Installation

Install all thirteen skills in a repository with one command:

```bash
npx skills add vaam-apps/aa-ssdlc
```

The README links docs/how-to/adopt.md for adopting AA-SSDLC in a repository and docs/reference/skills.md for the full skill reference.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| aa-threat-note | 2,839 | A threat model of fifteen lines or fewer for one change, with trust boundaries, STRIDE threats and the guardrail that answers each. |
| aa-ssdlc | 2,839 | The AI-Assisted Secure SDLC: the five gates a change passes before merge, who decides what, risk tiers, and which skill to load per step. |
| aa-plain-language | 2,839 | Plain-language writing rules for docs, READMEs, pull request descriptions and commits, with a prose checker script. |
| aa-madr | 2,839 | MADR 4 architecture decision records, with rules on who may accept one, numbering and amending past decisions. |
| aa-kpis | 2,839 | Business and quality KPIs for a change, each with a measure, baseline, target, counter-measure, source and human owner. |
| aa-guardrails | 2,839 | How to build and protect the tests, lint, type checks, SAST, dependency and secret checks that guard a change. |
| aa-docs-revamp | 2,839 | The procedure to revamp an existing repo's docs: inventory, map to Diataxis modes, move and split pages, fix links, add CI. |
| aa-diataxis | 2,839 | Diataxis applied to a repo: every page is exactly one of tutorial, how-to, reference or explanation and never mixes them. |
| aa-context-budget | 2,839 | The budget for AGENTS.md, CLAUDE.md and per-turn files, with a word-count script for CI. |
| aa-change-record | 2,839 | A short change record with fixed slots: intent, risk tier, KPIs, threat note, decisions, guardrails, evidence, validation. |
| aa-c4 | 2,839 | C4 model diagrams in Mermaid (context, container, component, deployment) plus sequence and state diagram rules. |
| aa-arc42 | 2,839 | Architecture documentation with the arc42 template, one file per section, with C4 diagrams and MADR ADRs. |
| aa-hexagonal | 2,838 | Ports and adapters for Rust, TypeScript, Kotlin and Swift, with conformance testkits and three lanes for 60 fps. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

AA-SSDLC is one coherent answer to the problem of agent-assisted development: an agent that writes code and docs at speed still needs a fixed shape for intent, risk and evidence, or it drifts. This suite encodes that shape as thirteen small skills that each load for one step of a change, so a Hermes agent gets the same gates, KPIs and guardrails on every repository that adopts the convention.

The skills make the agent write things down before it builds: a threat note of fifteen lines or fewer, a change record with fixed slots, and KPIs with owners. That produces a paper trail a human can validate, which is the point of the workflow.

For builders, the documentation skills are the quiet win: Diataxis keeps every page in one mode, plain-language rules keep prose readable, and arc42 plus C4 keep architecture diagrams consistent across a repo. These pay off long after the change that introduced them.

## Usage

| You say | What happens |
|---|---|
| "Start a change in this repo" | Loads aa-ssdlc and walks the change through its five gates, choosing the right skill for each step. |
| "Write the threat note for this change" | Loads aa-threat-note and produces a fifteen-line threat model that sets the risk tier. |
| "Record an architecture decision" | Loads aa-madr and writes a MADR 4 ADR with the correct numbering and acceptance rules. |
| "Draw the architecture diagram" | Loads aa-c4 and renders the C4 model in Mermaid, plus sequence and state diagrams for processes. |
| "This docs page mixes how-to and reference" | Loads aa-diataxis and splits the page into a single clean mode. |
| "Tighten our AGENTS.md" | Loads aa-context-budget and trims the file to minimal requirements and pointers, with a CI word count. |
| "Revamp the whole docs tree" | Loads aa-docs-revamp and inventories, remaps and moves pages without losing or adding facts. |

## Verification

Confirm the two core skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vaam-apps/aa-ssdlc/main/skills/aa-ssdlc/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/vaam-apps/aa-ssdlc/main/skills/aa-threat-note/SKILL.md | head -8
```

After installing, check the skills directory in the repository and read each SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| aa-threat-note | Pass | Pass | Pass |
| aa-ssdlc | Pass | Pass | Warn |
| aa-plain-language | Pass | Pass | Pass |
| aa-madr | Pass | Pass | Pass |
| aa-kpis | Pass | Pass | Pass |
| aa-guardrails | Pass | Pass | Warn |
| aa-docs-revamp | Pass | Pass | Warn |
| aa-diataxis | Pass | Pass | Warn |
| aa-context-budget | Pass | Pass | Pass |
| aa-change-record | Pass | Pass | Warn |
| aa-c4 | Pass | Pass | Pass |
| aa-arc42 | Pass | Pass | Pass |
| aa-hexagonal | Pass | Pass | Pass |

The sample covers 13 of 13 indexed listings, with 34 Pass, 5 Warn and 0 Fail across the three scanners. The five Warn cells are all Snyk findings on aa-ssdlc, aa-guardrails, aa-docs-revamp, aa-diataxis and aa-change-record; no scanner reported a Fail and no skill carries a trust-hub or socket warning.

## Limitations

- Snapshot data, verified 2026-12-28: 36,906 combined installs across 13 indexed listings; 0 GitHub stars; Apache-2.0; last pushed 2026-12-18. Counts drift over time.
- All 13 indexed listings were sampled, so there is no unreviewed tail in the security table.
- The workflow is opinionated: it assumes a repository whose AGENTS.md or CLAUDE.md names aa-ssdlc before any of the skills apply.
- Install is all-or-nothing with one command; the README does not document per-skill selection.
- The README is brief; the deeper guidance sits in docs/ and each skill's references/ folder.

## Related

- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup)
- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup)
- [CybeDefend - Agentic ASPM Security Audit Setup](/hermes/skills/catalog/cybedefend-cybedefend-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load aa-ssdlc at the start of any change in a repo that names it; the other twelve skills slot into its gates.
- Keep AGENTS.md and CLAUDE.md minimal: pointers, not layouts or status; aa-context-budget enforces this.
- Write the threat note before the change record; it sets the risk tier the guardrails then protect.
- Use aa-c4 for the diagram in every ADR and arc42 section so structure and decisions stay consistent.
- Add the prose and context-budget scripts to CI so docs stay plain and agent guides stay short.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
