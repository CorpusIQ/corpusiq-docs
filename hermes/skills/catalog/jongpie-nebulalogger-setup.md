---
title: "Nebula Logger Skills - Salesforce Observability Setup"
description: "jongpie/nebulalogger: 0.9K combined installs across 7 listings; Nebula Logger skills for install, instrumentation and observability on Salesforce."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jongpie-nebulalogger-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "salesforce", "observability", "apex"]
---

# Nebula Logger Skills - Setup Guide

**Source:** [jongpie/nebulalogger](https://www.skills.sh/jongpie/nebulalogger) via skills.sh - 0.9K combined installs across 7 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 982 stars, MIT license, `main` branch, last pushed 2027-01-01, one skill per folder under `skills/` with `SKILL.md`, 2,015 files.
**Category:** Salesforce observability and logging (install, instrumentation, console, purging, plugins, testing)
**Quality Tier:** 🟢 Green. 7 of 7 sampled skills, 3 scanners each: 21 Pass, 0 Warn, 0 Fail.

Nebula Logger is a widely used Salesforce observability framework, built natively on the platform for Apex, Lightning Components, Flow, OmniStudio and integrations. These seven agent skills package the recommended install, instrumentation, console, purging, plugin and testing patterns so a coding agent applies the framework the way its maintainers intend instead of rediscovering it.

The skills map to the framework's surfaces: install covers package selection and LoggerSettings__c hierarchy, instrumentation covers the logging APIs across Apex, LWC, Aura, Flow and OmniStudio, and the console, purging and plugin skills cover the day-to-day operations. The source slug uses lowercase jongpie/nebulalogger while the GitHub repo and install command use jongpie/NebulaLogger.

## Installation

Install the skills with the skills CLI:

```bash
npx skills add jongpie/NebulaLogger
```

The skills cover the agent-facing side. Nebula Logger itself is installed into a Salesforce org separately as an unlocked or managed package; the nebula-logger-install skill walks package selection, installation paths, permissions and LoggerSettings__c hierarchy for a first-time setup. The README also documents the org-side install, for example:

```bash
sf package install --wait 20 --security-type AdminsOnly --package 04tg7000000IzRdAAK
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nebula-logger-best-practices | 130 | Reviews, hardens and standardizes Nebula Logger usage across a Salesforce team with governance guardrails. |
| nebula-logger-testing-your-code | 126 | Writes Apex or LWC tests for code that calls Nebula Logger, isolating tests from persisted log records. |
| nebula-logger-instrumentation | 126 | Adds or updates instrumentation in Apex, LWC, Aura, Flow or OmniStudio with scenarios and tags. |
| nebula-logger-purging-and-retention | 123 | Configures how long log records are kept before deletion or archival via LogBatchPurger. |
| nebula-logger-console | 121 | Browses, filters and investigates Nebula Logger data in the Salesforce Logger Console UI. |
| nebula-logger-plugin-development | 118 | Builds plugins that extend Nebula Logger via the plugin framework and LoggerPlugin__mdt. |
| nebula-logger-install | 116 | Installs and configures Nebula Logger in a Salesforce org with permissions and first-run troubleshooting. |

No indexed listings fall below the table cutoff; all 7 appear above.

## Why This Matters for Hermes Agents

Salesforce observability has a lot of sharp edges: platform event limits, save-method selection, retention dates and the settings hierarchy. An agent that guesses these wastes governor limits or leaves logs unreadable. These skills encode the maintainer's recommended patterns, from which save method to use in a platform event context to how to isolate tests from persisted Log__c records.

For builders on the platform, the suite is a model of how to package framework knowledge for agents: one skill per surface, each with explicit trigger wording, so the agent loads only the slice a task needs. The install and instrumentation skills alone cover the first-run and daily-authoring paths most teams hit.

The framework is mature (nearly a thousand stars and an active main branch), and all seven skills scan clean across every scanner, which is unusual for a suite that references platform events and custom metadata.

## Usage

| You say | What happens |
|---|---|
| "Set up Nebula Logger in my org" | Loads nebula-logger-install and walks package selection, permissions and settings. |
| "Add logging to my Apex trigger" | Loads nebula-logger-instrumentation and applies the right save pattern and tags. |
| "Log from a Flow" | Loads nebula-logger-instrumentation and selects the matching invocable action. |
| "Find those error logs" | Loads nebula-logger-console and navigates the Logger Console app and list views. |
| "Keep only 30 days of logs" | Loads nebula-logger-purging-and-retention and tunes LogBatchPurger and retention dates. |
| "Test code that logs" | Loads nebula-logger-testing-your-code and isolates tests from persisted records. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jongpie/NebulaLogger/main/skills/nebula-logger-best-practices/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jongpie/NebulaLogger/main/skills/nebula-logger-install/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nebula-logger-best-practices | Pass | Pass | Pass |
| nebula-logger-testing-your-code | Pass | Pass | Pass |
| nebula-logger-instrumentation | Pass | Pass | Pass |
| nebula-logger-purging-and-retention | Pass | Pass | Pass |
| nebula-logger-console | Pass | Pass | Pass |
| nebula-logger-plugin-development | Pass | Pass | Pass |
| nebula-logger-install | Pass | Pass | Pass |

All 7 sampled skills cleared all three scanners (21 Pass, 0 Warn, 0 Fail). These are guidance skills for an already-installed Salesforce package, consistent with the clean verdicts, but re-check before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 860 combined installs across 7 indexed listings; 982 GitHub stars; MIT; last pushed 2027-01-01. Counts drift over time.
- The skills cover the agent side; the Nebula Logger Salesforce package must be installed into the org separately.
- The plugin framework is not available in the managed package; the unlocked package is recommended when plugins are needed.
- The skills.sh source uses lowercase jongpie/nebulalogger while the GitHub repo and install command use jongpie/NebulaLogger casing.

## Related

- [Jaganpro SF Skills - Salesforce Agent Suite](/hermes/skills/catalog/jaganpro-sf-skills-setup)
- [Salesforce Skills Library (sf-skills) - 330+ Agent Skills](/hermes/skills/catalog/salesforce-sf-skills-setup)
- [Agentforce ADLC Skills - Build, Test and Observe Agents](/hermes/skills/catalog/salesforceairesearch-agentforce-adlc-setup)
- [Arize Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/arize-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let nebula-logger-install drive the first run so package selection and permissions are right.
- Pick the save method deliberately; SYNCHRONOUS_DML rolls back on any exception.
- Isolate tests from persisted log records so test data does not leak into the console.
- Use the unlocked package when you want the plugin framework.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
