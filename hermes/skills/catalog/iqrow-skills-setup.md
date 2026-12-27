---
title: "Iqrow Skills - Teardown Map Learning Suite Setup"
description: "iqrow/skills: 0.9K combined installs across 5 listings; teardown skills that map a subject, find prior art, apply it and audit a project."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iqrow-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "learning", "teardown", "prior art", "technical writing"]
---

# Iqrow Skills - Setup Guide

**Source:** [iqrow/skills](https://www.skills.sh/iqrow/skills) via skills.sh - 0.9K combined installs across 5 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-22, skills under `skills/learning/` and `skills/writing/` (each a `SKILL.md` folder, with a `.claude-plugin/` marketplace manifest at the root), 40 files.
**Category:** Learning and writing skills: teardown maps of a subject plus technical writing help.
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 10 Pass, 4 Warn, 1 Fail.

iqrow/skills packages a teardown method for learning: one skill maps a subject into named parts, knobs and loops, and three companion skills look up prior art, apply a part of the map to your own project, and audit the whole project against it. A fifth skill shares a finished map. The repo also carries an unindexed technical-writing skill.

The suite runs on Claude Code and Codex through a plugin marketplace entry, or on any other agent through the skills CLI. teardown renders its map as an interactive 3D exploded view and needs Node.js 22 or later plus Chrome; teardown-upload needs the GitHub CLI.

## Installation

Pick one way per agent. For Claude Code:

```bash
claude plugin marketplace add iqrow/skills
claude plugin install iqrow-skills@iqrow
```

For Codex:

```bash
codex plugin marketplace add iqrow/skills
codex plugin add iqrow-skills@iqrow
```

For any other agent, the skills CLI copies the skills into the agent's skills folder. The README pins the CLI to its latest version:

```bash
npx skills@latest add iqrow/skills
```

skills.sh lists the same source under the canonical command `npx skills add iqrow/skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| teardown | 192 | Makes a map of a subject, splitting it into named parts, knobs and loops as a browsable 3D exploded view. |
| teardown-lookup | 190 | Finds the prior art for a problem, translates a goal or symptom into practitioners' categories, and recommends a decision and test. |
| teardown-upload | 188 | Uploads, shares, submits or publishes a finished teardown as a pull request to the public teardowns repository. |
| teardown-apply | 188 | Holds one part of a teardown map against your own project, reporting which knobs it sets and what to change. |
| teardown-audit | 187 | Audits a whole project against a teardown map and writes a strategy in Richard Rumelt's kernel: diagnosis, guiding policy, coherent actions. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Most agents answer "what is X" by summarising whatever they already know, which is weakest exactly where the user needs the real structure: the parts, knobs and loops a practitioner would name. teardown builds that map first, so later questions are grounded in a shared, browsable model instead of a prompt-sized guess.

The companion skills turn the map into workflow. lookup answers "what is this called and what is the standard way", apply holds one part against a concrete project, and audit turns the whole map into a Rumelt-style strategy with a diagnosis, a guiding policy and coherent actions. That is a reusable planning loop, not a one-off answer.

For builders, the suite is cheap and self-contained: no API keys, no account, just Node and Chrome for the map view. The only external dependency is the GitHub CLI on the upload skill, and it asks before anything goes public.

## Usage

| You say | What happens |
|---|---|
| "I want to bake bread" or "how is a game made?" | Loads teardown and builds an interactive exploded-view map of the subject. |
| "What is the standard way to do this?" | Loads teardown-lookup to find prior art and recommend a decision plus a test. |
| "How does this part apply to my project?" | Loads teardown-apply to locate the part in your own game, book or product. |
| "What is my product missing?" | Loads teardown-audit and writes a diagnosis, guiding policy and coherent actions. |
| "Share my teardown" | Loads teardown-upload, checks the map and opens a pull request on the public teardowns repo. |
| "Draft the README for this code change" | Loads the unindexed technical-writing skill for a clarity pass. |

## Verification

Confirm the two core skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/iqrow/skills/main/skills/learning/teardown/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/iqrow/skills/main/skills/learning/teardown-lookup/SKILL.md | head -8
```

After installing, check the skills are present under the agent's skills directory and read each SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| teardown | Pass | Pass | Warn |
| teardown-lookup | Pass | Pass | Warn |
| teardown-upload | Pass | Pass | Fail |
| teardown-apply | Pass | Pass | Warn |
| teardown-audit | Pass | Pass | Warn |

The sample covers all 5 indexed listings, with 10 Pass, 4 Warn and 1 Fail across the three scanners. The single Fail is a Snyk verdict on teardown-upload; the four Warns are all Snyk verdicts (teardown, teardown-lookup, teardown-apply, teardown-audit). Every skill passes the Gen Agent Trust Hub and Socket scanners.

## Limitations

- Snapshot data, verified 2026-12-27: 945 combined installs across 5 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- The repo also contains a sixth skill, technical-writing, which is not present in the skills.sh index and therefore carries no install count.
- teardown needs Node.js 22 or later and Chrome to check the rendered map; teardown-upload needs the GitHub CLI.
- The map grows as the teardown skills find parts the map lacks, so behaviour evolves with use rather than staying fixed.
- Sample films and gallery examples live in the teardown README and the Teardown Atlas site, not in this repo.

## Related

- [Education Agent Skills - 165 Teaching Skills](/hermes/skills/catalog/education-agent-skills-setup)
- [Bevibing Tutor Skills - Obsidian Study Vault and Quiz Setup](/hermes/skills/catalog/bevibing-tutor-skills-setup)
- [AI Engineering from Scratch - Course Tutor Skills Setup](/hermes/skills/catalog/ai-engineering-from-scratch-setup)
- [Advise Project Approach - Evidence-First Planning Setup](/hermes/skills/catalog/aaravkashyap12-advise-project-approach-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Build the map with teardown before asking follow-up questions; the map is the shared model the other three skills read.
- Use lookup when a number looks wrong or you have tuned the same setting twice; it names the prior art before you change anything.
- Ask for the subject in plain words ("how is a game made?") rather than the skill name; the trigger routes it.
- Approve the upload flow before anything goes public; teardown-upload strips raw page copies and your own project details first.
- Treat technical-writing as a companion pass whenever a code change needs a README update.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
