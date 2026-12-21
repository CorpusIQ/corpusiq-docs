---
title: "Cloud Foundation Fabric Skills - Terraform on GCP Setup"
description: "googlecloudplatform/cloud-foundation-fabric: 0.2K combined installs across 8 listings; Terraform landing zones and modular samples for Google Cloud."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/googlecloudplatform-cloud-foundation-fabric-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "terraform", "gcp", "infrastructure"]
---

# Cloud Foundation Fabric Skills - Setup Guide

**Source:** [googlecloudplatform/cloud-foundation-fabric](https://www.skills.sh/googlecloudplatform/cloud-foundation-fabric) via skills.sh - 0.2K combined installs across 8 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 2,170 stars, Apache-2.0 license, `master` branch, last pushed 2026-12-21, skills flat under `skills/<name>/SKILL.md` with `.agents/skills/` symlinks for the stable user-facing skills (3,580 files).
**Category:** Infrastructure as code / Terraform
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 21 Pass, 2 Warn, 1 Fail.

Cloud Foundation Fabric is Google Cloud's toolkit of end-to-end blueprints and a suite of lean Terraform modules, best known for the FAST landing-zone design. The agent skills under `skills/` give coding agents context, guidelines and tools for composing Fabric Terraform configurations and YAML factory datasets.

The skills encode their audience in their `name:` prefix (`fabric-`, `fast-`, or `cff-`). The stable user-facing skills are `fabric-builder`, `fast-networking` and `fast-prerequisites`, with `fabric-importer` incubating; contributor and maintainer skills (`cff-contributing`, `cff-issue-triage`, `cff-pr-review`, `cff-release`) ship separately. Cloning the repo exposes the stable skills through symlinks in `.agents/skills/`.

## Installation

The repo's skills README documents installing the user-facing skills with `agents-cli`:

```bash
agents-cli extension add GoogleCloudPlatform/cloud-foundation-fabric
```

Because every skill lives under `skills/<name>/`, you can also copy (or symlink) skills directly into a system skills folder:

```bash
cp -r skills/fabric-* skills/fast-* ~/.agents/skills/
cp -r skills/cff-* ~/.agents/skills/
```

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add googlecloudplatform/cloud-foundation-fabric`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fabric-builder | 207 | Generate idiomatic Cloud Foundation Fabric Terraform configurations and schema-validated YAML factory datasets for GCP resources. |
| release-process | 4 | Indexed listing with no matching directory in the current skills/ tree; the repo ships a cff-release maintainer skill for cutting releases, but this name has no description in the repository. |
| fast-prerequisites | 4 | Guide step-by-step through the FAST 0-org-setup prerequisites for Standard GCP and Google Cloud Dedicated environments. |
| fast-0-org-setup-prereqs | 3 | Indexed listing with no matching directory; the repo's fast-prerequisites skill covers the FAST 0-org-setup prerequisites. |
| fabric-importer | 2 | Reverse-engineer live GCP resources into Cloud Foundation Fabric Terraform modules with native import blocks. |
| tool-test-skill | 2 | Indexed listing with no matching directory in the current skills/ tree and no description in the repository. |
| fast-setup-poc | 2 | Indexed listing with no matching directory in the current skills/ tree and no description in the repository. |
| contributing | 2 | Indexed listing with no matching directory; the repo's cff-contributing skill is the design-first contributor guide and PR workflow. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Cloud Foundation Fabric is one of the largest, most actively maintained Terraform module suites on GitHub, and its skill layer encodes the idioms that make those modules composable: the `$context` interpolation, `data_defaults` / `data_overrides` / `data_merges`, and the project-factory and net-vpc-factory YAML formats. An agent without that context produces Terraform that looks right but breaks the factory conventions.

The `fabric-builder` skill is the practical payoff: it generates configurations and validates factory YAML against the repo's JSON schemas, backed by a live `scripts/fabric.py` that looks up modules and schemas. For a Hermes agent doing GCP infrastructure work, grounding generation in the actual schema is the difference between scaffolding and guessing.

The `fabric-importer` skill is a useful pattern on its own: it reverse-engineers live resources into modules and verifies the result with automated completeness and plan-convergence gates, so an import is proven correct rather than asserted.

## Usage

| You say | What happens |
|---|---|
| "Create GCP resources with Fabric modules" | `fabric-builder` composes idiomatic CFF Terraform and factory datasets. |
| "Validate this Fabric YAML factory file" | `fabric-builder` checks the dataset against the repo's JSON schemas. |
| "Import our existing GCP project into Fabric" | `fabric-importer` reverse-engineers resources into modules and verifies plan convergence. |
| "Prepare the prerequisites for FAST 0-org-setup" | `fast-prerequisites` walks through the Standard GCP or GCD prerequisites step by step. |
| "Design a FAST 2-networking dataset" | `fast-networking` designs and validates the topology YAML from requirements or diagrams. |

## Verification

Confirm a skill exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/GoogleCloudPlatform/cloud-foundation-fabric/master/skills/fabric-builder/SKILL.md | head -12
```

After installing, confirm the skill directories are present in your agent's skills path (or `.agents/skills/` after cloning), then ask for a small Fabric configuration and check that the generated YAML validates against the repo's schemas.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fabric-builder | Pass | Pass | Fail |
| release-process | Pass | Pass | Warn |
| fast-prerequisites | Pass | Pass | Pass |
| fast-0-org-setup-prereqs | Pass | Pass | Pass |
| fabric-importer | Pass | Pass | Pass |
| tool-test-skill | Pass | Pass | Pass |
| fast-setup-poc | Pass | Pass | Pass |
| contributing | Pass | Pass | Warn |

The sample covers all 8 indexed listings: 21 Pass, 2 Warn and 1 Fail across the three scanners. Every skill carries a Pass on the Gen Agent Trust Hub and on Socket. The single Fail is `fabric-builder` on Snyk, and the two Warns are `release-process` and `contributing` on Snyk. The skills generate Terraform and run Python scripts, so review the generated configuration and the `scripts/` before applying anything to a live GCP organization.

## Limitations

- Snapshot data, verified 2026-12-21: 226 combined installs across 8 indexed listings; 2,170 GitHub stars; Apache-2.0 license; last pushed 2026-12-21. Counts drift over time.
- The skills.sh index is out of step with the repo: three indexed names (fabric-builder, fabric-importer, fast-prerequisites) match directories in the current `skills/` tree, while five (release-process, fast-0-org-setup-prereqs, tool-test-skill, fast-setup-poc, contributing) have no matching directory; the tree instead ships cff-contributing, cff-issue-triage, cff-pr-review, cff-release and fast-networking.
- The skills assume the larger Fabric module ecosystem; they are useful mainly to agents already working with Terraform on Google Cloud.
- The install index counts are low relative to the repo's 2,170 stars, so the skills layer is a recent and lightly adopted addition to a much older project.

## Related

- [Maestro Mobile Testing Skill - E2E Test Setup](/hermes/skills/catalog/tovimx-maestro-mobile-testing-skill-setup)
- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)
- [Agent Stuff - Agent Skill Toolkit for Builders](/hermes/skills/catalog/agent-stuff-setup)
- [Agentara Skills - AI Builder Skill Suite Setup](/hermes/skills/catalog/agentara-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `fabric-builder` with its live `scripts/fabric.py` so module and schema lookups stay current instead of relying on memorized formats.
- Validate factory YAML against the repo's JSON schemas before writing Terraform that consumes it.
- For imports, trust the plan-convergence gate in `fabric-importer` as the signal of success, not the presence of generated files.
- Copy consumer skills (`fabric-*`, `fast-*`) and contributor skills (`cff-*`) separately, since the maintainer skills reference `../cff-contributing/`.
- Review every generated Terraform diff before applying it, especially anything touching IAM or project-level resources.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
