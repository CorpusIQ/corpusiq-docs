---
title: "Construction Agent Skills - Construction QA Suite Setup"
description: "constructelligence-lab/construction-agent-skills: 0.8K combined installs across 46 listings; construction skills for estimating, RFIs and schedules."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/constructelligence-lab-construction-agent-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "construction", "bim", "estimating"]
---

# Construction Agent Skills - Setup Guide

**Source:** [constructelligence-lab/construction-agent-skills](https://www.skills.sh/constructelligence-lab/construction-agent-skills) via skills.sh - 0.8K combined installs across 46 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 67 stars, CC-BY-4.0 license, `main` branch, last pushed 2026-12-18, one skill per `skills/<name>/SKILL.md` with examples, templates, references and scripts, 173 files.
**Category:** Construction and architecture (estimating, RFIs, scheduling, safety, renders, contracts)
**Quality Tier:** 🟢 Green. 20 of 46 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

constructelligence-lab/construction-agent-skills is a set of 46 skills that make Claude Code, Codex, Cursor and other agents useful on real construction work: bids, estimates, takeoffs, RFIs, submittals, daily reports, punch lists, schedules, safety, contracts, payment, renders, BIM and closeout.

Each skill tells the agent what to ask for, the steps to follow, what a good answer looks like, and what it must never do (invent a rate, a code requirement, a clause number or a load). Every skill has a worked example, and the ones that involve arithmetic ship a standard-library Python script that checks it.

## Installation

Install as a Claude Code plugin with slash commands, or use the any-agent one-liner:

```text
/plugin marketplace add constructelligence-lab/construction-agent-skills
/plugin install construction@construction-skills
```

```bash
npx @constructelligence/skills install claude
```

The same installer accepts `codex`, `claude-project`, `agents-md` or a target directory, and there is a no-Node path that pipes the repository's install.sh through bash. Then describe the job and the agent picks the right skill, or use a slash command like `/rfi`, `/daily-report` or `/punch-list`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| takeoff-review-checklist | 43 | Builds a trade-specific checklist for reviewing a quantity takeoff. |
| unit-rate-sanity-check | 42 | Reviews an estimate or bill of quantities for internal consistency. |
| mep-coordination-clash-triage | 35 | Triage an MEP clash report: real clash, which service moves, and who decides. |
| photorealistic-exterior-render | 33 | Writes an image-generation prompt for a photorealistic architectural exterior. |
| constructability-risk-review | 32 | Reviews a design like a superintendent and ranks buildability problems. |
| load-path-sanity-check | 30 | Sense-checks a structural scheme as questions for the engineer of record. |
| rfi-drafting | 29 | Drafts a request for information that gets answered first time. |
| daily-report-from-notes | 27 | Turns messy site notes and photos into a factual daily report. |
| design-brief-from-conversation | 25 | Turns client meeting notes into a one-page design brief. |
| code-and-accessibility-checklist | 24 | Builds a building code and accessibility review agenda. |
| programme-and-sequencing-options | 24 | Lays out three construction sequencing strategies and recommends one. |
| render-critique-before-client | 23 | Critiques an architectural render before it reaches a client or planner. |
| ifc-data-extraction-script | 23 | Writes and runs IfcOpenShell Python to extract IFC data to CSV or JSON. |
| lookahead-constraint-sweep | 23 | Sweeps a three-week lookahead for constraints before they stop work. |
| specification-section-draft | 22 | Drafts a specification section outline in the three-part structure. |
| change-order-pricing-narrative | 22 | Writes the narrative above a priced change order in a hard-to-argue tone. |
| productivity-assumption-stress-test | 22 | Stress-tests labour productivity assumptions at 85, 100 and 115 percent. |

The remaining 29 indexed listings range from 4 to 21 installs.

## Why This Matters for Hermes Agents

Construction documents are exactly the place a model is most likely to hallucinate, because the numbers that matter (rates, loads, clause numbers, code sections, dates) are the ones it cannot know. These skills are engineered around that: every output leaves those fields as marked blanks for a person to fill, and the arithmetic in estimates, pay applications and bid scoring runs through Python scripts rather than the model.

The guardrail design is what makes the suite trustworthy for builders. Structural and MEP skills are sense checks, never calculations; safety skills are drafted with a competent person; commercial skills are prepared for a lawyer to review. Each skill ends with who signs the output off and what never gets pasted in.

For a Hermes agent, the value is in turning scattered notes, photos and meeting transcripts into records someone can act on, without inventing a figure that would end up in front of a client or a regulator.

## Usage

| You say | What happens |
|---|---|
| "The slab level does not match the drawings, draft an RFI" | Loads rfi-drafting and writes a single-question RFI with the schedule impact stated. |
| "Write today's daily report from my voice notes" | Loads daily-report-from-notes and produces a factual site diary with gaps marked. |
| "Sanity check my estimate before Friday" | Loads unit-rate-sanity-check and flags quantity and rate mismatches. |
| "Make a snag list from my walk-round photos" | Loads punch-list-from-photos and builds a punch list each subcontractor can act on. |
| "We got an ITT for a school, should we bid it" | Loads bid-go-no-go and scores the opportunity with a defensible recommendation. |
| "Pull the door schedule out of this IFC model" | Loads ifc-data-extraction-script and writes IfcOpenShell Python to extract it. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/constructelligence-lab/construction-agent-skills/main/skills/rfi-drafting/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/constructelligence-lab/construction-agent-skills/main/skills/unit-rate-sanity-check/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| takeoff-review-checklist | Pass | Pass | Pass |
| unit-rate-sanity-check | Pass | Pass | Pass |
| mep-coordination-clash-triage | Pass | Pass | Pass |
| photorealistic-exterior-render | Pass | Pass | Pass |
| constructability-risk-review | Pass | Pass | Pass |
| load-path-sanity-check | Pass | Pass | Pass |
| rfi-drafting | Pass | Pass | Pass |
| daily-report-from-notes | Pass | Pass | Pass |
| design-brief-from-conversation | Pass | Pass | Pass |
| code-and-accessibility-checklist | Pass | Pass | Pass |
| programme-and-sequencing-options | Pass | Pass | Pass |
| render-critique-before-client | Pass | Pass | Pass |
| ifc-data-extraction-script | Pass | Pass | Pass |
| lookahead-constraint-sweep | Pass | Pass | Pass |
| specification-section-draft | Pass | Pass | Pass |
| change-order-pricing-narrative | Pass | Pass | Pass |
| productivity-assumption-stress-test | Pass | Pass | Pass |
| design-review-agenda | Pass | Pass | Pass |
| proposal-tailoring | Pass | Pass | Pass |
| contract-risk-review | Pass | Pass | Pass |

The sample covers 20 of 46 indexed listings, with 60 Pass, 0 Warn and 0 Fail across the three scanners. The other 26 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 798 combined installs across 46 indexed listings; 67 GitHub stars; CC-BY-4.0; last pushed 2026-12-18. Counts drift over time.
- Only 20 of the 46 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Structural and MEP skills are sense checks for coordination, not engineering calculations; an engineer of record still owns the numbers.
- The skills are drafts for a person to review, and rates, loads, clause numbers and dates are deliberately left blank.
- Skills are released under CC BY 4.0, so adapt them for your trades, regions and contract forms with credit.

## Related

- [Arch Studio Skills - AEC Agent Workflow Setup](/hermes/skills/catalog/alpacalabsllc-skills-for-architects-setup)
- [Open Architecture Standards Skills - 2D Floor Plan Setup](/hermes/skills/catalog/autodesk-platform-services-open-architecture-standards-2d-floor-plans-setup)
- [Flowful CAD Skill - 3D-Printable Model Setup Guide](/hermes/skills/catalog/flowful-ai-cad-skill-setup)
- [Archify - Interactive Architecture Diagram Skill Setup](/hermes/skills/catalog/archify-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Describe the job, not the skill name; the agent's trigger wording picks the right one.
- Attach the CSV or notes the skill needs up front, so it asks fewer questions.
- Treat every output as a draft for a named reviewer before it reaches a client, owner or regulator.
- Use the arithmetic skills (unit-rate, pay-application, bid scoring) when a figure needs to be checked by code, not by the model.
- Never paste contracts under negotiation, bid pricing or anything under an NDA into an AI tool.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
