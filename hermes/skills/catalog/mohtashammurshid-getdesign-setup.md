---
title: "getdesign - Design Systems from Any URL"
description: "mohtashammurshid/getdesign: 0.5K combined installs across 1 listing; turn any public URL into a production-grade design.md spec from the site's CSS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mohtashammurshid-getdesign-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "design systems", "design tokens", "design extraction"]
---

# getdesign - Setup Guide

**Source:** [mohtashammurshid/getdesign](https://www.skills.sh/mohtashammurshid/getdesign) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 58 stars, MIT license, `codex/fix-dashboard-authkit-cookies` branch, last pushed 2026-09-13, a single skill at `skills/getdesign/SKILL.md` (657 files).
**Category:** Design systems / design token extraction
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

getdesign turns any public URL into a production-grade `design.md` spec: palette, typography, components, layout, depth, motion, responsive rules and an agent prompt guide, all grounded in the site's actual CSS rather than hallucinated. The product is described as one implemented web app with four planned surfaces, and the portable agent skill is the fifth, installable surface.

The agent skill drives the agent's own WebFetch, browser and file-write tools, so it needs zero infrastructure and produces the same nine-section output. The repo also contains placeholder CLI and TypeScript SDK packages that are documented as future work, not full product surfaces yet.

## Installation

Install the skill into Claude Code, Codex, Cursor or any of the 40+ supported agents:

```bash
npx skills add MohtashamMurshid/getdesign
```

Then prompt your agent:

```text
extract the design system from cursor.com into design.md
```

The repo's own install and dev flow requires Bun 1.3 or newer and Node 20 or newer:

```bash
bun install
cd apps/web && bun run dev
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| getdesign | 487 | Turn any public URL into a 9-section design.md spec (colors, typography, components, layout, depth, motion, responsive, prompt guide) using the agent's own tools. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Reverse-engineering a design system from a live page is a common but error-prone agent task, because a model can invent colors and type scales instead of reading them. getdesign makes grounding the rule: the skill pulls the site's real CSS and builds the design.md from measured values, so the resulting tokens are reproducible rather than plausible.

Because the skill delegates to the agent's existing WebFetch, browser and Write tools, it works without a hosted API or an MCP server. That makes it easy to drop into a Hermes-style workflow where the agent already has web and file access, and the output is a single portable markdown spec that other agents and humans can consume.

The product framing is honest about scope: the web app is the implemented surface, while the CLI and SDK packages are placeholders. For a builder, the skill is the immediately useful piece, and the nine-section output shape is a reasonable target schema for design-system documentation.

## Usage

| You say | What happens |
|---|---|
| "Extract the design system from cursor.com into design.md" | Crawls the page, reads its CSS, and writes a 9-section design.md spec. |
| "Generate a style guide from this URL" | Produces palette, typography, layout and motion rules grounded in the site's CSS. |
| "Clone this site's look as design tokens" | Extracts brand tokens and writes them into the design.md document. |
| "Reverse-engineer the design system of this landing page" | Captures components and responsive rules from the live page. |

## Verification

Confirm the skill file exists on the `codex/fix-dashboard-authkit-cookies` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/MohtashamMurshid/getdesign/codex/fix-dashboard-authkit-cookies/skills/getdesign/SKILL.md | head -20
```

After installing, ask the agent to extract a known site and check that the output design.md carries measured colors and type values rather than generic defaults. The skill has no server component to verify beyond the file itself.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| getdesign | Pass | Pass | Warn |

The single sampled skill passes the Gen Agent Trust Hub and Socket and carries a Warn on Snyk. The skill reads live web content and writes local files through the agent's own tools, so the usual prompt-injection and content-trust considerations for scraping apply.

## Limitations

- Snapshot data, verified 2026-12-19: 487 combined installs across 1 indexed listing; 58 GitHub stars; MIT license; last pushed 2026-09-13. Counts drift over time.
- The default branch is `codex/fix-dashboard-authkit-cookies`, not `main`; keep that branch in any raw URL.
- The CLI and TypeScript SDK packages are documented placeholders, not working product surfaces yet; the agent skill and web app are the implemented parts.
- The skill depends on the agent having WebFetch, browser and file-write tools available.
- The README's five-surface description (web, API, CLI, SDK, skill) describes a target architecture; only the web app and the skill are implemented in this repo.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Point the skill at a single page first, then expand to the rest of the site once the first spec looks right.
- Cross-check a few extracted colors and type sizes against the live site before trusting the whole spec.
- Keep the output as design.md in the repo so the design system is reviewable and versionable.
- Since the skill uses the agent's own web tools, make sure those tools are enabled before invoking it.
- Remember the default branch is a feature branch; pin it in any fetch rather than assuming `main`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
