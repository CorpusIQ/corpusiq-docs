---
title: "Cua Skills - Computer-Use and Desktop Automation Setup"
description: "trycua/cua: 0.6K combined installs across 10 listings; computer-use skills for GUI and browser automation, sandboxes, Spaces and GPU-heavy work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/trycua-cua-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "computer use", "gui automation", "sandboxes", "desktop automation"]
---

# Cua Skills - Setup Guide

**Source:** [trycua/cua](https://www.skills.sh/trycua/cua) via skills.sh - 0.6K combined installs across 10 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 37,109 stars, MIT license, `main` branch, last pushed 2026-12-26, skills scattered across `libs/cua/skills/`, `libs/cua-driver/rust/Skills/`, `.agents/skills/`, `.cursor/skills/` and a top-level `skills/` folder, 12,062 files.
**Category:** Computer use and desktop automation (GUI and browser automation, sandboxes, remote Spaces, GPU workloads)
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 16 Pass, 3 Warn, 11 Fail.

trycua/cua is a large open-source computer-use platform: Cua Driver for native GUI and browser automation over CLI and MCP, Cua Spaces for remote desktops on machines you own, the cua SDK and CLI for sandboxes, and Cua Cloud for dedicated macOS environments. The skills.sh index surfaces ten agent skills from inside the monorepo, from driving a GUI to polling GitHub issues to running GPU work across your own computers.

The skills live in several folders and the index-to-tree mapping is loose: `cua-driver`, `cua-sandboxes`, `cua-spaces`, `cua-volume` and `supercomputer` sit under `libs/`, `poll-github-work` under `.agents/skills/`, and `verify-cua-driver` under `.cursor/skills/`. Several skills carry no frontmatter description, so their scope comes from the surrounding docs.

## Installation

```bash
npx skills add trycua/cua
```

This is the skills.sh listing command; the README carries no `npx skills add` line and installs the underlying tools instead. For Cua Driver (macOS and Linux):

```bash
/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"
```

For the cua SDK and CLI (which the sandbox, Spaces and supercomputer skills drive):

```bash
curl -fsSL https://cua.ai/install.sh | sh
```

The Windows equivalents use `irm` with the corresponding `install.ps1` URLs. Most skills need the `cua` CLI or the cua-driver daemon installed first.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cua-driver | 285 | Drive a native GUI app on macOS, Windows or Linux: snapshot the accessibility tree, act through element tokens, menu paths, window geometry or coordinates, and verify from fresh state. |
| gui-automation | 147 | Visually interact with a GUI: test buttons, fill forms, verify layouts, fuzz pages, automate flows and take screenshots on cloud VMs, Docker, local machines and sandboxes. |
| jev-use | 49 | Build a bounded computer-use loop where Cua Driver observes and acts, TypeSafe Jev selects from application-owned candidate IDs, and the caller validates every action. |
| poll-github-work | 42 | Poll and rank open GitHub issues, RFCs and pull requests for maintainer work, or start one explicitly selected item. |
| cua-sandboxes | 10 | Create, use and clean up disposable Linux or macOS sandboxes with the cua CLI or SDK, and browse the web inside one. |
| cua-spaces | 8 | Work inside a remote or local Space: run commands, move files, show the desktop, start coding agents, teleport signed-in apps and share the network. |
| cua-volume | 7 | Use the shared Cua Volume every Space and agent shares, for memory, outputs and files that must outlive a Space. |
| verify-cua-driver | 2 | Verify the Cua Driver daemon and CLI/MCP tools against fixture apps after driver changes, with AX-first actions and retained evidence. |
| supercomputer | 2 | Treat the user's computers as one machine: run training, fine-tuning, evals and GPU-heavy jobs with cua run. |
| cua-driver-rs | 1 | The Rust-built Cua Driver release, indexed as a skill but carrying no SKILL.md in the current tree. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Desktop apps are a blind spot for agents: a browser tab can be screenshotted, but a native window usually cannot. Cua Driver closes that gap by giving any agent open-source GUI and browser automation over CLI and MCP, with the same tool schema that carries over to Cua Cloud's dedicated macOS environments. For Hermes builders the interesting part is the layering: one driver skill for actuation, sandboxes for isolation, Spaces for remote desktops you own, and a supercomputer skill for GPU work, so a single workflow can move from a local window to a cloud desktop without rewriting the tools. The index is loose, though: some listings have no SKILL.md description and one (`cua-driver-rs`) has no SKILL.md in the tree at all, so treat the install index as broader than the documented skills. The security verdicts are mixed, with 11 Fail cells across the sample, so review each skill before giving an agent broad computer control.

## Usage

| You say | What happens |
|---|---|
| "Operate Calculator and verify 6 x 7 shows 42." | Uses cua-driver to drive the app and check the result from fresh state. |
| "Take a screenshot of my app." | Uses webview or driver screenshot tools to capture the running window. |
| "Run this in an isolated Linux sandbox." | Uses cua-sandboxes to create a disposable machine and run the code there. |
| "Work inside my Space and show me the desktop." | Uses cua-spaces to run commands in a remote or local Space and stream its desktop. |
| "What should I work on in this repo?" | Uses poll-github-work to rank open issues, RFCs and pull requests. |
| "Run this fine-tuning job on my best machine." | Uses supercomputer to dispatch GPU work across the user's computers. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/trycua/cua/main/libs/cua/skills/cua-sandboxes/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/trycua/cua/main/libs/cua-driver/rust/Skills/cua-driver/SKILL.md | head -8
```

After installing, confirm the skills appear in the agent's skills directory; the paths above reflect where they live in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cua-driver | Fail | Pass | Fail |
| gui-automation | Fail | Warn | Warn |
| jev-use | Pass | Pass | Fail |
| poll-github-work | Pass | Pass | Warn |
| cua-sandboxes | Pass | Pass | Fail |
| cua-spaces | Fail | Pass | Fail |
| cua-volume | Pass | Pass | Pass |
| verify-cua-driver | Pass | Pass | Fail |
| supercomputer | Pass | Pass | Fail |
| cua-driver-rs | Fail | Pass | Fail |

All 10 indexed listings were sampled, with 16 Pass, 3 Warn and 11 Fail across the three scanners. Four skills fail the Gen Agent Trust Hub scanner (cua-driver, gui-automation, cua-spaces, cua-driver-rs), and seven skills carry a Snyk Fail; only cua-volume passes all three. Treat a computer-control skill with a Fail verdict as needing your own review before use.

## Limitations

- Snapshot data, verified 2026-12-25: 553 combined installs across 10 indexed listings; 37,109 GitHub stars; MIT; last pushed 2026-12-26. Counts drift over time.
- The install index outruns the tree: cua-driver-rs carries an install count and a verdict but has no SKILL.md in the current tree, and several other skills have no frontmatter description.
- Outside Cua Spaces and Cua Driver Bench, the repo is MIT; those two are source-available under FSL-1.1-MIT, and optional extensions like cua-perception carry their own (AGPL-3.0) terms.
- gui-automation appears twice in the tree (under `libs/cua/skills/` and a top-level `skills/` folder) with the same description.
- Cua Spaces is in maintenance mode with no new feature development; Cua Cloud is a paid hosted service.

## Related

- [Civitai Skills - Open Source Platform Dev Workflows](/hermes/skills/catalog/civitai-skills-setup)
- [Open Computer Use - Codex Alternative Setup Guide](/hermes/skills/catalog/ifuryst-open-computer-use-setup)
- [Open Browser Use Skills - Browser Automation Setup](/hermes/skills/catalog/open-browser-use-setup)
- [VoiceStudio Skills - Local Voice Platform Setup](/hermes/skills/catalog/voicestudio-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a job needs; computer control plus a Fail verdict means broad access is not the safe default.
- Keep the cua-driver daemon out of the foreground, background delivery lets agents work without taking your pointer or focus.
- Prefer sandboxes for anything risky: a disposable Linux machine reproduces the task without touching your own computer.
- The driver and the sandbox skills both need the cua CLI or daemon, so install those before relying on the skills.
- Verify driver changes with verify-cua-driver before trusting a new build in automation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
