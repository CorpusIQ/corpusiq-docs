---
title: "Second Brain - Obsidian Vault Maintained by Agents Setup"
description: "nicholasspisak/second-brain: 10.9K combined installs across 4 indexed listings, an LLM-maintained Obsidian knowledge base using the LLM Wiki pattern."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/second-brain-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "obsidian", "knowledge base", "personal wiki"]
---

# Second Brain - Setup Guide

**Source:** [nicholasspisak/second-brain](https://www.skills.sh/nicholasspisak/second-brain) via skills.sh - 10.9K combined installs across 4 indexed listings

**GitHub:** [NicholasSpisak/second-brain](https://github.com/NicholasSpisak/second-brain), 792 stars, no LICENSE file, branch main, last pushed 2026-04-07, not archived. The four skills ship as SKILL.md files under skills/.

**Category:** Personal knowledge management - an LLM-maintained Obsidian vault built on the LLM Wiki pattern

**Quality Tier:** 🟡 Yellow. 4 of 4 skills sampled: 11 Pass, 1 Warn, 0 Fail verdicts across the three scanners.

Second Brain by Nicholas Spisak is a personal knowledge base for Obsidian that an LLM maintains, built on Andrej Karpathy's LLM Wiki pattern. You drop raw sources into a raw/ folder, and the agent compiles them into a structured, interlinked wiki of source summaries, entities, concepts, and synthesis pages, keeping an index and a log as it goes.

The four skills split the workflow into setup, ingest, query, and lint. A guided wizard initializes the vault, and every later pass builds on the same wiki schema, so Claude Code, Codex, Cursor, and Gemini CLI can all work against the same vault.

## Installation

Install the four skills from skills.sh:

```bash
npx skills add NicholasSpisak/second-brain
```

The README uses this same command. It needs Node.js for the npm route, Obsidian to browse the vault, and an AI coding agent that supports Agent Skills (Claude Code, Codex, Cursor, Gemini CLI, and 40+ others).

Then run the wizard by typing /second-brain in your agent. It walks through vault name, location, domain, agent config files, and optional CLI tools, one question at a time.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| second-brain | 2,974 | Initialize a new Obsidian vault through a 5-step wizard: name, location, domain, agent configs, and optional CLI tools |
| second-brain-ingest | 2,679 | Process raw source files into interlinked wiki pages, entities, and concepts |
| second-brain-query | 2,649 | Answer questions against the wiki, with citations and optional saved synthesis |
| second-brain-lint | 2,633 | Health-check the wiki for broken links, contradictions, orphans, and stale claims |

All 4 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This is a clean reference for how to split a durable personal-knowledge workflow into skills an agent can chain. The four skills share one wiki schema, so setup, ingest, query, and lint all read and write the same vault structure instead of each inventing its own. Ingest reads the full source, discusses takeaways before writing, and updates entity and concept pages rather than appending a fresh file, which keeps the knowledge base from fragmenting. Query searches the index first and cites wiki pages in every answer, so the agent can trace a claim back to the page that made it. Lint turns maintenance into a checklist with severity levels, and it is idempotent enough to run after every ten ingests or monthly. The wizard generates a CLAUDE.md, AGENTS.md, GEMINI.md, or Cursor rules file per agent, so several agents can work on the same vault without stepping on each other.

## Usage

| You say | What happens |
|---|---|
| "Set up my second brain" | /second-brain walks through the wizard for vault name, location, domain, agent configs, and optional CLI tools |
| "Process this article" | /second-brain-ingest reads the source, shares key takeaways, and writes source, entity, and concept pages with wikilinks |
| "What do I know about X" | /second-brain-query searches the index (or qmd for large wikis), synthesizes an answer, and cites wiki pages |
| "Audit my wiki" | /second-brain-lint checks broken wikilinks, orphans, contradictions, stale claims, and index consistency |
| "I added files to raw/" | /second-brain-ingest detects unprocessed files by diffing raw/ against wiki/log.md |
| "Run a health check" | /second-brain-lint reports errors, warnings, and info grouped by severity, then offers to fix them |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/NicholasSpisak/second-brain/main/skills/second-brain/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| second-brain | Warn | Pass | Pass |
| second-brain-ingest | Pass | Pass | Pass |
| second-brain-query | Pass | Pass | Pass |
| second-brain-lint | Pass | Pass | Pass |

Across the 4 sampled skills there are 11 Pass and 1 Warn cells. second-brain carries the single Warn from the Gen Agent Trust Hub; the other three skills pass all three scanners.

## Limitations

- Snapshot data, verified 2026-12-02: 10,935 combined installs across 4 indexed listings; 792 GitHub stars; no LICENSE file; last pushed 2026-04-07. Counts drift over time.
- The repository ships no LICENSE file, so reuse terms are not stated; treat it as source-available rather than under a standard open source license.
- The workflow is Obsidian-centric: you need Obsidian to browse the vault and the Obsidian Web Clipper to feed raw/ with clipped articles.
- The skill set is English-only and assumes a local, file-based vault; it does not sync or host anything itself.
- One of the four listings (second-brain) carries a Gen Agent Trust Hub Warn, so re-check the security pages before production use.

## Related

- [Claude Obsidian - Self-Organizing Second Brain Setup](/hermes/skills/catalog/claude-obsidian-setup)
- [Obsidian Agent Skills - Markdown, Bases and Canvas](/hermes/skills/catalog/obsidian-skills-setup)
- [COG Second Brain - Self-Evolving Knowledge Setup](/hermes/skills/catalog/cog-second-brain-setup)
- [memoria-vault - Multi-Agent Research OS for Obsidian](/hermes/skills/catalog/memoria-vault-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /second-brain again to re-run setup safely: the onboarding script is idempotent and will not overwrite existing files.
- Install qmd (npm i -g @tobilu/qmd) once the wiki grows past roughly 100 pages; the query skill uses it automatically.
- Lint after every ten ingests or monthly, and before any major query or synthesis work.
- Point the Obsidian attachment folder at raw/assets/ so clipped images save locally.
- Let the wizard generate configs for every agent you use; they all follow the same wiki schema.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
