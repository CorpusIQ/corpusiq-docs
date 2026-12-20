---
title: "CloudBase AI Toolkit - Agent Skills Setup Guide"
description: "tencentcloudbase/cloudbase-ai-toolkit: 1.8K combined installs across 52 listings; skills, plugins and MCP for CloudBase backend development from AI tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tencentcloudbase-cloudbase-ai-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "cloudbase", "tencent cloud", "backend", "mcp"]
---

# CloudBase AI Toolkit - Setup Guide

**Source:** [tencentcloudbase/cloudbase-ai-toolkit](https://www.skills.sh/tencentcloudbase/cloudbase-ai-toolkit) via skills.sh - 1.8K combined installs across 52 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 1,179 stars, MIT license, `main` branch, last pushed 2026-12-19, skills mirrored under `config/.claude/skills/`, `config/source/skills/`, `connectors/` and `plugin/` alongside an `mcp/` server and `dsh-plugin/` (2,699 files).
**Category:** Backend-as-a-service / cloud development
**Quality Tier:** 🟠 Orange. 20 of 52 sampled skills, 3 scanners each: 44 Pass, 2 Warn, 14 Fail.

CloudBase AI Toolkit is Tencent Cloud's integration layer for AI coding tools. The tagline is "AI writes the code, CloudBase runs the backend": the plugin installs the stack, the skills steer how code is written, and the MCP server operates databases, functions, storage and deployments from chat.

The 52 indexed listings cover WeChat Mini Program development, web frontends, cloud functions, CloudRun backends, auth across Node, web and Mini Program, document and relational databases, and AI model access. It ships the npm package `@cloudbase/cloudbase-mcp` and AI plugins for a long list of IDEs (Claude Code, Codex, Cursor, CodeBuddy and many more), plus remote MCP endpoints that need no local Node.

## Installation

The skills.sh listing command is:

```bash
npx skills add tencentcloudbase/cloudbase-ai-toolkit
```

The README's own install paths are a plugin, a skills collection, or a per-skill catalog:

```bash
npx plugins add TencentCloudBase/cloudbase-plugin
npx skills add TencentCloudBase/cloudbase-skills
npx skills add tencentcloudbase/skills --skill <name>
```

For MCP-only setups, the local launcher is:

```bash
npx -y @cloudbase/npm-launcher@1.3.0 @cloudbase/cloudbase-mcp@latest
```

The recommended remote mode points your IDE at an HTTP endpoint (`https://tcb-api.cloud.tencent.com/mcp/v1` for the China site, `https://tcb-api.tencentcloud.com/mcp/v1` for international) and finishes authorization in the browser. Prerequisites are Node.js 18.15 or newer and a CloudBase environment. The README also offers a one-prompt setup: ask the agent to open `https://docs.cloudbase.net/skill.md` and follow it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| miniprogram-development | 219 | Building, debugging, previewing and publishing WeChat Mini Programs. |
| auth-wechat-miniprogram | 88 | Native Mini Program auth: OPENID, UNIONID and wx.cloud identity. |
| cloudbase-document-database-in-wechat-miniprogram | 74 | Document database CRUD, queries and pagination from the Mini Program SDK. |
| ui-design | 72 | Visual direction, hierarchy and prototypes before implementing a UI. |
| cloudbase-platform | 67 | Platform overview and routing: capability selection, console and realtime. |
| ai-model-wechat | 60 | Mini Program AI via wx.cloud.extend.AI with generateText and streamText. |
| cloud-functions | 60 | Building and deploying Event and HTTP cloud functions. |
| web-development | 57 | Web frontend implementation with React, Vue, Vite and CloudBase Web. |
| spec-workflow | 53 | Requirements, technical design and task planning for larger changes. |
| cloudrun-development | 52 | CloudRun backend services (Function and Container modes) with VPC access. |
| auth-tool-cloudbase | 52 | Auth provider configuration and login-readiness before client work. |
| auth-nodejs-cloudbase | 51 | Node SDK auth: server-side identity, user lookup, custom login tickets. |
| ai-model-nodejs | 50 | Node.js backend AI via @cloudbase/node-sdk for functions and CloudRun. |
| data-model-creation | 50 | Indexed listing with no SKILL.md counterpart in the current tree; verify before install. |
| auth-web-cloudbase | 50 | Web authentication with multiple login methods and user management. |
| http-api-cloudbase | 49 | Calling CloudBase platform APIs over raw HTTP from backends and scripts. |
| cloud-storage-web | 49 | Cloud storage via the Web SDK: upload, download, temporary URLs and file management. |

The remaining 35 indexed listings range from 1 to 48 installs.

## Why This Matters for Hermes Agents

The hard part of shipping an app with an AI agent is usually not the frontend; it is the backend, and specifically schemas, permissions, functions, storage, environments and release. CloudBase turns that backend into a set of managed building blocks, and this toolkit is how an agent operates them from chat instead of generating code it cannot verify.

The split is deliberate and worth copying: skills shape structure and practice, while MCP handles environment and resources. That separation means an agent can reason about the right way to do something (the skill) and then actually do it against a live environment (the MCP tools), rather than doing both from memory.

The Mini Program and AI-model skills are the notable coverage here. WeChat Mini Program work is hard to do well without domain knowledge, and the ai-model skills encode routing rules (which SDK and model group per surface) that prevent the common mistake of proposing a Node proxy for a browser app.

## Usage

| You say | What happens |
|---|---|
| "Build a todo app with login and database on CloudBase" | The skills shape the structure while MCP provisions the database, auth and functions. |
| "Add a search-as-you-type picker to this Mini Program" | miniprogram-development guides project structure, config and wx.cloud integration. |
| "Deploy a long-running containerized service" | cloudrun-development covers Container mode with VPC access to MySQL/PostgreSQL/Redis. |
| "Add email and phone login to my web app" | auth-tool-cloudbase and auth-web-cloudbase configure providers then the frontend flow. |
| "Call an LLM from my Node backend" | ai-model-nodejs runs generateText and streamText through @cloudbase/node-sdk. |
| "Deploy this static site and inspect the logs" | The MCP tools handle hosting, deployment and log access from chat. |

## Verification

Confirm two representative skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tencentcloudbase/cloudbase-ai-toolkit/main/config/.claude/skills/miniprogram-development/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/tencentcloudbase/cloudbase-ai-toolkit/main/config/.claude/skills/cloudbase-platform/SKILL.md | head -12
```

After installing, run the login prompt and confirm the MCP tools can read your environment; the README recommends verifying data and APIs in your own environment rather than only reading local source files.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| miniprogram-development | Pass | Pass | Fail |
| auth-wechat-miniprogram | Pass | Pass | Pass |
| cloudbase-document-database-in-wechat-miniprogram | Pass | Pass | Pass |
| ui-design | Pass | Pass | Fail |
| cloudbase-platform | Pass | Pass | Fail |
| ai-model-wechat | Pass | Pass | Fail |
| cloud-functions | Pass | Pass | Warn |
| web-development | Pass | Pass | Fail |
| spec-workflow | Pass | Pass | Fail |
| cloudrun-development | Pass | Pass | Fail |
| auth-tool-cloudbase | Pass | Pass | Fail |
| auth-nodejs-cloudbase | Pass | Pass | Warn |
| ai-model-nodejs | Pass | Pass | Fail |
| data-model-creation | Pass | Pass | Pass |
| auth-web-cloudbase | Pass | Pass | Fail |
| http-api-cloudbase | Pass | Pass | Fail |
| cloud-storage-web | Pass | Pass | Fail |
| ai-model-web | Pass | Pass | Fail |
| relational-database-mcp-cloudbase | Pass | Pass | Fail |
| relational-database-web-cloudbase | Pass | Pass | Pass |

The sample covers 20 of 52 indexed listings. Gen Agent Trust Hub and Socket pass all 20; all 14 Fails sit on Snyk, concentrated in the WeChat, auth, database and web SDK skills. The toolkit runs Node and holds cloud credentials, so review the scripts and confirm sensitive actions before giving it a production environment.

## Limitations

- Snapshot data, verified 2026-12-19: 1,757 combined installs across 52 indexed listings; 1,179 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- The listing data-model-creation carries 50 installs but has no SKILL.md counterpart in the current tree; treat it as index-only until a new release restores it.
- The MCP server can create billed resources and mutate data; the README says the toolkit provides capability, not judgment, and you should confirm sensitive actions.
- Remote MCP mode drops local-filesystem features (upload, template download), and the international site does not yet expose NoSQL tools.
- The plugin and skills are mirrored across several directories (config/.claude/skills, config/source/skills, connectors, plugin); the canonical source of a given skill may differ from the path skills.sh indexed.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Fandhe Agent CLI Skills - Commit and PR Workflows](/hermes/skills/catalog/fandhe-agent-cli-skills-setup)
- [FuDesign2008 Open Skills - Jira, Git and Workflow Setup](/hermes/skills/catalog/fudesign-open-skills-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the plugin when the IDE supports it and the per-skill catalog when you only need knowledge constraints; do not run both on the same tool.
- Use the remote MCP endpoint for the fastest start; it needs no local Node and finishes login in the browser.
- Pick the endpoint matching your environment's site (China vs international); the two sites use separate accounts and credentials.
- Load the routing skill (cloudbase-platform) first, then the specific implementation skill it points to.
- For CI or non-interactive agents, set static credentials instead of the OAuth flow, and keep the key pair out of any repository.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
