---
title: "Academic Writing Skills - Evidence-Locked Manuscript Setup"
description: "wenyuchiou/academic-writing-skills: 0.8K combined installs across 6 listings; evidence-locked academic writing and review skills in English and Chinese."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wenyuchiou-academic-writing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "academic writing", "peer review", "manuscript"]
---

# Academic Writing Skills - Setup Guide

**Source:** [wenyuchiou/academic-writing-skills](https://www.skills.sh/wenyuchiou/academic-writing-skills) via skills.sh - 0.8K combined installs across 6 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 829 stars, MIT, `main` branch, last pushed 2026-12-23, `skills/<name>/SKILL.md` layout with three locale variants (en, zh-tw, zh-cn), 354 files.
**Category:** Academic writing / peer review (manuscript editing, .docx and .tex, citations)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 4 Warn, 0 Fail.

Academic Writing Skills turns drafts into clear papers backed by evidence, without overwriting your `.docx` formatting. It is evidence-locked: it separates confirmed results, cited mechanisms and author-locked terms, and flags missing sources and numbers for the author to fill in.

The suite ships in three locales (English, Traditional Chinese and Simplified Chinese), each split into a writing skill and a review skill. Review modules load progressively for equations, psychometrics/SEM, AI/LLM, water and flood studies, and Word write-back is fail-closed via Track Changes.

## Installation

The README carries no `npx skills add` command; it documents per-tool installs. The skills.sh listing command is:

```bash
npx skills add wenyuchiou/academic-writing-skills
```

The README's own paths:

- Claude Code: `claude plugin marketplace add WenyuChiou/ai-research-skills`, then `claude plugin install academic-writing-skills@ai-research-skills --scope user`.
- Antigravity, OpenClaw, Cursor or Meta Muse Code: clone the repo into `~/.agents/skills/academic-writing-skills`, then run `python scripts/install_flat_host_shims.py --dest ~/.agents/skills --include-locales`.
- Factory Droid, Codex, OpenCode or Hermes Agent: copy `skills/academic-writing-skills/` (and `skills/paper-review/` for review) into `.factory/skills/`, `.agents/skills/`, `.opencode/skills/` or `~/.hermes/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| academic-writing-skills | 290 | Frame and outline papers, plan and revise connected paragraphs, and align claims with evidence across sections, abstracts, supplements and reviewer responses. |
| paper-review | 173 | Reviewer-style, evidence-safe manuscript review with progressive method, domain and review-round overlays; reviews without editing files. |
| academic-writing-skills-zh-cn | 105 | Simplified-Chinese edition of the writing workflow for users who write in Chinese; the manuscript itself may be any language. |
| paper-review-zh-cn | 90 | Simplified-Chinese edition of the reviewer-style review, with optional psychometrics, computational and water modules. |
| academic-writing-skills-zh-tw | 66 | Traditional-Chinese edition of the writing workflow for users who write in Chinese. |
| paper-review-zh-tw | 64 | Traditional-Chinese edition of the reviewer-style review. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

The evidence-locked design is the key difference from a generic writing prompt: the skill enforces that every claim traces to a confirmed result, a cited mechanism or an author-locked term, and it flags missing sources instead of inventing them. For an agent producing scientific prose, that is a hard guardrail against overclaiming.

The tooling is equally careful about files: `manuscript_check.py` runs one-command `.docx` / `.tex` / `.md` checks, `audit_citations.py` does bidirectional citation audit, and `apply_verified_pass.py` verifies hashes and receipts before writing a `<stem>.revised.docx` with Word Track Changes. A Hermes agent can edit a manuscript without risking silent overwrites.

## Usage

| You say | What happens |
|---|---|
| "Frame this paper and build an outline" | Establishes the gap, questions, evidence and each paragraph's purpose without drafting yet. |
| "Revise only this paragraph" | Edits the paragraph while preserving the research goal, comparisons and established terms. |
| "Review this manuscript in four passes" | Runs argument, evidence, scholarly-writing and delivery-integrity passes and reports findings without editing files. |
| "Align my reviewer response with the latest manuscript" | Flags unmet promises and unverified cross-references in the response. |
| "Run the manuscript check on my paper" | Runs manuscript_check.py across the .docx/.tex/.md for structure and consistency. |
| "Audit my citations" | Runs audit_citations.py to verify each citation resolves and no source is dropped. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wenyuchiou/academic-writing-skills/main/skills/academic-writing-skills/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/wenyuchiou/academic-writing-skills/main/skills/paper-review/SKILL.md | head -12
```

After installing, confirm the skill directory exists under `skills/` and read its `SKILL.md` frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| academic-writing-skills | Pass | Pass | Warn |
| paper-review | Pass | Pass | Pass |
| academic-writing-skills-zh-cn | Pass | Pass | Warn |
| paper-review-zh-cn | Pass | Pass | Pass |
| academic-writing-skills-zh-tw | Pass | Pass | Warn |
| paper-review-zh-tw | Pass | Pass | Warn |

The sample covers 6 of 6 indexed listings, with four Snyk Warns (the three writing skills and paper-review-zh-tw) and no Fails. The writing skills run Python scripts over manuscript files, so review the write-back script before letting it touch files you cannot restore.

## Limitations

- Snapshot data, verified 2026-12-22: 788 combined installs across 6 indexed listings; 829 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- The six listings are three locale variants of two skills, not six distinct capabilities; the zh-cn and zh-tw entries carry identical references and scripts.
- Full `.docx` Track Changes write-back needs the host shell and Python; chat or web apps get the writing and review rules only.
- The README makes no promise about lowering Turnitin or AI-detector scores; it improves wording, logic and citations rather than trying to bypass detectors.

## Related

- [Codex Claude Academic Skills - Chinese Research Suite](/hermes/skills/catalog/codex-claude-academic-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the zh-tw or zh-cn entry when the user writes in Chinese; the manuscript itself may be any language.
- Run manuscript_check.py before apply_verified_pass.py; the write-back only proceeds after hashes and receipts verify.
- For review-only requests, use paper-review, which finds problems without editing your files.
- Copy the `general.json`, `cs.json` or `water.json` figure spec and run `figure_kit.py` to regenerate publication figures from your own labels and data.
- Keep the outline-first, one-paragraph-at-a-time order; it is the workflow's load-bearing discipline.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
