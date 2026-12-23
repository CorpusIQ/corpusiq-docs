---
title: "Stack Diagram - Architecture Diagram Skill Setup"
description: "caru-ini/stack-diagram: 4.1K combined installs across 1 indexed listing; describe your stack and get an architecture diagram with official logos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/caru-ini-stack-diagram-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "architecture diagram", "visualization", "documentation"]
---

# Stack Diagram - Setup Guide

**Source:** [caru-ini/stack-diagram](https://www.skills.sh/caru-ini/stack-diagram) via skills.sh - 4.1K combined installs across 1 indexed listing; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 3,378 stars, MIT license, `main` branch, last pushed 2026-12-20, skill under `skills/stack-diagram/SKILL.md` with bundled fonts, references and scripts, 257 files.
**Category:** Architecture diagrams / documentation (system and stack visualization)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

stack-diagram turns a one-sentence description of a stack into a cloud-architecture-style diagram with official vendor logos. It is a single agent skill that fetches real brand logos at build time, groups services into containers and routes clean orthogonal arrows, delivering a self-contained HTML file, a PNG, a React/TSX component, an editable draw.io file or a live artifact.

The skill also handles non-cloud subjects: dev tooling, monorepos and AI apps, and it renders every diagram in light and dark themes. Because the HTML output inlines its fonts and logos, a diagram renders anywhere without a network and can be published as a Claude artifact or shared to a public gallery.

## Installation

The README's install command is:

```bash
npx skills add caru-ini/stack-diagram
```

It works with Claude Code, Codex, Cursor and other agents that support skills. In the Claude apps you can instead upload `stack-diagram.zip` from the GitHub Releases page as a skill. The skill requires Python 3.9+ and network access to fetch logos; PNG and draw.io export use Playwright with Chromium.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| stack-diagram | 4,089 | Describe a stack in a sentence and get an architecture diagram with official logos, grouped containers and orthogonal arrows in HTML, PNG, TSX, draw.io or Artifact form. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Architecture diagrams are a high-frequency deliverable for agents, and hand-drawing them with accurate vendor logos is slow and error-prone. This skill compresses the whole job into a natural-language request, so an agent can produce a client-ready diagram instead of a text description of the system. The multi-format output matters because different handoffs need different shapes: an HTML file for sharing, a PNG for slides, a TSX component for embedding and a draw.io file for later editing. Logos come from each vendor's own icon packages where they exist, so the result looks correct rather than approximated. The self-contained HTML output is especially useful for agents that publish artifacts, since it renders offline with no asset URLs to break.

## Usage

| You say | What happens |
|---|---|
| "Diagram our stack: Next.js and a Hono API on Vercel" | Renders a cloud-architecture diagram with the real Next.js, Hono and Vercel logos. |
| "Draw our app on AWS" | Produces an AWS diagram using AWS's own icon set, grouping CloudFront, ALB, Fargate and RDS. |
| "Map our monorepo tooling" | Draws a pnpm workspace with Turborepo, Biome, Vitest and Lefthook, with GitHub Actions running CI. |
| "Show me our docs chatbot architecture" | Renders a diagram with Next.js, Supabase pgvector, Claude and Inngest. |
| "Give me this as an editable draw.io file" | Exports the diagram to a draw.io file you can edit by hand. |
| "Share this diagram as an artifact" | Produces a self-contained HTML file with inlined fonts and logos to publish as a Claude artifact. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/caru-ini/stack-diagram/main/skills/stack-diagram/SKILL.md | head -30
```

After installing, confirm the `skills/stack-diagram/` directory exists and read the SKILL.md frontmatter description to confirm the trigger wording before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| stack-diagram | Pass | Pass | Warn |

The single sampled skill carries one Snyk Warn and passes the other two scanners. The risk surface is the skill's Python scripts, which fetch logos at build time and use Playwright for PNG and draw.io export; re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 4,089 combined installs across 1 indexed listing; 3,378 GitHub stars; MIT; last pushed 2026-12-20. Counts drift over time.
- PNG and draw.io export need Playwright with Chromium, an extra dependency beyond the core HTML output.
- Logos are downloaded at build time from third-party sources and are never bundled, so diagram generation needs network access.
- The gallery feature posts to a public site and only after the user confirms twice; your prompt is never sent.

## Related

- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [DotNet Claude Kit - .NET 10 Engineering Setup](/hermes/skills/catalog/codewithmukesh-dotnet-claude-kit-setup)
- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup)
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the default HTML output first; it is one self-contained file that renders offline.
- Name concrete services (Next.js, Hono, Neon, Clerk, Stripe) so the skill can attach the right logos.
- Request draw.io only when you need to hand-edit, since PNG and draw.io add a Playwright dependency.
- Keep the description to one or two sentences; the skill maps named services to logos from that.
- Use the React/TSX output when the diagram needs to live inside an existing app.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
