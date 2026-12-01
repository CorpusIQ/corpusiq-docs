---
title: "MCP Ext Apps - Interactive UI Skills Setup"
description: "modelcontextprotocol/ext-apps: 6.4K combined installs. Four MCP Apps skills for interactive UI on MCP servers: create, migrate and convert apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mcp-ext-apps-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "mcp", "mcp apps", "interactive ui"]
---

# MCP Ext Apps - Setup Guide

**Source:** [modelcontextprotocol/ext-apps](https://www.skills.sh/modelcontextprotocol/ext-apps) via skills.sh - 6.4K combined installs across 5 indexed listings; first seen 2026-12-01 (Dec 1 morning sweep)

**GitHub:** [modelcontextprotocol/ext-apps](https://github.com/modelcontextprotocol/ext-apps), 3,178 stars, license metadata NOASSERTION (the repo's LICENSE file describes a transition from MIT to Apache-2.0 and the README badge states Apache 2.0), branch main, last pushed 2026-11-30, not archived. Skills live in plugins/mcp-apps/skills/<name>/SKILL.md.

**Category:** MCP Apps - interactive UI for MCP tools, embedded inline in AI chat clients

**Quality Tier:** 🟢 Production tier. 4 of 5 sampled listings returned Pass from all three scanners (12 Pass, 0 Warn, 0 Fail); the fifth listing was not parsed by any scanner. GitHub license metadata reports NOASSERTION.

modelcontextprotocol/ext-apps is the official repository for the MCP Apps protocol, an extension to the Model Context Protocol that lets MCP tools declare a ui:// resource containing an HTML interface. A compliant host fetches that resource and renders it in a sandboxed iframe, so a tool can present a chart, form or dashboard in context instead of returning plain text. The repo is the canonical home of both the specification and the SDK packages.

Alongside the spec and SDK, the repo ships four agent skills that walk a coding agent through building, migrating and wiring up MCP Apps. The skills.sh install index lists 5 entries totalling 6,393 installs, but one of them, "Migrate from OpenAI App", is a duplicate of the migrate-oai-app skill under a different name. The security scan sampled 5 of 5 listings and returned Pass from every scanner on the four parsed skills.

## Installation

The repo is the spec and SDK first, but the README's "Build with Agent Skills" section also documents the four skills. The skill install paths are separate from the SDK's npm packages.

Claude Code, via the plugin marketplace (from the README):

```
/plugin marketplace add modelcontextprotocol/ext-apps
/plugin install mcp-apps@modelcontextprotocol-ext-apps
```

Any other Agent Skills compatible agent, via the skills.sh CLI (from the agent skills guide at docs/agent-skills.md, which the README links for manual install):

```bash
npx skills add modelcontextprotocol/ext-apps
```

Manual install (from docs/agent-skills.md): clone the repo and copy the skills from plugins/mcp-apps/skills/ into your agent's skills directory:

```bash
git clone https://github.com/modelcontextprotocol/ext-apps.git
```

The README also documents the npm SDK packages (@modelcontextprotocol/ext-apps plus server, react and app-bridge entry points) for building MCP Apps programmatically; those are a separate install from the four skills cataloged here.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-mcp-app | 2,803 | Scaffolding a new MCP App with an interactive UI from scratch |
| add-app-to-server | 1,283 | Adding interactive UI to an existing MCP server's tools |
| migrate-oai-app | 1,147 | Migrating an existing OpenAI App to the MCP Apps SDK |
| convert-web-app | 1,069 | Turning an existing web app into a hybrid web + MCP App |

The remaining 1 indexed listing, "Migrate from OpenAI App" (91 installs), is a duplicate of the migrate-oai-app listing name; because its name contains spaces it is noted here in prose rather than as a table row.

## Why This Matters for Hermes Agents

MCP Apps give MCP tools a UI surface, which is the missing piece when a tool needs to show a chart, form, video player or design canvas rather than describe it. These four skills encode the full workflow, from scaffolding a fresh app through migrating an OpenAI App and adding UI to an existing server, so an agent can apply the protocol without hand-reading the spec. Because the skills ship inside the official repo, they stay aligned with the specification and SDK as both evolve. For a Hermes agent builder this is a worked reference for two things at once: how to write skills that teach a protocol, and how to package them inside a plugin (plugins/mcp-apps/.claude-plugin) alongside the SDK. The repo also documents 20+ example servers, so each skill's guidance can be checked against a runnable demo.

## Usage

| You say | What happens |
|---|---|
| "Create an MCP App" | create-mcp-app scaffolds a new MCP App with an interactive UI |
| "Migrate from OpenAI Apps SDK" | migrate-oai-app converts an existing OpenAI App to the MCP Apps SDK |
| "Add UI to my MCP server" | add-app-to-server adds interactive UI to an existing server's tools |
| "Add MCP App support to my web app" | convert-web-app wraps an existing web app as a hybrid MCP App |
| "What skills do you have?" | The agent lists create-mcp-app, migrate-oai-app, add-app-to-server and convert-web-app |

## Verification

After install, confirm the skills are present by asking your agent what skills it has; the four names should appear. Review one SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/modelcontextprotocol/ext-apps/main/plugins/mcp-apps/skills/create-mcp-app/SKILL.md
```

To run and debug a built app locally, the README points to the testing-mcp-apps guide; the example servers can be started with npm start from the repo root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-mcp-app | Pass | Pass | Pass |
| add-app-to-server | Pass | Pass | Pass |
| migrate-oai-app | Pass | Pass | Pass |
| convert-web-app | Pass | Pass | Pass |
| Migrate from OpenAI App | not parsed | not parsed | not parsed |

All four parsed skills returned Pass from every scanner. The fifth listing, "Migrate from OpenAI App", was not parsed by any scanner. GitHub license metadata reports NOASSERTION while the LICENSE file describes a transition from MIT to Apache-2.0, so confirm licensing before redistribution.

## Limitations

- Snapshot data, verified 2026-12-01: 6,393 combined installs across 5 indexed listings; 3,178 GitHub stars; license metadata NOASSERTION (LICENSE file describes an MIT to Apache-2.0 transition); last pushed 2026-11-30. Counts drift over time.
- One indexed listing, "Migrate from OpenAI App", is a duplicate of migrate-oai-app and was not parsed by the security scanners.
- GitHub license metadata reports NOASSERTION while the LICENSE file and README badge point to Apache-2.0; treat the transition note in LICENSE as authoritative before redistribution.
- This is a spec and SDK repository first; the four skills are a convenience layer, and the README's primary install instructions target the npm SDK packages.
- The repo ships no supported host implementation beyond the examples/basic-host reference, so host support varies by client.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [MCP Use Setup - Fullstack MCP Framework for Hermes](/hermes/skills/catalog/mcp-use-setup)
- [Build Mcp Server Setup](/hermes/skills/catalog/build-mcp-server-setup)
- [Native Mcp Setup](/hermes/skills/catalog/native-mcp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the four skills together via the plugin marketplace on Claude Code so their metadata and layout ship as one unit.
- The skills live under plugins/mcp-apps/skills/<name>/SKILL.md; read one before relying on it.
- Prefer the skills.sh CLI form (npx skills add modelcontextprotocol/ext-apps) for non-Claude agents.
- The SDK requires Node.js 20+; the four skills guide your agent through SDK usage rather than replacing it.
- Check the client matrix on the MCP site before building, since host support for MCP Apps varies by client.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
