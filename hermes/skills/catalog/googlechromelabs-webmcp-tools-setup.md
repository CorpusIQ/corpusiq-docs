---
title: "WebMCP Tools Skills - Agent-Ready Web Setup"
description: "Setup guide for googlechromelabs/webmcp-tools: 0.4K combined installs across 3 listings; skills for building, evaluating and auditing WebMCP tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/googlechromelabs-webmcp-tools/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "webmcp", "in-browser agents", "web tools"]
---

# WebMCP Tools Skills - Setup Guide

**Source:** [googlechromelabs/webmcp-tools](https://www.skills.sh/googlechromelabs/webmcp-tools) via skills.sh - 0.4K combined installs across 3 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 829 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-11. Skills live under `webmcp-skills/skills/` (build-webmcp-tools, evaluate-webmcp-tools-with-extension), with the skill-creator meta-skill under `webmcp-skills/.agents/skills/`.

**Category:** WebMCP tool design, implementation, evaluation, and auditing for in-browser AI agents.

**Quality Tier:** 🟠 Orange. 3 sampled skills, 3 scanners each: 7 Pass, 1 Warn, 1 Fail.

webmcp-tools is Google Chrome Labs' collection of developer utilities and demos supporting the WebMCP API, which lets a web page expose structured tools to in-browser AI agents. The repository packs three indexed agent skills: build-webmcp-tools designs, evaluates, audits and implements WebMCP tools; evaluate-webmcp-tools-with-extension runs webmcp-evals against a Chrome extension agent; and skill-creator is an internal meta-skill for authoring and measuring skills.

The public skills ship in webmcp-skills/skills/. build-webmcp-tools covers the whole lifecycle from user goals and role-play through schema.json, evals.json and framework implementation in React, Angular, Vanilla JS and declarative HTML. evaluate-webmcp-tools-with-extension configures Chrome and runs the webmcp-evals browser and simulate suites against a Chrome extension agent such as GoogleChromeLabs/webmcp-extension.

## Installation

Install with the Skills CLI, or copy the two public skill directories into your project's workspace skill folder:

```bash
npx skills add GoogleChromeLabs/webmcp-tools --path webmcp-skills
```

Manual install, from the `webmcp-skills/` directory:

```bash
# Claude Code (.claude/skills/)
mkdir -p <your-project>/.claude/skills
cp -r skills/build-webmcp-tools skills/evaluate-webmcp-tools-with-extension <your-project>/.claude/skills/

# Antigravity / Gemini CLI / Agent Skills standard (.agents/skills/)
mkdir -p <your-project>/.agents/skills
cp -r skills/build-webmcp-tools skills/evaluate-webmcp-tools-with-extension <your-project>/.agents/skills/
```

skill-creator is internal (metadata: internal: true) and is not one of the two installable public skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| build-webmcp-tools | 287 | Design, evaluate, audit and implement WebMCP tools: registerTool, declarative form attributes, React useWebMCP, Angular provideExperimentalWebMcpTools. |
| evaluate-webmcp-tools-with-extension | 89 | Configure Chrome and run webmcp-evals browser and simulate suites to evaluate a site's WebMCP tools against a Chrome extension agent. |
| skill-creator | 24 | Create, modify and measure skills: author from scratch, edit, run evals, benchmark, and tune descriptions for triggering. |

All 3 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The WebMCP API shifts in-browser agents from scraping DOM to calling declared tools, and a badly designed tool surface defeats the whole point: an agent that cannot discover the right tool, reads misleading descriptions, or triggers a consequential action without confirmation. build-webmcp-tools encodes the Chrome character budgets, opt-in annotations and the 16-point review checklist that make a tool surface safe and actually callable.

For a Hermes agent doing web work, the value is the evaluate-and-audit loop. build-webmcp-tools audits existing tools against Lighthouse "Agentic browsing" findings and the Chrome DevTools WebMCP pane, while evaluate-webmcp-tools-with-extension runs the same evals against a real extension agent instead of the built-in one. The two skills together turn "make my site agent-ready" into a measurable, testable task.

## Usage

| You say | What happens |
|---|---|
| "Add WebMCP tools to this project" | build-webmcp-tools inspects the codebase and walks the six-stage lifecycle from user goals through framework implementation. |
| "Analyze https://example.com for WebMCP user journeys" | build-webmcp-tools opens the live URL, checks llms.txt and document.modelContext.getTools(), and proposes prioritized journeys. |
| "Generate evals.json for my schema.json" | build-webmcp-tools writes positive, negative, multi-turn and ambiguity test cases for webmcp-evals. |
| "Run our evals against GoogleChromeLabs/webmcp-extension instead of the built-in agent" | evaluate-webmcp-tools-with-extension sets up a Chrome profile and gives the webmcp-evals browser --extension command. |
| "Audit the WebMCP tools in this repo" | build-webmcp-tools checks tools against the 16-point checklist and provides fixes plus DevTools verification steps. |

## Verification

Confirm the skills landed in your workspace skill folder, then fetch one shipped SKILL.md from the `main` branch to review it before installing (returns 200):

```bash
ls -l .claude/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/googlechromelabs/webmcp-tools/main/webmcp-skills/skills/build-webmcp-tools/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| build-webmcp-tools | Pass | Pass | Warn |
| evaluate-webmcp-tools-with-extension | Pass | Pass | Fail |
| skill-creator | Pass | Pass | Pass |

evaluate-webmcp-tools-with-extension carries a Snyk Fail cell, and build-webmcp-tools carries a Snyk Warn; the Gen Agent Trust Hub and Socket Pass on all three. The sample covers all 3 indexed listings.

## Limitations

- Snapshot data, verified December 12, 2026: 400 combined installs across 3 indexed listings; 829 GitHub stars; Apache-2.0; last pushed 2026-12-11. Counts drift over time.
- skill-creator is an internal meta-skill under .agents/skills/, derived from Anthropic's skill-creator; it is not one of the two installable public skills.
- This is not an officially supported Google product and is not eligible for the Google Open Source Software Vulnerability Rewards Program.
- The skills target the client-side WebMCP surface (in-browser tools); they do not cover backend MCP servers over stdio or SSE, or standalone scraping scripts.
- The webmcp-evals CLI, declarative polyfill and demo catalog ship in the same repository but are not skills; the install count reflects only the three indexed skill listings.

## Related

- [MCP Ext Apps - Interactive UI Skills Setup](/hermes/skills/catalog/mcp-ext-apps-setup)
- [mcp2cli - MCP, OpenAPI and GraphQL CLI Setup](/hermes/skills/catalog/knowsuchagency-mcp2cli-setup)
- [Open Computer Use - Codex Alternative Setup Guide](/hermes/skills/catalog/ifuryst-open-computer-use-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with build-webmcp-tools; it auto-activates when your prompt mentions WebMCP, document.modelContext, or making a web app agent-ready.
- Add evaluate-webmcp-tools-with-extension only when you are testing against an installed Chrome extension agent, not the built-in agent.
- Install one or both public skills with the Skills CLI, or copy the directories manually into .claude/skills/ or .agents/skills/.
- For a persistent profile or a running Chrome, use the --user-data-dir and --browser-url flags the evaluate skill documents.
- Treat skill-creator as internal: it is how the repository authors and measures its own skills, not something to install into a user project.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
