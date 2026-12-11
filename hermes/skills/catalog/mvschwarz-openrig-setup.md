---
title: "OpenRig - Multi-Agent Rig Orchestration Setup"
description: "mvschwarz/openrig: 2.0K combined installs; define and run persistent teams of Claude Code, Codex and Pi coding agents from YAML rig specs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mvschwarz-openrig-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "claude code", "codex", "orchestration", "agent teams"]
---

# OpenRig - Setup Guide

**Source:** [mvschwarz/openrig](https://www.skills.sh/mvschwarz/openrig) via skills.sh - 2.0K combined installs across 38 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [mvschwarz/openrig](https://github.com/mvschwarz/openrig), 9,078 stars, Apache-2.0, branch main, last pushed 2026-12-11, not archived. The rigs skill lives at skills/rigs/SKILL.md; canonical copies of the core, PM and process skills sit under skills/_canonical/, and bundled copies ship inside the daemon's assets and specs directories for the CLI and its plugins.

**Category:** Multi-agent orchestration: define and run a persistent network of Claude Code, Codex and Pi coding agents from YAML rig and agent specs.

**Quality Tier:** 🟠 Community. Ten of 38 listings sampled; rigs and openrig-herdr each carry a Snyk Fail, so the suite is Orange even though Gen Agent Trust Hub and Socket Pass on every sampled skill.

OpenRig turns a pile of terminal sessions into a persistent, organized team of coding agents. You define the team in YAML (a rig spec of agents, each with a role, model, permissions and guidance), boot it with one command, and talk to a lead agent about the outcome you want; it coordinates specialists across teams and brings back results and the decisions that need your attention. The rigs skill is the entry point: it has your agent tell you what it will run and change before it does, install OpenRig, open the OpenRig view, and hand your goal to OpenRig's operator.

Around that entry skill sits a full operating system. openrig-skills covers life inside a running rig (fleet recovery, seat handover, watchdog wakes, in-rig upgrades), openrig-architect authors new rig and agent specs, openrig-herdr and openrig-cmux render fleet terminals as interactive tiles, and a set of process skills (verification-before-completion, specification-system, plan-review, human-in-the-loop) encodes the discipline the team follows. The install counts are heavily skewed: rigs leads at 1,253 while the next skill, openrig-skills, sits at 29.

## Installation

Two routes from the README: add the rigs skill to your agent and let it drive, or install the CLI directly.

```bash
npx skills add https://github.com/mvschwarz/openrig/tree/v0.7.31/skills/rigs --skill rigs --agent claude-code
```

Swap --agent codex or --agent pi for the other harnesses; the pi target installs to .agents/skills, which OMP reads. This pin installs the shared skill only.

```bash
curl -fsSL https://raw.githubusercontent.com/mvschwarz/openrig/v0.7.31/scripts/install.sh | sh
```

For a step-by-step route, install the CLI with npm install -g @openrig/cli and preview the broader setup with rig setup --dry-run before applying rig setup. You need Node.js 22 (22.14.0 or newer) or 24, tmux, macOS or Linux (WSL2 on Windows), and Claude Code or Codex signed in.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| rigs | 1,253 | Installing, starting and updating OpenRig from your own session; attaching to a team, opening the TUI or operator, and handing a goal to the operator. |
| openrig-skills | 29 | Operating a running rig from inside it: fleet recovery, seat handover, watchdog wakes, cross-host reach and in-rig upgrades. |
| ui-mockup | 26 | Creating UI mockups at three fidelity levels: ASCII wireframes, standalone HTML mockups, and live prototypes. |
| openrig-herdr | 21 | Opening OpenRig fleet terminals as a herdr wall of live interactive agent tiles, with read-only cross-rig views. |
| openrig-architect | 21 | Designing multi-agent topologies: authoring RigSpec and AgentSpec files and startup content for new rigs. |
| developing-openrig | 21 | Changing OpenRig's own source in a clone: locating the owning file, choosing tests, and preparing pull requests. |
| openrig-upgrade | 20 | Preparing and performing an OpenRig CLI or daemon upgrade while preserving live seats and local work. |
| openrig-cmux | 20 | Opening OpenRig fleet terminals into cmux as live agent tiles. |
| verification-before-completion | 20 | Checking work is actually complete before claiming it done, fixed or passing, and before commits or pull requests. |
| specification-system | 20 | Authoring rig, agent and workflow specs, with the four failure modes and the validation-vs-runtime-realization distinction. |
| rig-bundles-and-shareable-artifacts | 20 | Creating rig bundles and shareable artifacts. |
| plan-review | 20 | Reviewing implementation plans before work proceeds. |
| human-in-the-loop | 20 | Keeping a human in the loop at decisions that need approval. |
| exec-summary | 20 | Producing executive summaries of work. |

The remaining 24 indexed listings range from 4 to 19 installs; they cover the in-rig operating skills (watchdog, rig-lifecycle, test-driven-development, systematic-debugging), the team roles (review-team, requirements-writer, oversight-team, orchestration-team, development-team) and supporting skills such as agent-browser, context-engineering, office-hours, frontend-design, backlog-capture and agent-starters.

## Why This Matters for Hermes Agents

For a builder, OpenRig solves the coordination problem that coding agents otherwise leave you with: a pile of independent terminal sessions, each with its own context, that you have to herd by hand. Instead you declare the team once in YAML and talk to a lead agent, which routes work to specialists and surfaces only the decisions that need you. The skill boundary is what makes it usable: rigs handles setup and re-attaching to a team, while openrig-skills handles life inside a running rig, so an agent is never guessing which half of the system it is operating. The discipline skills (verification-before-completion, specification-system, plan-review, human-in-the-loop) are worth lifting even if you never run a rig, because they encode the checks that keep an agent from claiming work done before it is. The main caveat is the security posture: two sampled skills carry a Snyk Fail and the kernel's default permissions are broad, so review the verdicts and the permission policy before giving it a project.

## Usage

| You say | What happens |
|---|---|
| Set up OpenRig for this repo | The rigs skill walks through installing OpenRig, opening the view and handing the goal to the operator. |
| Bring my team back | The rigs skill re-attaches to the stopped team and resumes its seats. |
| Open my rigs as a wall of tiles | openrig-herdr renders the fleet into live interactive agent tiles. |
| Design a new agent team | openrig-architect authors the RigSpec and AgentSpec files for a new topology. |
| Something broke inside the rig | openrig-skills picks the right skill for recovery, handover or a watchdog wake. |
| Upgrade OpenRig without losing my seats | openrig-upgrade upgrades the CLI or daemon while preserving live seats. |
| Make sure this is actually done | verification-before-completion checks the work before it claims completion. |

## Verification

```bash
npx skills add mvschwarz/openrig
curl -sL https://raw.githubusercontent.com/mvschwarz/openrig/main/skills/rigs/SKILL.md | head -12
npx skills list
```

The raw SKILL.md path returns 200 (probed 2026-12-11). After installing, the rigs skill loads with /rigs in Claude Code, $rigs in Codex, or /skill:rigs in OMP.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| rigs | Pass | Pass | Fail |
| openrig-skills | Pass | Pass | Pass |
| ui-mockup | Pass | Pass | Pass |
| openrig-herdr | Pass | Pass | Fail |
| openrig-architect | Pass | Pass | Pass |
| developing-openrig | Pass | Pass | Pass |
| openrig-upgrade | Pass | Pass | Warn |
| openrig-cmux | Pass | Pass | Pass |
| verification-before-completion | Pass | Pass | Pass |
| specification-system | Pass | Pass | Pass |

Ten of 38 listings were sampled. The two Snyk Fails are rigs and openrig-herdr; openrig-upgrade carries a Snyk Warn; the remaining seven sampled skills Pass all three auditors.

## Limitations

- Snapshot data, verified December 11, 2026: 1,968 combined installs across 38 indexed listings; 9,078 GitHub stars; Apache-2.0; last pushed 2026-12-11. Counts drift over time.
- Only 10 of 38 listings were sampled for security verdicts; the other 28 are unverified.
- Two sampled skills carry a Snyk Fail (rigs and openrig-herdr); review those reports before production use.
- Setup is not passive: it writes an OpenRig block to ~/.tmux.conf, may install tmux or Herdr, and the kernel's default permissions are broader than a project team's, so back up your config files first.
- It requires Node.js 22 (22.14.0 or newer) or 24, tmux, macOS or Linux (WSL2 on Windows), and a signed-in Claude Code or Codex; OMP alone is not a kernel provider.
- The install index is heavily skewed toward rigs (1,253) while most of the remaining 37 listings sit at 20 or fewer installs.

## Related

- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup/)
- [OpenMAIC Skills - Multi-Agent Interactive Classroom Setup](/hermes/skills/catalog/openmaic-setup/)
- [Alethe Orchestrate - Multi-Agent Orchestration Skill Setup](/hermes/skills/catalog/alethe-orchestrate-skill-setup/)
- [SuperClaude Skills - Claude Code Persona Suite Setup](/hermes/skills/catalog/tony363-superclaude-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the rigs skill for setup and the openrig-skills skill for running a rig; the boundary keeps install-time and in-rig work separate.
- Let the agent drive setup, but read the skill's SKILL.md after the add command; adding it is the first step, not the last.
- Prefer openrig-herdr over openrig-cmux for fleet terminals; cmux is the best-effort provider and herdr is the default, proof-gated one.
- Run the installer with --dry-run first so you see the plan before it changes anything.
- Start with the starter team (a builder and a reviewer for one bounded change) before committing to the seven-agent factory.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
