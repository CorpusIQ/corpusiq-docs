---
title: "ABAP Skills - Agent Skills for SAP ABAP Developers"
description: "likweitan/abap-skills: 4.1K combined installs. Agent skills for SAP ABAP: RAP, CDS, OData, ABAP Cloud, testing and clean core."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/abap-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "sap abap", "cds views", "abap cloud"]
---

# ABAP Skills - Setup Guide

**Source:** [likweitan/abap-skills](https://www.skills.sh/likweitan/abap-skills) via skills.sh - 4.1K combined installs across 19 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [likweitan/abap-skills](https://github.com/likweitan/abap-skills) - 85 stars, MIT license, branch main, last pushed 2026-11-23; skills live under `skills/<name>/SKILL.md` with per-skill `references/` and `scripts/` folders.

**Category:** SAP ABAP development skills - RAP, CDS, OData, ABAP Cloud, testing, authorization, eventing and migration

**Quality Tier:** 🟡 Yellow - MIT license and 85 stars, but one of the 19 sampled listings (odata) carries a Warn on Snyk; no Fails across the sample.

ABAP Skills is an open-source collection of agent skills for SAP ABAP development, published as a single MIT-licensed repository and indexed on skills.sh. Each skill is a self-contained SKILL.md that covers one slice of modern ABAP: RAP (RESTful ABAP Programming Model), CDS view entities, OData services, ABAP Cloud and clean core, unit testing, authorization and IAM, BAdI enhancements, abapGit and BTP tooling. Skills install through the skills CLI or by copying the skills directory into an agent's skills folder.

The skills.sh index lists 19 skills at 4,125 combined installs, led by abap (290), abap-cloud (253) and rap (248). Two of the 19 indexed listings (clean-abap and sap-fiori-apps-reference) have no counterpart directory in the current repository tree; the other 17 map to the skills/ tree. The README notes two prerequisites: uv for validation and the BTP diagram generator, and Node.js 16+ for the Fiori URL generator and abaplint.

## Installation

Install with the skills CLI, which works with GitHub Copilot, Claude Code, Cursor, Codex, OpenCode and other compatible agents:

```bash
npx skills add likweitan/abap-skills                # choose skills interactively
npx skills add likweitan/abap-skills --skill abap   # install a single skill
npx skills add likweitan/abap-skills --global       # make skills available across projects
npx skills add likweitan/abap-skills --list         # preview without installing
```

Claude Code - copy skills into the skills directory, then restart Claude Code:

```bash
git clone https://github.com/likweitan/abap-skills.git
cp -r abap-skills/skills/* ~/.claude/skills/
```

OpenCode - tell it to fetch and follow the install document:

```text
Fetch and follow instructions from https://raw.githubusercontent.com/likweitan/abap-skills/refs/heads/main/.opencode/INSTALL.md
```

GitHub Copilot in VS Code uses docs/README.github-copilot-vscode.md. Prerequisites: uv (validation and BTP diagram generator scripts) and Node.js 16+ (Fiori URL generator and abaplint).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| abap | 290 | abaplint static analysis and Clean ABAP manual review with prioritized findings. |
| abap-cloud | 253 | ABAP Cloud development, clean core levels A-D, wrapper patterns and released API classification. |
| rap | 248 | RAP (RESTful ABAP Programming Model): behavior definitions, EML, managed and unmanaged BOs, draft and actions. |
| abap-unit-testing | 245 | ABAP Unit tests: assertions, test doubles, mocks, dependency injection and CDS/SQL/RAP test environments. |
| cds-view-entities | 243 | CDS view entities: data modeling, annotations, associations, compositions and access controls. |
| abap-sql-amdp | 240 | Modern ABAP SQL and AMDP: window functions, CTEs, aggregates and database procedures. |
| btp-diagram-generator | 239 | SAP BTP solution architecture diagrams as native draw.io files per SAP's official guidelines. |
| odata | 238 | OData V2/V4 services via RAP bindings and SEGW, plus annotations, external consumption and troubleshooting. |
| badi-enhancement | 237 | BAdI (Business Add-In) development: enhancement spots, fallback classes, filters and key user extensibility. |
| released-abap-classes | 236 | Find released ABAP classes (clean core Level A) for email, UUID, JSON/XML, HTTP and RAP. |
| abap-cloud-migration | 233 | Migrate classic ABAP toward higher clean core levels with released API replacements and ATC checks. |
| authorization-iam | 231 | Authorization objects, checks, IAM apps, business catalogs and roles, plus CDS access control. |
| rap-business-events | 229 | RAP business events and SAP Event Mesh: event definitions, bindings and event-driven patterns. |
| abapgit | 228 | abapGit workflows: repository setup, serialization, branching and transport-vs-git CI/CD. |
| atc-cloudification | 227 | ATC clean core and Cloud Readiness checks via the SAP Cloudification Repository. |
| btp-abap-environment | 226 | SAP BTP ABAP Environment setup: service instances, ADT connectivity, communication arrangements and IAM. |
| sap-fiori-url-generator | 223 | SAP Fiori Launchpad URLs from app names via AppList.json fuzzy lookup. |
| clean-abap | 57 | Indexed listing with no counterpart directory in the current repo tree; Clean ABAP review is covered by the abap skill. |

The remaining 1 indexed listing is sap-fiori-apps-reference (2 installs), which has no counterpart directory in the current repo tree and no published description.

## Why This Matters for Hermes Agents

ABAP Skills is a compact, well-organized example of a domain-specialist catalog: every skill is one self-contained SKILL.md with optional references/ and scripts/ folders, and the whole thing installs through the same skills CLI that Hermes builders already use. For teams working on SAP systems, the skills turn a general-purpose agent into a working ABAP assistant - code quality via abaplint and Clean ABAP, modern ABAP Cloud and clean core migration, RAP and CDS modeling, and OData service exposure. The btp-diagram-generator is a standout: it emits draw.io files per SAP's official BTP Solution Diagram guidelines and ships its own icon library and Python builder scripts, which shows how far a skill can go beyond text instructions. The prerequisites note (uv and Node.js 16+) is worth reading before adoption, since the validation and Fiori URL skills depend on them. The install-count spread (290 for the top skill down to a handful) is a useful reminder that SAP skills serve a niche audience rather than a mass-market catalog.

## Usage

| You say | What happens |
|---|---|
| "Check this ABAP code for Clean ABAP compliance" | Uses abap to run abaplint static analysis and Clean ABAP review. |
| "Create a managed RAP business object with draft handling" | Uses rap for behavior definitions and EML, or rap-business-events for event bindings. |
| "Add UI annotations for a Fiori list report" | Uses cds-view-entities for CDS annotations and associations. |
| "Expose my RAP BO as an OData V4 service" | Uses odata for service bindings and OData annotations. |
| "Rank results with window functions in ABAP SQL" | Uses abap-sql-amdp for window functions, CTEs and AMDP. |
| "Draw an L2 BTP architecture with CAP, HANA Cloud and S/4HANA" | Uses btp-diagram-generator to emit a native draw.io file. |
| "Generate a URL for the Create Maintenance Request app" | Uses sap-fiori-url-generator to look up the app and build the FLP URL. |

## Verification

The skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/likweitan/abap-skills/main/skills/abap/SKILL.md
```

After a clone, list the skills directory and run the repo's validation script:

```bash
git clone --depth 1 https://github.com/likweitan/abap-skills.git /tmp/abap-skills
ls /tmp/abap-skills/skills/
cd /tmp/abap-skills && uv run python scripts/validate_skills.py
```

The skills directory holds 17 skill folders plus per-skill references/ and scripts/ folders.

## Security

skills.sh verdicts for sampled skills (verified Nov 28 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| abap | Pass | Pass | Pass |
| abap-cloud | Pass | Pass | Pass |
| rap | Pass | Pass | Pass |
| abap-unit-testing | Pass | Pass | Pass |
| cds-view-entities | Pass | Pass | Pass |
| abap-sql-amdp | Pass | Pass | Pass |
| btp-diagram-generator | Pass | Pass | Pass |
| odata | Pass | Pass | Warn |
| badi-enhancement | Pass | Pass | Pass |
| released-abap-classes | Pass | Pass | Pass |
| abap-cloud-migration | Pass | Pass | Pass |
| authorization-iam | Pass | Pass | Pass |
| rap-business-events | Pass | Pass | Pass |
| abapgit | Pass | Pass | Pass |
| atc-cloudification | Pass | Pass | Pass |
| btp-abap-environment | Pass | Pass | Pass |
| sap-fiori-url-generator | Pass | Pass | Pass |
| clean-abap | Pass | Pass | Pass |
| sap-fiori-apps-reference | Pass | Pass | Pass |

This guide is Yellow because one of the 19 sampled listings (odata) carries a Warn on Snyk and none carries a Fail; the other 18 sampled listings pass all three auditors.

## Limitations

- Snapshot data, verified 2026-11-28: 4,125 combined installs across 19 indexed listings; 85 GitHub stars; MIT license; last pushed 2026-11-23. Counts drift over time.
- Two of the 19 indexed listings (clean-abap at 57 installs and sap-fiori-apps-reference at 2) have no counterpart directory in the current repo tree, and the README skills table omits them too; Clean ABAP review lives under the abap skill.
- The btp-diagram-generator is heavy: it bundles a large SVG icon library and Python builder scripts, which is more than a plain instruction skill.
- SAP skills target a niche audience, so install counts are modest (the top listing has 290 installs).
- Some skills depend on external tooling: uv for validation and the diagram generator, and Node.js 16+ for the Fiori URL generator and abaplint.

## Related

- [SAP Skills - BTP, CAP and ABAP Agent Suite](/hermes/skills/catalog/sap-skills-setup)
- [SAP AI Skills Library - Enterprise Agent Skills Setup](/hermes/skills/catalog/sap-ai-skills-library-setup)
- [Open UX Tools - SAP Fiori Agent Skills Setup](/hermes/skills/catalog/sap-open-ux-tools-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing; each is a single file with frontmatter plus instructions, so the curl path gives you the whole skill to review.
- Install selectively with --skill <name>; the btp-diagram-generator bundles a large SVG icon library and Python builder scripts you may not need for plain code review.
- Use SKILLS_INDEX.md in the repo for a categorized view of the skills instead of parsing the README table.
- Run uv run python scripts/validate_skills.py before submitting a skill change, per the contributing guide.
- clean-abap and sap-fiori-apps-reference have no directory in the current tree, so install them by name from the skills CLI and confirm what lands before relying on them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
