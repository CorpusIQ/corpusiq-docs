---
title: "Webconsulting Skills - 140 Skill TYPO3 and PHP Setup"
description: "dirnbauer/webconsulting-skills: 5,387 installs across 96 listings; 140 archived skills for TYPO3, PHP modernization, UI patterns and AI search."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/webconsulting-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "typo3", "php", "web development", "archived"]
---

# Webconsulting Skills - Setup Guide

**Source:** [dirnbauer/webconsulting-skills](https://www.skills.sh/dirnbauer/webconsulting-skills) via skills.sh - 5.4K combined installs across 96 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [dirnbauer/webconsulting-skills](https://github.com/dirnbauer/webconsulting-skills), 33 stars, NOASSERTION license, branch main, last pushed 2026-07-27, not archived. 140 SKILL.md files in a 1621-file tree. Under skills/<name>/, 140 skills plus Cursor rule mirrors and an install.sh that targets the supported client directories.

**Category:** TYPO3 and PHP Web Development Skills - content blocks, DDEV, extension upgrades, PHP modernization and UI patterns.

**Quality Tier:** 🟡 Yellow - the sampled skills are mostly Pass with isolated Warn and one Snyk-only gap; the repository is archived and frozen.

A frozen library: 140 agent skills from a TYPO3 and PHP consultancy, archived at their final state with a pointer that TYPO3 work continues in `dirnbauer/typo3-skills`. The spread is broader than TYPO3 alone - document processing, UI design patterns, CLI tooling, Context7 usage, AI search optimization, refactoring, a legal Impressum generator, PHP modernization and a security audit skill - which is why it keeps collecting installs despite the archive.

Installation runs through an `install.sh` that detects whether it is in a vendor directory, a project subdirectory or a standalone clone, then writes to the supported client directories and regenerates legacy `.mdc` rules in `.cursor/rules/` for backwards compatibility. The TYPO3-specific skills are the deep ones: content blocks, DDEV environments, extension upgrades and version updates, each with the conventions a TYPO3 integrator would otherwise restate in every prompt.

## Installation

```bash
# Clone, then run the installer (detects vendor or project layout)
git clone https://github.com/dirnbauer/webconsulting-skills.git
cd webconsulting-skills
chmod +x install.sh && ./install.sh

# Restart Cursor or Claude Code afterwards so skills reload
```

The README recommends the standalone clone. A Composer (VCS) install path is documented for PHP projects that prefer to pull the skills as a dependency. TYPO3 work has moved to `dirnbauer/typo3-skills`, so treat this repository as a reference set rather than a growing one.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| document-processing | 312 | Extract, convert and restructure office documents and PDFs inside a coding session. |
| ui-design-patterns | 308 | Concrete UI patterns and component conventions for frontend implementation. |
| cli-tools | 298 | Command-line tooling workflows and shell conventions for agent-driven tasks. |
| context7 | 280 | Pull current library documentation through Context7 instead of relying on model memory. |
| ai-search-optimization | 280 | Structure content and markup for AI answer engines and retrieval surfaces. |
| refactor | 278 | Scoped refactor procedure with behaviour checks between steps. |
| typo3-content-blocks | 133 | TYPO3 content block definitions, templates and backend layout conventions. |
| legal-impressum | 125 | Generate the German Impressum page structure a TYPO3 site needs. |
| typo3-ddev | 116 | DDEV environment setup and conventions for TYPO3 projects. |
| typo3-extension-upgrade | 104 | Extension upgrade procedure across TYPO3 versions. |

The remaining 86 indexed listings range from 11 to 103 installs.

## Why This Matters for Hermes Agents

Most agent work on a legacy PHP or TYPO3 codebase goes wrong at the framework-specific detail: the wrong template path, an upgrade step that skips a major version, a backend layout that ignores the site package. These skills encode that detail. The archive status actually raises their value as reference material: the content is fixed, so a skill that worked against a given TYPO3 version still describes that version accurately. For a Hermes agent, the transferable parts are the install-time client detection and the AI search optimization skill, both of which apply outside TYPO3.

## Usage

| You say | What happens |
|---|---|
| "Create a TYPO3 content block for a teaser grid" | typo3-content-blocks writes the definition, template and backend layout entries. |
| "Set up DDEV for this TYPO3 project" | typo3-ddev applies the environment conventions for the project. |
| "Upgrade this extension to the next TYPO3 major" | typo3-extension-upgrade walks the version steps in order. |
| "Modernize this PHP 7 code to 8.3" | php-modernization applies the language upgrade rules. |
| "Generate the Impressum page" | legal-impressum produces the required German legal page structure. |
| "Pull the current docs for this library" | context7 fetches live documentation instead of answering from memory. |

## Verification

```bash
# Confirm a skill landed after install
ls ~/.claude/skills/typo3-content-blocks/SKILL.md
# Read the content block contract
curl -s https://raw.githubusercontent.com/dirnbauer/webconsulting-skills/main/skills/typo3-content-blocks/SKILL.md | head -n 12
# Check the archive notice
curl -s https://api.github.com/repos/dirnbauer/webconsulting-skills | grep archived
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| document-processing | Pass | Pass | Warn |
| ui-design-patterns | Pass | Pass | Pass |
| cli-tools | Warn | Warn | Warn |
| context7 | Pass | Pass | Warn |
| ai-search-optimization | Pass | Warn | Pass |
| refactor | Pass | Pass | Pass |
| typo3-content-blocks | Pass | Pass | Pass |
| legal-impressum | Pass | Pass | Pass |
| typo3-ddev | Pass | Warn | Pass |
| typo3-extension-upgrade | Pass | Pass | Pass |
| php-modernization | Pass | Pass | Pass |
| webconsulting-branding | Pass | Pass | Pass |
| typo3-update | Pass | Pass | Pass |
| deepfake-detection | Pass | Pass | Pass |
| security-audit | Pass | Warn | Pass |
| typo3-security | Pass | Pass | Pass |
| typo3-datahandler | Pass | Pass | Pass |
| security-incident-reporting | Pass | Pass | Pass |
| typo3-seo | Pass | Pass | Pass |
| typo3-rector | Pass | Pass | Pass |

Of the 60 sampled cells, 52 are Pass, 8 are Warn, and 0 are Fail; no sampled skill carries a Fail cell.

## Limitations

- Snapshot data, verified 2026-12-05: 5,387 combined installs across 96 indexed listings; 33 GitHub stars; NOASSERTION; last pushed 2026-07-27. Counts drift over time.
- The repository is archived (last push 2026-07-27) and the README points TYPO3 work to dirnbauer/typo3-skills, so new TYPO3 conventions will not appear here.
- No recognised license: GitHub reports NOASSERTION, so check the terms before redistributing the skills.
- The 96 indexed listings sit against 140 skills in the repository, so the install index samples rather than enumerates the set.
- The installer writes into multiple client directories and regenerates Cursor rules; review what it touches before running it on a shared machine.
- The legal-impressum skill encodes German requirements only and is not a substitute for legal review.

## Related

- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/claude-seo-ai-setup)
- [Claude SEO - 31-Skill Universal SEO Suite Setup](/hermes/skills/catalog/claude-seo-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the archive notice first: for current TYPO3 work install dirnbauer/typo3-skills instead.
- Run install.sh from the clone rather than copying folders; it handles client detection and the Cursor rule mirror.
- Use the TYPO3 skills as version-pinned reference for the release they were written against.
- The ai-search-optimization and context7 skills are the two that travel outside TYPO3 work.
- Review installer writes on shared machines; it targets several client directories at once.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
