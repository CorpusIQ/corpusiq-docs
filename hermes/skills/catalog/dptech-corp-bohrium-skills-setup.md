---
title: "Bohrium Skills - Scientific Compute Agent Setup"
description: "dptech-corp/bohrium-skills: 0.2K combined installs across 20 listings; CLI-native agent skills for the Bohrium scientific compute platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dptech-corp-bohrium-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "scientific computing", "research", "cli"]
---

# Bohrium Skills - Setup Guide

**Source:** [dptech-corp/bohrium-skills](https://www.skills.sh/dptech-corp/bohrium-skills) via skills.sh - 0.2K combined installs across 20 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 13 stars, no LICENSE file, `main` branch, last pushed 2026-12-02, skills under `en/`, `zh/` and a bundled English `skills/` directory (`<name>/SKILL.md` plus `references/` and `agents/openai.yaml`), 276 files.
**Category:** Scientific computing platform skills (papers, PDFs, datasets, jobs, nodes, sandboxes) driven through the Bohrium CLI
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 44 Pass, 10 Warn, 6 Fail.

Bohrium Skills are CLI-native skill packages for the Bohrium scientific compute platform, shipped in English (`en/`), Chinese (`zh/`) and a bundled English `skills/` directory. Each skill drives one `bohr` command family: paper search, PDF parsing, datasets, files, container images, compute jobs, interactive nodes, knowledge bases, sandboxes, scholars and the LKM claim graph. The content is locked to the released `bohr 2.9.68` CLI, with a source lock file recording the version.

The skills do not bundle the CLI; installing `bohr` and installing the skills are two separate steps. The main README is Chinese, while the `en/` folders carry English descriptions and the repository also serves as an Agent Plugins 1.0 package.

## Installation

Install and sign in to the Bohrium CLI first:

```bash
npm install -g @dptech-corp/bohr-cli@latest
bohr auth login
bohr doctor
```

Then install the skills. Gemini CLI:

```bash
gemini extensions install https://github.com/dptech-corp/bohrium-skills
```

Claude Code: `/plugin marketplace add dptech-corp/bohrium-skills` then `/plugin install bohrium-skills@bohrium`. Codex: `codex plugin marketplace add dptech-corp/bohrium-skills` then `codex plugin add bohrium-skills@bohrium`. Or clone and install one skill locally:

```bash
git clone https://github.com/dptech-corp/bohrium-skills.git
cd bohrium-skills
bohr skills local install ./zh/bohrium-paper-search --target codex --scope user
```

Run `bohrium-setup` first after installing so the agent completes the CLI sign-in before using the other skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bohrium-pdf-parser | 12 | Parse a PDF's text, tables, equations, charts, figures and page layout with `bohr pdf parse`. |
| bohrium-paper-search | 12 | Search academic papers and patents with `bohr paper search` and `bohr paper patent`. |
| bohrium-lkm | 12 | Search and trace scientific claims, reasoning chains and paper knowledge graphs with `bohr lkm`. |
| bohrium-scholar-search | 11 | Search scholars and retrieve a known profile with `bohr scholar`. |
| bohrium-web-search | 10 | Search the open web with `bohr search web`. |
| bohrium-sandbox | 10 | Manage Bohrium cloud sandbox lifecycle, quotas, execution, files and templates. |
| bohrium-project | 10 | Create, list, inspect or delete projects and their members with `bohr project`. |
| bohrium-node | 10 | Manage interactive CPU and GPU development nodes with `bohr node`. |
| bohrium-knowledge-base | 10 | Manage knowledge bases and their documents with `bohr kb`. |
| bohrium-job | 10 | Submit, list, inspect, stop and delete compute jobs with `bohr job`. |
| bohrium-image | 10 | Discover, pull, push, build and manage container images with `bohr image`. |
| bohrium-dataset | 10 | Create, list, version, download and delete datasets with `bohr dataset`. |
| bohrium-wiki | 6 | SciencePedia term and concept search via the `bohr wiki` CLI, indexed under its internal guide name. |
| bohrium-mentor | 5 | Ask the AI science mentor with `bohr agents mentor` for literature-grounded Q&A. |
| polymer-db | 5 | Indexed listing with no counterpart in the current tree. |
| bohrium-tools | 4 | Browse the scientific Tools library with `bohr wiki tools`. |
| bohrium-sciencepedia | 4 | Search and explain scientific terms and course knowledge trees with `bohr wiki`. |
| bohrium-file | 4 | Manage personal and project-share files with `bohr file`. |
| bohrium-database | 4 | Query polymer and structure databases and discover private tables with `bohr database`. |

The remaining 1 indexed listing is bohrium-setup (3 installs), CLI install, sign-in and doctor-check onboarding.

## Why This Matters for Hermes Agents

Bohrium Skills show how to wrap a real scientific compute platform as CLI-native skills rather than a bespoke API client. Each skill is scoped to one `bohr` command family, so an agent can run paper search, PDF parsing, dataset management, batch jobs and interactive GPU nodes through a version-locked CLI instead of inventing HTTP calls. The LKM skill is the distinctive piece: it traces scientific claims, reasoning chains and paper knowledge graphs, giving literature work provenance rather than a bare list of results.

The safety rules are worth copying into any paid API-facing skill set: check `bohr billing pricing` before a paid call, prefer `--dry-run` and `-o json`, and treat an accepted async request as not-done until the terminal state is verified. The English and Chinese skill sets are parallel, so the same skill ships in two languages with the same locked version.

The main caveat is licensing: the repository has no LICENSE file, so it is not clearly open source despite being publicly readable.

## Usage

| You say | What happens |
|---|---|
| "Search 2020+ papers on lithium metal battery SEI" | bohrium-paper-search runs `bohr paper search` with date filters. |
| "Parse this PDF into tables and equations" | bohrium-pdf-parser runs `bohr pdf parse` and reads back the result. |
| "Submit this batch job and check results" | bohrium-job submits via `bohr job` and polls status and logs. |
| "Spin up a GPU dev node" | bohrium-node creates and connects a node with `bohr node`. |
| "Trace the claim in this paper" | bohrium-lkm searches the claim graph with `bohr lkm`. |
| "Search the web for documentation" | bohrium-web-search runs `bohr search web`. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dptech-corp/bohrium-skills/main/en/bohrium-paper-search/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dptech-corp/bohrium-skills/main/skills/bohrium-sandbox/SKILL.md | head -8
```

After installing, run `bohrium-setup` so the agent installs `bohr`, signs in and runs `bohr doctor` before any other skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bohrium-pdf-parser | Pass | Pass | Warn |
| bohrium-paper-search | Pass | Pass | Warn |
| bohrium-lkm | Pass | Pass | Pass |
| bohrium-scholar-search | Pass | Pass | Warn |
| bohrium-web-search | Pass | Pass | Warn |
| bohrium-sandbox | Pass | Pass | Fail |
| bohrium-project | Fail | Pass | Warn |
| bohrium-node | Pass | Pass | Pass |
| bohrium-knowledge-base | Pass | Pass | Pass |
| bohrium-job | Pass | Pass | Fail |
| bohrium-image | Pass | Pass | Warn |
| bohrium-dataset | Fail | Pass | Warn |
| bohrium-wiki | Pass | Pass | Pass |
| bohrium-mentor | Pass | Pass | Warn |
| polymer-db | Pass | Pass | Fail |
| bohrium-tools | Pass | Pass | Warn |
| bohrium-sciencepedia | Pass | Pass | Warn |
| bohrium-file | Pass | Pass | Pass |
| bohrium-database | Pass | Pass | Pass |
| bohrium-setup | Pass | Pass | Fail |

The sample covers all 20 indexed listings with 44 Pass, 10 Warn and 6 Fail across the three scanners. The Fail cells are bohrium-sandbox, bohrium-job, polymer-db and bohrium-setup (Snyk) plus bohrium-project and bohrium-dataset (Gen Agent Trust Hub).

## Limitations

- Snapshot data, verified 2026-12-26: 162 combined installs across 20 indexed listings; 13 GitHub stars; no LICENSE file; last pushed 2026-12-02. Counts drift over time.
- The repository has no LICENSE file, so treat it as unspecified rather than clearly open source.
- bohrium-wiki and polymer-db are indexed listings without a matching SKILL.md in the current tree.
- The skills are locked to `bohr 2.9.68`; re-check pricing and parameters with `bohr billing pricing` before paid calls.
- The main README is Chinese; English descriptions live in the `en/` skill folders.

## Related

- [Scientific Agent Skills - Research Workflow Setup](/hermes/skills/catalog/scientific-agent-skills-setup)
- [Claude Scientific Skills - AI Research Suite Setup](/hermes/skills/catalog/thegovind-claude-scientific-skills-setup)
- [Scientific Agent Skills - Research Toolkit Setup](/hermes/skills/catalog/hkphysics-scientific-agent-skills-setup)
- [arXiv - Academic Paper Search Setup Guide](/hermes/skills/catalog/arxiv-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run bohrium-setup first so the agent installs `bohr`, signs in and passes `bohr doctor` before using other skills.
- Choose one language per skill (`en/` or `zh/`); do not install both for the same skill.
- Use `--dry-run` and `-o json` for automation, and check exit codes plus the `ok` field.
- Check `bohr billing pricing` before any paid read or write command.
- Use `bohr paper` for papers and `bohr lkm` for claim provenance; they cover different objects.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
