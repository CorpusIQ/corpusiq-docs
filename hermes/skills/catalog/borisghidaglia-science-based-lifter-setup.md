---
title: "Science-Based Lifter - Evidence-Based Training Skills Setup"
description: "borisghidaglia/science-based-lifter: 2.2K combined installs across 7 listings; evidence-based training, nutrition and hypertrophy guidance."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/borisghidaglia-science-based-lifter-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "strength training", "hypertrophy", "nutrition", "fitness"]
---

# Science-Based Lifter - Setup Guide

**Source:** [borisghidaglia/science-based-lifter](https://www.skills.sh/borisghidaglia/science-based-lifter) via skills.sh - 2.2K combined installs across 7 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-03-03, one skill per `skills/<name>/SKILL.md` with `references/` support notes, 56 files.
**Category:** Strength training and nutrition guidance (hypertrophy, program design, diet, periodization)
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 21 Pass, 0 Warn, 0 Fail.

borisghidaglia/science-based-lifter packages evidence-based lifting guidance distilled from four published training and nutrition textbooks: The Renaissance Diet 2.0 (rp-diet), Scientific Principles of Hypertrophy Training (rp-training), Science and Development of Muscle Hypertrophy 2nd ed (schoenfeld-hypertrophy), and the Stronger By Science templates by Greg Nuckols (sbs-training). A program-creation skill orchestrates the domain skills into complete training and nutrition programs, and an assessment skill opens with a fitness and nutrition evaluation.

The suite indexes 7 listings on skills.sh with 2,183 combined installs. Six skills ship as one folder per skill under skills/ with reference notes; israetel-training is indexed but has no matching directory in the current tree. The repo carries no LICENSE file, and the README returned a 503 at fetch time, so install commands come from the skills.sh listing rather than the README.

## Installation

The README returns a 503 at fetch time, so it carries no install command. The skills.sh listing command installs the full skill set:

```bash
npx skills add borisghidaglia/science-based-lifter
```

The program-creation skill references the same command in its prerequisites and expects the four domain skills it orchestrates to be present, so install the whole set rather than one skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| rp-diet | 607 | Evidence-based nutrition from The Renaissance Diet 2.0: macros, calories, meal timing, fat loss, muscle gain, cutting and bulking. |
| assessment | 352 | Open with a fitness and nutrition assessment that spots gaps and points at where to start. |
| program-creation | 327 | Orchestrate the domain skills into a complete training and nutrition program matched to experience level. |
| schoenfeld-hypertrophy | 313 | Muscle growth guidance from Science and Development of Muscle Hypertrophy 2nd ed: volume, frequency, rep ranges, exercise selection. |
| rp-training | 293 | Hypertrophy training guidance from Scientific Principles of Hypertrophy Training: sets, reps, recovery, periodization. |
| sbs-training | 271 | Stronger By Science templates by Greg Nuckols: autoregulated progression and the 12 SBS spreadsheet programs. |
| israetel-training | 20 | Indexed listing with no matching directory in the current tree; not described in the repo, so verify before relying on it. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Training and nutrition advice is everywhere, and most of it is unsupported. This suite pins an agent's lifting guidance to four named source texts, so a Hermes agent can answer training and diet questions with the same cited principles a coach would use instead of generic fitness filler.

The skill split mirrors the domain: separate skills for diet, hypertrophy training, SBS program templates and assessment, with program-creation acting as the coordination skill that assembles them into a complete plan. An agent can answer a focused question with one skill or produce a full program by chaining several. The suite is Markdown reference material with no executable scripts, so the install is a low-risk read-only knowledge drop that any agent that reads SKILL.md can use.

## Usage

| You say | What happens |
|---|---|
| "Write me a 12-week hypertrophy program" | program-creation orchestrates rp-training and schoenfeld-hypertrophy into a full routine. |
| "Set up my cutting diet" | rp-diet applies Renaissance Diet 2.0 macros, calories and meal timing. |
| "Assess my training and nutrition" | assessment scores the current setup and points at the gaps to fix first. |
| "Run the SBS program builder" | sbs-training walks through autoregulated progression and the 12 SBS templates. |
| "Why does volume matter for muscle growth?" | schoenfeld-hypertrophy answers from the 2nd ed text on mechanisms and training variables. |
| "Build me a periodized training block" | rp-training applies overload, fatigue management and phase potentiation. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/borisghidaglia/science-based-lifter/main/skills/rp-diet/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/borisghidaglia/science-based-lifter/main/skills/schoenfeld-hypertrophy/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| rp-diet | Pass | Pass | Pass |
| assessment | Pass | Pass | Pass |
| program-creation | Pass | Pass | Pass |
| schoenfeld-hypertrophy | Pass | Pass | Pass |
| rp-training | Pass | Pass | Pass |
| sbs-training | Pass | Pass | Pass |
| israetel-training | Pass | Pass | Pass |

All 7 sampled skills pass all three scanners (21 Pass, 0 Warn, 0 Fail). The suite is Markdown reference material with no executable scripts, so the main risk is the accuracy of the health and training advice itself rather than supply-chain exposure.

## Limitations

- Snapshot data, verified 2026-12-25: 2,183 combined installs across 7 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2026-03-03. Counts drift over time.
- The repo has no LICENSE file, so treat the material as all-rights-reserved unless you confirm reuse terms elsewhere.
- israetel-training is indexed (20 installs) but has no directory in the current tree, and its content is not described anywhere in the repo.
- The README returned a 503 at fetch time, so the install commands here come from the skills.sh listing and the program-creation skill, not the README.
- The guidance is synthesized from published textbooks (Renaissance Periodization, Stronger By Science); treat it as educational reference, not medical or dietary advice.

## Related

- [Health Coach - AI Health Management Skill Setup](/hermes/skills/catalog/h1an1-health-coach-setup)
- [Agent Oura - Oura Ring Health Data Skill](/hermes/skills/catalog/jjenkins-agent-oura-setup)
- [Terra API Skills - Health Data Integration Setup](/hermes/skills/catalog/tryterra-agent-skills-setup)
- [Open Medical Skills - Physician-Reviewed Medical AI Skills](/hermes/skills/catalog/open-medical-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole set at once; program-creation orchestrates the four domain skills and expects them present.
- Start with assessment to baseline, then let program-creation build the plan from the domain skills.
- Match the skill to the goal: rp-diet for diet, rp-training or schoenfeld-hypertrophy for muscle, sbs-training for structured programs.
- Keep the source textbook named in each answer so advice stays grounded in the referenced work.
- Treat output as educational reference; the repo has no license file to clarify reuse terms.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
