---
title: "AIBlueprint Skills - Claude Code Configuration Setup"
description: "Setup guide for melvynx/aiblueprint: 2.9K combined installs across 42 listings; a Claude Code and Codex config CLI with security hooks and skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/melvynx-aiblueprint-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "codex", "hooks", "agents"]
---

# AIBlueprint Skills - Setup Guide

**Source:** [melvynx/aiblueprint](https://www.skills.sh/melvynx/aiblueprint) via skills.sh - 2.9K combined installs across 42 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** [melvynx/aiblueprint](https://github.com/melvynx/aiblueprint), 269 stars, no root LICENSE file (the README states MIT), branch `main`, last pushed 2026-12-10, not archived. Skills live under `agents-config/skills/` (fourteen directories) plus `.claude/skills/update-config/` and `fix-on-my-computer` under two scripts subdirectories; a TypeScript CLI sits under `src/` with a web docs site under `web/`.

**Category:** Claude Code and Codex configuration - security hooks, workflow skills, agents, statusline and shell shortcuts.

**Quality Tier:** 🟠 Orange - 53 Pass, 4 Warn and 3 Fail cells across 20 sampled skills; cli fails the Gen Agent Trust Hub and Socket, and oneshot fails the Gen Agent Trust Hub.

melvynx/aiblueprint is the AIBlueprint CLI, a configuration tool for Claude Code and Codex that installs security hooks, reusable workflow skills, a statusline, specialized agents and shell shortcuts from one `npx` command. The README describes it as supercharging Claude Code and Codex with command-validation hooks that block dangerous operations, a lightweight statusline showing Git and session context, and 30+ reusable workflow skills; the skills.sh index carries 42 listings led by apex at 742 installs.

The free configuration installs every directory under `agents-config/skills/` (fourteen skills such as apex, skill-manager, rules-manager and hooks-manager) plus a `.claude/skills/update-config` skill for syncing skills back into the repo. Twenty of the 42 listings were sampled for security, and the sample is mostly clean apart from the cli and oneshot listings, which fail scanners. The repository ships no root LICENSE file even though the README states MIT.

## Installation

The CLI runs without a separate install step; `npx` fetches and runs it:

```bash
# Run setup (interactive, no installation required)
npx aiblueprint-cli@latest agents setup

# Install all features without prompts
npx aiblueprint-cli@latest agents setup --skip
```

Install individual skills directly into `~/.claude/skills/` with the skills CLI:

```bash
# Install all skills
npx skills@latest add melvynx/aiblueprint

# Install a single skill
npx skills add melvynx/aiblueprint --skill app-icon
```

Or install the Claude Code plugin:

```bash
/plugin marketplace add melvynx/aiblueprint
/plugin install aibp-base@AIBlueprint
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| apex | 742 | Adaptive APEX implementation with scoped delegation, durable checkpoints, risk-based tests, review and proof-backed verification for features, bug fixes and migrations. |

The remaining 41 indexed listings range from 1 to 480 installs.

## Why This Matters for Hermes Agents

The value of aiblueprint for a Hermes agent is that it turns agent environment setup into a single command instead of a pile of hand-edited config files. The command-validation hooks block dangerous operations such as rm -rf, privilege escalation and remote execution at write time, which is a stronger guarantee than prompting a model to be careful. The statusline and the shell shortcuts (cc, ccc, cx, cxc) are conveniences, but the hooks and skills are the substance.

The skills encode disciplined engineering workflows: apex runs a scoped implementation loop with durable checkpoints, risk-based tests and proof-backed verification, while rules-manager, hooks-manager and agents-manager turn the agent's own configuration into a maintained artifact rather than ad hoc edits. Because the CLI installs every directory under agents-config/skills/, a Hermes agent receives a coherent, versioned skill set in one step, and update-config can sync skills back into the repository so the configuration itself stays under version control. Treat the security sample with care: cli and oneshot fail scanners, so review them before enabling.

## Usage

| You say | What happens |
|---|---|
| "Set up my Claude Code environment" | The CLI runs `agents setup` and installs hooks, skills, agents and the statusline. |
| "Run this feature with disciplined execution" | apex runs the adaptive APEX loop with delegation, checkpoints, risk-based tests and verification. |
| "Block dangerous commands in my terminal" | Command-validation hooks block rm -rf, privilege escalation and remote execution. |
| "Create or edit my project rules" | rules-manager creates and maintains AGENTS.md and .agents/rules/. |
| "Add a post-edit TypeScript formatting hook" | hooks-manager or `agents add hook post-edit-typescript` wires the hook. |
| "Make sub-agents compete on this task" | arena spins up N sub-agents with strategy cards and runs a single-elimination bracket. |
| "Generate an app icon" | app-icon generates an iOS and Android launcher icon and post-processes it for store specs. |

## Verification

Confirm the skills landed in the agent skills directory after install, then probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls ~/.claude/skills/

curl -s -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/melvynx/aiblueprint/main/agents-config/skills/apex/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| apex | Pass | Pass | Pass |
| app-icon | Pass | Pass | Pass |
| appstore-connect | Pass | Pass | Warn |
| claude-memory | Pass | Pass | Pass |
| cli | Fail | Fail | Warn |
| skill-manager | Pass | Pass | Pass |
| rules-manager | Pass | Pass | Pass |
| grill-me | Pass | Pass | Pass |
| environments-manager | Pass | Warn | Pass |
| audit-memories | Pass | Pass | Pass |
| agents-manager | Pass | Pass | Pass |
| use-style | Pass | Pass | Pass |
| audit-skills | Pass | Pass | Pass |
| hooks-manager | Pass | Pass | Pass |
| arena | Pass | Pass | Pass |
| update-config | Pass | Pass | Pass |
| ultrathink | Pass | Pass | Pass |
| audit-test | Pass | Pass | Pass |
| prompt-creator | Pass | Pass | Pass |
| oneshot | Fail | Pass | Warn |

The sample covers 20 of the 42 indexed listings. Of the 60 cells, 53 are Pass, 4 are Warn and 3 are Fail; the Fail cells sit on cli (Gen Agent Trust Hub and Socket) and oneshot (Gen Agent Trust Hub). The repository also carries no root LICENSE file despite the README stating MIT.

## Limitations

- Snapshot data, verified Dec 12, 2026: 2,887 combined installs across 42 indexed listings; 269 GitHub stars; no root LICENSE file (README states MIT); last pushed 2026-12-10. Counts drift over time.
- The skills.sh index (42 listings) outruns the repository tree, which holds sixteen SKILL.md files; 26 indexed listings such as claude-memory, cli, ultrathink and oneshot have no matching skill directory in the current tree.
- The two Fail listings (cli and oneshot) were sampled for security but have no directory in the current tree, so their verdicts are index-level signals only.
- The CLI targets Claude Code and Codex, and skills install into ~/.claude/skills/, so review before adapting them to another harness.
- The README states MIT but the repository ships no root LICENSE file, so licensing is unconfirmed despite the badge.

## Related

- [Claude Codex Settings - Configs, Plugins and Hooks Setup](/hermes/skills/catalog/claude-codex-settings-setup)
- [Codex Plugin for Claude Code - Setup Guide](/hermes/skills/catalog/openai-codex-plugin-cc-setup)
- [Alleneubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)
- [Custom Plugin Node.js - 12 Skills for Claude Code](/hermes/skills/catalog/custom-plugin-nodejs-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the interactive setup once before `--skip`, so you can review exactly what the CLI changes.
- Use `agents unify` to centralize global skills and agents into `~/.agents` and keep project-local config from drifting.
- Install single skills with `--skill` (for example app-icon or rules-manager) when you only need one.
- Run update-config to sync skills from `~/.claude/skills` back into the repo so your configuration stays versioned.
- Review the cli and oneshot verdicts on skills.sh before enabling them; they are the only Fail cells in the sample.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
