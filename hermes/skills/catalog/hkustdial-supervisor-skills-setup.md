---
title: "HKUSTDial Supervisor Skills - Setup Guide"
description: "Setup guide for hkustdial/supervisor-skills: 11.7K combined installs across 12 indexed listings; research supervisor skills for the paper pipeline."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hkustdial-supervisor-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "research", "academic writing", "paper review"]
---

# HKUSTDial Supervisor Skills - Setup Guide

**Source:** [hkustdial/supervisor-skills](https://www.skills.sh/hkustdial/supervisor-skills) via skills.sh - 11.7K combined installs across 12 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 14,772 stars, NOASSERTION license, `main` branch, last pushed 2026-11-23. Ten skills live under `skills/<name>/SKILL.md` and two external contributions under `others/<name>/SKILL.md`; a bilingual `handbook/` and a second README pair each skill with the underlying theory.

**Category:** Academic research skills (paper pipeline: idea, writing, figures, review, rebuttal)

**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 31 Pass, 4 Warn, 1 Fail.

hkustdial/supervisor-skills distills a decade of advising experience from an assistant professor at HKUST (Guangzhou) into a set of directly callable AI skills for the research lifecycle, from idea evaluation through paper writing to submission and rebuttal. The 12 indexed listings span idea assessment, survey-grade literature research, paper structuring and drafting, figure design, polish and pre-submission review, plus Draw.io diagram reconstruction and peer-review rebuttal guidance.

The repo pairs the executable skills with a bilingual handbook (six chapters, in English and Chinese) covering how to evaluate paper quality, generate ideas, write papers, design figures, run vibe research and analyze top-venue case studies. Companion agent plugins Ducktor and DeepSeek-Ducktor wrap the same methodology as native Claude Code, Codex and DeepSeek Harness plugins.

## Installation

Install by sending this prompt to your AI assistant (Claude Code, Cursor, Codex or Kimi):

```text
Help me install Supervisor-Skills from https://github.com/HKUSTDial/Supervisor-Skills with Skills.
```

For a native agent experience, the companion plugins Ducktor (Claude Code and Codex) and DeepSeek-Ducktor (DeepSeek Harness) wrap the same methodology; after installing, type /duck on once in a project and the agent explains the research reasoning behind each step while it works.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| idea-evaluator | 1,144 | Score a research idea against a five-dimension framework (higher, faster, stronger, cheaper, broader) plus feasibility and novelty checks. |
| pre-submission-reviewer | 1,143 | Audit a draft across macro logic, grammar, LaTeX and figures with a CRITICAL/MAJOR/MINOR severity taxonomy before submission. |
| figure-designer | 1,125 | Design the three core paper figures (motivated example, solution overview, experimental results) and choose the right chart and tool. |
| intro-drafter | 1,094 | Draft or outline the Introduction using a six-paragraph flowchart with verified citations. |
| tech-paper-template | 1,077 | Structure a technical paper's full logical skeleton with a thinking-template table and a four-point consistency check. |
| vibe-research-workflow | 1,068 | Guide AI-assisted research across Vibe Coding, Vibe Figure and Vibe Writing, with tool recommendations per stage. |
| benchmark-paper-template | 1,055 | Structure Benchmark and Evaluation papers with the five-pillar framework, Introduction logic chain and section skeleton. |
| paper-polish | 934 | Polish existing prose: grammar, tone calibration, AI-tone removal and Chinese-to-English rewriting without changing meaning. |
| paper-writer | 886 | Draft publishable paper prose from your own materials, with every claim traced and citations verified. |
| deep-research | 879 | Run a survey-grade literature review with multi-angle search, citation verification and a MECE synthesis report. |
| drawio-reconstruction | 764 | Reconstruct reference images into editable Draw.io files with rendered previews, via a manifest batch or serial fallback. |
| rebuttal-guidance | 569 | Plan peer-review rebuttals by matching reviewer mindset to response strategy for each comment. |

All 12 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

These skills encode a senior advisor's tacit judgment rather than generic writing advice. idea-evaluator turns a draft idea into a reviewer-style verdict using a five-dimension framework and a fatal-flaws audit, so an agent can say "this direction is weak" with reasons before you commit a semester to it. paper-writer and paper-polish enforce evidence discipline: every factual claim must trace to your materials or verified literature, and any edit that could change scientific meaning is flagged rather than silently applied.

The suite covers the full paper lifecycle, which means a Hermes agent can hand a project off between skills without losing the methodology: tech-paper-template builds the skeleton, intro-drafter writes the prose, figure-designer shapes the figures, pre-submission-reviewer audits the draft, and rebuttal-guidance plans responses to reviewers. For teams that want the reasoning made explicit, the Ducktor plugins narrate each decision and record it to the project's .duck/ directory, so the agent's judgment is reviewable after the fact.

## Usage

| You say | What happens |
|---|---|
| "Evaluate my research idea" | idea-evaluator scores it across five dimensions and flags fatal flaws. |
| "Review my draft before submission" | pre-submission-reviewer audits logic, grammar, LaTeX and figures with a severity taxonomy. |
| "Design the figure for my paper" | figure-designer recommends the layout, labelling and tool for each core figure type. |
| "Draft the Introduction" | intro-drafter writes flowing Introduction prose with verified citations. |
| "Do a literature review on this topic" | deep-research runs a survey-grade search and synthesizes an evidence-first report. |
| "Rebuild this image as a Draw.io diagram" | drawio-reconstruction produces an editable .drawio file with a rendered preview. |
| "Help me respond to reviewer comments" | rebuttal-guidance matches each comment to a response strategy. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/HKUSTDial/Supervisor-Skills/main/skills/idea-evaluator/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| idea-evaluator | Pass | Pass | Warn |
| pre-submission-reviewer | Pass | Pass | Warn |
| figure-designer | Pass | Pass | Pass |
| intro-drafter | Pass | Pass | Pass |
| tech-paper-template | Pass | Pass | Pass |
| vibe-research-workflow | Pass | Pass | Fail |
| benchmark-paper-template | Pass | Pass | Pass |
| paper-polish | Pass | Pass | Pass |
| paper-writer | Pass | Pass | Warn |
| deep-research | Pass | Pass | Warn |
| drawio-reconstruction | Pass | Pass | Pass |
| rebuttal-guidance | Pass | Pass | Pass |

The sample covers 12 of the 12 indexed listings. One skill (vibe-research-workflow) carries a Snyk Fail verdict and four skills carry Snyk Warn verdicts.

## Limitations

- Snapshot data, verified Dec 13, 2026: 11,738 combined installs across 12 indexed listings; 14,772 GitHub stars; NOASSERTION; last pushed 2026-11-23. Counts drift over time.
- The GitHub license field is NOASSERTION while the README states CC BY-NC-SA 4.0 (non-commercial, share-alike); treat the content as non-commercial and attribute the source.
- vibe-research-workflow carries the lone Snyk Fail in the sample, and four skills carry Snyk Warn verdicts; review those before production use.
- The skills are prompt and reference files, not a packaged tool: installation means sending the install prompt to an assistant or copying SKILL.md files, with no package manager step.
- The primary documentation and handbook are Chinese-first, though the English handbook chapters mirror the same content.

## Related

- [Academic Research Skills - Paper Pipeline for Agents Setup](/hermes/skills/catalog/academic-research-skills-setup)
- [AI Research Skills - 100-Skill ML Research Library Setup](/hermes/skills/catalog/ai-research-skills-setup)
- [Agent Skill Creator - Skill Generation and Templating Setup](/hermes/skills/catalog/agent-skill-creator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with idea-evaluator before committing to a paper scope; it is the most-installed skill and routes non-STEM ideas to substitute frameworks.
- Pair tech-paper-template with intro-drafter to go from logical skeleton to Introduction prose in one pass.
- The Ducktor plugin records decisions into the project's .duck/ directory, so you can review why each step was taken after the fact.
- For Chinese manuscripts, paper-polish rewrites to submission-quality English while flagging any edit that could change meaning.
- Read the handbook chapter that matches your stage before invoking the corresponding skill, so the skill runs with the theory behind it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
