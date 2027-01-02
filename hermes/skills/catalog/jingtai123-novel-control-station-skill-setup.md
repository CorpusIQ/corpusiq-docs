---
title: "Novel Control Station - Chinese Novel Writing Skill Setup"
description: "jingtai123/novel-control-station-skill: 0.1K combined installs across 1 listing; a control system for writing full Chinese long-form novels."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jingtai123-novel-control-station-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "novel writing", "fiction", "chinese"]
---

# Novel Control Station - Setup Guide

**Source:** [jingtai123/novel-control-station-skill](https://www.skills.sh/jingtai123/novel-control-station-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 448 stars, MIT license, `main` branch, last pushed 2026-03-29, SKILL.md and README at the root with a `references/` document library and `assets/` scripts, 55 files.
**Category:** Long-form fiction writing (Chinese web novels, continuity control, document-driven drafting, style modules)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

Novel Control Station is a Chinese long-form fiction creation system that upgrades an agent from generating stories to running a whole novel to completion. It interviews for genre, audience, protagonist and ending direction, produces a full outline and character files, then drives chapter-by-chapter drafting against a project document set, writing back dynamic state after every chapter to suppress setting drift, character distortion, plot-line breaks and forgotten foreshadowing. The README is in Chinese; the summaries here translate its claims.

The single indexed listing carries 118 installs. The skill supports a continuous "marathon" creation mode with a Windows startup script that forces chapters to be written to disk rather than only printed.

## Installation

The repository README carries no `npx skills add` command; its quick-start is prompt-based (tell the agent to use novel-control-station). The skills.sh listing command installs the skill:

```bash
npx skills add jingtai123/novel-control-station-skill
```

The SKILL.md is the control entrypoint, and the `references/` document library (style modules, control cards, templates) is read on demand rather than loaded all at once.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| novel-control-station | 118 | A document-driven control system for Chinese long-form fiction: outline and character files, chapter control cards, dynamic state writeback and style modules. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Long-form fiction fails late: settings forgotten, characters flattened, plot lines diverging, foreshadowing dropped. This skill turns those failures into up-front controls plus a per-chapter writeback loop, so the story's state lives in project documents rather than model memory. For a Hermes agent, the transferable idea is document-driven continuity: an outline, character bible, relationship graph, foreshadowing ledger and dynamic state file that the agent updates after every chapter. The marathon mode makes the loop unattended but verifies that chapters actually land on disk.

## Usage

| You say | What happens |
|---|---|
| "Design a long Chinese novel for me" | Loads novel-control-station and interviews for genre, audience, protagonist, length and ending, then delivers outline and character files. |
| "Draft the next chapter" | Loads the skill, reads the project truth files and chapter control card, then drafts against them. |
| "Update project state after this chapter" | Loads the skill and writes back events, relationship changes, plot progress and foreshadowing status. |
| "Run in continuous creation mode" | Loads the skill and drives chapter after chapter to a natural ending, with a startup script for resumption. |
| "De-AI this chapter" | Loads the skill's authenticity revision pass to remove abstract filler and restore the book's own voice. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jingtai123/novel-control-station-skill/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| novel-control-station | Warn | Pass | Fail |

The single sampled skill carries a Warn from Gen Agent Trust Hub and a Fail from Snyk, so review its dependency and security pages before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 118 combined installs across 1 indexed listing; 448 GitHub stars; MIT; last pushed 2026-03-29. Counts drift over time.
- The README and reference documents are in Chinese, so non-Chinese agents need translation before use.
- The single sampled skill carries Warn and Fail verdicts, so check its skills.sh security pages before relying on it.
- Marathon mode is documented for Windows with a PowerShell runner; other platforms need adaptation.

## Related

- [Chinese Novelist - AI Fiction Writing Skill Setup](/hermes/skills/catalog/zh30-chinese-novelist-skill-setup)
- [Novel Writer Skills - Chinese Fiction Writing Suite Setup](/hermes/skills/catalog/novel-writer-skills-setup)
- [Sumeru Writing - Chinese Web Novel Skills Setup](/hermes/skills/catalog/xindoo-sumeru-setup)
- [Chinese Webnovel Skills - Web Novel Writing Toolkit Setup](/hermes/skills/catalog/tance-mang-chinese-webnovel-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Lock the title system before chapter drafting if the project uses chapter titles.
- Have the agent deliver a full outline and character files before any chapter prose.
- Generate the marathon startup script before enabling continuous mode, so a session can resume.
- Let the skill's writeback run after every chapter; skipping it is what causes mid-book drift.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
