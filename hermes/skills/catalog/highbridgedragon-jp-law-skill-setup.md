---
title: "JP Law - Japanese Legal Research Skill Setup"
description: "highbridgedragon/jp-law-skill: 0.5K combined installs across 1 listing; search Japanese laws and regulations via the official e-Gov Law API V2."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/highbridgedragon-jp-law-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "legal research", "japanese law", "api"]
---

# JP Law - Setup Guide

**Source:** [highbridgedragon/jp-law-skill](https://www.skills.sh/highbridgedragon/jp-law-skill) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-22, one skill under `jp-law/SKILL.md` with references and bash scripts, 37 files.
**Category:** Legal research / Japanese law lookup (e-Gov Law API)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

JP Law (highbridgedragon/jp-law-skill) lets an agent search and retrieve Japanese laws and regulations directly from the official e-Gov Law API V2, with no authentication required. It covers law name search, article retrieval, amendment history, and full-text keyword search, so an agent can pull a specific article of the Civil Code or the Companies Act without leaving the conversation.

The skill ships bash scripts under `jp-law/scripts/` that call the API with curl, so it works on any agent that can run bash. The API's own endpoint maps to `GET /laws`, `GET /law_data`, `GET /law_revisions` and `GET /keyword`, and the skill's references document the API and response formats.

## Installation

Install via the skills CLI:

```bash
npx skills add HighBridgeDragon/jp-law-skill
```

For desktop and web apps, download `jp-law.zip` from the project Releases page and import it: claude.ai and Claude Desktop accept a Skills upload (code execution and allow-list domains must be enabled), and OpenAI Codex accepts the unzipped `jp-law` folder under `~/.agents/skills/`. Per-client requirements are in `docs/install.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jp-law | 471 | Search and retrieve Japanese laws and regulations via the e-Gov Law API V2, including article retrieval, amendment history and keyword search. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Statutory text is the kind of data an agent should never paraphrase from memory, and the e-Gov Law API is the authoritative source. This skill wires that source in as first-class tooling, so a Hermes agent answering a legal or compliance question cites the actual article text instead of reconstructing it.

The no-auth design matters for adoption: the API is free and open, so the skill works immediately with no key or account, which removes the usual first-run friction of a research integration. The bash-script transport is also deliberately minimal, calling curl through helper scripts such as fetch-law.sh and search-keyword.sh, which keeps the skill portable across agents that can run a shell.

For builders, the reference material shows how to layer a domain vocabulary (law aliases, response formats) on top of a raw REST API, which is a reusable pattern for any regulatory or official-data integration.

## Usage

| You say | What happens |
|---|---|
| "Show me Article 709 of the Japanese Civil Code" | Runs fetch-law.sh and returns the article text from the e-Gov API. |
| "Find laws about personal information protection" | Runs search-laws.sh to match a law name and resolve its law id. |
| "List recent amendments to the Companies Act" | Runs fetch-revisions.sh and returns the amendment history. |
| "Search for articles containing a keyword" | Runs search-keyword.sh for a full-text search across all laws. |
| "Show Article 709 as it stood on 2020-01-01" | Retrieves the article with an as-of date for a past point in time. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/highbridgedragon/jp-law-skill/main/jp-law/SKILL.md | head -12
```

After installing, run the law id validation to confirm the alias references resolve:

```bash
cd jp-law
bash scripts/validate-law-ids.sh
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jp-law | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail. The skill is a set of bash scripts that call a public API with no bundled dependencies, which matches the clean verdict, but re-check the page before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 471 combined installs across 1 indexed listing; 2 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- The API covers national laws (Constitution, Acts, Cabinet Orders and ordinances); treaties, notices, guidelines and municipal bylaws are out of scope.
- The scripts are written in bash, so Windows environments need Git Bash or WSL as documented.
- claude.ai and Claude Desktop installs require enabling code execution and adding the API domain to an allow-list.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Cite the retrieved article text with its law id and revision rather than paraphrasing, since the API is the source of record.
- Use the keyword search endpoint for cross-law full-text queries, and the as-of parameter when a past point in time matters.
- Pair this with the author's jp-diet-minutes-skill to move between statutes and Diet deliberations in one workflow.
- Run validate-law-ids.sh after any edit to the law aliases reference to catch stale identifiers.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
