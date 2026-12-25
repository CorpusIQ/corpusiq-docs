---
title: "Vibium - Verification Layer for Coding Agents Setup"
description: "vibiumdev/vibium: 0.9K combined installs across 3 listings; browser automation and check skills that give coding agents a verification layer."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vibiumdev-vibium-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "browser automation", "verification", "webdriver bidi"]
---

# Vibium - Setup Guide

**Source:** [vibiumdev/vibium](https://www.skills.sh/vibiumdev/vibium) via skills.sh - 0.9K combined installs across 3 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 2,974 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-24, a Go CLI with JavaScript, Python and Java clients plus `skills/browser` and `skills/check`, 1,063 files.
**Category:** Browser automation and verification (browser control, acceptance checking, WebDriver BiDi)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 7 Pass, 0 Warn, 2 Fail.

Vibium is a verification layer for coding agents: a single lightweight binary (about 17 MB, no runtime dependencies) built on the WebDriver BiDi standard. It ships as a CLI skill, an MCP server, and JavaScript/TypeScript, Python and Java client libraries. Installing the skills gives an agent browser automation plus an independent check step that returns PASS, FAIL or REVIEW with recorded evidence.

skills.sh indexes three listings (vibe-check, browser and check); the repository ships the browser and check skills, and vibe-check is the earlier name under which the check skill was indexed before it was renamed.

## Installation

Install the CLI and run setup, which also installs Chrome when it is missing:

```bash
npm install -g vibium
vibium setup
```

For non-interactive agents, use `vibium setup --non-interactive`. To install the skills, run `npx skills add https://github.com/VibiumDev/vibium` and select all Vibium skills in the installer. Run and Check need Vibium 26.11 or newer plus AI configuration; `vibium setup` writes the ai.env settings, and `vibium ready` confirms the setup.

An MCP server is also available (`npx -y vibium mcp`); configure it however your agent takes MCP servers, and see the MCP setup guide for options.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vibe-check | 823 | Top-indexed listing; the earlier name of the check skill, a formal PASS, FAIL or REVIEW verification step with recorded evidence. |
| check | 38 | Hands a claim to a fresh verifier context and returns PASS, FAIL or REVIEW with recorded evidence via vibium check. |
| browser | 38 | Automates Chrome and Firefox from the CLI: navigate, inspect, fill forms, screenshot, record and delegate goals with vibium run. |

No indexed listings fall below the cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Agents build and fix applications fast, but nothing in the loop guarantees the result is actually right. Vibium closes that gap with an independent verifier: the coding agent builds, and a fresh check context investigates the running behavior with constrained browser tools, so a claim is judged by evidence rather than by the same reasoning that produced the code.

The browser skill is AI-native in a useful sense: an agent learns the full automation toolkit from one install, and plain-language goals can be delegated to `vibium run` while known steps stay explicit CLI commands. Standards-based WebDriver BiDi means the tool is not tied to a proprietary protocol, and the single-binary design keeps deployment simple.

For Hermes agents, the practical win is a verifiable acceptance step in the development loop: your own browser inspection does not substitute for the check invocation, so the agent can hand back a PASS or FAIL verdict with a recording attached instead of a claim.

## Usage

| You say | What happens |
|---|---|
| "Navigate to the login page and inspect it" | browser maps the page and returns interactive elements with references. |
| "Verify the cart has exactly one battery pack" | check returns PASS, FAIL or REVIEW with recorded evidence. |
| "Fill out this form and submit it" | browser fills fields by reference and clicks submit. |
| "Screenshot this page with labels" | browser captures an annotated screenshot. |
| "Check this claim against the live app" | check opens a fresh verifier context and records the result. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/VibiumDev/vibium/main/skills/browser/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/VibiumDev/vibium/main/skills/check/SKILL.md | head -8
```

Then run `vibium ready` to confirm the binary and browser are set up before a live check.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vibe-check | Pass | Pass | Fail |
| check | Pass | Pass | Pass |
| browser | Pass | Pass | Fail |

All three listings were sampled. Gen Agent Trust Hub and Socket pass every skill; the two Fail cells sit in the Snyk column for vibe-check and browser. The repository's security model reads this as a capability rating rather than a finding: the browser skills shell out to the CLI you installed and run under your agent's normal tool-permission prompts.

## Limitations

- Snapshot data, verified 2026-12-24: 899 combined installs across 3 indexed listings; 2,974 GitHub stars; Apache-2.0; last pushed 2026-12-24. Counts drift over time.
- The vibe-check listing has no skills/vibe-check directory in the current tree; it was renamed to check on 2026-09-08 and carries the accumulated install count under the old name.
- Run and Check need an AI provider configured via ai.env; a model is required for `vibium run` and `vibium check`.
- Chrome is the default engine; Firefox is supported but is not the tested baseline for live checks.

## Related

- [ax - Agent Experience Layer Skills Setup](/hermes/skills/catalog/necmttn-ax-setup)
- [Tone.js - Web Audio Skill for Coding Agents Setup](/hermes/skills/catalog/plyght-tonejs-skill-setup)
- [Robotics Agent Skills - Production-Grade ROS1/ROS2 Skills](/hermes/skills/catalog/robotics-agent-skills-setup)
- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer explicit CLI commands when you know the steps; use `vibium run` when a model should work out how to reach a browser goal.
- Your own browser inspection does not substitute for `vibium check`; hand the claim to a fresh verifier context.
- Use `vibium map` to label interactive elements, then click by reference.
- Keep `vibium ready` in the setup loop; it inspects browser and driver files without launching a browser.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
