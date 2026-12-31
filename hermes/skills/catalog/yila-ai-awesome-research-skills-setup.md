---
title: "Awesome Research Skills - SCI and SSCI Writing Suite Setup"
description: "yila-ai/awesome-research-skills: 0.5K combined installs across 4 listings; skills for planning, drafting, revising and polishing SCI/SSCI papers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yila-ai-awesome-research-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "academic writing", "research writing", "paper polishing"]
---

# Awesome Research Skills - Setup Guide

**Source:** [yila-ai/awesome-research-skills](https://www.skills.sh/yila-ai/awesome-research-skills) via skills.sh - 0.5K combined installs across 4 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 178 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-26, one skill per folder under `skills/` with references, scripts and benchmark suites, 180 files.
**Category:** Academic research writing and presentation (SCI/SSCI paper drafting, polishing, de-templating and paper-to-slides)
**Quality Tier:** 🟢 Green. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

Awesome Research Skills from Yila.ai is an open-source skill stack for the research lifecycle, from planning and drafting to revising, polishing and presenting SCI/SSCI papers. Four skills ship today: science-research-writing, sci-ssci-polishing, academic-humanizer and research-presentation. Across the workflow, agents show their sources, checks, uncertainty and changes instead of silently rewriting the research.

The writing skills preserve evidence, citations, terminology, limitations and claim strength; scientific judgment stays with the author. research-presentation carries the evidence into a talk without flattening the science.

## Installation

```bash
npx skills add Yila-AI/awesome-research-skills --global --agent codex --skill '*' --yes --copy
```

Or install only the capability you need:

```bash
npx skills add Yila-AI/awesome-research-skills --global --agent codex --skill science-research-writing --yes --copy
npx skills add Yila-AI/awesome-research-skills --global --agent codex --skill sci-ssci-polishing --yes --copy
```

Node.js 18 or later is required for the installer. The full-stack command installs every available skill; the per-skill commands copy only the selected runtime skill into the agent's skills directory. List installable skills with `npx skills add Yila-AI/awesome-research-skills --list`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sci-ssci-polishing | 135 | Translate Chinese academic prose or polish English manuscript sections for SCI, SSCI or interdisciplinary submission. |
| academic-humanizer | 135 | Remove generic or templated AI-like patterns from academic prose while preserving claims, numbers and citations. |
| research-presentation | 131 | Turn a paper or research results into a source-grounded, editable presentation with speaker notes and render QA. |
| science-research-writing | 113 | Plan, draft, revise or audit an empirical paper from the author's materials with target-journal-aware guidance. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Fluent text is not faithful text. A generic rewrite can silently strengthen a bounded result into a universal claim, and an agent that rewrites without a contract will do exactly that. These skills encode the opposite default: evidence can be clarified, organized, translated and polished, but it must not be silently strengthened. Numbers, citations, protected terms, null results and claim strength are treated as invariants.

The mechanics are reusable beyond this repository. The Evidence-Preserving Draft Contract, the Claim-Strength Contract and the Target-Journal Model Builder are documented as components any research agent can adopt, which is useful for builders who want their own agents to stop overclaiming.

The deterministic draft checks matter too: skills run invariant checkers over their output rather than trusting the model's word. For a Hermes agent producing papers, reviews or talks, that turns writing into a task with a verifiable contract instead of a vibe.

## Usage

| You say | What happens |
|---|---|
| "Plan and draft my paper from these materials" | science-research-writing routes to a plan, draft, revision or audit and asks one blocking question at a time. |
| "Polish this Discussion paragraph for clarity" | sci-ssci-polishing improves order and tone while preserving numbers, citations and limitations. |
| "Make this draft sound less templated" | academic-humanizer reports the changed patterns and keeps every claim and citation intact. |
| "Turn my paper into conference slides" | research-presentation builds a narrative arc, evidence ledger and source-grounded deck plan. |
| "Check my manuscript for overclaiming" | science-research-writing flags unsupported statements instead of fixing them silently. |
| "Translate my Chinese manuscript to publication English" | sci-ssci-polishing produces publication-oriented English with a preservation audit. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Yila-AI/awesome-research-skills/main/skills/science-research-writing/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Yila-AI/awesome-research-skills/main/skills/sci-ssci-polishing/SKILL.md | head -8
```

After installing, read the SKILL.md frontmatter for the trigger wording and point the agent at the skill's references.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sci-ssci-polishing | Pass | Pass | Pass |
| academic-humanizer | Pass | Pass | Pass |
| research-presentation | Pass | Pass | Pass |
| science-research-writing | Pass | Pass | Pass |

The sample covers all 4 indexed listings, with 12 Pass, 0 Warn and 0 Fail across the three scanners. Every sampled skill passed all three scanners; no Warn or Fail cells were reported.

## Limitations

- Snapshot data, verified 2026-12-30: 514 combined installs across 4 indexed listings; 178 GitHub stars; Apache-2.0; last pushed 2026-11-26. Counts drift over time.
- The polishing skill began with a 1,000-paper SCI/SSCI metadata pool used for screening, not a claim that 1,000 full texts were downloaded or used to train a model.
- The skills are public beta and do not replace author, domain-specialist, statistical, ethical or professional editorial review.
- A frozen comparative benchmark is not yet published for research-presentation; its showcase is examples, not evidence of universal quality.
- The Academic Humanizer does not claim detector evasion or certify that a revision is human-written.

## Related

- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)
- [Jurgendn Agent Skills - Research and Academic Suite Setup](/hermes/skills/catalog/jurgendn-agent-skills-setup)
- [Jwynia Agent Skills - Presentation and Writing Suite](/hermes/skills/catalog/jwynia-agent-skills-setup)
- [Research Paper Writing Pipeline - Hermes Skill Setup Guide](/hermes/skills/catalog/research-paper-writing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; each copy lands only the selected runtime skill.
- Start from one sentence plus your materials; the skill routes to plan, draft, revision or audit on its own.
- Supply genuine author samples to academic-humanizer so its calibration matches the author's real voice.
- Run the invariant checkers before trusting any rewrite; they are the skill's actual guardrail.
- Reuse the Evidence-Preserving Draft Contract in your own research agent rather than re-deriving it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
