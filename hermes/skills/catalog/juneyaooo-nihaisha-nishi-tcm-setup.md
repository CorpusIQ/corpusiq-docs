---
title: "Nihaisha TCM - Ni Haisha Course Study Skill Setup"
description: "juneyaooo/nihaisha-nishi-tcm: 0.8K combined installs across 2 listings; searchable Ni Haisha TCM study with formula and acupoint lookup."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/juneyaooo-nihaisha-nishi-tcm-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "tcm", "education", "knowledge base", "study"]
---

# Nihaisha TCM - Setup Guide

**Source:** [juneyaooo/nihaisha-nishi-tcm](https://www.skills.sh/juneyaooo/nihaisha-nishi-tcm) via skills.sh - 0.8K combined installs across 2 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 2,338 stars, no LICENSE file, main branch, last pushed 2026-12-16, a root SKILL.md plus references/, assets/screenshots/, scripts/ and a nihaisha_kg Python package (3,107 files).
**Category:** Education / Traditional Chinese Medicine study
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

juneyaooo/nihaisha-nishi-tcm distills the Ni Haisha Traditional Chinese Medicine course recordings into a searchable, evidence-backed agent skill. The main listing, nihaisha, covers the Shang Han Lun, Jin Gui Yao Lue, Zhongjing Xinfa, clinical cases, Bagang Bianzheng, Fuyang Forum, Yijinjing, Liang Dong dialogues, the Stanford lecture, Tianji, Huangdi Neijing, Shennong Bencao and acupuncture modules, with board and PPT screenshot evidence indexed by lesson and topic.

The skill is notable for its evidence discipline: 2,986 screenshot evidence entries, PDF page-level sourcing with stable document IDs, and a safety boundary that keeps the material in study and theory territory rather than diagnosis or dosing. A smaller second listing, nihaixia, carries 7 installs.

## Installation

The repo's README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add juneyaooo/nihaisha-nishi-tcm
```

The README's own install flow is prompt-based: paste an install request naming the repo URL to your agent, which clones the repository and copies it into the agent's skills directory, then restart the agent so the skill metadata reloads. The tree also ships an `install_as_skill.sh` helper. Lightweight mode reads only the bundled references/, assets/ and search scripts, with no extra dependencies and no model downloads.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nihaisha | 823 | Searchable Ni Haisha TCM course study: six-channel and formula-pattern lookup, acupoint and herb reference, lesson review and screenshot evidence indexing. |
| nihaixia | 7 | Second skills.sh listing; no matching directory in the current tree, whose only skill file is the root nihaisha SKILL.md. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Large course corpora are hard for agents because the raw material is hours of video and scattered transcripts. nihaisha shows a different approach: distill the recordings into indexed Markdown modules, keep screenshot and PDF evidence at page level, and route every question through a small set of reference files instead of a giant dump.

The skill's routing is explicit and agent-friendly. A plain-language symptom becomes a differential question, then a formula comparison, then a lesson map. Every claim can be traced to a screenshot or PDF page with a stable citation format.

The safety layer is worth copying for any knowledge skill: the skill refuses diagnosis, prescription, dosing and self-administered acupuncture, and it keeps external safety references (acupuncture depth limits) separate from the teacher's own course material.

## Usage

| You say | What happens |
|---|---|
| "Summarize the difference between Taiyang wind stroke and wind cold" | Routes to the six-channel and formula-pattern references and compares the two presentations. |
| "Which courses cover the Shang Han Lun?" | Maps the Shang Han Lun module and its lesson map, with screenshot evidence counts. |
| "Find board screenshots for Xiao Chai Hu Tang" | Searches the screenshot evidence index and returns asset paths for the matching boards. |
| "Where does Ni Haisha discuss chest bi in the Jin Gui?" | Looks up the Jingui module and returns the relevant course passages. |
| "How should I organize my acupuncture notes?" | Emits Markdown notes that can be appended to the references for study. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/juneyaooo/nihaisha-nishi-tcm/main/SKILL.md | head -12
```

The README documents search scripts for source evidence (scripts/search_screenshots.py and scripts/search_pdf_evidence.py); run one after install to confirm the reference indexes resolve before relying on the skill for study answers.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nihaisha | Pass | Warn | Pass |
| nihaixia | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. Neither listing carries a Fail; nihaisha carries Warn on Socket and nihaixia carries Warn on Snyk, with Pass elsewhere. The skill bundles search scripts and a Python package, so review them before enabling any code execution.

## Limitations

- Snapshot data, verified 2026-12-17: 830 combined installs across 2 indexed listings; 2,338 GitHub stars; no LICENSE file; last pushed 2026-12-16. Counts drift over time.
- The repo has no LICENSE file, and the README states the material is for personal study, technical exchange and non-commercial use; course, screenshot and transcript copyrights belong to the original rights holders.
- The RAG plus knowledge graph mode has been taken down for rework; only the lightweight bundled mode is usable, and the nihaisha_kg package should not be invoked while it is offline.
- The install index outruns the tree: nihaixia carries 7 installs but has no matching directory in the current repository.
- The skill is study and theory only; it refuses diagnosis, prescription, dosing and self-administered acupuncture, and the bundled material must not be used for clinical decisions.

## Related

- [Superpowers ZH - Chinese AI Coding Skills Setup](/hermes/skills/catalog/jnmetacode-superpowers-zh-setup)
- [Xiaohei Illustrations - Chinese Article Image Skill Setup](/hermes/skills/catalog/xiaohei-illustrations-setup)
- [rnskill Content Suite - Chinese AI Skills Setup](/hermes/skills/catalog/rnskill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep answers grounded in references/index.md first, then load only the module the question needs instead of the whole corpus.
- Use the screenshot and PDF search scripts when you need exact wording or a page-level traceback.
- Treat the acupuncture depth safety reference as an external source, distinct from the teacher's own course material.
- Do not enable the nihaisha_kg package or RAG assets while the RAG mode is offline.
- This is study material only; route any real health question to a licensed clinician.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
