---
title: "AdsPower Browser - Skill, MCP and CLI Setup"
description: "adspower/adspower-browser: 4.3K combined installs. Skill, MCP and CLI for driving the AdsPower LocalAPI: profiles, proxies, groups and RPA."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/adspower-adspower-browser-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "browser automation", "antidetect browser", "profile management"]
---

# AdsPower Browser - Setup Guide

**Source:** [adspower/adspower-browser](https://www.skills.sh/adspower/adspower-browser) via skills.sh - 4.3K combined installs across 1 indexed listing; first seen 2026-11-30 (Nov 30 evening sweep)

**GitHub:** [adspower/adspower-browser](https://github.com/adspower/adspower-browser), 162 stars, MIT license, branch main, last pushed 2026-11-18, not archived. The skill lives at skills/adspower-browser/SKILL.md with 30 reference files under references/.

**Category:** Browser Automation - AdsPower LocalAPI control for profiles, proxies, groups, kernels and RPA

**Quality Tier:** 🟡 the single sampled listing passes Gen Agent Trust Hub and Socket and warns on Snyk.

AdsPower is an antidetect browser used for multi-account management, and adspower/adspower-browser is the official companion that exposes its LocalAPI to agents. The repository is a pnpm monorepo shipping three surfaces: an agent skill, an MCP server (local-api-mcp-typescript), and a standalone adspower-browser CLI.

The skill teaches an agent to open, launch and configure browser profiles, manage groups, tags, proxies and dynamic proxy traffic, download or list browser kernels, apply client patches, check API status and drive RPA automation. The MCP server exposes the same operations as typed tools for any MCP-capable harness, while the CLI runs independently of the AdsPower client and also supports headless mode.

## Installation

The skill installs across Claude Code, Codex, Cursor, OpenCode, Gemini CLI, OpenClaw and Hermes:

```bash
npx skills add https://github.com/adspower/adspower-browser --skill adspower-browser
```

Hermes:

```bash
hermes skills install https://github.com/AdsPower/adspower-browser/blob/main/skills/adspower-browser --force
```

OpenClaw:

```bash
npx clawhub@latest install adspower-browser --force
```

The CLI installs globally and runs independently of the AdsPower client:

```bash
npm install -g adspower-browser
ads start -k <KEY>     # start AdsPower
ads stop              # stop AdsPower
ads restart           # restart AdsPower
ads status            # query AdsPower run status
ads get-browser-list  # list profile configs
```

The MCP server registers as local-api-mcp-typescript with PORT and API_KEY (default port 50325), here in the portable mcpServers form:

```json
{
  "mcpServers": {
    "adspower-local-api": {
      "command": "npx",
      "args": ["-y", "local-api-mcp-typescript"],
      "env": {
        "PORT": "50325",
        "API_KEY": "your_api_key"
      }
    }
  }
}
```

Requirements from the README: the AdsPower client and Node 18 or greater.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| adspower-browser | 4,339 | Browser profile, proxy, group, kernel and RPA automation through the AdsPower LocalAPI |

No indexed listings fall below the threshold; the single listing appears above.

## Why This Matters for Hermes Agents

AdsPower gives each account its own isolated browser fingerprint, and this repository is the official bridge that lets an agent drive it programmatically. The skill turns natural-language requests such as "open this profile" or "list my groups" into LocalAPI calls, so an agent can manage dozens of isolated browser environments without hand-writing requests. The MCP server exposes the same surface as typed tools, which makes it straightforward to wire AdsPower control into any MCP-capable harness including Hermes. The CLI is deliberately isolated from the AdsPower client and runs headless, so an agent can script environment setup in CI or on a server that has no GUI. For a Hermes agent builder, the repository is also a reference for structuring a multi-surface delivery: one skill, one MCP server and one CLI generated from the same core package. Note the Snyk warning on the skill and the requirement for an AdsPower account and API key before any call succeeds.

## Usage

| You say | What happens |
|---|---|
| "open profile 42" | Launches the browser profile for that ID through the LocalAPI |
| "list my browser profiles" | Returns the profile list from AdsPower |
| "create a profile for this account" | Creates a new browser profile with the given configuration |
| "add this proxy to profile 7" | Applies a proxy, including dynamic proxy traffic, to the profile |
| "list my groups and tags" | Returns group and tag management data |
| "download the latest browser kernel" | Fetches the kernel version AdsPower needs |
| "run this RPA flow" | Executes an RPA automation against a profile |

## Verification

After installing, review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/adspower/adspower-browser/main/skills/adspower-browser/SKILL.md
```

For the CLI, confirm the binary is reachable and can query the running client:

```bash
ads status
ads get-browser-list
```

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| adspower-browser | Pass | Pass | Warn |

Across the single sampled skill the three scanners returned 2 Pass, 1 Warn and 0 Fail.

## Limitations

- Snapshot data, verified 2026-11-30: 4,339 combined installs across 1 indexed listing; 162 GitHub stars; MIT license; last pushed 2026-11-18. Counts drift over time.
- It is a single skill plus an MCP server and CLI, not a broad suite: everything centres on driving the AdsPower LocalAPI.
- You need an AdsPower account and client plus an API key (default local port 50325) before any call succeeds.
- Some LocalAPI endpoints are introduced incrementally by client version; on an outdated client, requests can return "Not found". Upgrade the client and retry.
- The CLI is isolated from the AdsPower client: it does not share local caches or kernels, and headless mode is required to operate the client from a server.
- Security verdicts are a point-in-time sample of one skill; re-check before production use.

## Related

- [Browser-Use Automation - AI Browser for Anti-Bot Sites Setup](/hermes/skills/catalog/browser-use-automation-setup)
- [LiarJS Skills - Browser Fingerprint & Playwright Stealth Setup](/hermes/skills/catalog/liarjs-fingerprint-skills-setup)
- [Midscene Skills - AI-Powered Visual Browser Automation Setup](/hermes/skills/catalog/midscene-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the full skill rather than cherry-picking: the SKILL.md pulls in 30 reference files for profiles, proxies, groups, kernels and RPA.
- Keep the API key in an environment variable (API_KEY) and let the port default to 50325, or pass --port to override.
- For headless server use, run the CLI instead of the GUI client and start the client in headless mode so no desktop session is needed.
- Prefer the MCP server when you want typed tools the agent can call directly; the skill is the friendlier path for conversational agents.
- Pin the AdsPower client to the latest patch version so newer LocalAPI endpoints do not return "Not found".

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
