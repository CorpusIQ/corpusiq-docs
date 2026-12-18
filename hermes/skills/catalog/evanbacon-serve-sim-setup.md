---
title: "Serve Sim - iOS Simulator Streaming Setup"
description: "evanbacon/serve-sim: 1.4K combined installs across 3 listings; host and drive iOS simulators for AI agent tools with the skills layer."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/evanbacon-serve-sim-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "ios", "simulator", "developer tools"]
---

# Serve Sim - Setup Guide

**Source:** [evanbacon/serve-sim](https://www.skills.sh/evanbacon/serve-sim) via skills.sh - 1.4K combined installs across 3 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 3,017 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-17, skills at `skills/serve-sim/SKILL.md`, `.codex/skills/serve-sim-placeholder-assets/SKILL.md`, and `.agents/skills/serve-sim-duo-verification/SKILL.md` (556 files).
**Category:** iOS simulator tooling / agent tooling
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 7 Pass, 1 Warn, 1 Fail.

serve-sim is "the `npx serve` of Apple Simulators": it spawns a small Swift helper that captures a booted iOS Simulator's framebuffer via `simctl io`, exposes it as an MJPEG stream plus a WebSocket control channel, and serves a React preview UI on top. It works with any booted iOS Simulator with no Xcode plugin and no in-app instrumentation, and it streams at 60 FPS in the browser.

The skills layer teaches AI coding agents how to drive that stream. The main serve-sim skill covers taps, gestures, accessibility refs, hardware buttons, rotation, camera injection, permissions, recording, and the persistent control process. Two companion skills support it: serve-sim-placeholder-assets audits the Device Hub-style placeholder previews, and serve-sim-duo-verification verifies Duo folding and rotation behavior after changes.

## Installation

The README installs the skill with `bunx add-skill` and a Claude Code marketplace command, not `npx skills`. The skills.sh listing command is:

```bash
npx skills add evanbacon/serve-sim
```

The README's own install paths are:

```bash
bunx add-skill EvanBacon/serve-sim
# in Claude Code:
/plugin marketplace add EvanBacon/serve-sim
```

The CLI itself needs macOS with Xcode command line tools and a maintained Node.js LTS (Node 20+), and the bundled helper ships as an arm64 binary, so it runs on Apple Silicon only. Start it with `npx serve-sim`, which serves the preview at http://localhost:3200.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| serve-sim | 1,114 | Control and stream a running iOS, iPad, or Apple Watch Simulator with `npx serve-sim`: preview, accessibility refs, taps, gestures, hardware buttons, rotation, camera injection, permissions, recording, and CoreAnimation debug. |
| serve-sim-placeholder-assets | 307 | Audit and update serve-sim's Device Hub-style simulator placeholder assets from local Xcode/CoreTypes resources after a new Xcode or macOS seed, or when previews look wrong. |
| serve-sim-duo-verification | 28 | Verify serve-sim Duo folding, guest orientation, and model rotation against a local iOS Simulator after changing Duo pose, orientation, or display selection. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Serve-sim gives an agent eyes and hands on a live iOS Simulator through a single CLI. The skill layer translates "tap this button" into coordinate and accessibility-ref taps, and it can read the accessibility tree and wait for the screen to settle, which is the kind of deterministic feedback loop that makes UI testing and screenshot verification actually automatable.

The security posture is unusual and worth copying: host shell execution and `.ipa` installs are off unless the server starts with `--allow-exec`, and the exec token is written to an owner-only file, never sent in an HTTP response. That is a concrete, reviewed pattern for exposing a local control surface to an agent without handing it a shell by default.

For Hermes builders working on iOS tooling or React Native, serve-sim closes the gap between an agent that reads code and one that can see and drive the running app. The stream is also tunnelable, so a remote simulator can be interacted with as if it were local.

## Usage

| You say | What happens |
|---|---|
| "Show me the booted simulator" | Runs `npx serve-sim` and serves a 60 FPS preview at http://localhost:3200. |
| "Tap the login button" | The agent finds the element by accessibility ref and taps it, then waits for the screen to settle. |
| "Fold the iPhone Duo to book mode" | Runs `serve-sim fold 130 -d <udid>` and drives the hinge angle on the preview. |
| "Record this interaction" | Starts a recording through the control channel and writes the clip to disk. |
| "Check the placeholder previews after the Xcode update" | Loads serve-sim-placeholder-assets to audit the Device Hub previews against the new CoreTypes resources. |

## Verification

Confirm the three skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/evanbacon/serve-sim/main/skills/serve-sim/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/evanbacon/serve-sim/main/.codex/skills/serve-sim-placeholder-assets/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/evanbacon/serve-sim/main/.agents/skills/serve-sim-duo-verification/SKILL.md | head -12
```

The main skill ships a `references/agent-guide.md` playbook and a `scripts/` folder with `check-prereqs.sh` and `ensure-running.sh` helpers.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| serve-sim | Pass | Pass | Fail |
| serve-sim-placeholder-assets | Pass | Pass | Pass |
| serve-sim-duo-verification | Pass | Pass | Warn |

The sample covers 3 of 3 indexed listings. serve-sim carries a Fail on Snyk and serve-sim-duo-verification a Warn; the placeholder-assets skill passes all three. The host shell is off by default (`--allow-exec` gates `serve-sim exec` and `.ipa` drag-to-install), and the exec token is never sent in an HTTP response, so keep exec disabled unless a task genuinely needs it.

## Limitations

- Snapshot data, verified 2026-12-18: 1,449 combined installs across 3 indexed listings; 3,017 GitHub stars; Apache-2.0 license; last pushed 2026-12-17. Counts drift over time.
- Apple Silicon only: the bundled `serve-sim-bin` helper is an arm64 binary and does not run on Intel Macs.
- The README's root `README.md` is a redirect to `packages/serve-sim/README.md`; most setup and capability detail lives in that sub-package readme.
- The repo tree also contains a `thermo-nuclear-code-quality-review` skill directory that is not in the skills.sh index.
- The main skill carries a Snyk Fail; review the dependency findings on skills.sh before production use.

## Related

- [iOS Accessibility Agent Skill - VoiceOver and Dynamic Type](/hermes/skills/catalog/dadederk-ios-accessibility-agent-skill-setup)
- [Apple Accessibility Skills - SwiftUI and AppKit Audit Setup](/hermes/skills/catalog/rgmez-apple-accessibility-skills-setup)
- [Figma to SwiftUI - iOS Implementation Skill Setup](/hermes/skills/catalog/daetojemax-figma-to-swiftui-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use accessibility refs (`tap @eN --settle`) instead of raw coordinates; the skill waits for the framebuffer and AX tree to settle before and after taps.
- Keep `--allow-exec` off unless you need host commands or `.ipa` installs, and never expose an exec-enabled port through a raw TCP forward.
- For remote work, tunnel the preview URL and pass `--url` / `--auth-token` (or `SERVE_SIM_URL` / `SERVE_SIM_AUTH_TOKEN`) to drive it from another machine.
- Read `skills/serve-sim/references/agent-guide.md` first; it is the canonical playbook for the CLI's agent-facing surface.
- Run `scripts/check-prereqs.sh` before first use to confirm Xcode command line tools and the Node runtime are present.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
