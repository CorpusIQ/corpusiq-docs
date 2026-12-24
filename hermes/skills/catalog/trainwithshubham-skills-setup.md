---
title: "TrainWithShubham Skills - DevOps Career Tools Setup"
description: "trainwithshubham/skills: 0.3K combined installs across 2 listings; agent skills for resume review, LinkedIn audit and DevOps mock interviews."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/trainwithshubham-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "career coaching", "DevOps", "interviews"]
---

# TrainWithShubham Skills - Setup Guide

**Source:** [trainwithshubham/skills](https://www.skills.sh/trainwithshubham/skills) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 47 stars, MIT license, `main` branch, last pushed 2026-05-01, skills under `skills/<skill>/SKILL.md`, 21 files.
**Category:** Career coaching (resume review, LinkedIn audit, and DevOps interview prep)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

TrainWithShubham Skills (trainwithshubham/skills) are agent skills maintained by Shubham Londhe for real-world engineering careers, especially DevOps, SRE, Cloud and Platform engineering. The two indexed listings are resume-review and mock-interview; the repository also ships a linkedin-review skill that the skills.sh index does not carry.

resume-review reviews a resume like a professional recruiter and an ATS in one pass, producing a recruiter verdict, an ATS score out of 100, a 7 Deadly Sins diagnostic, and STAR-based before-and-after bullet rewrites. mock-interview runs a scenario-based DevOps or Cloud interview in interviewer voice, then flips to coach mode for a per-question analysis and a tailored prep plan.

## Installation

```bash
npx skills add TrainWithShubham/skills
```

Or install a single skill:

```bash
npx skills add TrainWithShubham/skills --skill resume-review
npx skills add TrainWithShubham/skills --skill mock-interview
```

Resumes and LinkedIn profiles must be text-based PDFs (not scanned images), and a job description is required for resume-review.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| resume-review | 229 | Review a resume like a recruiter and an ATS, with a verdict, ATS score, sin check and rewrites. |
| mock-interview | 45 | Run a scenario-based DevOps, SRE or Cloud mock interview, then analyze and build a prep plan. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

These skills package hard-won career coaching into triggerable agent behavior, which is a clean example of domain expertise turned into a repeatable skill. The resume-review skill encodes concrete rules (the 7 Deadly Sins, STAR plus XYZ rewrites, India and remote market specifics) rather than generic advice.

The mock-interview skill is a good template for any evaluative agent: it conducts in one voice, then flips to a coach voice for the critique, keeping the two phases separate so the assessment does not leak into the questions.

For builders, the reference-file layout (scoring rubrics, keyword banks, market-specific rules, question patterns) shows how to keep a SKILL.md lean while pushing detail into references/, which keeps context costs down.

The ATS score and level detection also demonstrate how to give an agent a concrete numeric output instead of an open-ended critique, which is easier to act on.

## Usage

| You say | What happens |
|---|---|
| "Review my resume for a senior DevOps role" | Loads resume-review and scores the resume against the job description. |
| "Roast my resume" | Loads resume-review and runs the 7 Deadly Sins diagnostic with rewrites. |
| "Mock interview me for a K8s role at a fintech" | Loads mock-interview and runs a scenario-based session. |
| "Is this resume ATS-friendly" | Loads resume-review and returns the ATS score with keyword gaps. |
| "Prep me for a staff SRE interview" | Loads mock-interview at the staff difficulty tier with a 7-day plan. |
| "Audit my LinkedIn profile" | Points to linkedin-review (in the repo, not the skills.sh index). |
| "Why am I not getting interviews" | Loads resume-review to diagnose and prioritize fixes. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/trainwithshubham/skills/main/skills/resume-review/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/trainwithshubham/skills/main/skills/mock-interview/SKILL.md | head -12
```

After installing, share a resume and a job description and confirm the skill triggers, then check the frontmatter `description` for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| resume-review | Pass | Pass | Warn |
| mock-interview | Pass | Pass | Pass |

The sample covers both indexed listings. Both skills pass Gen Agent Trust Hub and Socket; the only flag is Snyk-only, with 1 Warn and no Fail. These are prompt-and-reference skills with no shipped dependencies, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 274 combined installs across 2 indexed listings; 47 GitHub stars; MIT; last pushed 2026-05-01. Counts drift over time.
- The repository ships a third skill, linkedin-review, that the skills.sh index does not carry, so the install counts understate the suite.
- Resumes and LinkedIn profiles must be text-based PDFs; scanned images will not work.
- The skills are coaching content and never guarantee an outcome; the ATS score and verdicts are heuristics, not a hiring decision.
- Grounded in the author's Resume Masterclass and cited 2024-2026 sources, so the rules reflect that framing rather than a neutral review.

## Related

- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [Vercel Open Agents - Cloud Agent Skills Setup Guide](/hermes/skills/catalog/vercel-labs-open-agents-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [AWS Agent Skills - Per-Service Cloud Engineering Setup](/hermes/skills/catalog/aws-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always supply a job description with resume-review, since it drives the keyword and semantic-entity scoring.
- Export LinkedIn profiles as Save to PDF before sharing, so linkedin-review can read them.
- Pass mock-interview parameters inline (for example /mock-interview kubernetes mid Amazon 5) to skip the setup questions.
- Use the reference files (scoring-rubric.md, keywords-bank.md) to tune the review to a specific market.
- Treat the ATS score as a signal to fix specific bullets, not as an absolute measure of the resume.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
