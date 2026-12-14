---
title: "LGPD Skills - Brazil Privacy Compliance Setup"
description: "Setup guide for goul4rt/lgpd-skills: 3.2K combined installs across 19 listings; LGPD, ANPD and ECA Digital compliance skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lgpd-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "lgpd", "privacy", "data protection", "brazil"]
---

# LGPD Skills - Brazil Privacy Compliance Setup

**Source:** [goul4rt/lgpd-skills](https://www.skills.sh/goul4rt/lgpd-skills) via skills.sh - 3.2K combined installs across 19 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 367 stars, MIT license, `main` branch, last pushed 2026-11-30. Nineteen skills live under `skills/<name>/SKILL.md` with one maestro orchestrator (lgpd-audit) plus 18 sub-skills, alongside plugin manifests for Claude Code, Codex, Cursor and OpenCode and a Gemini extension.

**Category:** Privacy engineering and LGPD compliance

**Quality Tier:** 🟢 Green. 19 of 19 sampled skills, 3 scanners each: 57 Pass, 0 Warn, 0 Fail.

goul4rt/lgpd-skills is a modular privacy-engineering toolkit that turns Brazil's Lei 13.709/2018 (LGPD), ANPD resolutions and Lei 15.211/2025 ECA Digital obligations into executable agent skills. A single maestro skill (lgpd-audit) triages requests and routes them through 18 specialized sub-skills, each producing versioned artifacts under a `.lgpd/` directory in the audited repository.

The suite runs in Claude Code, Codex, Gemini CLI, Cursor and OpenCode, and pairs code-level auditing of schemas, routes, SDKs and cookies with drafting of living governance artifacts such as ROPA, RIPD, consent ledgers and privacy policies. It is MIT licensed and ships automated Prisma schema validation, strict TypeScript compilation and scenario regression tests.

## Installation

Any agent via the skills CLI:

```bash
npx skills add goul4rt/lgpd-skills
```

Or a single skill, for example the maestro:

```bash
npx skills add goul4rt/lgpd-skills --skill lgpd-audit
```

Claude Code via the plugin marketplace:

```
/plugin marketplace add goul4rt/lgpd-skills
/plugin install lgpd-skills@lgpd-skills
```

The README also documents Codex, Gemini CLI, Cursor and OpenCode installs, plus a manual copy of the `skills/lgpd-*` directories.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lgpd-privacy-policy | 203 | Drafting and versioning an LGPD Art. 9 privacy policy with DPO/ATPP disclosure and ECA Digital notes. |
| lgpd-audit | 201 | Maestro orchestrator for LGPD code audits, gap analysis and routing breaches to incident response, chaining 18 sub-skills. |
| lgpd-retention-erasure | 180 | Retention schedules, backup and replica erasure and operator propagation under LGPD Arts. 15, 16 and 18. |
| lgpd-data-mapping | 178 | Canonical data inventory of processing activities, databases, APIs, cookies, SDKs and third-party roles. |
| lgpd-legal-basis | 177 | Choosing and documenting the lawful basis per activity under Arts. 7, 11 and 14, with LIA templates. |
| lgpd-dsar | 171 | Data subject rights endpoints and workflows under Arts. 18-20, standard versus ATPP SLAs. |
| lgpd-incident-response | 170 | Security incident runbook: 3-business-day ANPD notification and a 5-year log under Res. 15/2024. |
| lgpd-anonymization | 168 | Anonymization and pseudonymization techniques that take data out of LGPD scope or cut analytics risk. |
| lgpd-audit-logging | 167 | Tamper-evident, hash-chained audit logging for LGPD accountability (Art. 6 X) and security (Art. 46). |
| lgpd-eca-digital-minors | 166 | ECA Digital (Lei 15.211/2025) obligations for products likely accessed by children and adolescents. |
| lgpd-consent-schema | 166 | Append-only, database-enforced consent ledger satisfying LGPD Art. 8, Art. 14 and Art. 18 IX. |
| lgpd-international-transfer | 163 | International transfer assessments under Arts. 33-36, Brazilian SCCs and the EU adequacy decision. |
| lgpd-dpo-encarregado | 163 | Designating the Encarregado (DPO) or documenting the ATPP low-risk exemption with a mandatory channel. |
| lgpd-dpa | 163 | Structuring and reviewing Data Processing Agreements under LGPD Arts. 39, 42, 46 and 48. |
| lgpd-ropa | 162 | Generating and maintaining the ROPA record of processing operations under Art. 37. |
| lgpd-ripd | 162 | Producing the RIPD impact report with LINDDUN threat modeling and AI/LLM exposure (Art. 38). |
| lgpd-encryption-keys | 162 | Encryption in transit and at rest, column encryption, blind indexing and KMS key management. |
| lgpd-vendor-audit | 161 | Classifying third-party privacy roles and running due diligence under Arts. 39 and 42. |

The remaining 1 indexed listings range from 160 to 160 installs.

## Why This Matters for Hermes Agents

LGPD compliance is usually a mix of code-level problems and living paperwork, and agents that only write advice leave the engineering undone. These skills give a Hermes agent a deterministic path from "audit our privacy posture" to concrete diffs and versioned `.lgpd/` artifacts, so the agent can implement controls rather than just describe them.

The maestro design matters for autonomy: an agent does not need to know all 18 sub-skills to start, because lgpd-audit routes by scenario (greenfield, legacy, hybrid or active breach) and chains the right sub-skills in order. An emergency phrase such as "we had a data leak" jumps straight to incident response instead of waiting for a full discovery pass.

For operators the coverage is unusually complete for one source: legal basis, data mapping, DPO/ATPP, consent ledger, DSAR, retention, encryption, vendors, international transfers and the newer ECA Digital rules for minors all live in a single repo. Every artifact lands in a predictable `.lgpd/` tree, which makes review and audit trails easier to keep.

## Usage

| You say | What happens |
|---|---|
| "Do an LGPD and privacy diagnosis of this project" | lgpd-audit asks for scenario (greenfield, legacy or hybrid), then chains data mapping, legal basis and downstream skills into `.lgpd/` artifacts. |
| "We just found an endpoint exposing CPFs and emails" | lgpd-audit routes to emergency lgpd-incident-response, which records T+0, guides containment and flags the ANPD notification deadline. |
| "Build a consent ledger for signups" | lgpd-consent-schema emits a Prisma append-only ledger with SQL triggers and TypeScript helpers for grant, revoke and supersede events. |
| "Map every place we process personal data" | lgpd-data-mapping inventories databases, APIs, cookies, SDKs and telemetry, and produces `.lgpd/data-map.md`. |
| "Which lawful basis applies to this feature?" | lgpd-legal-basis documents the basis per activity and writes a legitimate-interest assessment under Art. 7 or Art. 11. |
| "Draft our privacy policy" | lgpd-privacy-policy consolidates the ROPA into an Art. 9 policy and pauses at a legal-review checkpoint before publication. |
| "What do we owe for a product minors may use?" | lgpd-eca-digital-minors assesses Lei 15.211/2025 obligations and modulates controls by ecosystem role and risk. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/goul4rt/lgpd-skills/main/skills/lgpd-audit/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lgpd-privacy-policy | Pass | Pass | Pass |
| lgpd-audit | Pass | Pass | Pass |
| lgpd-retention-erasure | Pass | Pass | Pass |
| lgpd-data-mapping | Pass | Pass | Pass |
| lgpd-legal-basis | Pass | Pass | Pass |
| lgpd-dsar | Pass | Pass | Pass |
| lgpd-incident-response | Pass | Pass | Pass |
| lgpd-anonymization | Pass | Pass | Pass |
| lgpd-audit-logging | Pass | Pass | Pass |
| lgpd-eca-digital-minors | Pass | Pass | Pass |
| lgpd-consent-schema | Pass | Pass | Pass |
| lgpd-international-transfer | Pass | Pass | Pass |
| lgpd-dpo-encarregado | Pass | Pass | Pass |
| lgpd-dpa | Pass | Pass | Pass |
| lgpd-ropa | Pass | Pass | Pass |
| lgpd-ripd | Pass | Pass | Pass |
| lgpd-encryption-keys | Pass | Pass | Pass |
| lgpd-vendor-audit | Pass | Pass | Pass |
| lgpd-legacy-retrofit | Pass | Pass | Pass |

The sample covers 19 of 19 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 3,243 combined installs across 19 indexed listings; 367 GitHub stars; MIT; last pushed 2026-11-30. Counts drift over time.
- Security verdicts cover all 19 of 19 indexed listings, all Pass across the three scanners; there are no Warn or Fail cells in this snapshot.
- This is a privacy-engineering toolkit, not legal certification: the README requires validation by a DPO and a data-protection lawyer before publishing policies or notifying ANPD.
- The primary README is in Portuguese with a linked English README.en.md; some Portuguese trigger phrases ("anonimizar", "tivemos um vazamento") matter for skill activation.
- Install counts concentrate in the maestro and privacy-policy skills, so individual sub-skills carry modest community signal on their own.

## Related

- [Privacy and Data Protection Skills - 282 Procedures](/hermes/skills/catalog/privacy-data-protection-skills-setup)
- [GRC Skills - Governance, Risk and Compliance Suite](/hermes/skills/catalog/grc-skills-setup)
- [Mastepanoski Skills - UX & AI Compliance Audits Setup](/hermes/skills/catalog/mastepanoski-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the maestro: `lgpd-audit` routes by scenario and chains sub-skills, so you do not need to learn all 18 before the first run.
- Run lgpd-data-mapping first in any new audit; the README says data mapping must precede legal basis, ROPA, RIPD and retention work.
- Keep the `.lgpd/` directory under version control: it is the living record of findings, gaps and remediation across every skill run.
- Install a single skill (for example lgpd-audit) to start, then pull the full suite once repeat privacy work surfaces.
- Treat policy and incident outputs as drafts: the privacy policy and ANPD notifications are checkpoints that require human legal review before publication.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
