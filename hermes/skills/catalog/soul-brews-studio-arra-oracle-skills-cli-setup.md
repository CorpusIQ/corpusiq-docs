---
title: "Arra Oracle Skills CLI - Oracle Skills Suite Setup"
description: "soul-brews-studio/arra-oracle-skills-cli: 3.9K combined installs across 88 listings; session memory, codebase reading and oracle rituals for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/soul-brews-studio-arra-oracle-skills-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "session memory", "codebase reading", "oracle rituals"]
---

# Arra Oracle Skills CLI - Setup Guide

**Source:** [soul-brews-studio/arra-oracle-skills-cli](https://www.skills.sh/soul-brews-studio/arra-oracle-skills-cli) via skills.sh - 3.9K combined installs across 88 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 133 stars, MIT license, `alpha` branch, last pushed 2026-12-24, one skill per top-level folder (`skills/<name>/SKILL.md`) with vault skills under `src/skills/<name>/SKILL.md`, 296 files.
**Category:** Session memory, codebase reading and oracle rituals for AI coding agents
**Quality Tier:** 🟠 Orange. 20 of 88 sampled skills, 3 scanners each: 41 Pass, 10 Warn, 9 Fail.

Soul Brews Studio (Nat Weerawan) publishes arra-oracle-skills-cli, a shelf of agent skills written for Claude Code and portable to anything that reads the Agent Skills format. The skills cover session memory, codebase reading, and the rituals an "oracle" runs on itself. The README counts 29 skills while skills.sh indexes 88 listings; installs run through Vercel's skills CLI or the repo's own `arra-oracle-skills` binary.

The suite is notable for its install hygiene: a single `--all` install links one skill store into many agent directories, and a lockfile at `~/.agents/.skill-lock.json` is what makes list, update and remove work. Profiles (`minimal`, `standard`, `full`, `lab`) let one flag install a whole set, and the repo is tested against the `npx skills` path on every push.

## Installation

Install everything with the skills CLI, or pick named skills:

```bash
npx skills add Soul-Brews-Studio/arra-oracle-skills-cli
npx skills add Soul-Brews-Studio/arra-oracle-skills-cli -l
npx skills add Soul-Brews-Studio/arra-oracle-skills-cli -g -s recap -s rrr -s trace
```

With no flags the command lists what is there and asks which skills and which agents you want. Add `-g` for user-level installs, `-a claude-code` to target one agent, and `--all` for everything. After install, `npx skills ls -g` lists, `npx skills update` refreshes, and `npx skills remove <name>` takes one away.

In Claude Code you can use the plugin instead of the terminal:

```
/plugin marketplace add Soul-Brews-Studio/arra-oracle-skills-cli
/plugin install oracle-skills@oracle-skills
```

The repo's own CLI covers the agents Vercel's does not reach, and adds profiles:

```bash
bunx --bun github:Soul-Brews-Studio/arra-oracle-skills-cli#alpha install -g -y -p full
```

Use `npx skills` unless you need something it lacks; it is the path the repo tests on every push.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| oracle-family-scan | 211 | Oracle Family Registry: the index of all known Oracles (800+ and growing). |
| recap | 152 | Session orientation and awareness. |
| forward | 149 | Hand off the current session to the next one. |
| rrr | 148 | Create a session retrospective with an AI diary and reusable lessons. |
| project | 120 | Clone and track external repos. |
| learn | 96 | Explore a codebase with parallel Haiku agents: clone, read and document. |
| oracle-prism | 95 | Multi-perspective analysis. |
| resonance | 95 | Capture a resonance moment when something clicks or feels right. |
| philosophy | 95 | Display Oracle philosophy. |
| where-we-are | 94 | Session awareness, an alias for a mid-session check of topic, timeline and pending items. |
| trace | 94 | Find projects, code and knowledge across git history, repos, docs and Oracle. |
| dig | 94 | Mine Claude Code sessions: timeline, gaps, repo attribution and session history. |
| bampenpien | 94 | Diligent practice: a guided conversation about doing hard things without knowing why. |
| oracle-cheatsheet | 93 | Generate a copy-paste cheat sheet from the current session. |
| who-are-you | 93 | Show current AI identity, model info, session stats and Oracle philosophy. |
| psi | 93 | Attach a code repo's psi vault to a caretaker oracle. |
| incubate | 93 | Clone or create repos for active development. |
| go | 93 | Manage Oracle skills: list, install, remove, find, switch profiles and update. |
| feel | 93 | Capture how the system feels: energy, momentum, burnout and breakthrough. |
| create-shortcut | 93 | Create local skills as shortcuts, making real commands in .claude/skills. |
| bud | 93 | Create a new oracle via maw bud. |
| awaken | 93 | Guided Oracle birth and awakening ritual. |
| about-oracle | 93 | What is Oracle. |

The remaining 65 indexed listings range from 1 to 91 installs.

## Why This Matters for Hermes Agents

Session continuity is the hardest thing to hand to an agent, and this shelf turns it into small, task-scoped skills. A Hermes agent can mine past sessions with dig, orient a new session with recap, and hand off cleanly with forward, so context survives between runs instead of being rebuilt from scratch.

Codebase work gets the same treatment: learn reads a repo with parallel agents, trace finds projects across git history, and find-root-cause chases a bug to its origin. Each skill names its trigger words in third person, so the agent routes to the right one without the user naming it.

The oracle rituals (awaken, bud, psi, soul) give builders a memory model for their own agents, while the toolkit skills (go, create-shortcut, oracle-cheatsheet) keep the shelf itself manageable. Profiles make the whole thing one flag, which matters for builders who install on several agents at once.

## Usage

| You say | What happens |
|---|---|
| "What did I work on this week?" | Loads dig and mines session history for a timeline. |
| "Hand this session over to the next one" | Loads forward and writes a handoff for the next session. |
| "Run a retrospective on this session" | Loads rrr and writes an AI diary with reusable lessons. |
| "Explore this repo I just shared" | Loads learn and reads it with parallel agents. |
| "Where does this project live?" | Loads trace and searches git history, repos and docs. |
| "Make a shortcut for my deploy command" | Loads create-shortcut and writes a slash command. |

## Verification

Confirm two skill files exist on the `alpha` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Soul-Brews-Studio/arra-oracle-skills-cli/alpha/skills/dig/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Soul-Brews-Studio/arra-oracle-skills-cli/alpha/skills/go/SKILL.md | head -8
```

After installing, check the skill landed in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| oracle-family-scan | Fail | Pass | Fail |
| recap | Pass | Pass | Warn |
| forward | Pass | Pass | Warn |
| rrr | Pass | Pass | Warn |
| project | Pass | Pass | Fail |
| learn | Pass | Pass | Warn |
| oracle-prism | Pass | Pass | Warn |
| resonance | Pass | Pass | Warn |
| philosophy | Pass | Pass | Pass |
| where-we-are | Pass | Pass | Warn |
| trace | Pass | Pass | Fail |
| dig | Pass | Pass | Pass |
| bampenpien | Pass | Pass | Pass |
| oracle-cheatsheet | Pass | Pass | Fail |
| who-are-you | Pass | Pass | Pass |
| psi | Pass | Pass | Warn |
| incubate | Pass | Warn | Fail |
| go | Pass | Pass | Fail |
| feel | Pass | Pass | Fail |
| create-shortcut | Warn | Pass | Fail |

The sample covers 20 of 88 indexed listings, with 41 Pass, 10 Warn and 9 Fail across the three scanners. Several Fail cells land in Snyk, and oracle-family-scan carries a Fail in Gen Agent Trust Hub and Snyk. The other 68 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-24: 3,921 combined installs across 88 indexed listings; 133 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- Only 20 of the 88 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- skills.sh indexes 88 listings while the README counts 29 skills, so the exact catalog size differs by source.
- Everything targets the `alpha` branch; `main` is dead, so keep `alpha` in any raw URL.
- The repo's own binary carries a frozen copy of the skills, so update by re-running the GitHub command rather than through an installed binary.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [BMAD Labs Skills - Architecture and Delivery Toolkit](/hermes/skills/catalog/bmad-labs-skills-setup)
- [Claude Code Harness - Plan Work Review Setup](/hermes/skills/catalog/chachamaru127-claude-code-harness-setup)
- [Claude Code Skills - Agentic Coding & Skill](/hermes/skills/catalog/claude-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `-s`; a full `--all` write links into many agent directories at once.
- Use `npx skills` unless you need profiles or the agents it does not reach.
- Pick a group from the README (Session, Code, Thinking, Oracle, Toolkit) rather than the whole shelf.
- Ask for the result, not the skill name, so the agent picks the right skill from its description.
- Pass `-g` for global installs; `ls` and `remove` default to project scope and will report nothing otherwise.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
