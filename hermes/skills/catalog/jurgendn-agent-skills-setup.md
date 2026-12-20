---
title: "Jurgendn Agent Skills - Research and Academic Suite Setup"
description: "jurgendn/agent-skills: 6.4K combined installs across 93 listings; research, paper writing, PhD applications, IELTS and GRE prep skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jurgendn-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "academic research", "paper writing", "test prep", "phd applications"]
---

# Jurgendn Agent Skills - Setup Guide

**Source:** [jurgendn/agent-skills](https://www.skills.sh/jurgendn/agent-skills) via skills.sh - 6.4K combined installs across 93 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 21 stars, MIT license, `main` branch, last pushed 2026-12-18, skills filed one level deep at `skills/<category>/<skill>/SKILL.md` with shared references, evals and installer scripts (278 files).
**Category:** Academic research, paper writing and test preparation
**Quality Tier:** 🟡 Yellow. 20 of 93 sampled skills, 3 scanners each: 54 Pass, 6 Warn, 0 Fail.

jurgendn's agent-skills is a focused collection of agent skills for research, industrial R&D, paper writing, PhD applications, language learning, presentations and implementation-heavy coding work. The catalog is organized by category, from research discovery, evidence, reasoning, experimentation, engineering and communication through publishing and workflows, plus an academic-career branch for PhD applications and a test-prep branch for IELTS and GRE.

The suite is notable for its breadth and its discipline: skills are narrow and activation-oriented, and the frontmatter descriptions state which one should trigger when two overlap. The repository policy favors research, paper writing, PhD applications, language learning, reproducibility and research implementation, and prefers removing generic skills over archiving them.

## Installation

The README installs through wrapper scripts that call the official `skills` CLI. Skills are filed one level deep (`skills/<category>/<skill>/`), which the CLI discovers by default and flattens to the bare skill name. Node.js is required because the scripts call `npx`.

Install all skills:

```bash
./scripts/install.sh
```

Install a single skill (or a glob):

```bash
./scripts/install.sh --skill ielts-writing-task2
```

Windows equivalents are `scripts\install.ps1 -Skill NAME` and `scripts\install.bat`. The installers default to:

```bash
npx skills add https://github.com/jurgendn/agent-skills.git --skill '*'
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ielts-writing-task2 | 153 | Draft, score and improve IELTS Writing Task 2 essays. |
| ielts-speaking-coach | 142 | Simulate, score and give feedback on IELTS Speaking Parts 1-3. |
| ielts-learning-planner | 140 | Build a personalised IELTS study plan with weekly schedules and milestones. |
| ielts-writing-task1 | 138 | Draft, score and improve IELTS Academic Writing Task 1 reports. |
| ielts-vocabulary-builder | 134 | Build and drill IELTS vocabulary for Writing, Speaking and Reading. |
| ielts-reading-strategies | 118 | Teach and practise IELTS Reading strategies and question types. |
| apply-sop-writer | 96 | Write and iterate PhD Statements of Purpose against the program's declared theme. |
| professor-mentor-technical-teaching | 95 | Explain advanced technical topics with professor-style intuition and rigor. |
| apply-cold-email-drafter | 92 | Draft and revise cold emails to professors and PIs for PhD outreach. |
| apply-cv-builder | 91 | Build and restructure academic CVs for PhD and research applications. |
| experiment-design | 89 | Design minimal, decision-relevant experiments and diagnose failing runs. |
| ielts-progress-reporter | 87 | Aggregate marked IELTS feedback into periodic progress reports. |
| literature-triangulation | 86 | Build a source-grounded map of a research area across papers and code. |
| pytorch-training-recipe | 85 | Produce implementable PyTorch training recipes with logging and checks. |
| apply-program-fit-mapper | 85 | Map research interests to programs, tracks and faculty fit. |
| apply-package-auditor | 85 | Audit a full PhD application package for theme fit and coherence. |

The remaining 77 indexed listings range from 37 to 83 installs.

## Why This Matters for Hermes Agents

For a builder shipping research or academic tooling, this suite covers the whole lifecycle: find a gap, triangulate the literature, design the experiment, run the training recipe, write the paper, answer reviewers and release the artifact. The skills are small and composable, so an agent can route a single request to one skill or sequence several through a flow. The application branch turns the same idea on PhD admissions, from cold email to CV to SOP to a full package audit. The test-prep branch is a ready-made example of structured feedback loops: coach, score, then re-probe older errors on a spaced schedule. The repository policy is a useful model too: keep skills narrow and activation-oriented, and write frontmatter so overlapping skills declare which one triggers. For Hermes builders, the installer scripts and the skills.json catalog are a clean reference for packaging a multi-skill suite with one-line install.

## Usage

| You say | What happens |
|---|---|
| "Design an experiment to test this method" | Runs experiment-design to pick baselines, controls and success criteria. |
| "Help me with my PhD applications" | Routes through flow-phd-application to sequence CV, fit, SOP, recommenders and outreach. |
| "Score my IELTS Task 2 essay" | Uses ielts-writing-task2 to draft, score and suggest band-level improvements. |
| "Turn this paper into a PyTorch training script" | Uses pytorch-training-recipe for a runnable recipe with logging and checks. |
| "Is this claim actually supported by the literature?" | Uses literature-triangulation to build a source-grounded map and flag unsupported consensus. |
| "./scripts/install.sh --skill gap-finder" | Installs a single research skill via the skills CLI. |

## Verification

Confirm two representative skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jurgendn/agent-skills/main/skills/test-prep/ielts-writing-task2/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/jurgendn/agent-skills/main/skills/research-experimentation/experiment-design/SKILL.md | head -12
```

After installing, run `./scripts/install.sh --skill <name>` and confirm the skill lands under the bare name in your agent's skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ielts-writing-task2 | Pass | Pass | Pass |
| ielts-speaking-coach | Pass | Pass | Pass |
| ielts-learning-planner | Pass | Pass | Warn |
| ielts-writing-task1 | Pass | Pass | Pass |
| ielts-vocabulary-builder | Pass | Pass | Pass |
| ielts-reading-strategies | Pass | Pass | Pass |
| apply-sop-writer | Pass | Pass | Warn |
| professor-mentor-technical-teaching | Pass | Pass | Pass |
| apply-cold-email-drafter | Pass | Pass | Pass |
| apply-cv-builder | Pass | Pass | Pass |
| experiment-design | Pass | Pass | Pass |
| ielts-progress-reporter | Pass | Pass | Warn |
| literature-triangulation | Pass | Pass | Warn |
| pytorch-training-recipe | Pass | Pass | Pass |
| apply-program-fit-mapper | Pass | Pass | Warn |
| apply-package-auditor | Pass | Pass | Pass |
| hypothesis-and-ablation-planner | Pass | Pass | Pass |
| flow-phd-application | Pass | Pass | Warn |
| research-codebase | Pass | Pass | Pass |
| apply-recommendation-letter-strategist | Pass | Pass | Pass |

The sample covers 20 of 93 indexed listings. All twenty carry Pass on the Gen Agent Trust Hub and Socket; six carry a Snyk Warn (ielts-learning-planner, apply-sop-writer, ielts-progress-reporter, literature-triangulation, apply-program-fit-mapper, flow-phd-application) and none carry a Fail.

## Limitations

- Snapshot data, verified 2026-12-20: 6,430 combined installs across 93 indexed listings; 21 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The MIT license excludes some material: the IELTS band descriptor files and the GRE scoring rubric are carved out under NOTICE.
- Installation requires Node.js; the wrapper scripts exit with an error if `npx` is not found.
- The repo tree carries a few skills that are not in the skills.sh install index (for example gre-issue-essay, gre-quant-coach and gre-reading-comprehension), so the 93-listing count understates the full catalog.
- The suite is research and academic focused; generic coding skills are de-emphasized by the repository policy.

## Related

- [HKUSTDial Supervisor Skills - Setup Guide](/hermes/skills/catalog/hkustdial-supervisor-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)
- [Research Paper Lifecycle Skills - Academic Writing Setup](/hermes/skills/catalog/research-paper-lifecycle-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill NAME`; the installer flattens the category path to the bare name.
- Route a whole application through flow-phd-application and single pieces to the matching singleton skills.
- For IELTS prep, start with ielts-learning-planner, then the per-band skills, then ielts-progress-reporter for spaced re-probes.
- Check NOTICE before redistributing; the IELTS band descriptors and GRE rubric are not MIT-covered.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
