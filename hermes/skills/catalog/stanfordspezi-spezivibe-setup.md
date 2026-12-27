---
title: "SpeziVibe - Digital Health Agent Skills for Spezi"
description: "stanfordspezi/spezivibe: 1.5K combined installs across 14 listings; digital health planning, FHIR and compliance skills for Spezi apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/stanfordspezi-spezivibe-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "digital health", "fhir", "stanford spezi"]
---

# SpeziVibe - Setup Guide

**Source:** [stanfordspezi/spezivibe](https://www.skills.sh/stanfordspezi/spezivibe) via skills.sh - 1.5K combined installs across 14 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 29 stars, MIT license, `main` branch, last pushed 2026-11-23, one skill per folder under `skills/<name>/SKILL.md` with a Docusaurus docs site, 114 files.
**Category:** Digital health app development (planning, FHIR, compliance)
**Quality Tier:** 🟡 Yellow. 14 of 14 sampled skills, 3 scanners each: 38 Pass, 4 Warn, 0 Fail.

SpeziVibe packages reusable product, clinical, regulatory, interoperability and platform guidance into 14 installable skills for building digital health software with AI coding tools. It supports the broader Stanford Spezi mission of lowering the barrier to thoughtful, high-quality digital health experiences, and is developed at the Stanford Mussallem Center for Biodesign.

The skills form a pipeline: define the clinical need, plan the product (UX, data model, compliance, study), plan the build, optionally choose a Spezi platform, then build. A `build-an-app` orchestrator runs the planning skills in order and hands the implementation plan to the coding agent, so teams do not need to learn each skill or its order.

## Installation

Install every skill, list what is available, or target a specific agent:

```bash
npx skills add StanfordSpezi/SpeziVibe --skill '*'
npx skills add StanfordSpezi/SpeziVibe --list
npx skills add StanfordSpezi/SpeziVibe --skill '*' -a claude-code
```

A manual option downloads the latest spezivibe-skills.zip from Releases and copies the skill folders into the coding tool's skills directory (for example .claude/skills/ for Claude Code).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fhir-data-model-design | 160 | Map clinical concepts to FHIR R4 resources, terminology and relationships. |
| digital-health-ux-planning | 136 | Plan user journeys, onboarding, engagement and day-to-day workflows. |
| digital-health-compliance-planning | 128 | Plan HIPAA, IRB, FDA, GDPR and governance controls. |
| keep-a-changelog-generator | 125 | Draft structured changelogs from git history. |
| health-data-model-planning | 121 | Shape the app's health data backbone: entities, relationships and lifecycle states. |
| release-notes-generator | 120 | Summarize a release's features, fixes and migration concerns. |
| digital-health-study-planning | 119 | Plan a study protocol: enrollment, consent, data collection and outcomes. |
| biodesign-needs-finding | 119 | Guide Stanford Biodesign needs-finding to define a health-app need statement. |
| app-build-planner | 119 | Turn planning outputs into a milestone-based build plan. |
| spezi-platform-selection | 117 | Choose React Native or Apple-native and set up the matching Spezi starter template. |
| build-an-app | 117 | Orchestrate the planning skills in order and hand off to implementation. |
| project-wiki | 85 | Set up a persistent, AI-maintained knowledge base for the project. |
| fasten-ehr-integration | 26 | Pull patient-authorized EHR records via Fasten Connect with a privacy walkthrough. |
| fhir-questionnaire-authoring | 3 | Write FHIR R4 Questionnaires the app renders as intended, reviewed in Phoenix. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Digital health software carries constraints that general coding assistants rarely surface: HIPAA and FDA obligations, FHIR interoperability, consent and study-protocol requirements, and clinical safety. SpeziVibe turns those into small planning skills a Hermes agent can run before code exists, so regulatory and clinical considerations land in the plan instead of being rediscovered after implementation.

The pipeline order matters more than the individual skills. biodesign-needs-finding forces a rigorous need statement before any solution; the planning skills each write a brief to docs/planning/; app-build-planner sequences everything into milestones. For a Hermes agent, that means the plan is reviewable and the build is verifiable milestone by milestone.

For builders, the suite is structured cleanly for standard skills tooling and stays approachable for teams new to AI coding workflows. The Fasten EHR integration skill is the one to watch: it moves real patient data, so it ships a mandatory walkthrough of where the data travels and the privacy obligations of holding it.

## Usage

| You say | What happens |
|---|---|
| "Help me define the clinical need for my app" | Loads biodesign-needs-finding and guides the Stanford Biodesign process. |
| "Plan the compliance posture" | Loads digital-health-compliance-planning and covers HIPAA, IRB, FDA and GDPR. |
| "Design the data model" | Loads health-data-model-planning or fhir-data-model-design for FHIR-oriented structures. |
| "Build me a health app" | Loads build-an-app, runs the planning skills in order, then hands off to implementation. |
| "Pull real EHR records" | Loads fasten-ehr-integration and walks through Fasten Connect plus the privacy review. |
| "Write our app's surveys" | Loads fhir-questionnaire-authoring and checks each questionnaire against the app renderer. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/stanfordspezi/spezivibe/main/skills/fhir-data-model-design/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/stanfordspezi/spezivibe/main/skills/build-an-app/SKILL.md | head -8
```

After installing, confirm the skill folders appear under .claude/skills/ (or the target agent's skills directory).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fhir-data-model-design | Pass | Pass | Pass |
| digital-health-ux-planning | Pass | Pass | Pass |
| digital-health-compliance-planning | Pass | Pass | Pass |
| keep-a-changelog-generator | Pass | Pass | Pass |
| health-data-model-planning | Pass | Pass | Pass |
| release-notes-generator | Pass | Pass | Pass |
| digital-health-study-planning | Pass | Pass | Pass |
| biodesign-needs-finding | Pass | Pass | Pass |
| app-build-planner | Pass | Pass | Pass |
| spezi-platform-selection | Pass | Pass | Pass |
| build-an-app | Pass | Pass | Warn |
| project-wiki | Pass | Pass | Warn |
| fasten-ehr-integration | Pass | Pass | Warn |
| fhir-questionnaire-authoring | Pass | Pass | Warn |

All 14 indexed listings carry a sampled verdict, with 38 Pass, 4 Warn and 0 Fail across the three scanners. The four Warn cells are Snyk findings on build-an-app, project-wiki, fasten-ehr-integration and fhir-questionnaire-authoring; no skill returned a Fail. Re-check the skills.sh pages before production use, especially before handling real patient data.

## Limitations

- Snapshot data, verified 2026-12-26: 1,495 combined installs across 14 indexed listings; 29 GitHub stars; MIT; last pushed 2026-11-23. Counts drift over time.
- The Fasten EHR integration skill moves real patient data; review its privacy obligations carefully before use.
- fhir-questionnaire-authoring sits at 3 installs, the least-used listing, so its paths are the least battle-tested.
- The README targets Claude Code, Codex and Gemini CLI workflows; other agents may need a manual install from the zip.

## Related

- [HCLS Agent Skills - Healthcare and Life Sciences Suite](/hermes/skills/catalog/awslabs-hcls-agent-skills-setup)
- [Anthropic Healthcare Skills - Clinical Workflow Suite Setup](/hermes/skills/catalog/anthropic-healthcare-skills-setup)
- [Terra API Skills - Health Data Integration Setup](/hermes/skills/catalog/tryterra-agent-skills-setup)
- [MedSci Skills - Medical Research Agent Skills Setup](/hermes/skills/catalog/medsci-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with build-an-app when unsure where to begin; it figures out which planning skills to run and in what order.
- Run biodesign-needs-finding first on any new idea so the need statement is free of embedded solutions.
- Skip spezi-platform-selection if you are not using a Spezi template; the planning briefs work in any codebase.
- Seed the project-wiki early so interviews, papers and observations compound from the start.
- Use -a claude-code (or -a codex) to pin the target agent when installing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*