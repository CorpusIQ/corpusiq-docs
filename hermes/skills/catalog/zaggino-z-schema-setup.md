---
title: "z-schema - JSON Schema Validator Skills Setup"
description: "zaggino/z-schema: 1.9K combined installs across 7 listings; skills for writing, validating and migrating JSON Schemas with the z-schema library."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zaggino-z-schema-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "json schema", "validation", "developer library"]
---

# z-schema - Setup Guide

**Source:** [zaggino/z-schema](https://www.skills.sh/zaggino/z-schema) via skills.sh - 1.9K combined installs across 7 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 349 stars, license NOASSERTION (the in-repo LICENSE file is MIT), `main` branch, last pushed 2026-12-21, skills under `skills/<name>/SKILL.md` plus a `.github/skills/` mirror, 311 files.
**Category:** JSON Schema validation / developer library skills
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 19 Pass, 1 Warn, 1 Fail.

zaggino/z-schema is a fast, lightweight JSON Schema validator for Node.js and browsers with full support for draft 2020-12 plus 2019-09, 07, 06 and 04. Its skill collection teaches an agent the library end to end: writing schemas, validating data, migrating between draft versions, registering custom format validators, and handling validation errors, with a skill-creator and a contributor guide for the repo itself.

The skills target the library's actual API surface (ZSchema.create, the safe and async variants, compile, registerFormat, setRemoteReference), so they are most useful to a Hermes agent that is writing or reading z-schema code, building API validation, or migrating a project's schemas to a newer draft.

## Installation

The README installs the library, not the skills:

```bash
npm install z-schema
```

For the CLI:

```bash
npm install --global z-schema
z-schema mySchema.json myData.json
```

The README carries no skills install command. To add the skills to an agent, use the skills.sh listing command:

```bash
npx skills add zaggino/z-schema
```

The skills themselves live under `skills/` and `.github/skills/`; they describe the library rather than installing it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| writing-json-schemas | 360 | Author JSON Schema definitions for use with z-schema validation. |
| validating-json-data | 300 | Validate JSON data against JSON Schema using the z-schema library. |
| migrating-json-schemas | 250 | Migrate JSON Schemas between draft versions, from draft-04 to draft-2020-12. |
| custom-format-validators | 245 | Register and manage custom format validators in z-schema. |
| skill-creator | 244 | Create, improve and test skills for the z-schema library. |
| handling-validation-errors | 244 | Inspect, filter and map z-schema validation errors for application use. |
| contributing-to-z-schema | 244 | Contribute to the z-schema codebase, PR workflow and tests. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

For an agent that writes API validation, config parsing or schema migrations, this collection removes the need to guess at a library's API. validating-json-data and writing-json-schemas encode the draft-specific behaviour (oneOf/anyOf/if-then-else, required and additionalProperties, prefixItems, $ref and $defs) an agent otherwise reconstructs from memory and gets subtly wrong.

handling-validation-errors is the piece most generic tooling skips: walking nested inner errors from anyOf/oneOf/not combinators, mapping error codes to user-facing messages, and building form-field error mappers. migrating-json-schemas covers the keyword-level changes between drafts (id to $id, definitions to $defs, items to prefixItems), which is tedious and error-prone by hand.

## Usage

| You say | What happens |
|---|---|
| "Validate this JSON against this schema" | validating-json-data walks the library's validate modes and error handling. |
| "Write a schema for this API payload" | writing-json-schemas structures the schema with $ref, $defs and constraints. |
| "Migrate this schema to draft 2020-12" | migrating-json-schemas maps deprecated keywords to their replacements. |
| "Add a custom format for email" | custom-format-validators registers a sync or async format validator. |
| "Why did this validation fail?" | handling-validation-errors maps error codes to readable messages. |
| "Add a feature to z-schema" | contributing-to-z-schema guides the codebase, tests and PR workflow. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zaggino/z-schema/main/skills/writing-json-schemas/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/zaggino/z-schema/main/skills/validating-json-data/SKILL.md | head -12
```

After installing, confirm the skill directories exist under `skills/` and read each SKILL.md frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| writing-json-schemas | Pass | Pass | Pass |
| validating-json-data | Pass | Pass | Pass |
| migrating-json-schemas | Pass | Pass | Pass |
| custom-format-validators | Pass | Pass | Fail |
| skill-creator | Pass | Pass | Pass |
| handling-validation-errors | Pass | Pass | Pass |
| contributing-to-z-schema | Pass | Pass | Warn |

The sample covers all 7 indexed listings. One listing carries a Snyk Fail (custom-format-validators) and one carries a Warn (contributing-to-z-schema); everything else passes. These are prompt skills with no installable dependencies, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,887 combined installs across 7 indexed listings; 349 GitHub stars; NOASSERTION license (the in-repo LICENSE file is MIT); last pushed 2026-12-21. Counts drift over time.
- GitHub reports NOASSERTION for the repository even though the in-repo LICENSE file is the MIT license; treat the skills as MIT unless you verify otherwise.
- The skills describe the z-schema library, which requires Node.js 22 or later; they are not a standalone task library.
- The README has no skills install command; you must use the skills.sh listing command or copy the SKILL.md files manually.
- Skill descriptions reference library-specific options (async, safe, customFormats, reportPathAsArray); they only apply when working with z-schema itself.

## Related

- [Turso Skills - SQLite-Compatible Database Engineering](/hermes/skills/catalog/turso-setup)
- [D3.js Visualization Skill - Interactive Charts Setup](/hermes/skills/catalog/chrisvoncsefalvay-claude-d3js-skill-setup)
- [Custom Plugin Node.js - 12 Skills for Claude Code](/hermes/skills/catalog/custom-plugin-nodejs-setup)
- [Fabricioctelles Skills - Agent Skills Collection Setup](/hermes/skills/catalog/fabricioctelles-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the library with `npm install z-schema` and the skills with `npx skills add zaggino/z-schema`; they serve different purposes.
- Reach for validating-json-data before writing any validation code so the agent uses the documented safe/async variants instead of guessing.
- Use migrating-json-schemas whenever a project moves between JSON Schema drafts; the keyword mapping is the tedious part.
- Read docs/security.md before validating input or schemas from sources you do not control.
- Clone with `git clone --recursive` if contributing; the repository uses submodules.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
