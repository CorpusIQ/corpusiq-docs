---
title: "cc-foundry - Claude Code Discipline Skills Setup"
description: "xobotyi/cc-foundry: 1.0K combined installs across 74 listings; Claude Code plugins for coding, commit, planning and writing discipline."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xobotyi-cc-foundry-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "coding discipline", "developer workflow"]
---

# cc-foundry - Setup Guide

**Source:** [xobotyi/cc-foundry](https://www.skills.sh/xobotyi/cc-foundry) via skills.sh - 1.0K combined installs across 74 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 25 stars, MIT license, `master` branch, last pushed 2026-12-26, skills under `plugins/<plugin>/skills/<name>/SKILL.md` plus `.claude/skills/release/SKILL.md`, 664 files.
**Category:** Claude Code plugins for coding, commit, planning and writing discipline
**Quality Tier:** 🟡 Yellow. 20 of 74 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

xobotyi/cc-foundry is a set of Claude Code plugins the author works with every day, made public. It packages a working discipline (how Claude codes, commits, plans and writes) plus language and platform knowledge for Go, JavaScript, TypeScript, PHP, Python, Rust, frontend, backend, Grafana, CLI and infrastructure work.

The rules come with their reasons, and the repository is developed using its own plugins, so it doubles as a sample of what they produce. Skills are plain folders with a `SKILL.md` and references, so most adapt to other agents with little work; the few whose subject is Claude Code itself (claude-md, output-style-engineering) are the exceptions.

## Installation

Install through the Claude Code plugin marketplace. Each command adds the marketplace the first time it runs:

```text
/plugin install the-coder --marketplace xobotyi/cc-foundry
/plugin install git-commit --marketplace xobotyi/cc-foundry
/plugin install skill-enforcer --marketplace xobotyi/cc-foundry
/plugin install golang --marketplace xobotyi/cc-foundry
```

Swap `golang` for your language. The README carries no `npx skills add` line; `npx skills add xobotyi/cc-foundry` is the skills.sh listing command. From the shell, `claude plugin update <plugin-name>@foundry` updates one plugin.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| phpunit | 365 | PHPUnit testing framework conventions: class-based tests, config, data providers, mocking and assertions. |
| bun | 15 | Write and review Bun: the Bun-native API surface, HTTP server, file I/O, shell, bun:test and the package manager. |
| skill-engineering | 14 | Author and maintain Agent Skills: routing metadata, body content, references, evaluation and distribution. |
| prompt-engineering | 14 | Write and debug instruction text on any surface, from requests to CLAUDE.md and tool descriptions. |
| output-style-engineering | 14 | Design and maintain Claude Code output styles: mechanism, frontmatter, role, voice and rules. |
| php | 13 | PHP language conventions, modern idioms and the type system. |
| javascript | 13 | JavaScript language conventions that hold agent output to the baseline the project declares. |
| vue | 12 | Vue 3 conventions: Composition API, SFC structure, reactivity, composables and TypeScript. |
| subagent-engineering | 12 | Design and maintain Claude Code subagents: delegation, frontmatter and system prompt. |
| react | 12 | React component discipline: pure components, minimal state and effects as escape hatches. |
| nodejs | 12 | Write and review Node.js: modules, streams, event loop, permissions and node:test. |
| golang | 12 | Go conventions, error handling, interfaces, generics, concurrency and testing. |
| css | 12 | CSS conventions, layout systems and modern patterns through low specificity. |
| claude-md | 12 | Write and maintain CLAUDE.md and .claude/rules/ files, layer by layer. |
| ansible | 12 | Write, review and run Ansible, from the pinned core line to what ansible-lint and Molecule prove. |
| accessibility | 12 | Web accessibility discipline: semantic HTML first, ARIA only when needed, keyboard access always. |

The remaining 58 indexed listings range from 1 to 11 installs.

## Why This Matters for Hermes Agents

The suite targets failure modes that are invisible until they cost you: Claude skipping the skill that holds the answer, committing an hour of work as one unit, writing JavaScript from twenty years of the language at once, or resuming after a break as though nothing changed. Each plugin targets one such failure, and some are measured, not asserted.

The discipline rules apply directly to Hermes agents too. The git-commit skill splits a diff into the smallest working units and audits message bodies against the staged diff; the draft pipeline moves an idea through gates before work starts. Both translate cleanly to any agent that reads a rules file.

For builders, the language plugins are the highest-leverage piece: they pin each language to the version the project declares and ship a crate or package shortlist, which is exactly the context a general model gets wrong. The infrastructure and Grafana skills add the same discipline to domains where insecure defaults are the norm.

## Usage

| You say | What happens |
|---|---|
| "Split my hour of work into commits" | Loads the git-commit plugin and the commit skill splits the diff into smallest working units with audited messages. |
| "Set up a Go project" | Loads golang and applies conventions, error handling, interfaces and testing for the module's Go version. |
| "Write Vue components" | Loads vue and applies Vue 3 conventions, Composition API and SFC structure. |
| "Plan work before anyone builds" | Loads draft and moves an idea through Discovery, Research, Alignment, Frame and Tasks gates. |
| "Keep my sessions aware of time" | Loads wall-clock and injects the wall clock and elapsed time into the prompt. |
| "Make my corrections stick" | Loads the-workflow and debrief turns corrections into rules the agent reads next time. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xobotyi/cc-foundry/master/plugins/php/skills/phpunit/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/xobotyi/cc-foundry/master/plugins/the-coder/skills/coding/SKILL.md | head -8
```

After installing, check the plugin is enabled in the agent's session and read the skill's SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| phpunit | Pass | Pass | Pass |
| bun | Pass | Pass | Pass |
| skill-engineering | Pass | Pass | Warn |
| prompt-engineering | Pass | Pass | Pass |
| output-style-engineering | Pass | Pass | Warn |
| php | Pass | Pass | Pass |
| javascript | Pass | Pass | Pass |
| vue | Pass | Pass | Pass |
| subagent-engineering | Pass | Pass | Warn |
| react | Pass | Pass | Pass |
| nodejs | Pass | Pass | Warn |
| golang | Pass | Pass | Pass |
| css | Pass | Pass | Pass |
| claude-md | Pass | Pass | Pass |
| ansible | Pass | Pass | Pass |
| accessibility | Pass | Pass | Pass |
| typescript | Pass | Pass | Pass |
| tailwindcss | Pass | Pass | Pass |
| promql | Pass | Pass | Pass |
| prometheus | Pass | Pass | Pass |

The sample covers 20 of 74 indexed listings: 56 Pass, 4 Warn and 0 Fail across the three scanners. All four Warn cells are Snyk (skill-engineering, output-style-engineering, subagent-engineering, nodejs); there are no Fail cells. The other 54 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-27: 1,022 combined installs across 74 indexed listings; 25 GitHub stars; MIT; last pushed 2026-12-26. Counts drift over time.
- Only 20 of the 74 listings carry a sampled security verdict above; the rest are unreviewed here.
- The hooks, output styles, status line and language-server configs work only in Claude Code; most skills adapt to other agents with little work, except the few whose subject is Claude Code itself.
- The README installs through the Claude Code plugin marketplace and carries no `npx skills add` command.
- The repository branch is `master`, not `main`.

## Related

- [Spatie Guidelines - Laravel and PHP Standards](/hermes/skills/catalog/spatie-guidelines-skills-setup)
- [19 Matt Pocock TypeScript Skills for Hermes Agent](/hermes/skills/catalog/mattpocock-skills-setup)
- [FaasJS Skills - Full-Stack TypeScript Conventions Setup](/hermes/skills/catalog/faasjs-faasjs-setup)
- [TypeScript Style Guide Skills - Setup Guide](/hermes/skills/catalog/mkosir-typescript-style-guide-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the plugins that match your work (the-coder, git-commit, skill-enforcer plus your language) rather than the whole marketplace.
- Turn on auto-update from the Marketplaces tab; plugins do not update in the background by default.
- The repository is developed with its own plugins, so its commit log and settings double as examples.
- Adapt a skill to another agent by pointing it at that agent's rules file instead of CLAUDE.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
