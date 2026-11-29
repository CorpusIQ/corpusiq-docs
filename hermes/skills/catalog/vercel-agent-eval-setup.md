---
title: "Vercel Agent Eval - Frontend Design and React Skills"
description: "vercel-labs/agent-eval: 3.3K combined installs. Vercel's agent evaluation harness, indexed for three design and React skills in its playground."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vercel-agent-eval-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "vercel", "frontend design", "react", "web design"]
---

# Vercel Agent Eval - Setup Guide

**Source:** [vercel-labs/agent-eval](https://www.skills.sh/vercel-labs/agent-eval) via skills.sh - 3.3K combined installs across 3 indexed listings; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [vercel-labs/agent-eval](https://github.com/vercel-labs/agent-eval) - 284 stars, no LICENSE file, branch main, last pushed 2026-11-13; the three indexed skills live under `packages/playground/.agents/skills/<name>/SKILL.md`, with vercel-react-best-practices also shipping an AGENTS.md and a rules/ directory of per-rule files.

**Category:** Design - frontend interface design, web interface guidelines and React performance guidance

**Quality Tier:** 🟢 Green - all three sampled listings pass all three auditors (Gen Agent Trust Hub, Socket, Snyk); the repository ships no LICENSE file.

vercel-labs/agent-eval is the home of the @vercel/agent-eval framework, which runs AI coding agents against a framework in disposable sandboxes and measures pass rates. The skills.sh index lists three skills from this repository at 3,261 combined installs: frontend-design, web-design-guidelines and vercel-react-best-practices.

The listing carries a mismatch worth stating up front. The repository's product is an evaluation harness, not a skill collection: the three indexed skills ship inside the playground package at `packages/playground/.agents/skills/` as project skills that the harness's Next.js playground loads, rather than as a standalone skill set with a documented install command.

## Installation

The repository README documents installing the @vercel/agent-eval harness, not the skills. The three indexed skills ship in the tree under `packages/playground/.agents/skills/` and load as project skills when the harness runs its playground. There is no documented command that installs them as standalone skills.

To run the framework that carries them (requires Node.js 22 or later):

```bash
npx @vercel/agent-eval init my-agent-evals
cd my-agent-evals
npm install
cp .env.example .env
npx @vercel/agent-eval --dry
npx @vercel/agent-eval
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-design | 2,392 | Create distinctive, production-grade frontend interfaces such as websites, landing pages, dashboards, React components and HTML/CSS layouts, with a bold aesthetic that avoids generic AI styling. |
| web-design-guidelines | 452 | Review UI code for Web Interface Guidelines compliance, checking accessibility, UX and design best practices and returning findings in terse file:line format. |
| vercel-react-best-practices | 417 | Apply React and Next.js performance optimization guidelines, 57 rules across 8 categories, when writing, reviewing or refactoring components, pages and data fetching. |

All 3 indexed listings clear the 400-install threshold and appear in the table above.

## Why This Matters for Hermes Agents

vercel-labs/agent-eval is a worked example of how a framework author verifies that coding agents actually succeed with their stack: each eval pairs a PROMPT.md task with an EVAL.ts test suite, runs it against agents such as Claude Code, Codex, OpenCode, Gemini and Cursor in disposable sandboxes, and records pass rates, token usage and provenance per run. The measurement loop is the lesson for Hermes builders: deterministic file and shell assertions first, then an agentic LLM judge for open-ended quality criteria that exact assertions cannot express. The three indexed skills are also worth reading on their own terms. frontend-design is a full briefing on committing to a bold aesthetic direction and executing it in real code. web-design-guidelines fetches the latest Web Interface Guidelines at runtime before each review, so its checks track the upstream ruleset. vercel-react-best-practices is a 57-rule React and Next.js performance catalog grouped by impact, from eliminating waterfalls to bundle size and server-side performance. The caution mirrors the mismatch the index shows: these skills are fixtures inside an evaluation harness, so a builder should copy the guidance rather than expect a maintained skill collection.

## Usage

| You say | What happens |
|---|---|
| "Build a landing page that does not look AI-generated" | frontend-design commits to a bold aesthetic direction and generates polished HTML/CSS or React with distinctive typography and layout. |
| "Review my UI for accessibility and UX issues" | web-design-guidelines fetches the latest Web Interface Guidelines and checks the specified files, returning terse file:line findings. |
| "Refactor this React page to remove waterfall data fetching" | vercel-react-best-practices applies its async rule category to eliminate sequential awaits and parallelize requests. |
| "Optimize my Next.js bundle size" | vercel-react-best-practices applies its bundle-size rule category, covering dynamic imports, preload and deferred third-party code. |
| "Audit my site against design best practices" | web-design-guidelines runs the fetched ruleset over the files and reports each non-compliant line. |
| "Design a distinctive React component for my dashboard" | frontend-design commits to an aesthetic direction and generates a styled, production-grade component. |

## Verification

The three skills live under `packages/playground/.agents/skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before use:

```bash
curl -sL https://raw.githubusercontent.com/vercel-labs/agent-eval/main/packages/playground/.agents/skills/frontend-design/SKILL.md
```

vercel-react-best-practices is the largest of the three, with an AGENTS.md plus a rules/ directory of per-rule files. frontend-design ships its own LICENSE.txt; web-design-guidelines is a single SKILL.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-design | Pass | Pass | Pass |
| web-design-guidelines | Pass | Pass | Pass |
| vercel-react-best-practices | Pass | Pass | Pass |

All three sampled listings pass all three auditors, which makes this guide Green. The repository still ships no LICENSE file, so confirm licensing before relying on any of these skills in production.

## Limitations

- Snapshot data, verified 2026-11-29: 3,261 combined installs across 3 indexed listings; 284 GitHub stars; no LICENSE file; last pushed 2026-11-13. Counts drift over time.
- The index scores design and React guidance skills from a repository whose product is an evaluation harness: the three skills ship inside the playground package and are not a standalone skill collection.
- No documented command installs the three skills on their own; the README only documents installing the @vercel/agent-eval harness.
- The repository root has no LICENSE file, so there is no clear license governing the harness or the skills, even though vercel-react-best-practices declares MIT in its SKILL.md and frontend-design points to a per-skill LICENSE.txt.
- The skills.sh listing is the only public install signal; with 284 stars and a single main branch, treat adoption as early.

## Related

- [Vercel Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/vercel-agent-skills-setup)
- [Vercel Labs UI SDK - Agent UI Behavior Library](/hermes/skills/catalog/vercel-labs-ui-setup)
- [web-quality-skills - Google-Grade Web Quality Audits](/hermes/skills/catalog/web-quality-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before using it; the curl path above returns the whole skill.
- Treat the three entries as guidance to read, not a plug-in collection: the repository's product is the evaluation harness, and there is no install command for the skills themselves.
- vercel-react-best-practices is the richest entry, with 57 rules across 8 categories plus an AGENTS.md; frontend-design and web-design-guidelines are single SKILL.md files.
- web-design-guidelines fetches the latest Web Interface Guidelines at runtime, so its findings track the upstream ruleset without a local update.
- Confirm licensing before shipping anything built on these skills, since the repository has no LICENSE file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
