---
title: "Crit Skills - Agent Plan and Diff Review Setup"
description: "tomasz-tomczyk/crit: 1.2K combined installs across 3 listings; review agents' plans, diffs and running apps in the browser, local-first."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tomasz-tomczyk-crit-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "plan review"]
---

# Crit Skills - Setup Guide

**Source:** [tomasz-tomczyk/crit](https://www.skills.sh/tomasz-tomczyk/crit) via skills.sh - 1.2K combined installs across 3 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 1,435 stars, MIT license, `main` branch, last pushed 2026-12-19, a Go binary plus agent skills under `integrations/<agent>/skills/` (1,541 files).
**Category:** Code review / plan review
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 5 Pass, 3 Warn, 1 Fail.

Crit is a local-first tool by Tomasz Tomczyk for reviewing what a coding agent produces before you ship it. It opens a browser UI where you click a line, leave a comment, and the agent picks it up and acts on it. The adaptive UI treats plans and code as different jobs: `crit plan.md` renders markdown with comments, `crit` shows git changes as syntax-highlighted diffs, and `crit http://localhost:3000` proxies a running app with a review layer on top.

Three skills ride on the binary: crit runs the interactive review loop, crit-cli authors or replies to comments programmatically, and crit-story adds a chaptered overview for large branch or PR reviews. Everything runs from a single binary bound to loopback, and Crit collects no telemetry.

## Installation

Install the binary first (the README carries no `npx skills add` line; the skills.sh listing command is `npx skills add tomasz-tomczyk/crit`):

```bash
brew install crit
```

Then integrate with your agent. Claude Code:

```text
claude plugin marketplace add tomasz-tomczyk/crit
claude plugin install crit@crit
```

Crit also works with Cursor, GitHub Copilot, OpenCode, Codex, Gemini, Hermes, Windsurf, Cline, Grok, Aider, and Pi. Other install methods include `go install github.com/tomasz-tomczyk/crit/cmd/crit@latest`, `nix profile install github:tomasz-tomczyk/crit`, and release binaries.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| crit | 501 | Review code changes, a plan, a live page, or a local HTML file with inline comments and structured feedback. |
| crit-cli | 496 | Author or reply to crit comments programmatically, publish, or sync to a GitHub PR or GitLab MR. |
| crit-story | 226 | Author a chaptered story overview of a diff and continue the review loop. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

The highest-risk moment in agent work is the handoff: a plan or a diff that looks right but has a wrong assumption on line 40. Crit turns that handoff into a two-way loop instead of a one-shot read. You point at the exact line that is wrong, and the agent gets the comment, addresses it, and reopens the review until you approve.

The adaptive UI is the key design decision. Plans, diffs, and running apps get different review surfaces, and Mermaid diagrams, Excalidraw scenes, and static HTML all render so you can comment on the actual thing, not a flattened paste.

The local-first posture matters too: reviews live in Crit's state directory, per branch, and the server binds to 127.0.0.1. Files stay on your machine unless you explicitly share, which makes Crit safe to run against code you cannot push to a review service.

## Usage

| You say | What happens |
|---|---|
| "Run /crit on this diff" | Opens the review UI over your git changes with syntax-highlighted diffs. |
| "/crit plan.md" | Renders the plan with review comments, one per line. |
| "/crit http://localhost:3000" | Proxies the running app and adds a review layer on top. |
| "/crit-story this branch" | Authors a chaptered overview of the change before line-by-line review. |
| "Crit comment on line 42" | crit-cli writes an inline comment programmatically. |
| "crit share" | Publishes the review so someone else can leave feedback. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tomasz-tomczyk/crit/main/integrations/claude-code/skills/crit/SKILL.md | head -10
curl -fsSL https://raw.githubusercontent.com/tomasz-tomczyk/crit/main/integrations/hermes/skills/crit/SKILL.md | head -10
```

After installing, run `crit check` to see the config file and state folder in use, and confirm the binary is on your PATH with `crit --version`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| crit | Warn | Pass | Fail |
| crit-cli | Pass | Pass | Warn |
| crit-story | Pass | Pass | Warn |

The sample covers all 3 indexed listings. One fail (crit on Snyk) and three warns; Socket passes on all three skills. Crit has no network authentication, so keep the server on loopback or use SSH or Tailscale rather than exposing a non-loopback host.

## Limitations

- Snapshot data, verified 2026-12-20: 1,223 combined installs across 3 indexed listings; 1,435 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- The crit skill activates only on an explicit /crit or a direct ask; a generic review request does not trigger it.
- Crit is a CLI binary plus agent skills, not a skills-only package, so the binary must be installed separately.
- Review data lives in Crit's state directory per branch, not in the repo.
- The same three skills are duplicated across many integration folders (one per agent), so the listing counts spread across those copies.

## Related

- [Marimo Pair - Notebook Agent Skill Setup](/hermes/skills/catalog/marimo-team-marimo-pair-setup)
- [MemPalace - Local-First AI Memory for Agents](/hermes/skills/catalog/mempalace-setup)
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [Browser Control - Local Browser Driver Setup](/hermes/skills/catalog/anomalyco-browser-control-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /crit after any piece of work, whether the agent wrote a plan or changed code.
- Use /crit-story for large branch, PR, or MR reviews to get the shape of the change before line-by-line review.
- Set agent_cmd only in the global ~/.crit.config.json; project-level config files cannot override it.
- Prefer loopback plus SSH or Tailscale over non-loopback hosts, since Crit has no network authentication.
- Use `crit stop --all` then `crit migrate-xdg` to move an existing install to the XDG folder layout.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
