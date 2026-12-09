---
title: "Avoid AI Design - De-Slop AI-Generated Frontends"
description: "funboy322/avoid-ai-design: 1.3K combined installs across 1 indexed listing; audits AI-generated frontends and rewrites them to stop looking AI-made."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/avoid-ai-design-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "design audit", "ai slop", "frontend"]
---

# Avoid AI Design - Setup Guide

**Source:** [funboy322/avoid-ai-design](https://www.skills.sh/funboy322/avoid-ai-design) via skills.sh - 1.3K combined installs across 1 indexed listing; first seen December 9, 2026 (Dec 9 morning sweep)

**GitHub:** [funboy322/avoid-ai-design](https://github.com/funboy322/avoid-ai-design), 189 stars, MIT license, branch main, last pushed 2026-12-07, not archived. A single SKILL.md sits at the repo root, with references/ (ai-tells-catalog.md, aesthetic-directions.md, design-md-template.md), scripts/ (detect.mjs and detect.test.mjs), examples/demo/ and docs/.

**Category:** Auditing and rewriting AI-generated frontend code so it stops looking AI-made.

**Quality Tier:** 🟡 Yellow. 2 Pass, 1 Warn, 0 Fail across 1 sampled skill; avoid-ai-design carries a Snyk Warn.

avoid-ai-design audits AI-generated frontend code and rewrites it so it stops looking AI-generated, including the "tasteful" defaults that replaced the purple gradient: cream with terracotta, near-black with one acid-green signal, and all-caps mono labels. It is the design counterpart to avoid-ai-writing, applied to UI instead of prose.

The skill scans code for 90 tells, each with a detection signal, a note on why it reads as AI, and fixes for HTML/CSS and React + Tailwind + shadcn, ranked by who notices them (P0 a layperson, P1 a designer, P2 craft). A zero-dependency scanner, scripts/detect.mjs, finds the code-certain tells with no model call, and on multi-page work the skill writes a DESIGN.md so page two cannot drift from page one.

## Installation

```bash
npx skills add funboy322/avoid-ai-design
```

Or clone into your agent's skills directory (~/.agents/skills/ is the cross-client convention):

```bash
git clone https://github.com/funboy322/avoid-ai-design.git ~/.claude/skills/avoid-ai-design
```

No build step. Restart your agent and run /skills; avoid-ai-design should be in the list.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| avoid-ai-design | 1,274 | Audit and rewrite AI-generated frontend code - scan for 90 AI tells, derive a direction from the product, and rewrite the interface (or report findings only in detect mode). |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill names the second-order convergence that many anti-slop tools miss: once models avoid the purple gradient, they cluster on cream-and-terracotta, near-black with one signal, and template chrome, so a checker that only flags the first-order defaults already loses. Its 90-tell catalog cites a source for each claim and is explicit about what not to flag - a tell is evidence of a default nobody chose, never proof that a model made the page. The scanner is a directly reusable pattern: exit code 2 on any P0 or P1 finding and 0 when clean, so it doubles as a CI gate, and it honors per-line ignore comments for choices a user actually asked for. For Hermes agents it is a check to run after generating UI, not a generator to trust.

## Usage

| You say | What happens |
|---|---|
| De-slop this landing page | The skill scans for AI tells, derives a direction from the product, and rewrites the page. |
| Audit App.tsx for AI design tells, don't change anything | detect mode scans and reports findings only, with no edits. |
| Make this component look less AI-generated | It flags the tells on the component and rewrites it around a product-grounded direction. |
| Scan src/ for AI tells | scripts/detect.mjs prints per-file findings with severity, a stack count, and an exit code for CI. |
| Add a pricing page that matches the rest of the site | It reads the existing DESIGN.md or pages and builds the new page on the same system. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/funboy322/avoid-ai-design/main/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/funboy322/avoid-ai-design
```

The SKILL.md and the skills.sh source page both resolve (both return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| avoid-ai-design | Pass | Pass | Warn |

avoid-ai-design carries a Snyk Warn; the other two auditors are clean. 1 of 1 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 1,274 combined installs across 1 indexed listing; 189 GitHub stars; MIT license; last pushed 2026-12-07. Counts drift over time.
- The scanner covers the half of the audit that lives in source; palette weight, spacing rhythm, and structure-level sameness still need a render.
- A tell is evidence of a default nobody chose, never proof that a model made the page.
- The rewrite preserves functionality, props, state, routing, accessibility, and copy meaning, but a UI that is already distinctive is left alone.
- Security verdicts are sampled on 1 of 1 listings; the Snyk Warn is worth re-checking before production use.

## Related

- [Unslop - AI-Looking UI Redesign Skill Setup](/hermes/skills/catalog/heydamir-unslop-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)
- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run scripts/detect.mjs with --json for machine-readable output and --min=P1 to hide polish-level findings.
- Add a PostToolUse hook so every UI edit is scanned as it lands, and P0/P1 tells are fixed in the same turn.
- Start detect mode with phrases like "just audit" or "don't change the code" when reviewing code you should not touch.
- Name a direction up front ("rewrite this around our shipping-label look") to skip the derivation step.
- Treat a per-file stack of six or more tells as a template - the combination, not any single hit, is what reads as generated.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
