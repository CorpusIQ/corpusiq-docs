---
title: "Chasen Liao Resume Skills - Resume and JD Workflow Setup"
description: "chasen-liao/resume-skills: 1.5K combined installs across 8 listings; a resume workflow that builds a master resume and tailors it to job descriptions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chasen-liao-resume-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "resume", "job search", "ats"]
---

# Chasen Liao Resume Skills - Setup Guide

**Source:** [chasen-liao/resume-skills](https://www.skills.sh/chasen-liao/resume-skills) via skills.sh - 1.5K combined installs across 8 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 56 stars, MIT license, `main` branch, last pushed 2026-11-18, skills under `skills/` with `SKILL.md`, an `agents/` manifest and `references/`, 113 files.
**Category:** Resume building and job application workflow (master resume, JD tailoring, ATS checking, version management)
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 19 Pass, 3 Warn, 2 Fail.

chasen-liao/resume-skills turns resume writing into a repeatable agent workflow. Instead of generating a resume from a prompt, the suite first builds a master resume and a private fact library from an imported resume or an interview, then analyzes the target job description, derives a tailored per-role version, checks ATS readability, and maintains separate versions per application. The output is standalone HTML that prints to PDF, plus an ATS-safe single-column variant.

The key rule throughout is fact discipline: the agent never invents experience, skills, metrics or JD matches, and treats JD keywords as requirements rather than facts about you. A bundled npm package adds a local Canvas editor for final visual tweaks on the generated HTML without rerunning the whole workflow. The README, skill descriptions and generated documents are written in Chinese.

## Installation

Install all skills (requires Node.js 20 or newer), then reopen or start a fresh agent session:

```bash
npx skills add Chasen-Liao/resume-skills
npx skills add Chasen-Liao/resume-skills --list
```

Install the two skills jd-tailorer needs for its shared fact and writing contracts:

```bash
npx skills add Chasen-Liao/resume-skills --skill resume-builder jd-tailorer --agent codex --yes
```

The local Canvas editor is a separate npm package, needed only for visual fine-tuning:

```bash
npx -p @chasen-liao/resume-skills@latest resume-skills editor resume_visual.html
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| resume-builder | 308 | Creates or updates the resume master and private fact library, then generates visual A4 or ATS-safe resumes from confirmed facts. |
| jd-tailorer | 288 | Analyzes JD requirements and candidate fit, and derives a per-role tailored resume from the master or delivers a fit diagnosis. |
| resume-workflow | 270 | Orchestrates master building, JD matching, per-role tailoring or visual fine-tuning to pick the right entry point. |
| resume-canvas | 134 | Opens the local Canvas editor to adjust text, font size, spacing and margins on a visual HTML resume, then re-validates the PDF. |
| resume-ats-optimizer | 133 | Checks ATS readability of text extraction order, section structure and JD keyword coverage before applying. |
| resume-bullet-writer | 132 | Rewrites resume bullet points and ordering without adding facts the user did not provide. |
| job-description-analyzer | 132 | Breaks a JD into hard requirements, plus points, keywords, matched evidence and real gaps. |
| resume-version-manager | 131 | Maintains distinct tailored versions across companies and roles with per-version records. |

No indexed listings fall below the table cutoff; all 8 appear above.

## Why This Matters for Hermes Agents

Resume generation is where an agent is most likely to fabricate, because the model knows plausible-sounding achievements it was never told. This suite makes the honest path the structured one: a fact library with per-fact sources and confidence, a JD analysis that separates requirements from your evidence, and a version manager that tracks what changed for each application.

The workflow matters for builders because it is a clean example of state management for a personal artifact. The master and fact library stay stable, tailored versions live in per-company directories, and the agent re-verifies facts after any edit. That is the same discipline a codebase agent should apply to a canonical model plus per-environment overrides.

The two-output design (visual HTML and ATS-safe single-column) covers both audiences, and the Canvas editor closes the loop for small fixes without a full workflow rerun.

## Usage

| You say | What happens |
|---|---|
| "Build my resume from scratch" | Loads resume-builder, interviews for facts, then generates a visual or ATS-safe master. |
| "Am I a fit for this JD?" | Loads jd-tailorer and returns requirements, evidence and real gaps in the conversation. |
| "Tailor my resume to this role" | Loads jd-tailorer, confirms the changes, then derives a per-role version from the master. |
| "Check my resume before I apply" | Loads resume-ats-optimizer and reports extraction order and keyword coverage. |
| "Tweak the spacing on my visual resume" | Opens the local Canvas editor, saves to HTML, then re-renders and re-validates the PDF. |
| "Manage versions for five companies" | Loads resume-version-manager and keeps a per-role directory per application. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Chasen-Liao/resume-skills/main/skills/resume-builder/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Chasen-Liao/resume-skills/main/skills/jd-tailorer/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| resume-builder | Pass | Pass | Fail |
| jd-tailorer | Pass | Pass | Warn |
| resume-workflow | Pass | Pass | Warn |
| resume-canvas | Pass | Pass | Fail |
| resume-ats-optimizer | Pass | Pass | Pass |
| resume-bullet-writer | Pass | Pass | Pass |
| job-description-analyzer | Pass | Pass | Warn |
| resume-version-manager | Pass | Pass | Pass |

Across the 8 sampled skills there are 19 Pass, 3 Warn and 2 Fail. The two Snyk Fail cells land on resume-builder and resume-canvas, and the three Warn cells on jd-tailorer, resume-workflow and job-description-analyzer. The repository ships Node scripts and an npm package, so re-check the Snyk pages before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 1,528 combined installs across 8 indexed listings; 56 GitHub stars; MIT; last pushed 2026-11-18. Counts drift over time.
- The install index lists 8 skills, but the current tree ships 4 SKILL.md files (resume-builder, jd-tailorer, resume-workflow, resume-canvas); resume-ats-optimizer, resume-bullet-writer, job-description-analyzer and resume-version-manager have no SKILL.md counterpart in the tree, though the README describes their capabilities.
- Output is HTML plus browser-printed PDF; the suite does not generate DOCX.
- ATS-safe output lowers parsing risk but is not a guarantee of passing any specific ATS or landing an interview.
- The skills.sh source uses lowercase chasen-liao while the GitHub repo and install commands use Chasen-Liao casing.

## Related

- [Reactive Resume Skills - Career Agent Suite Setup](/hermes/skills/catalog/reactive-resume-reactive-resume-setup)
- [Jwynia Agent Skills - Presentation and Writing Suite](/hermes/skills/catalog/jwynia-agent-skills-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)
- [Calliope Writing Skills - Fiction Editor Agent Suite Setup](/hermes/skills/catalog/calliope-editor-writing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with resume-workflow when you want the agent to pick the entry point for you.
- Install resume-builder alongside jd-tailorer so the shared fact and writing contracts resolve.
- Ask for the fit diagnosis before generating a tailored version; do not have the agent fabricate JD matches.
- Use the local Canvas editor only for visual tweaks, not for fact or content changes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
