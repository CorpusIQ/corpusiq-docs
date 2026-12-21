---
title: "Health Coach - AI Health Management Skill Setup"
description: "h1an1/health-coach: 0.5K combined installs across 1 indexed listing; an open-source AI health coach for meal analysis, labs and body tracking."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/h1an1-health-coach-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "health", "nutrition", "tracking"]
---

# Health Coach - Setup Guide

**Source:** [h1an1/health-coach](https://www.skills.sh/h1an1/health-coach) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 70 stars, MIT license, `main` branch, last pushed 2026-03-22, a single root SKILL.md with config templates, clinical references, report templates and scripts (22 files).
**Category:** Health / nutrition tracking
**Quality Tier:** 🟢 Green. 1 of 1 sampled skill, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Health Coach is an open-source personal health management skill that turns an AI agent into a health coach: clinical-grade nutritional analysis, medical marker interpretation, exercise programming and longitudinal body tracking, all running locally with zero data upload. It ships bilingual in Chinese and English and includes a 600+ entry Chinese food nutrition database.

The knowledge base covers BMR/TDEE formulas and macro targets, blood panels and lab markers, training principles with injury notes, a three-tier evidence classification for supplements, and GLP-1 weight-loss medication guidance. Scripts initialize a profile, parse an Apple Health XML export, and generate daily, weekly and monthly reports. All data stays 100% local in the workspace; nothing is uploaded, shared or transmitted.

## Installation

Install globally and skip the prompts:

```bash
npx skills add H1an1/health-coach -g -y
```

Then initialize a profile in your working directory (interactively prompts for height, weight and age, then computes BMR, TDEE and target calories):

```bash
cd your-workspace
bash ~/.agents/skills/health-coach/scripts/init.sh .
```

Optionally import Apple Health data by exporting from the iPhone Health app, unzipping, and running:

```bash
python3 ~/.agents/skills/health-coach/scripts/apple_health.py export/apple_health_export/export.xml --output health/ --days 30
```

Generate reports with `bash ~/.agents/skills/health-coach/scripts/report.sh . --weekly` or `--monthly`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| health-coach | 522 | AI health coach: meal photo analysis, lab interpretation, body tracking, exercise and reports. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Health data is the one domain where an agent that hallucinates is dangerous, not just annoying. Health Coach responds by grounding every claim in clinical reference files and keeping all data local, so the model's latitude is constrained by sources rather than by vibes.

The structure is a model for domain skills generally: a single SKILL.md entry point, a `config/` directory for user profile templates, a `references/` directory of clinical knowledge, `templates/` for report output, and small scripts that do the deterministic work (BMR/TDEE math, XML parsing, report assembly). The agent provides the judgment; the scripts and references provide the ground truth.

For builders, the privacy design is the headline feature to copy: the skill operates entirely through local files and the agent's context, with no backend, no upload and no sharing. That is the right default for any sensitive-data skill, health or otherwise.

## Usage

| You say | What happens |
|---|---|
| "Analyze this meal photo" | Estimates calories and macros, with the Chinese food database as reference. |
| "Interpret my latest blood panel" | Reads the markers against the medical-markers reference and explains them. |
| "Build me a training plan" | Programs exercise with injury awareness and heart-rate zones from exercise.md. |
| "Should I take creatine?" | Applies the three-tier supplement evidence classification and interaction notes. |
| "Track my weight this month" | Logs entries and generates a weekly or monthly progress report. |
| "Import my Apple Health export" | Parses the XML export into weight, workouts, steps, heart rate and sleep. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/H1an1/health-coach/main/SKILL.md | head -12
```

After installing, run the init script and confirm it creates a `health/` directory with your profile, goals and reminder config. All data stays in that local directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| health-coach | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listing: 3 Pass, 0 Warn and 0 Fail. The skill is local-only and makes no network calls, which is consistent with the clean verdicts. It is informational and educational, not medical advice.

## Limitations

- Snapshot data, verified 2026-12-20: 522 combined installs across 1 indexed listing; 70 GitHub stars; MIT license; last pushed 2026-03-22. Counts drift over time.
- The skill is informational and educational only; it does not provide medical diagnosis or treatment, and the README's bilingual disclaimer says to consult a qualified provider.
- Image-based features (meal photo analysis, lab result interpretation) vary by model; the skill was developed and tested on Claude Opus 4.6, so verify outputs on other models.
- Last pushed 2026-03-22; the knowledge base and reference files may not reflect the latest clinical guidance.
- The Apple Health import script expects a specific export directory layout; adjust the paths if your export differs.

## Related

- [Arize Phoenix Skills - LLM Observability for Agents](/hermes/skills/catalog/arize-phoenix-skills-setup)
- [Book-to-Skill - Book to Agent Skill Converter Setup](/hermes/skills/catalog/book-to-skill-setup)
- [Gingiris Skills - SEO, GEO and Growth Ops Setup](/hermes/skills/catalog/gingiris-skills-setup)
- [GPT Researcher - Autonomous Deep Research Agent Setup](/hermes/skills/catalog/gpt-researcher-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run init.sh in the working directory where you want the health data to live; the skill never writes outside it.
- Keep the profile and goal templates current; the reports are only as good as the profile they summarize.
- Use the weekly report as a check-in and the monthly report for trend analysis; both are scripted, not model-written.
- Verify image-based analyses against the reference files, especially lab values, before acting on them.
- Treat supplement and medication guidance as reference material to confirm with a clinician, not as a prescription.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
