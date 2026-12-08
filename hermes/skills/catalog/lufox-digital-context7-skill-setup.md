---
title: "Context7 Skill - Live Library Docs for Agents"
description: "lufox-digital/context7-skill: 2.2K combined installs across 1 indexed listing; REST wrapper for live Context7 library docs with no MCP overhead."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lufox-digital-context7-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "library docs", "context7", "documentation lookup"]
---

# Context7 Skill - Setup Guide

**Source:** [lufox-digital/context7-skill](https://www.skills.sh/lufox-digital/context7-skill) via skills.sh - 2.2K combined installs across 1 indexed listing; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [lufox-digital/context7-skill](https://github.com/lufox-digital/context7-skill), 98 stars, NOASSERTION license, branch main, last pushed 2026-12-06, not archived. The skill lives at skills/context7/SKILL.md with a REST wrapper at skills/context7/scripts/context7.sh.

**Category:** Live library documentation lookup via the Context7 REST API, without MCP overhead.

**Quality Tier:** 🟡 Yellow. 2 Pass, 1 Warn, 0 Fail across 1 sampled skill; context7 carries a Snyk Warn.

lufox-digital/context7-skill (published by Lufox Digital GmbH) is a lightweight REST wrapper that replaces the Context7 MCP server with no MCP context overhead. Instead of registering MCP tools whose schemas sit in context permanently, the skill fetches the same current docs directly from the Context7 REST API on demand, so library documentation costs roughly 100 tokens when invoked rather than a persistent schema cost.

The single indexed listing (context7, 2,222 installs) covers React, Next.js, Vue, Django, Laravel, and more (the README cites 50+ libraries). It ships one SKILL.md plus a context7.sh wrapper with search and docs subcommands. The README documents one API-key fact: CONTEXT7_API_KEY is optional and grants higher rate limits; no numeric rate-limit thresholds are stated.

## Installation

Marketplace (Claude Code):

```bash
/plugin marketplace add lufox-digital/claude-code-marketplace
/plugin install context7@netresearch-claude-code-marketplace
```

Without a marketplace, clone into the personal skills directory (Claude Code 2.1.157 and later loads it automatically):

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/lufox-digital/context7-skill.git ~/.claude/skills/context7
```

npx (any Agent Skills-compatible agent):

```bash
npx skills add https://github.com/lufox-digital/context7-skill --skill context7
```

Composer (PHP projects) and npm (Node projects) routes also exist:

```bash
composer require netresearch/context7-skill
```

```bash
npm install --save-dev @netresearch/agent-skill-coordinator github:netresearch/context7-skill
```

The npm route requires the @netresearch/agent-skill-coordinator package, which discovers the skill in node_modules and registers it in AGENTS.md via a postinstall hook.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| context7 | 2,222 | Fetch up-to-date library documentation via the Context7 REST API when the Context7 MCP server is unavailable or not configured. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Context7 is a curated source of live library docs, and this skill is the low-overhead way to reach it: a direct REST call instead of a registered MCP server whose tool schemas consume context for the whole session. The README's comparison table states the tradeoff plainly, roughly 500 to 2000 tokens always for the MCP server versus about 100 tokens on demand for the skill. For builders, the wrapper is small enough to audit: a single shell script that builds the request URL, percent-encodes query and topic, and sends the Authorization header only when CONTEXT7_API_KEY is set. The repo is also a governance reference, shipping a security assurance case, split licensing (MIT for code, CC-BY-SA-4.0 for content), and a test suite that fakes curl so no request reaches the API. The tradeoff is scope: this is a documentation-lookup tool, not a general API client.

## Usage

| You say | What happens |
|---|---|
| How do I use React hooks? | The skill calls the Context7 REST API and returns current React docs for hooks. |
| What's the Next.js App Router API? | It fetches Next.js App Router reference with topic filtering. |
| Show me Prisma query patterns | It looks up the Prisma library and returns query examples. |
| Express middleware documentation | It fetches Express docs focused on middleware. |
| Search for the prisma library ID | context7.sh search "prisma" lists matching Context7 library IDs. |
| Fetch Prisma docs on queries | context7.sh docs "/prisma/prisma" "queries" returns topic-filtered docs. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/lufox-digital/context7-skill/main/skills/context7/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/lufox-digital/context7-skill/main/skills/context7/scripts/context7.sh | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/lufox-digital/context7-skill
```

The context7 SKILL.md, the context7.sh wrapper, and the skills.sh source page all resolve (the SKILL.md path and the source page return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| context7 | Pass | Pass | Warn |

context7 passes Gen Agent Trust Hub and Socket but carries a Snyk Warn. 1 of 1 listing was sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 2,222 combined installs across 1 indexed listing; 98 GitHub stars; NOASSERTION license; last pushed 2026-12-06. Counts drift over time.
- License mismatch: GitHub metadata reports NOASSERTION, while the README states split licensing (MIT for code, CC-BY-SA-4.0 for content).
- The README gives no numeric rate-limit thresholds; it states only that CONTEXT7_API_KEY (optional) grants higher rate limits.
- Single-skill repo: it covers the Context7 REST API path only, not the Context7 MCP server.
- The Context7 API is by Upstash (per the README credits), so availability depends on the upstream Context7 service.

## Related

- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup)
- [Agent Skills Collection - 181 Engineering Skills Setup](/hermes/skills/catalog/emmraan-agent-skills-setup)
- [Claude Codex Settings - Configs, Plugins and Hooks Setup](/hermes/skills/catalog/claude-codex-settings-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the marketplace route for Claude Code so updates flow through `/plugin update` instead of manual pulls.
- Set CONTEXT7_API_KEY only if you hit rate limits; the wrapper sends the Authorization header only when it is set.
- Prefer the on-demand wrapper over the Context7 MCP server if you need docs only occasionally.
- Run `bash tests/context7.sh` to verify the wrapper's URL construction and header handling without hitting the API.
- Confirm the split licensing before redistributing: MIT covers code, CC-BY-SA-4.0 covers the skill content.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
