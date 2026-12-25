---
title: "Snagly - Web QA Testing Skills for Coding Agents Setup"
description: "softwaretestingtrends/snagly: 1.1K combined installs across 31 listings; Playwright web QA skills for accessibility, visual regression and bug triage."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/softwaretestingtrends-snagly-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "web qa", "playwright", "accessibility", "visual regression"]
---

# Snagly - Setup Guide

**Source:** [softwaretestingtrends/snagly](https://www.skills.sh/softwaretestingtrends/snagly) via skills.sh - 1.1K combined installs across 31 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-08-10, one skill per folder under `skills/` with optional references, scripts and assets, 43 files.
**Category:** Web QA testing (browser flows, accessibility, visual regression, performance, SEO, i18n, bug triage)
**Quality Tier:** 🟡 Yellow. 20 of 31 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

Snagly is an open-source toolkit from Software Testing Trends that turns a coding agent into a QA engineer for web apps. Each skill has a single, well-defined job and hands off to the others: browser flows, accessibility, visual regression, performance, SEO, i18n, bug triage, plus a small Jira family for turning findings into tracked tickets. Everything runs through Playwright, either the Playwright MCP server or `@playwright/cli`.

The README counts 30 skills while skills.sh indexes 31 listings (the 31st is `playwright-cli`, the upstream CLI skill Snagly deliberately does not bundle). The suite ships as a vendor-neutral Agent Plugin and installs through skills.sh for 70+ agents.

## Installation

Install every skill with the skills CLI, which detects your agent and installs into the directory it reads:

```bash
npx skills add softwaretestingtrends/snagly --all
```

As a Claude Code plugin, run `/plugin marketplace add softwaretestingtrends/snagly` then `/plugin install snagly@snagly`, which namespaces skills as `snagly:<skill>`. The Agent Plugin path points your client at `https://github.com/softwaretestingtrends/snagly` and installs from source.

Before driving a browser, install a current Node.js LTS and either `@playwright/cli` (`npm install -g @playwright/cli@latest`, then `playwright-cli install --skills`) or the Playwright MCP server configured for your agent. Run `playwright-cli install-browser chromium` for the browser binary. Audit skills fetch axe-core, web-vitals, pixelmatch and Retire.js from npm on first run; the Jira family needs Python 3.10+ and a Jira Cloud API token.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| visual-regression | 44 | Diffs two visual-snapshot runs with pixel comparison to flag unintended visual changes for review. |
| figma-compare | 40 | Compares a Figma design against the live implementation field by field, distinguishing defects from stale mocks. |
| accessibility-audit | 40 | Runs an axe-core scan plus manual keyboard, focus-order and alt-text checks, reporting by WCAG criterion. |
| test-case-writer | 39 | Expands a terse scenario into a detailed test-case document with preconditions, test data and per-step results. |
| visual-snapshot | 38 | Captures full-page screenshots of main pages and compiles them into one HTML gallery for review. |
| seo-audit | 38 | Checks technical SEO: titles, meta descriptions, canonicals, meta robots, structured data and sitemap sanity. |
| scenario-mapper | 38 | Explores a site with a real browser and outputs a CSV of candidate sanity-test scenarios. |
| test-plan | 37 | Writes a strategic test plan: scope, risk-based priorities, cadence, release exit criteria and a coverage ledger. |
| i18n-audit | 37 | Checks locale coverage, leaked translation keys, RTL layout, text overflow and hreflang correctness. |
| flow-runner | 37 | Drives a browser through a scenario, asserting each expected outcome and capturing evidence on failure. |
| user-guide | 36 | Generates an end-user how-to guide from a verified flow, with a highlighted screenshot per step. |
| network-assertion | 36 | Mocks network responses for error, loading and empty states and asserts on real traffic. |
| form-fuzzing | 36 | Tests form fields with edge-case inputs; a UX robustness check, not security testing. |
| bug-triage | 36 | Reproduces a reported bug, captures an evidence bundle and writes a minimal repro with a root-cause hypothesis. |
| auth-session-audit | 36 | Tests session and auth lifecycle edge cases such as expiry, concurrent sessions and token reuse. |
| report-generator | 35 | Synthesizes outputs from the other skills into one prioritized, human-readable report. |
| performance-audit | 35 | Measures Core Web Vitals via the web-vitals library and rates them against Google's published limits. |
| link-audit | 35 | Crawls the site to find broken links, broken images, redirect loops and long redirect chains. |
| fix-verifier | 35 | Re-verifies recorded defects against the current build and returns a per-defect verdict. |
| email-verification | 35 | Verifies the email half of a flow end to end: trigger, arrival, content and link follow-through. |
| e2e-codegen | 35 | Converts a verified scenario into a runnable Playwright test spec and runs it before handoff. |
| crud-tester | 35 | Tests full create, edit and delete lifecycles under self-containment rules on a safe tenant. |
| cross-browser-matrix | 35 | Runs a scenario across Chromium, Firefox and WebKit or viewports into one comparison table. |

The remaining 8 indexed listings range from 8 to 34 installs.

## Why This Matters for Hermes Agents

Manual QA does not scale to every change an agent makes, and an agent that edits code but never verifies it ships regressions silently. Snagly packages verification as small, task-scoped skills a Hermes agent reaches for per job: a discovery skill maps what is worth testing, an execution skill asserts outcomes in a real browser, and audit skills sweep accessibility, performance, SEO and i18n site-wide.

Two design choices matter for builders. Every skill states what it did not cover instead of implying completeness, and mocked, lab or inferred results are never presented with the same confidence as verified ones. The defect loop closes end to end: a bug is reproduced with evidence, filed in Jira as a dry run, then re-verified on later builds, so nothing lives only in a chat transcript.

Because the skills drive a real browser through Playwright rather than guessing from markup, a Hermes agent can produce evidence-backed findings a human can review, which is the difference between "it looks fine" and "here is the screenshot, trace and repro".

## Usage

| You say | What happens |
|---|---|
| "Explore this site and find what is worth testing" | scenario-mapper explores the site and writes a CSV of candidate sanity-test scenarios. |
| "Run the checkout flow end to end" | flow-runner drives the browser and asserts the expected outcome at each step. |
| "Run an accessibility audit on our site" | accessibility-audit runs axe-core plus manual checks and reports findings by WCAG criterion. |
| "Reproduce this bug" | bug-triage captures an evidence bundle and writes a minimal repro with a root-cause hypothesis. |
| "File this in Jira" | bug-creator dedupes and files a ticket with evidence attached, dry-run until --apply. |
| "Check for visual regressions since the last deploy" | visual-regression diffs two visual-snapshot runs and flags unintended changes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/softwaretestingtrends/snagly/main/skills/visual-regression/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/softwaretestingtrends/snagly/main/skills/figma-compare/SKILL.md | head -8
```

After installing, confirm the skills appear in the agent's skills directory and read a SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| visual-regression | Pass | Pass | Pass |
| figma-compare | Pass | Pass | Pass |
| accessibility-audit | Pass | Pass | Pass |
| test-case-writer | Pass | Pass | Pass |
| visual-snapshot | Pass | Pass | Pass |
| seo-audit | Pass | Pass | Pass |
| scenario-mapper | Pass | Pass | Pass |
| test-plan | Pass | Pass | Pass |
| i18n-audit | Pass | Pass | Pass |
| flow-runner | Pass | Pass | Pass |
| user-guide | Pass | Pass | Pass |
| network-assertion | Pass | Pass | Pass |
| form-fuzzing | Pass | Pass | Pass |
| bug-triage | Pass | Pass | Pass |
| auth-session-audit | Pass | Pass | Pass |
| report-generator | Pass | Pass | Pass |
| performance-audit | Pass | Pass | Warn |
| link-audit | Pass | Pass | Pass |
| fix-verifier | Pass | Pass | Pass |
| email-verification | Pass | Pass | Warn |

The sample covers 20 of 31 indexed listings, with 58 Pass and 2 Warn across the three scanners and no Fails. Both Warns sit in the Snyk column (performance-audit and email-verification); the other 11 listings were not sampled, so check their security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-24: 1,087 combined installs across 31 indexed listings; 4 GitHub stars; MIT; last pushed 2026-08-10. Counts drift over time.
- Only 20 of the 31 indexed listings carry a sampled security verdict; the rest are unreviewed here.
- The README counts 30 skills while skills.sh indexes 31 listings, so the exact catalog size differs by source.
- Browser skills depend on `@playwright/cli` or the Playwright MCP server plus browser binaries, which Snagly does not bundle.
- The skills.sh install copies files, so re-run the install command to pick up new releases; nothing updates on its own.

## Related

- [Awesome QA Skills - Bilingual QA Testing Suite Setup](/hermes/skills/catalog/awesome-qa-skills-setup)
- [Supabase Pentest Skills - 24-Skill Audit Suite](/hermes/skills/catalog/supabase-pentest-skills-setup)
- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup)
- [Chrome DevTools AXI - Agent Browser CLI Setup](/hermes/skills/catalog/chrome-devtools-axi-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with start-testing, the front door that routes a vague request to the right skill and checks prerequisites first.
- Run from the project directory where you want working files; target profiles live in targets/ and artifacts land in runs/, bugs/, snapshots/, scenarios/ and test-cases/.
- Approve the dry-run Jira payload before adding --apply; every write defaults to dry-run.
- Pair fix-verifier with bug-triage so every reported defect gets re-checked against later builds.
- Name a safe tenant in the target profile so crud-tester can mutate without touching live data.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
