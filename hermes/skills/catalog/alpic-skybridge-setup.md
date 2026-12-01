---
title: "Skybridge - MCP Apps Framework Setup"
description: "alpic-ai/skybridge: 8.6K combined installs across 4 indexed listings. Type-safe full-stack React framework for building MCP Apps and ChatGPT Apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alpic-skybridge-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "mcp", "react", "typescript"]
---

# Skybridge - Setup Guide

**Source:** [alpic-ai/skybridge](https://www.skills.sh/alpic-ai/skybridge) via skills.sh - 8.6K combined installs across 4 indexed listings; first seen 2026-12-01 (Dec 1 sweep)

**GitHub:** [alpic-ai/skybridge](https://github.com/alpic-ai/skybridge), 2,212 stars, MIT license, branch main, last pushed 2026-12-01, not archived. Skills live in skills/<name>/SKILL.md at the repo root.

**Category:** MCP Apps and ChatGPT Apps - full-stack TypeScript framework

**Quality Tier:** 🟠 Orange tier. 4 of 4 sampled skills parsed; 9 Pass, 1 Warn, 2 Fail verdicts. Fail skills: chatgpt-app-builder and skybridge (Snyk); mcp-app-builder carries one Snyk Warn.

Skybridge is Alpic's full-stack TypeScript framework for MCP Apps and ChatGPT Apps, published on skills.sh under alpic-ai/skybridge. It wraps the low-level MCP SDKs with type-safe, React-powered abstractions so a developer or an agent can build interactive UI views rendered from an MCP server, then run them in Claude, ChatGPT, VSCode, and other UI-enabled MCP clients. The repo ships three skills inside a large monorepo of packages, examples, and docs.

The skills.sh install index carries 4 listings. Three of them (chatgpt-app-builder, mcp-app-builder, skybridge) have matching skills/<name>/SKILL.md directories and guide the full build lifecycle from bootstrapping through deploying. The fourth, audit-fix (1 install), has no counterpart in the current tree. The README's agent install is npx skills add alpic-ai/skybridge -s skybridge; humans bootstrap with npm create skybridge@latest.

## Installation

For agents, install the skill from the marketplace:

```bash
npx skills add alpic-ai/skybridge -s skybridge
```

For humans, bootstrap a new project:

```bash
npm create skybridge@latest my-app
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| chatgpt-app-builder | 7,282 | Creating and updating ChatGPT plugins end to end |
| skybridge | 1,118 | Building ChatGPT plugins and MCP Apps with the framework |
| mcp-app-builder | 210 | Creating and updating MCP Apps end to end |
| audit-fix | 1 | No matching directory in the current tree |

All 4 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Skybridge is a reference for how agent skills can scaffold a whole app framework instead of describing a single task. Its three builder skills walk an agent through the full MCP App lifecycle: brainstorming ideas against UX guidelines, bootstrapping a project, implementing tools and views, debugging, deploying, and connecting to a host. The type-safe end-to-end design (tRPC-style inference from the MCP tool definition down to the React view) shows a Hermes builder how to remove a class of runtime errors by construction. The write-once, run-everywhere abstraction over Claude, ChatGPT, and VSCode is a useful model for skills that must target multiple agent hosts. The example library (ecommerce, travel, SaaS) plus a dev server with a local emulator and a permanent tunnel together demonstrate a complete agent-driven development loop worth mirroring in a Hermes skill suite.

## Usage

| You say | What happens |
|---|---|
| "Create a new MCP app" | skybridge bootstraps a project with tools, views, and state |
| "Migrate my MCP server to the Skybridge framework" | the skill walks the migration to type-safe views |
| "Add a new view to my MCP app" | the skill implements the view with React hooks |
| "Build a ChatGPT plugin for our product" | chatgpt-app-builder scaffolds and connects the plugin |
| "Deploy the app" | the skill guides deployment to Alpic or any Node.js host |

## Verification

After installing the skill, ask the agent "What skills do you have?" to confirm it registered, then review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/alpic-ai/skybridge/main/skills/skybridge/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| chatgpt-app-builder | Pass | Pass | Fail |
| skybridge | Pass | Pass | Fail |
| mcp-app-builder | Pass | Pass | Warn |
| audit-fix | Pass | Pass | Pass |

Two of the three builder skills fail Snyk (chatgpt-app-builder and skybridge); mcp-app-builder carries a Snyk Warn, and audit-fix passes all three scanners.

## Limitations

- Snapshot data, verified 2026-12-01: 8,611 combined installs across 4 indexed listings; 2,212 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- The audit-fix listing (1 install) has no matching skills/<name>/SKILL.md directory in the current tree.
- chatgpt-app-builder and skybridge fail Snyk, so review their dependency posture before production use.
- The framework targets ChatGPT plugins and MCP Apps specifically; it is not a general-purpose skill pack.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [MCP Use Setup - Fullstack MCP Framework for Hermes](/hermes/skills/catalog/mcp-use-setup)
- [Build Mcp Server Setup](/hermes/skills/catalog/build-mcp-server-setup)
- [ChatGPT Skills - 12-Suite Deterministic Toolkit](/hermes/skills/catalog/chatgpt-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with npx skills add alpic-ai/skybridge -s skybridge, then confirm with "What skills do you have?" before scaffolding.
- Use npm create skybridge@latest for a human-first bootstrap that ships blank, demo, and ecom templates.
- Treat the three builder skills as overlapping; they share the same lifecycle docs, so pick the one matching your target runtime.
- The dev server provides a local emulator and a permanent tunnel, so you can connect the app to Claude or ChatGPT without redeploying.
- audit-fix has no tree counterpart; do not assume it is installed when the index lists it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
