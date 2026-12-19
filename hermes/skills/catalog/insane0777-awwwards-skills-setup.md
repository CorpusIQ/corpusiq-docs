---
title: "Awwwards Skills - Site Recreation and Motion Study Setup"
description: "insane0777/awwwards-skills: 5.5K combined installs across 9 listings; agent skills that recreate sites, study motion and capture WebGL evidence."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/insane0777-awwwards-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "web design", "motion study", "site recreation", "awwwards"]
---

# Awwwards Skills - Setup Guide

**Source:** [insane0777/awwwards-skills](https://www.skills.sh/insane0777/awwwards-skills) via skills.sh - 5.5K combined installs across 9 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 11 stars, MIT license, `main` branch, last pushed 2026-12-05, nine skills at `skills/<name>/SKILL.md` each with a `v2-routing.md` reference, plus `_memory/techniques.json` on two skills (36 files).
**Category:** Web design / site recreation and motion study
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 17 Pass, 9 Warn, 1 Fail.

Awwwards MCP Agent Skills is a nine-skill workflow layer from INSANE0777 that pairs with awwwards-mcp, a free MCP server for searching award-winning sites, capturing live pages, and measuring motion and structure. The skills teach an agent the order to call the MCP tools in, what evidence to collect, and how to verify a build against a real reference. They are workflow instructions, not a standalone tool.

The suite covers the full loop: recreate a site from a URL, extract an evidence-backed DESIGN.md, run the capture-to-review-to-build motion study, rebuild multi-section pages one locked section at a time, author motion into converted projects, and repair the MCP when parsers drift. It is tested against awwwards-mcp 1.23.0 with Node.js 22.20+ and the skills CLI 1.7.6.

## Installation

The README carries the full install path. Pin the CLI and a release tag for a reproducible install:

```bash
npx skills@1.7.6 add INSANE0777/awwwards-skills@skills-v2026.11.23
```

Or follow the default branch:

```bash
npx skills add INSANE0777/awwwards-skills
```

The CLI prompts for scope and target agents; use `--all` for every skill on every detected agent, `--skill <name>` to pick one, `-g` for a user-level install, or `-a claude-code` to target one agent. Install the MCP server with `npm install -g awwwards-mcp` (or run `npx -y awwwards-mcp` without a global install), then register it with your agent, for example `claude mcp add awwwards` in Claude Code or `codex mcp add awwwards` in Codex, both pointing at `npx -y awwwards-mcp`. Optional live captures and motion recording also need Playwright, Chromium and ffmpeg installed globally.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| awwwards-inspiration | 718 | Design references before writing UI: search by color, tag, technology or award, build a design brief, keep the local index fresh, or capture a named reference site. |
| awwwards-design-md | 651 | Generate an evidence-backed DESIGN.md for a public URL: design system, colors, typography, spacing, radii, shadows and components, in Google design.md format. |
| awwwards-motion-study | 649 | Record, study and verify a reference site's animation frame-by-frame, then turn it into a motion inventory and check the build against it. |
| awwwards-section-loop | 612 | Rebuild a multi-section page one locked section at a time, with selector fallback rules and a lock-before-next discipline. |
| awwwards-setup | 603 | First-run onboarding: ask preference questions, persist them to `~/.awwwards-mcp/preferences.json`, and wire the MCP server. |
| awwwards-doctor | 585 | Diagnose and fix MCP failures such as BlockedError, parser drift, empty results and failed captures, then recover the in-flight task. |
| recreate | 571 | Recreate a site from a URL as a faithful hand-built implementation, QA-verified against the live site, optionally converted to Vite/Astro/Next. |
| motion-authoring | 570 | Author real per-section motion from `motion.manifest.json` plus inert skeletons, with reduced-motion handling and a verification gate. |
| awwwards-atlas | 494 | Work with the opt-in Atlas section/component evidence layer (`AWWWARDS_MCP_ATLAS=1`): import, capture, search, inspect status and export. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Site recreation and design study are evidence problems, not coding problems. These skills encode a repeatable loop for an agent: capture structure and tokens from a live reference, build one section at a time against captured geometry, and verify motion against recorded frames rather than memory. A Hermes agent that reads SKILL.md gets that discipline without the publisher's proprietary tooling, since the skills are plain workflow instructions layered over a free MCP server.

The lock-before-next rule in awwwards-section-loop and the capture-to-review-to-build order in awwwards-motion-study are directly reusable patterns for any agent that rebuilds from a reference. The doctor skill is a model for how an agent should handle its own tooling failures: run diagnostics, apply mechanical fixes, and recover the user's task. And the fair-use guardrails, recreate must keep its study disclaimer and must not ship borrowed assets, are worth copying into any agent that produces design work.

## Usage

| You say | What happens |
|---|---|
| "Recreate this site from https://..." | recreate collects stack, band, component, token, image and motion evidence, builds a study recreation, runs the QA gate, and optionally converts to Vite/Astro/Next. |
| "Make it feel like an award-winning dark portfolio" | awwwards-inspiration searches references, builds a design brief, and captures a named site. |
| "Extract the design system from this page" | awwwards-design-md produces a cited DESIGN.md with observed tokens, structure, screenshots and up to three components. |
| "Build this page section by section" | awwwards-section-loop maps the page structure, builds one section, verifies its band, locks it, and moves on. |
| "Study this reference's animation before we code" | awwwards-motion-study records the live site, reviews frames, writes a motion inventory, and re-checks the build. |
| "My awwwards captures are coming back empty" | awwwards-doctor runs the doctor, drift and index scripts, applies fixes, and recovers the in-flight task. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/INSANE0777/awwwards-skills/main/skills/recreate/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/INSANE0777/awwwards-skills/main/skills/awwwards-inspiration/SKILL.md | head -8
```

After installing, confirm the MCP server is registered and reachable, then run a preference check through awwwards-setup to confirm the preference file writes.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| awwwards-inspiration | Warn | Pass | Fail |
| awwwards-design-md | Pass | Pass | Warn |
| awwwards-motion-study | Pass | Pass | Warn |
| awwwards-section-loop | Pass | Pass | Warn |
| awwwards-setup | Pass | Pass | Warn |
| awwwards-doctor | Pass | Pass | Warn |
| recreate | Pass | Pass | Warn |
| motion-authoring | Pass | Pass | Warn |
| awwwards-atlas | Pass | Pass | Warn |

The sample covers all 9 indexed listings. Eight of nine skills carry Pass on the Gen Agent Trust Hub and Socket with Warn on Snyk; awwwards-inspiration carries a Snyk Fail plus a Gen Agent Trust Hub Warn. The workflow calls an external MCP server and runs Node scripts, so review the skill-memory and validation scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 5,453 combined installs across 9 indexed listings; 11 GitHub stars; MIT license; last pushed 2026-12-05. Counts drift over time.
- The skills are workflow instructions layered over awwwards-mcp; they do nothing on their own and require the MCP server plus Node.js 22.20+.
- Live captures, structure analysis, motion recording and build verification need Playwright, Chromium and ffmpeg installed globally alongside the server.
- Several helper scripts (doctor, parser-drift-probe, record-scrollthrough, skill-memory) are checkout-only and not shipped in installed skill copies.
- The recreate skill's outputs carry a study disclaimer and must not be deployed or presented as original work; captures and recordings are local study artifacts.
- awwwards-inspiration carries a Snyk Fail and a Gen Agent Trust Hub Warn; review the security pages before production use.

## Related

- [5dive Skills - Knowledge Compile and Dev Loop Setup](/hermes/skills/catalog/5dive-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Callicrate Skills - AGENTS.md & Documentation Authoring](/hermes/skills/catalog/callicrate-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pin both the CLI and a release tag (`npx skills@1.7.6 add INSANE0777/awwwards-skills@skills-v2026.11.23`) so installs reproduce.
- Install each skill as a whole directory (SKILL.md, LICENSE, v2-routing.md and _memory/techniques.json), not just the SKILL.md.
- In a v2 MCP profile, a 1.x tool name is a routing error; each skill links its own v2-routing.md mapping.
- Read section 3 of skills/awwwards-doctor/SKILL.md before any cache reset; the reset backs up `$AWWWARDS_CACHE_DIR` first.
- Use `npx skills add INSANE0777/awwwards-skills -l` to list contents before installing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
