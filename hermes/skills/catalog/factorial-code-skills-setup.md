---
title: "Factorial Code Skills - Setup Guide"
description: "factorialco/factorial-code-skills: 6.2K combined installs. Official skills for building processes, modules, forms and integrations on Factorial Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/factorial-code-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "factorial code", "process automation", "integrations"]
---

# Factorial Code Skills - Setup Guide

**Source:** [factorialco/factorial-code-skills](https://www.skills.sh/factorialco/factorial-code-skills) via skills.sh - 6.2K combined installs across 15 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [factorialco/factorial-code-skills](https://github.com/factorialco/factorial-code-skills) - 1 star, MIT license, branch main, last pushed Nov 27 2026; skills live under `skills/<name>/SKILL.md` with bundled `references/` and `assets/` folders, and CI validates every skill on each pull request.

**Category:** Official agent skills for the Factorial Code platform - process, module, form, integration and CLI development

**Quality Tier:** 🟡 Yellow - all 15 sampled listings pass the Gen Agent Trust Hub and Socket, but 10 carry a Warn cell on Snyk; no Fails across the sample.

Factorial Code is Factorial's build-on platform for its HR product: developers create processes, modules, forms and integrations that run inside Factorial. This repository is the official home of the Factorial Code Agent Skills, which teach a skills-compatible coding agent (Claude Code, Codex, Cursor and others) how to write those processes and modules, drive the CLI, author input-parameter schemas and build forms, so the platform's AI rules live in one canonical place.

skills.sh indexes 15 of these skills at 6,216 combined installs, spanning the whole build path: core concepts, the JavaScript and Python runtimes, the fcode CLI, forms, Factorial Actions and UI triggers, plus the validation and release steps that gate production. A single integration-capability-analysis skill extends the suite into Factorial's integrations framework for payroll and finance connectors.

## Installation

The README installs skills with the skills CLI (vercel-labs/skills). Install the whole suite, or pick a single skill by name:

```bash
# Install all skills
npx skills add factorialco/factorial-code-skills

# Install a specific skill
npx skills add factorialco/factorial-code-skills --skill fcode-javascript
```

Each skill is a directory under `skills/` holding a `SKILL.md` plus any bundled `references/` and `assets/`. Validate a single skill with skills-ref:

```bash
npx skills-ref validate skills/fcode-javascript
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fcode-json-schema | 507 | Author parametersSchema.json input-parameter schemas: every supported input type and validation option, with a complete annotated sample. |
| fcode-forms | 507 | Build a process's input-parameter form shown inside Factorial: where it appears, multi-step flows, OAuth, pairing tables and file uploads. |
| fcode-core-concepts | 506 | Learn the platform architecture: processes, modules, execution context, variables, datastore, storage and naming conventions. |
| fcode-javascript | 505 | Write JavaScript (Node.js v22) processes and modules: the async main() entry point, fcode.context and datastore helpers. |
| fcode-python | 504 | Write Python 3.13 processes and modules: main(), fcode.context, datastore and storage helpers, PEP 8 conventions. |
| fcode-cli | 504 | Use the fcode CLI for local development and cloud sync: pull, add, run, push, webhooks and workspace config. |
| fcode-agent | 504 | The iterative, confirmation-driven workflow for building Factorial Code processes and modules end to end. |
| fcode-examples | 468 | Reference implementations: a payroll integration, an inbound import, a custom app lifecycle, OAuth and pairing tables. |
| fcode-i18n | 379 | Workspace locales and translations: locale files, the fcode.i18n helper, execution-locale selection and i18n CLI commands. |
| fcode-ama | 370 | Platform user journey and support: access, app creation, OAuth, demo companies, the Test marketplace and publication. |
| fcode-code-validation | 354 | Pre-production review of an app: run the static check catalog and write APP_VALIDATION_REPORT.md with a release verdict. |
| fcode-release | 352 | Release an app to production with fcode app:releases:request, copying the dev workspace into prod. |
| fcode-ui-triggers | 324 | Surface a process as a button in the Factorial UI: factorial.uiTrigger settings, labels, icons and result envelopes. |
| fcode-factorial-actions | 220 | Expose a process to Factorial as a Factorial Action: the factorial metadata block and the Factorial One tool contract. |
| integration-capability-analysis | 212 | Analyse a third-party API spec against the integrations framework and produce an integration mapping document. |

All 15 indexed listings clear the 212-install threshold and appear in the table above.

## Why This Matters for Hermes Agents

Factorial Code Skills is a clean example of a vendor shipping its own AI rules as Agent Skills, so every agent pointed at the platform works from the same canonical guidance instead of improvising. The suite is structured as a dependency chain: fcode-core-concepts is the recommended starting point, the fcode-javascript and fcode-python skills define the two runtimes, and fcode-agent wraps them in a plan-and-confirm workflow that validates each step before moving on. The form, Factorial Action and UI trigger skills show how an agent reaches into a SaaS product's UI surface from process code, which is the hard part of platform work. The fcode-code-validation and fcode-release pair is worth copying directly: a static check catalog that classifies findings as Blocker, Warning or Suggestion, then a gated release command. For a Hermes builder, the interesting part is the integration-capability-analysis skill, which turns a raw vendor API spec into a field-by-field mapping document, a reusable pattern for any integration scoping task.

## Usage

| You say | What happens |
|---|---|
| "Build a payroll integration end to end" | Uses fcode-agent for the plan-and-confirm workflow and fcode-examples for a proven payroll reference. |
| "Write a Python process for this task" | Uses fcode-python for the main() entry point, fcode.context and datastore helpers. |
| "Author the input-parameter schema" | Uses fcode-json-schema to define every supported input type and validation option. |
| "Add a form to my process" | Uses fcode-forms to configure where the form appears and wire multi-step flows. |
| "Release my app to production" | Uses fcode-code-validation first, then fcode-release to request the production copy. |
| "Can we integrate with this vendor API?" | Uses integration-capability-analysis to map capabilities and fields against Factorial's framework. |
| "How do I create an app and set up OAuth?" | Uses fcode-ama to walk the platform journey from access to publication. |

## Verification

The skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/factorialco/factorial-code-skills/main/skills/fcode-javascript/SKILL.md
```

After a clone, confirm the catalog and validate one skill:

```bash
git clone --depth 1 https://github.com/factorialco/factorial-code-skills.git /tmp/factorial-code-skills
ls /tmp/factorial-code-skills/skills/
npx skills-ref validate /tmp/factorial-code-skills/skills/fcode-javascript
```

## Security

skills.sh verdicts for sampled skills (verified Nov 28 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fcode-json-schema | Pass | Pass | Pass |
| fcode-forms | Pass | Pass | Warn |
| fcode-core-concepts | Pass | Pass | Warn |
| fcode-javascript | Pass | Pass | Pass |
| fcode-python | Pass | Pass | Pass |
| fcode-cli | Pass | Pass | Warn |
| fcode-agent | Pass | Pass | Pass |
| fcode-examples | Pass | Pass | Warn |
| fcode-i18n | Pass | Pass | Warn |
| fcode-ama | Pass | Pass | Warn |
| fcode-code-validation | Pass | Pass | Pass |
| fcode-release | Pass | Pass | Warn |
| fcode-ui-triggers | Pass | Pass | Warn |
| fcode-factorial-actions | Pass | Pass | Warn |
| integration-capability-analysis | Pass | Pass | Warn |

Ten of the 15 sampled listings carry a Warn cell on Snyk (fcode-forms, fcode-core-concepts, fcode-cli, fcode-examples, fcode-i18n, fcode-ama, fcode-release, fcode-ui-triggers, fcode-factorial-actions and integration-capability-analysis). Five pass all three auditors (fcode-json-schema, fcode-javascript, fcode-python, fcode-agent and fcode-code-validation).

## Limitations

- Snapshot data, verified Nov 28 2026: 6,216 combined installs across 15 indexed listings; 1 GitHub star; MIT license; last pushed Nov 27 2026. Counts drift over time.
- Install counts are low and flat (507 at the top, 212 at the bottom), so treat this as a new, early-stage suite rather than a heavily adopted one.
- The repository has 1 star and was pushed very recently, so there is little community track record to lean on yet.
- Ten of the 15 listings carry a Snyk Warn cell; re-check the security pages on skills.sh before relying on them in production.
- The skills assume the Factorial Code platform and its fcode CLI, so they are of limited use outside a Factorial Code workspace.

## Related

- [Celigo AI Skills - Celigo Integrations Setup](/hermes/skills/catalog/celigo-ai-skills-setup)
- [n8n Skills - Workflow Automation for Business Operators Setup](/hermes/skills/catalog/n8n-skills-setup)
- [Make Skills - Automation Platform Suite Setup](/hermes/skills/catalog/make-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with fcode-core-concepts before writing process or module code; the skill itself says to start there.
- Install the whole suite with the CLI, then curl a single SKILL.md raw to review it before committing to it.
- Follow the fcode-agent plan-and-confirm workflow for end-to-end builds rather than improvising a method.
- Run fcode-code-validation before any release to get the Blocker, Warning and Suggestion report with a promotion verdict.
- Read the matching fcode-examples reference before writing an integration; each maps to a proven working pattern.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
