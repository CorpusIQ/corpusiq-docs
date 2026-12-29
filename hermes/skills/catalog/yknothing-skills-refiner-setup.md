---
title: "Skills Refiner - Skill Governance Toolkit Setup"
description: "yknothing/skills-refiner: 0.4K combined installs across 5 listings; a skill governance toolkit for auditing, evaluating and debugging agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yknothing-skills-refiner-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "skill governance", "observability", "meta-skills"]
---

# Skills Refiner - Setup Guide

**Source:** [yknothing/skills-refiner](https://www.skills.sh/yknothing/skills-refiner) via skills.sh - 0.4K combined installs across 5 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 25 stars, MITNC-1.0 license (per README; the GitHub API reports NOASSERTION), `main` branch, last pushed 2026-12-24, one skill per `skills/<name>/SKILL.md` with bin, lib, references and tests folders, 270 files.
**Category:** Skill governance (audit, evaluation, observability and interpretation of agent skills systems)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 14 Pass, 1 Warn, 0 Fail.

yknothing/skills-refiner is a skill governance toolkit for analyzing, interpreting, evaluating and debugging agent skills systems. Five skills split across two layers: skills-refiner and skills-appreciation handle analysis and interpretation, while skills-panorama, skill-hygiene and skill-debug handle governance and observability.

The suite follows an "AI judges, scripts collect" philosophy: shell scripts gather structured facts and the agent applies judgment. It also maintains a "conservative by default" rule, flagging observations rather than recommending removal when evidence is unclear, and treating "not observed" as an observation rather than a verdict. It complements a creation tool such as skill-creator to close the full lifecycle from creation through design audit, governance, observability and interpretation.

## Installation

Install all five skills globally with the skills CLI:

```bash
npx skills add yknothing/skills-refiner --skill skills-refiner --skill skills-appreciation --skill skills-panorama --skill skill-hygiene --skill skill-debug -g
```

Each skill installs independently, for example design audit only or the standalone scanner:

```bash
npx skills add yknothing/skills-refiner --skill skills-refiner -g
npx skills add yknothing/skills-refiner --skill skill-hygiene -g
```

The read-only governance scripts need Bash, `jq` and a SHA-256 implementation. Local cleanup additionally needs Node.js major 24, and its mutation adapter is macOS-only; Linux can review installed entries but cleanup mutation fails closed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| skills-refiner | 113 | Design-level audit and refinement of a skill repo, skill or workflow framework. |
| skill-hygiene | 87 | Auditing and governing installed skills: cleanup, quarantine and upgrades. |
| skills-appreciation | 86 | Teaching-grade explanation and interpretation of a skill or skills system. |
| skill-debug | 84 | Observability: discovery probes, activation canaries and dashboards. |
| skills-panorama | 14 | Read-only topology map and triage of installed skills. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Agent skills grow fast and degrade silently: skills pass assertion tests but suffer scope creep, poor context engineering or hidden fragility, and users install dozens across multiple agent directories with no view of what is stale, broken or even locally visible. This suite addresses both failure modes with design-level audit and operational visibility.

For a Hermes agent, the tools close a real loop: skills-panorama maps what is installed and who sees it, skill-hygiene evaluates health and quality, skill-debug traces activation canaries for local evidence, and skills-refiner delivers design judgment that functional tests cannot reach. The whole chain is read-only by default, so it can be run against a production skills directory without mutating it.

The conservative posture matters: the scanners distinguish direct evidence from inference and refuse to declare a skill broken just because it was never activated. That makes the suite a safe first pass before any manual cleanup.

## Usage

| You say | What happens |
|---|---|
| "Audit my skill repository" | Loads skills-refiner and reviews design, scope and context efficiency. |
| "Map what skills are installed here" | Loads skills-panorama and writes a read-only topology report. |
| "Scan installed skills for broken ones" | Loads skill-hygiene and runs the fact collector for health issues. |
| "Are my skills actually being loaded" | Loads skill-debug and traces activation canaries. |
| "Explain why this skill is designed this way" | Loads skills-appreciation and writes a teaching-grade interpretation. |
| "Give me a one-shot health snapshot" | Loads skill-debug and runs the doctor script over probe, dashboard and hygiene. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yknothing/skills-refiner/main/skills/skills-refiner/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/yknothing/skills-refiner/main/skills/skill-hygiene/SKILL.md | head -8
```

After installing, confirm the skill folder is present under the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| skills-refiner | Pass | Pass | Pass |
| skill-hygiene | Pass | Pass | Warn |
| skills-appreciation | Pass | Pass | Pass |
| skill-debug | Pass | Pass | Pass |
| skills-panorama | Pass | Pass | Pass |

All five indexed listings were sampled, with 14 Pass and 1 Warn across the scanners and no Fail. The single Warn cell sits in the Snyk column on skill-hygiene, the skill that shells out to shell scripts for fact collection. The suite keeps its data local and does not send anything externally.

## Limitations

- Snapshot data, verified 2026-12-28: 384 combined installs across 5 indexed listings; 25 GitHub stars; MITNC-1.0 (per README; GitHub API reports NOASSERTION); last pushed 2026-12-24. Counts drift over time.
- Read-only scripts need Bash, `jq` and a SHA-256 implementation; cleanup mutation needs Node.js 24 and is macOS-only.
- skill-debug's aggregate doctor command returns a partial-result exit code until skill-hygiene is also installed.
- The suite is a governance layer, not a skill authoring tool; it complements skill-creator rather than replacing it.
- "Not observed" is treated as an observation, not a verdict, so zero activations do not by themselves flag a skill.

## Related

- [somasays Skill Creator - Claude Skills Setup](/hermes/skills/catalog/somasays-skill-creator-setup)
- [Agent Skill Creator - Skill Generation and Templating Setup](/hermes/skills/catalog/agent-skill-creator-setup)
- [Hermes Agent Skill Authoring - Official Guide for Writing](/hermes/skills/catalog/hermes-agent-skill-authoring-setup)
- [Skill Vetter - Setup Guide for Hermes Agents](/hermes/skills/catalog/skill-vetter-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run skills-panorama before any cleanup so you review a map, not a guess.
- Treat skill-hygiene as evidence, not a verdict; the agent decides, the scripts only collect.
- Keep the doctor script as your one-shot health check when both skill-debug and skill-hygiene are installed.
- Install skills-refiner alone when you only want design judgment, with no runtime dependency on the other skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
