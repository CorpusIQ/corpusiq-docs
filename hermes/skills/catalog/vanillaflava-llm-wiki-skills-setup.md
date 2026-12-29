---
title: "LLM Wiki Skills - Compounding Knowledge Wiki Setup"
description: "vanillaflava/llm-wiki-skills: 0.5K combined installs across 6 listings; turn a markdown vault into a compounding knowledge wiki for your LLM sessions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vanillaflava-llm-wiki-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "knowledge wiki", "obsidian", "markdown"]
---

# LLM Wiki Skills - Setup Guide

**Source:** [vanillaflava/llm-wiki-skills](https://www.skills.sh/vanillaflava/llm-wiki-skills) via skills.sh - 0.5K combined installs across 6 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 74 stars, MIT license, `master` branch, last pushed 2026-07-11, six skills under `<name>/SKILL.md` with `references/` and `assets/` templates, 50 files.
**Category:** Personal knowledge wiki (markdown vault, wikilinks and compounding knowledge for LLM sessions)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 17 Pass, 1 Warn, 0 Fail.

vanillaflava's llm-wiki-skills implements Andrej Karpathy's llm-wiki pattern: a personal knowledge wiki of Markdown files and wikilinks that compounds with every source you add and every question you ask. Six skills build and maintain the wiki, with no backend, no API and no cloud sync unless you add one. It works with Obsidian, Logseq or any folder of Markdown files, and follows the agentskills.io open standard.

The skills are plain instructional language, not code, and ship a GUI install for Claude Desktop. The wiki is only as good as the sources you feed it and the questions you ask, and the README is explicit that everything the agent reads is sent to your LLM provider.

## Installation

Install all six skills with the skills CLI:

```bash
npx skills add vanillaflava/llm-wiki-skills --all
```

This installs to `~/.agents/skills/` and symlinks to each agent's native directory. On Claude Desktop, download each `.skill` file from the latest release and upload it under Customize > Skills, or clone the repo and upload the `.skill` files from the root.

For a manual install, copy the entire skill folder (not just SKILL.md), since skills bundle `references/` and `assets/` they read at runtime:

```
Claude Code:     ~/.claude/skills/<skill-name>/
Codex CLI:       ~/.codex/skills/<skill-name>/
Gemini CLI:      ~/.gemini/skills/<skill-name>/
GitHub Copilot:  configure via chat.agentSkillsLocations in VS Code
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wiki-crystallize | 91 | Distil a chat thread or working session into a structured wiki page capturing decisions, findings and open questions. |
| wiki-config | 87 | Set up, validate and reconfigure the wiki: deploys config, schema, templates and folder structure on first run. |
| wiki-lint | 86 | Health-check the wiki: scan for broken wikilinks, orphaned pages, stale index entries and schema errors, and write a lint report. |
| wiki-integrate | 85 | Weave a page into the knowledge graph by adding index entries and backlinks in both directions. |
| wiki-ingest | 85 | Process source files from raw/ into synthesised wiki pages and move each to ingested/ as an atomic commit. |
| wiki-query | 84 | Answer questions from the compiled wiki with wikilink citations, optionally filing valuable answers as new pages. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Agents lose their working memory when a session cycles: the context window fills, and the next session starts from scratch. This suite turns a long working session into a wiki page, so the next agent starts from a structured artifact instead of re-explaining where the last one left off.

The pattern is compounding rather than retrieval. A one-shot RAG store is a pile of documents to query; a wiki is a compiled artifact that gets richer with every source and every good question, and `wiki-crystallize` is the mechanism that archives each session's durable signal into it.

For builders, the suite has no dependencies beyond an agent with filesystem access and a folder of Markdown. The six skills stay in their lanes: ingest turns raw sources into pages, integrate links them, lint audits their health, query reads them with citations, and config owns the schema.

## Usage

| You say | What happens |
|---|---|
| "Set up my wiki" | Loads `wiki-config` and creates the config, schema, templates and folder structure in one guided step. |
| "Import these PDFs and clippings" | Loads `wiki-ingest` and synthesises raw/ sources into wiki pages, then moves each to ingested/. |
| "Save what we worked out this session" | Loads `wiki-crystallize` and distils the conversation into a structured wiki page. |
| "What does my wiki say about X?" | Loads `wiki-query` and answers with wikilink citations from the compiled notes. |
| "Nothing links to this new page" | Loads `wiki-integrate` and adds index entries and backlinks in both directions. |
| "Is my wiki healthy?" | Loads `wiki-lint` and writes a dated report of broken links, orphans and stale entries. |

## Verification

Confirm a skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vanillaflava/llm-wiki-skills/master/wiki-config/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wiki-crystallize | Pass | Pass | Pass |
| wiki-config | Pass | Pass | Pass |
| wiki-lint | Pass | Pass | Pass |
| wiki-integrate | Pass | Pass | Pass |
| wiki-ingest | Pass | Pass | Warn |
| wiki-query | Pass | Pass | Pass |

The sample covers all 6 indexed listings, with 17 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn is Snyk on `wiki-ingest`; no Fail cells appear in this snapshot.

## Limitations

- Snapshot data, verified 2026-12-29: 518 combined installs across 6 indexed listings; 74 GitHub stars; MIT; last pushed 2026-07-11. Counts drift over time.
- The default branch is `master`, not `main`; keep `master` in raw URLs and do not "fix" it.
- The skills are plain instructional language with no bundled code or remote calls of their own, but every file the agent reads is sent to your LLM provider; the wiki is not private from the provider.
- Claude Desktop needs a filesystem MCP (the README suggests Desktop Commander or the Anthropic filesystem MCP); Claude.ai web and mobile cannot reach local files and are not recommended.
- `npx skills update` has known issues with remote change detection; re-run the install command to fetch the latest version.

## Related

- [Karpathy LLM Wiki - Knowledge Base Skill Setup](/hermes/skills/catalog/karpathy-llm-wiki-setup)
- [LLM Wiki - Local Knowledge API Client Setup](/hermes/skills/catalog/llm-wiki-skill-setup)
- [Wiki Spaces Skills - Nestable Wiki for Coding Agents Setup](/hermes/skills/catalog/anfreire-wiki-spaces-setup)
- [COG Second Brain - Self-Evolving Knowledge Setup](/hermes/skills/catalog/cog-second-brain-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/wiki-config` first; the other skills bundle the same templates and will offer to set you up if you skip it.
- Scope your filesystem MCP to the wiki root only, and give that folder an obvious name like "Agent Access".
- End every heavy working session with `/wiki-crystallize`; the next session boots from the wiki page, not from scrollback.
- Replace the placeholder values in wiki-config.md's `blacklist` field with real folder names before the wiki is useful.
- Copy the entire skill folder, not just SKILL.md, when installing by hand; the references and templates are read at runtime.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
