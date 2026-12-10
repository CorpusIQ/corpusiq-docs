---
title: "OpenMAIC Skills - Multi-Agent Interactive Classroom Setup"
description: "thu-maic/openmaic on skills.sh: 1.3K combined installs across 38 listings; teaching skills for the Open Multi-Agent Interactive Classroom platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openmaic-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "education", "multi-agent", "classroom"]
---

# OpenMAIC Skills - Setup Guide

**Source:** [thu-maic/openmaic](https://www.skills.sh/thu-maic/openmaic) via skills.sh - 1.3K combined installs across 38 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [thu-maic/openmaic](https://github.com/thu-maic/openmaic), 46,637 stars, MIT license, branch main, last pushed 2026-12-10, not archived. The openmaic skill lives at skills/openmaic/SKILL.md with references, and 24 built-in teaching-style skills live under skills/agent-runtime/<name>/SKILL.md.

**Category:** Multi-agent interactive classroom and teaching-style skills.

**Quality Tier:** 🟠 Community. The openmaic listing carries a Fail from Snyk in the sampled verdicts.

OpenMAIC, the Open Multi-Agent Interactive Classroom, is an open-source AI platform from Tsinghua's THU-MAIC group that turns any topic or document into a rich, interactive classroom. Multi-agent orchestration generates slides, quizzes, interactive simulations and project-based learning, delivered by AI teachers and classmates that can speak and draw on a whiteboard in real time.

The skills mirror that shape: the openmaic skill is a guided SOP for setting up, generating and extending OpenMAIC, and the agent-runtime skills encode distinct teaching styles such as lecture, workshop, deep-interactive, Feynman learning, social-emotional learning and K-12 core-literacy planning. The README notes twenty-four built-in skills, and the index also carries a long tail of PBL micro-skills at 3 installs each.

## Installation

The README installs the openmaic skill through ClawHub:

```bash
clawhub install openmaic
```

Or import the skills/openmaic/ folder from the repo into Codex, DeepSeek, WorkBuddy or another workbench. To install through skills.sh, use the generic skills.sh installer form:

```bash
npx skills add thu-maic/openmaic --skill openmaic -g
```

To self-host the platform (Node.js 22, pnpm 10 and PostgreSQL 16 required):

```bash
git clone https://github.com/thu-maic/openmaic
cd openmaic
pnpm install
pnpm db:up
pnpm dev
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openmaic | 334 | Guided setup, classroom generation and extension of OpenMAIC and its @openmaic SDK. |

The remaining 37 indexed listings range from 3 to 50 installs.

## Why This Matters for Hermes Agents

The skill set turns a generic agent into a teaching system with a defined pedagogy. The openmaic skill walks the agent through hosted or self-hosted setup, provider keys, classroom generation and secondary development on the @openmaic SDK, so an agent can stand up a whole classroom rather than just write lesson text. The agent-runtime skills give the agent named styles to route into: lecture-style for systematic explanation, workshop-style for hands-on tasks, deep-interactive for manipulable simulations, and Feynman learning for teach-back. The PBL micro-skills decompose project-based learning into plan, code, check and recap steps, which is a clean example of a scoped agent workflow. The caveat is trust, the openmaic listing carries a Snyk Fail, and self-hosting needs a real Node and PostgreSQL stack, so review before production use.

## Usage

| You say | What happens |
|---|---|
| Generate a classroom from this topic | The openmaic skill submits an async generation job and polls until the classroom is ready. |
| Teach this concept by having me explain it | feynman-learning runs the explain, gap-find and rebuild cycle. |
| Make this lesson hands-on | workshop-style loads exercise-driven pages with a closing project. |
| Build an explorable simulation of this mechanism | deep-interactive plans simulations, diagrams and code the learner manipulates. |
| Give me a masterclass on this subject | lecture-style loads slide-driven narration with rare, deliberate checkpoints. |
| Add emotional and collaboration goals to this lesson | social-emotional-learning infuses SEL goals into the subject content. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/thu-maic/openmaic/main/skills/openmaic/SKILL.md | head -20
```

The SKILL.md fetch returned HTTP 200. After install, confirm the skill landed with:

```bash
ls ~/.claude/skills | grep openmaic
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openmaic | Pass | Pass | Fail |
| k12-core-literacy-planning | Pass | Pass | Pass |
| feynman-learning | Pass | Pass | Pass |
| deep-interactive | Pass | Pass | Pass |
| social-emotional-learning | Pass | Pass | Pass |
| lecture-style | Pass | Pass | Pass |
| learning-to-learn | Pass | Pass | Pass |
| workshop-style | Pass | Pass | Pass |

All 8 sampled listings carry real verdicts; openmaic is the only sampled skill with a Fail (Snyk). 8 of 38 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-10: 1,319 combined installs across 38 indexed listings; 46,637 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- The openmaic listing carries a Fail from Snyk in the sampled verdicts, so review it before unattended use.
- The 37 below-threshold listings are the 24 built-in teaching-style skills plus a PBL tail, eleven of which sit at 3 installs each.
- The repository bundles workspace packages with their own licenses, such as mathml2omml under LGPL-3.0-or-later and pptxgenjs under MIT.
- Self-hosting needs Node.js 22, pnpm 10 and PostgreSQL 16, so the skills are not a lightweight install.

## Related

- [Canvas LMS MCP - Teaching Operations Skills Setup](/hermes/skills/catalog/vishalsachdev-canvas-mcp-setup)
- [Academic Skills - Research and Paper Workflow](/hermes/skills/catalog/crazymsn-academic-skills-setup)
- [Hermes Agent Self-Evolution - Auto-Learning Skill Framework](/hermes/skills/catalog/hermes-agent-self-evolution-setup)
- [Alethe Orchestrate - Multi-Agent Orchestration Skill Setup](/hermes/skills/catalog/alethe-orchestrate-skill-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load the openmaic skill first; it is the setup and generation router for everything else.
- Use hosted mode with an access code from open.maic.chat before committing to a self-hosted stack.
- Route into a named teaching style instead of asking for generic lesson content, lecture-style, workshop-style or deep-interactive.
- Export classrooms to PPTX or offline HTML to share the result without the platform.
- Review the Snyk Fail on the openmaic listing before wiring it into automated classroom generation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
