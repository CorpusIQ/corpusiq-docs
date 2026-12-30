---
title: "Yahyabedirhan Skills - Effort and Design Suite Setup"
description: "yahyabedirhan/skills: 2.8K combined installs across 40 listings; personal agent skills for effort workflow, design, communication and machine setup."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yahyabedirhan-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "effort workflow", "system design", "agent setup"]
---

# Yahyabedirhan Skills - Setup Guide

**Source:** [yahyabedirhan/skills](https://www.skills.sh/yahyabedirhan/skills) via skills.sh - 2.8K combined installs across 40 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-12-20, one skill per top-level folder (`skills/<name>/SKILL.md` with references and agents), 228 files.
**Category:** Agent workflow and delivery (effort workflow, design frameworks, communication style, agent setup, daily workflows)
**Quality Tier:** 🟠 Orange. 20 of 40 sampled skills, 3 scanners each: 45 Pass, 13 Warn, 2 Fail.

yahyabedirhan/skills is a personal collection of agent skills the maintainer uses across projects, mixing skills written in the repository with forks of upstream skills such as mattpocock/skills and humanlayer/skills, each fork recorded in FORKS.md. The suite is organized into five families: effort workflow, design frameworks, communication style, agent setup, and daily workflows. Skills in the same family name each other, so they are meant to be installed together.

The suite covers taking a feature from idea to merged pull request, designing code and systems through delivery frameworks, controlling how an agent explains its work, and setting up and auditing what agents run with. The design skills adapt Hello Interview's low-level and system design lessons.

## Installation

Install one skill by name with the skills CLI:

```bash
npx skills add yahyabedirhan/skills -s <skill-name>
```

Leave out `-s` to pick from a list, and add `-g` to install for your user rather than the current project. For example `-s to-pr`, `-s system-design` or `-s wispr-flow-dictionary`.

Some skills are also Claude Code plugins from this repository's marketplace:

```bash
claude plugin marketplace add yahyabedirhan/skills
claude plugin install effort-workflow@yahyabedirhan-skills
claude plugin install system-design@yahyabedirhan-skills
```

Install a skill one way or the other, not both. A skill installed both ways loads twice in Claude Code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| set-up-machine | 118 | Set up or audit a machine's agent harnesses from one rule table, shared global instructions and per-harness rules. |
| set-up-project | 96 | Set up or audit a project for coding agents: AGENTS.md, issue tracker, triage labels and release lifecycle. |
| maintain-environment | 96 | Change what agents run with (rules, instructions, skills) through npx skills and carry it to every harness. |
| orchestrate-effort | 92 | Build an effort from its spec and tickets through delegate agents and open a pull request. |
| low-level-design | 91 | Design or explain code at the module, class, file and folder level through a delivery framework. |
| settle-session | 90 | Settle a session by saving its work, recording what remains and freeing merged worktrees. |
| orchestrating | 89 | Carry an effort from idea to merged pull request as the one contact, delegating the build. |
| wispr-flow-dictionary | 88 | Tune the Wispr Flow dictation dictionary from real history with a local CLI. |
| to-pr | 88 | Open a pull request or rewrite its description with a one-sentence why and reviewer notes. |
| system-design | 88 | Design or explain systems at the service, data store, API and scale level. |
| to-tickets | 88 | Break a plan or spec into tracer-bullet tickets with blocking edges, published to the tracker. |
| to-spec | 88 | Turn the current conversation into a spec and publish it to the project issue tracker. |
| treehouse | 87 | Lease, list, return and destroy git worktrees from a pre-warmed pool. |
| settle-effort | 87 | Settle an effort once its pull request may merge, running the post-merge follow-ups. |
| email | 87 | Read, search and tidy mail through the Spark CLI and Gmail connector, keeping drafts in chat. |
| orchestrate-with-handoff | 86 | Pick up an effort from a handoff document and orchestrate it to a pull request. |

The remaining 24 indexed listings range from 1 to 85 installs.

## Why This Matters for Hermes Agents

This suite packages a complete software delivery loop as small, named skills, so a Hermes agent gets a repeatable path from idea to merged pull request instead of improvising one per project. The effort-workflow family hands work from a thinking session to a fresh build agent, with handoff documents and settle steps that close the loop, which matters for builders who run many small efforts and want a consistent record of each one.

The agent-setup family is the other half: set-up-machine and set-up-project write the same rule table, global instructions and harness files across Claude Code, Codex, opencode, Grok and Pi, so the safety rails are declared once and enforced everywhere. maintain-environment carries any later change from its source to every install.

The design skills separate concerns cleanly: low-level-design for modules and classes, system-design for services and scale, cli-design for command-line interfaces. Each runs through a delivery framework that starts simple and adds only what a requirement proves necessary.

For a Hermes agent that talks to users, the communication and daily-workflow skills matter too: show-me explains the current topic visually, and email plus calendar read mail and free time without ever sending or writing, which keeps everyday tasks safe.

## Usage

| You say | What happens |
|---|---|
| "Set up this machine for my coding agents" | Loads set-up-machine and writes the rule table and harness files, then audits on a rerun. |
| "Open a PR for this change" | Loads to-pr and writes a description with a one-sentence why and a visual change outline. |
| "Turn this conversation into a spec" | Loads to-spec and publishes the synthesized spec to the project tracker. |
| "Break this spec into tickets" | Loads to-tickets and writes tracer-bullet tickets with their blocking edges. |
| "Settle this session" | Loads settle-session, saves the work and frees clean merged worktrees. |
| "Design the system for this feature" | Loads system-design and works through the delivery framework. |
| "What did dictation mishear this week" | Loads wispr-flow-dictionary and fixes the dictionary from real dictation history. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yahyabedirhan/skills/main/skills/to-pr/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/yahyabedirhan/skills/main/skills/set-up-machine/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| set-up-machine | Fail | Pass | Fail |
| set-up-project | Pass | Pass | Warn |
| maintain-environment | Pass | Pass | Warn |
| orchestrate-effort | Pass | Pass | Warn |
| low-level-design | Pass | Pass | Pass |
| settle-session | Pass | Pass | Pass |
| orchestrating | Pass | Pass | Warn |
| wispr-flow-dictionary | Warn | Pass | Pass |
| to-pr | Pass | Pass | Warn |
| system-design | Pass | Pass | Warn |
| to-tickets | Pass | Pass | Warn |
| to-spec | Pass | Pass | Pass |
| treehouse | Pass | Pass | Warn |
| settle-effort | Pass | Pass | Warn |
| email | Pass | Pass | Warn |
| orchestrate-with-handoff | Pass | Pass | Pass |
| init-effort | Pass | Pass | Pass |
| handover-to-herdr | Pass | Pass | Warn |
| handoff | Pass | Pass | Pass |
| implement | Pass | Pass | Warn |

The sample covers 20 of 40 indexed listings, with 45 Pass, 13 Warn and 2 Fail across the three scanners. The two Fail cells land on set-up-machine, on the Gen Agent Trust Hub and Snyk scanners. The other 20 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-29: 2,776 combined installs across 40 indexed listings; 4 GitHub stars; MIT; last pushed 2026-12-20. Counts drift over time.
- Only 20 of the 40 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The install index outruns the tree: seven indexed listings (init-effort, orchestrate-with-herdr, make-explainer, init-effort-with-herdr, close-effort, wispr-flow, maintain-skills) carry install counts but have no skills/<name>/SKILL.md in the current tree.
- Several skills are forks of upstream skills (mattpocock/skills, humanlayer/skills); their per-fork changes and third-party licenses live in FORKS.md, not in this guide.
- set-up-machine wires a hook to its installed path, so install it through npx skills rather than a plugin; a plugin update would move the path.

## Related

- [Dot Agent Skills - Coding Agent Workflow Setup](/hermes/skills/catalog/siviter-xyz-dot-agent-setup)
- [Solatis Claude Config - Claude Code Workflow Setup](/hermes/skills/catalog/solatis-claude-config-setup)
- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)
- [DesignSkills - Design Thinking for Agents Setup](/hermes/skills/catalog/abhsin-designskills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a family together rather than one skill at a time; skills in the same family name each other.
- Pick one install path per skill: npx skills or the Claude Code plugin, never both, or the skill loads twice.
- Use `-g` for a user-level install so the skill is available in every project.
- Ask for the outcome, not the skill name; the agent picks the right skill from its description.
- Read a skill's docs/decisions entry before changing it; each decision records why the skill is shaped the way it is.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
