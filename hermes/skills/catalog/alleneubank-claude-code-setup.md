---
title: "Allen Eubank Claude Code - Best-Practices Skills Setup"
description: "alleneubank/claude-code: 16.1K combined installs across 40 listings; per-language best-practices skills, commands, and subagents for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alleneubank-claude-code-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "best practices", "coding agent"]
---

# Allen Eubank Claude Code - Setup Guide

**Source:** [alleneubank/claude-code](https://www.skills.sh/alleneubank/claude-code) via skills.sh - 16.1K combined installs across 40 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [alleneubank/claude-code](https://github.com/alleneubank/claude-code), 49 stars, Apache-2.0, branch main, last pushed 2026-06-24, archived. Skills live under .claude/skills/<name>/SKILL.md and auto-load by file context.

**Category:** Per-language and per-tool best-practices skills for coding agents, plus slash commands, subagents, and plugins for Claude Code.

**Quality Tier:** 🟠 Community. 20 of 40 listings sampled; Gen Agent Trust Hub and Socket both Pass on all 20, Snyk reports 12 Pass, 7 Warn, and 1 Fail (axe-ios-simulator); the repository is archived and ships no active maintenance.

This is a personal Claude Code configuration that doubles as a standalone skill suite. The core value is the `.claude/skills/` directory: one SKILL.md per language or tool that fires automatically when the agent touches the matching file types, so Python edits load Python rules and React edits load React rules without anyone invoking a command. Around that sits the rest of a working setup: slash commands for commit, triage, and handoff; four subagents; a plugin marketplace manifest for a Codex review gate; and an idempotent `install.sh` that symlinks everything into `~/.claude/`.

The skills are the part you can lift into any agent. Each one is a tight, context-triggered playbook (`typescript-best-practices`, `python-best-practices`, `go-best-practices`, `react-best-practices`, and so on) that states the conventions the agent should follow while it is inside files of that type. For an operator assembling a coding agent, this is a clean model to copy: name each skill by the language or tool it governs, put the trigger conditions in the description, and keep the body to the rules that change behavior.

## Installation

The repository ships an idempotent installer rather than a single skill file. Clone it and run the installer, or copy just the skills directory:

```bash
git clone https://github.com/alleneubank/claude-code.git ~/code/claude-code
cd ~/code/claude-code
./install.sh            # symlink runtime assets into ~/.claude/
./install.sh --check    # report drift without changing anything
```

The installer links `CLAUDE.md`, `commands/`, `agents/`, and `.claude/skills/` into `~/claude`, and `codex.json` for the Codex reviewer plugin. To take only the skills, point your agent at the `.claude/skills/` directory or install the collection generically through skills.sh:

```bash
npx skills add alleneubank/claude-code
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| typescript-best-practices | 3,464 | Read and write TypeScript or JavaScript (.ts, .tsx, .js, tsconfig.json) with the repo's conventions. |
| react-best-practices | 3,192 | Read and write React components (.tsx, .jsx). |
| python-best-practices | 2,265 | Python files, pyproject.toml, requirements.txt. |
| web-fetch | 943 | Fetch web pages as clean markdown for docs and articles. |
| nix-best-practices | 577 | Nix flakes, overlays, shell.nix, flake.nix. |
| zig-best-practices | 541 | Zig files, build.zig, build.zig.zon. |
| electrobun-best-practices | 343 | Electrobun desktop apps in TypeScript and their config. |
| tamagui-best-practices | 340 | Tamagui projects and @tamagui imports. |
| go-best-practices | 337 | Go files and go.mod. |
| playwright-best-practices | 332 | Writing and modifying Playwright tests. |
| axe-ios-simulator | 304 | Automating the iOS Simulator, screenshots, and accessibility checks. |
| openai-image-gen | 287 | Generating images from prompts. |
| git-best-practices | 274 | Commits, branches, pull requests, and history rewrites. |
| tilt | 251 | Tilt deployment health, logs, and dev environments. |
| orbstack-best-practices | 250 | OrbStack Linux VMs and Docker on macOS. |
| canton-network-repos | 203 | Canton Network participants, DAML contracts, and Splice apps. |
| atlas-best-practices | 197 | Atlas CLI, schema HCL/SQL, and migration reviews. |
| git-rebase-sync | 194 | Rebase a feature branch onto the latest origin base. |
| testing-best-practices | 188 | Unit, integration, and end-to-end test strategy. |
| e2e | 175 | Running end-to-end tests and fixing flaky failures. |
| op-cli | 163 | 1Password CLI operations. |
| tiltup | 156 | Bringing up a Tilt development environment. |
| ios-device-screenshot | 155 | Capturing iOS device screenshots. |
| extract-transcripts | 121 | Extracting agent session transcripts. |

The remaining 16 skills (spec-best-practices, codex, tmux, git-worktree-tidy, zmx, improve, tmux-processes, specalign, data-driven-testing, ios-device-toolkit, brief-best-practices, zig-docs, gen-env, writing-skills, writing-plans, dispatching-parallel-agents) each hold fewer than 100 installs and are not tabled here.

## Why This Matters for Hermes Agents

The design pattern is the takeaway more than any single skill. Context-triggered best-practices skills mean the agent stops applying one generic house style to every language and starts following the conventions that belong to the file it is editing. A Python request gets Python idioms; a React edit gets React idioms; both come from the same installation. When an operator is wiring a coding agent to a real codebase, that per-file routing removes a large class of "looks confident, breaks the build" output. The commands and subagents round out a workflow (commit drafting, issue fixing, handoff generation) that a team can adopt wholesale. The caveats are real: the repository is archived, so treat it as a reference implementation to fork rather than a maintained dependency, and audit the one Snyk Fail before enabling the iOS Simulator skill.

## Usage

| You say | What happens |
|---|---|
| Add an endpoint to our Python service | python-best-practices loads with the .py edits and applies the repo's Python conventions. |
| Build me a new button component | react-best-practices loads and follows the component conventions. |
| Why is the Go build failing | go-best-practices loads with the .go files. |
| Write Playwright tests for the checkout flow | playwright-best-practices loads and follows the test patterns. |
| Draft a conventional commit for this diff | The bundled /commit command stages and writes the commit. |
| Generate a handoff for another agent | The /handoff command writes a self-contained handoff to ~/.handoffs/. |
| Review this branch with Codex | The codex-reviewer plugin runs the Codex review gate. |

## Verification

```bash
ls ~/.claude/skills | grep best-practices
curl -sL https://raw.githubusercontent.com/alleneubank/claude-code/main/.claude/skills/python-best-practices/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-10). After running `./install.sh`, the same skills appear under `~/.claude/skills/` and fire automatically when the matching file types are opened.

## Security

skills.sh verdicts for the 20 sampled skills (verified 2026-12-10); re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| typescript-best-practices | Pass | Pass | Pass |
| react-best-practices | Pass | Pass | Pass |
| python-best-practices | Pass | Pass | Pass |
| web-fetch | Pass | Pass | Warn |
| nix-best-practices | Pass | Pass | Warn |
| zig-best-practices | Pass | Pass | Pass |
| electrobun-best-practices | Pass | Pass | Warn |
| tamagui-best-practices | Pass | Pass | Warn |
| go-best-practices | Pass | Pass | Pass |
| playwright-best-practices | Pass | Pass | Pass |
| axe-ios-simulator | Pass | Pass | Fail |
| openai-image-gen | Pass | Pass | Pass |
| git-best-practices | Pass | Pass | Pass |
| tilt | Pass | Pass | Warn |
| orbstack-best-practices | Pass | Pass | Warn |
| canton-network-repos | Pass | Pass | Pass |
| atlas-best-practices | Pass | Pass | Warn |
| git-rebase-sync | Pass | Pass | Pass |
| testing-best-practices | Pass | Pass | Pass |
| e2e | Pass | Pass | Pass |

All 20 sampled listings carry real verdicts (20 of 40 sampled). The single Fail is axe-ios-simulator on Snyk; the rest are Pass or Warn.

## Limitations

- Snapshot data, verified 2026-12-10: 16,080 combined installs across 40 indexed listings; 49 GitHub stars; Apache-2.0; last pushed 2026-06-24. Counts drift over time.
- The repository is archived, so the skills are frozen as of the last push; fork it if you need to evolve any skill.
- Only 20 of 40 listings were sampled for security verdicts; the other 20 are unverified.
- The skill set is tuned to one developer's stack (Electrobun, Tamagui, OrbStack, Atlas, Canton), so several skills will be inert in a different codebase.
- The suite assumes Claude Code's `.claude/skills/` layout; other agents need the skills copied to their own skills directory or installed through skills.sh.

## Related

- [Dev Agent Skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup/)
- [Python Skills - Engineering Standards Suite Setup](/hermes/skills/catalog/wdm-python-skills-setup/)
- [Golang Skills - Engineering Patterns Setup](/hermes/skills/catalog/cxuu-golang-skills-setup/)
- [Playwright Skill - Browser Automation for Agents](/hermes/skills/catalog/playwright-skill-setup/)
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only `.claude/skills/` if you already have commands and subagents; the skills are the portable part.
- Rename or delete the stack-specific skills (Electrobun, Tamagui, OrbStack, Atlas, Canton) so your agent is not nudged toward tools you do not use.
- Treat `typescript-best-practices`, `python-best-practices`, and `react-best-practices` as the templates: one skill per language, trigger conditions in the description, rules only in the body.
- Run `./install.sh --check` after edits to see drift before it reaches the agent.
- Audit the axe-ios-simulator skill (Snyk Fail) before granting an agent control of the simulator.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
