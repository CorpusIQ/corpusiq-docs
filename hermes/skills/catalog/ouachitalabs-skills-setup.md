---
title: "Ouachita Labs Skills - Accounting and EDGAR Setup"
description: "ouachitalabs/skills: 0.3K combined installs across 4 listings; accounting, SEC EDGAR and BAML skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ouachitalabs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "accounting", "sec edgar", "baml", "beancount"]
---

# Ouachita Labs Skills - Setup Guide

**Source:** [ouachitalabs/skills](https://www.skills.sh/ouachitalabs/skills) via skills.sh - 0.3K combined installs across 4 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 2 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-07, one skill per top-level folder (`<skill>/SKILL.md` with references and examples), 22 files.
**Category:** Accounting and financial data (Beancount double-entry bookkeeping, SEC EDGAR, BAML structured outputs)
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

ouachitalabs/skills is a small personal collection of skills the author uses with coding agents. It covers Beancount double-entry accounting, the edgartools SEC EDGAR wrapper, BAML for LLM structured outputs, and an unslop (web) skill for removing LLM UI smells from a web page.

The README is a one-paragraph note describing the skills as freely distributable under the Apache license, with no install command. Two of the four indexed listings (Beancount Accounting and unslop (web)) carry no parsed skills.sh security verdict.

## Installation

The README carries no install command. Each skill is a SKILL.md folder that Claude Code and other agents can read directly; `npx skills add ouachitalabs/skills` is the skills.sh listing command.

The README states the skills are free to distribute and modify under the Apache license and are provided at your own risk.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| Beancount Accounting | 226 | Record, query and reconcile Beancount double-entry accounting: add transactions, check balances, categorize spending and run BQL queries. |
| baml | 60 | Learn and apply the BAML programming language for structured, type-safe LLM outputs. |
| edgartools | 32 | Navigate SEC EDGAR filings with the edgartools Python wrapper around the EDGAR API. |
| unslop (web) | 2 | Remove LLM UI smells and unmotivated design patterns from a web page. |

No indexed listings fall below the table cutoff; all 4 appear above.

## Why This Matters for Hermes Agents

Accounting and financial-data work is precise and unforgiving: a wrong transaction entry or a misread filing is a real error, not a style issue. These skills give a Hermes agent concrete, loadable procedures for Beancount double-entry bookkeeping and SEC EDGAR lookups instead of hoping the model remembers the syntax.

BAML is a different kind of value: it is a DSL for structured, type-safe LLM outputs, and the skill condenses the language into a quick reference the agent can apply when a task needs reliable JSON instead of free text.

The unslop (web) skill is the odd one out, aimed at design rather than finance: it lists LLM UI smells and how to avoid them, which pairs with the catalog's broader de-sloping guidance.

## Usage

| You say | What happens |
|---|---|
| "Record a $42 expense for coffee in Beancount" | Loads Beancount Accounting and writes a double-entry transaction in the correct syntax. |
| "Balance my accounts and show me the outstanding checks" | Loads Beancount Accounting and runs BQL queries to reconcile balances. |
| "What did this company file with the SEC?" | Loads edgartools and pulls filings through the EDGAR API wrapper. |
| "Give me structured output from this prompt" | Loads baml and writes a .baml schema with type-safe client code. |
| "This page feels AI-generated, clean it up" | Loads unslop (web) and rewrites the page against a list of LLM UI smells. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ouachitalabs/skills/main/beancount/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ouachitalabs/skills/main/baml/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| Beancount Accounting | not parsed | not parsed | not parsed |
| baml | Pass | Pass | Pass |
| edgartools | Pass | Pass | Warn |
| unslop (web) | not parsed | not parsed | not parsed |

The sample covers all 4 indexed listings, with 5 Pass, 1 Warn and 0 Fail across the three scanners. Two listings (Beancount Accounting and unslop (web)) carry no parsed verdict on any scanner, so treat them as unreviewed; edgartools carries a single Snyk Warn.

## Limitations

- Snapshot data, verified 2026-12-31: 320 combined installs across 4 indexed listings; 2 GitHub stars; Apache-2.0; last pushed 2026-12-07. Counts drift over time.
- Two of the four listings (Beancount Accounting and unslop (web)) have no parsed security verdict, so their provenance is unverified here.
- The README is a short personal note with no install command or usage documentation; the skills are provided at your own risk.
- The skills.sh listing names (Beancount Accounting, unslop (web)) differ from the folder names (beancount, unslop-web), which is normal but worth noting when scripting paths.

## Related

- [AI Accounting Skills - Bookkeeping to Beancount Setup](/hermes/skills/catalog/cynco-labs-ai-accounting-skills-setup)
- [FinanceSkills - Accounting and Audit Skill Suite Setup](/hermes/skills/catalog/financeskills-setup)
- [CPA Skills - Accounting and Tax Agent Toolkit Setup](/hermes/skills/catalog/adoptai-cpa-skills-setup)
- [IFRS Accounting Standards Advisor - Setup Guide](/hermes/skills/catalog/camiloespinoza-ifrs-accounting-standards-advisor-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep a `beancount` file per ledger and let the skill's BQL reference handle queries instead of hand-writing balance math.
- Pair edgartools lookups with the filing's accession number so the agent can re-fetch the exact document later.
- Use baml when a downstream step needs guaranteed-typed output; it generates client code for Python, TypeScript, Go and Ruby.
- Re-check the two not-parsed listings on skills.sh before running them in production.
- The folder names are lowercase (beancount, unslop-web) while skills.sh lists friendlier names; map them when scripting installs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
