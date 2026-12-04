---
title: "LLM Wiki - Local Knowledge API Client Setup"
description: "nashsu/llm_wiki_skill: 1.9K combined installs across 1 indexed listing, documentation-only client for the local LLM Wiki HTTP API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/llm-wiki-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "wiki", "knowledge base", "http api", "local"]
---

# LLM Wiki - Setup Guide

**Source:** [nashsu/llm_wiki_skill](https://www.skills.sh/nashsu/llm_wiki_skill) via skills.sh - 1.9K combined installs across 1 indexed listing; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [nashsu/llm_wiki_skill](https://github.com/nashsu/llm_wiki_skill), 156 stars, no license (license is None and there is no LICENSE file in the tree), branch main, last pushed 2026-05-19, not archived. The skill is four markdown files: SKILL.md, api-reference.md, examples.md, and README.md.

**Category:** Knowledge base - documentation-only client for the local LLM Wiki desktop app HTTP API

**Quality Tier:** 🟡 Yellow. 1 of 1 skills sampled: 3 Pass, 0 Warn, 0 Fail across the three scanners; the clean verdicts are held back from Green only because the repository ships no licence file.

The llm-wiki skill lets an AI agent (Claude Code, Codex, and others) query the user's locally running LLM Wiki desktop app over its built-in HTTP API. It is documentation-only: the API is a standard HTTP+JSON contract called with curl, fetch, requests, or whatever HTTP tool the environment already has, with no client library, no SDK, and no compile step.

This is a client for the locally running LLM Wiki desktop application, not the Karpathy wiki-authoring pattern. It queries a running app over HTTP; it does not author or maintain a wiki.

## Installation

Recommended one-liner via the skills CLI:

```bash
npx skills add https://github.com/nashsu/llm_wiki_skill.git --skill llm-wiki
```

Or clone and symlink into Claude Code:

```bash
git clone https://github.com/nashsu/llm_wiki_skill.git
ln -s "$(pwd)/llm_wiki_skill" ~/.claude/skills/llm-wiki
```

The skill is three markdown files plus a README and can be dropped anywhere the agent runtime discovers skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| llm-wiki | 1,926 | Query a locally running LLM Wiki desktop app over its HTTP API |

All 1 indexed listing appears in the table above.

## Why This Matters for Hermes Agents

llm-wiki is a clean example of the documentation-only skill: the entire runtime is the desktop app's HTTP API, and the skill's job is to give the agent the contract, the auth model, and the failure modes, nothing else. That keeps the skill trivial to install and review, since there are no scripts or wrappers to audit, and it delegates all read semantics to a local service the user already runs. The API is deliberately read-only except for one rescan endpoint, which means the agent can search and cite the user's wiki without a write path to misuse. For a Hermes agent, it is a useful pattern for exposing a local tool over HTTP and letting a small markdown skill document the boundary rather than re-implement it.

## Usage

| You say | What happens |
|---|---|
| "What does my wiki say about X?" | The agent runs hybrid search (keyword plus vector) and reads the result |
| "Show me the neighborhood of node Y" | The agent traverses wikilinks in the graph |
| "Read me the page about Z" | The agent fetches file content over the API |
| "I added new docs, re-index" | The agent calls sources/rescan, the only mutating endpoint |
| "Give me an overview of my wiki" | The agent returns the file tree plus index.md |

## Verification

Smoke-test the API before relying on the skill (replace the token):

```bash
export LLM_WIKI_API_TOKEN=***
curl -s http://127.0.0.1:19828/api/v1/health
curl -s -H "Authorization: Bearer $LLM_WIKI_API_TOKEN" http://127.0.0.1:19828/api/v1/projects
```

Review the SKILL.md:

```bash
curl -sL https://raw.githubusercontent.com/nashsu/llm_wiki_skill/main/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| llm-wiki | Pass | Pass | Pass |

All three scanners return Pass for the single sampled skill. The skill itself is documentation-only, so its risk surface is the local LLM Wiki API it documents; the absence of a licence is the reason it sits at Yellow rather than Green.

## Limitations

- Snapshot data, verified 2026-12-03: 1,926 combined installs across 1 indexed listing; 156 GitHub stars; no license; last pushed 2026-05-19. Counts drift over time.
- The repo has no license and no LICENSE file, so it cannot be treated as open source under a known grant; this keeps it at Yellow despite all-Pass verdicts.
- This is a documentation-only client for the locally running LLM Wiki desktop app, not the Karpathy wiki-authoring pattern; it queries a running app, it does not author a wiki.
- The API binds to 127.0.0.1 and is read-only except for sources/rescan; the token is a local secret and any process with it can read the wiki.
- It matches LLM Wiki API v1 as shipped in app version 0.4.10+; check api-reference.md for drift after a major version bump.

## Related

- [Karpathy LLM Wiki - Knowledge Base Skill Setup](/hermes/skills/catalog/karpathy-llm-wiki-setup)
- [Second Brain - Obsidian Vault Maintained by Agents Setup](/hermes/skills/catalog/second-brain-setup)
- [Claude Obsidian - Self-Organizing Second Brain Setup](/hermes/skills/catalog/claude-obsidian-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start the LLM Wiki desktop app before asking the agent; the API only binds while it is running.
- Generate a token in Settings > API Server, or export LLM_WIKI_API_TOKEN for the agent process.
- Add `| jq` to curl commands for pretty JSON output when jq is installed.
- Keep the token local; the default CORS is permissive and relies on token secrecy.
- Re-run npx skills add to update, or git pull in a cloned checkout.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
