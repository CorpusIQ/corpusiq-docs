---
title: "CNKang Skills - Qdrant Memory and Dev Workflows Setup"
description: "cnkang/skills: 1.2K combined installs. Development and Qdrant memory workflow skills that install independently."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cnkang-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "qdrant", "memory", "dev workflow"]
---

# CNKang Skills - Setup Guide

**Source:** [cnkang/skills](https://www.skills.sh/cnkang/skills) via skills.sh - 1.2K combined installs across 4 indexed listings; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [cnkang/skills](https://github.com/cnkang/skills) - 0 stars, MIT license, branch main, last pushed 2026-11-30; each skill is a top-level directory (<skill>/SKILL.md) with its own LICENSE and scripts/, plus .github/ workflows, docs/, and tests/.

**Category:** Developer Tools - Qdrant memory plus dev workflow skills (conventional commits, SonarCloud inspection, quality-gate fixes)

**Quality Tier:** 🟡 Yellow - Snyk returns Warn on two of the four sampled skills, with no Fail cells.

The repository is a five-skill collection for development and Qdrant memory workflows, though the skills.sh index lists four listings. Each skill ships independently at the repo root (qdrant-memory/, conventional-commit-batcher/, sonarcloud-link-inspector/, repository-quality-gate-fixer/), each with its own SKILL.md, LICENSE, and scripts. The README also documents a fifth skill, dev-jev, which has no skills.sh listing.

Each skill installs and runs on its own without requiring the others. The qdrant-memory skill supplies agent-neutral memory search and edit instructions, while its runtime is installed separately.

## Installation

Requires Node.js/npm. The verified baseline is skills 1.7.0, which needs Node.js 22.20.0+:

```bash
npx skills@latest --version          # check the CLI version
npx skills@latest add cnkang/skills --list          # list skills without installing
npx skills@latest add cnkang/skills                 # interactive install, project scope default
```

Install one or two skills for a specific agent:

```bash
npx skills@latest add cnkang/skills --skill conventional-commit-batcher -a codex
npx skills@latest add cnkang/skills --skill repository-quality-gate-fixer sonarcloud-link-inspector -a codex
```

The -a flag selects the agent (codex, claude-code, opencode, cursor, gemini-cli, kiro-cli, kimi-code-cli, qwen-code, hermes-agent). The CLI does not install Python dependencies; install SonarCloud deps in the task's virtualenv:

```bash
python3 -m pip install -r <installed-sonarcloud-skill-dir>/requirements.txt
```

For the qdrant-memory skill, install the skill and its runtime separately:

```bash
npx skills@latest add cnkang/skills --skill qdrant-memory -a hermes-agent -g
python3 -m venv /private/path/qdrant-env
/private/path/qdrant-env/bin/python -m pip install 'hermes-plugin-qdrant-memory[mcp]==0.7.3'
```

Then initialize an authorized collection with qdrant-memory --home /private/path/profile init and doctor (see the runtime reference).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| qdrant-memory | 1,170 | Durable agent memory via scoped search, explicit saves with exact-ID updates, maintenance, migration, and trust rules through MCP tools, the standalone CLI, or Hermes. |

The remaining 3 indexed listings range from 7 to 9 installs.

## Why This Matters for Hermes Agents

This is a focused study in shipping a memory skill that outlives any one host. qdrant-memory is agent-neutral: it ships operating instructions plus a separately installed runtime whose CLI can serve stdio MCP or run standalone, so the same memory surface works from Codex, OpenCode, Pi, or Hermes. The four scoped MCP tools (search, add, update, delete) enforce explicit, authorized writes rather than implicit extraction, and the exact-ID update pattern is good discipline for Hermes memory hygiene. The repo's explicit stance (installing or loading a skill does not authorize edits, commits, or pushes) is a guardrail worth adopting verbatim. The conventional-commit-batcher, sonarcloud-link-inspector, and repository-quality-gate-fixer skills are smaller but show how to ship per-host adapter templates and safety gates alongside a SKILL.md.

## Usage

| You say | What happens |
|---|---|
| "Recall my review preferences" | qdrant-memory runs a scoped search over authorized memories. |
| "Save this preference for later" | qdrant-memory persists the fact with an exact ID for later updates. |
| "Split these changes into logical commits" | conventional-commit-batcher groups independent changes into Conventional Commits without pushing. |
| "What is this SonarCloud link?" | sonarcloud-link-inspector fetches read-only details from the EU/US API. |
| "Audit this PR's quality gates" | repository-quality-gate-fixer diagnoses and suggests remediations without committing. |

## Verification

Fetch the README and a skill's SKILL.md before installing:

```bash
curl -sL https://raw.githubusercontent.com/cnkang/skills/main/README.md
curl -sL https://raw.githubusercontent.com/cnkang/skills/main/qdrant-memory/SKILL.md
curl -sL https://raw.githubusercontent.com/cnkang/skills/main/conventional-commit-batcher/SKILL.md
curl -sL https://raw.githubusercontent.com/cnkang/skills/main/sonarcloud-link-inspector/SKILL.md
```

All four paths return 200 and match the in-repo layout: each skill is a top-level directory with its own SKILL.md, LICENSE, and scripts/.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| qdrant-memory | Pass | Pass | Warn |
| sonarcloud-link-inspector | Pass | Pass | Warn |
| repository-quality-gate-fixer | Pass | Pass | Pass |
| conventional-commit-batcher | Pass | Pass | Pass |

Gen Agent Trust Hub and Socket pass on all four sampled skills. Snyk returns Warn on qdrant-memory and sonarcloud-link-inspector; repository-quality-gate-fixer and conventional-commit-batcher clear all three auditors. No skill carries a Fail, which is why the tier above is Yellow.

## Limitations

- Snapshot data, verified 2026-11-29: 1,194 combined installs across 4 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The README documents five skills, but only four have skills.sh listings; dev-jev is in the tree with no index entry.
- The npx skills CLI does not install Python dependencies; sonarcloud-link-inspector and the qdrant-memory runtime must be installed separately.
- Three of the four listings sit under 10 installs, so adoption outside qdrant-memory is still early.
- Loading a skill does not install services or authorize writes; qdrant-memory needs its runtime and a configured profile before use.

## Related

- [Qdrant Skills - Vector Search, Retrieval and Memory Setup](/hermes/skills/catalog/qdrant-skills-setup)
- [Deep Agents Memory - LangChain Persistent Memory](/hermes/skills/catalog/deep-agents-memory-setup)
- [Episodic Memory - Semantic Search for Coding Agents](/hermes/skills/catalog/episodic-memory-setup)
- [SonarQube Agent Plugins - Code Quality Skills Setup](/hermes/skills/catalog/sonarsource-sonarqube-agent-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you need; each is self-contained and independent.
- Use npx skills@latest add cnkang/skills --list to preview before installing.
- Install the qdrant-memory runtime separately and pin the exact version (hermes-plugin-qdrant-memory[mcp]==0.7.3).
- Ask for plan-only review before letting conventional-commit-batcher commit anything.
- Supply the SonarCloud token via an environment variable for private data.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
