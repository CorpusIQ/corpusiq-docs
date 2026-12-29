---
title: "Jablonkai Skills - 85 Reusable Agent Skills Setup"
description: "jablonkai/skills: 1.7K combined installs across 85 listings; task skills for creative apps, GitHub workflows, dev, and macOS automation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jablonkai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "creative apps", "github workflows", "macos automation", "cad"]
---

# Jablonkai Skills - Setup Guide

**Source:** [jablonkai/skills](https://www.skills.sh/jablonkai/skills) via skills.sh - 1.7K combined installs across 85 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 8 stars, GPL-3.0 license, `main` branch, last pushed 2026-12-29, one skill per top-level folder (`skills/<name>/SKILL.md` with `references/`, `scripts/` and `assets/`), 1,276 files.
**Category:** Creative-app automation, GitHub workflows, development and analysis, macOS automation, 3D/CAD, and niche-domain data (ultrarunning, genealogy).
**Quality Tier:** 🟠 Orange. 20 of 85 sampled skills, 3 scanners each: 38 Pass, 14 Warn, 8 Fail.

jablonkai/skills is a personal catalog of reusable, task-oriented skills for AI coding agents, written in the open Agent Skills format and portable across Claude Code and compatible tools. One directory per skill holds a `SKILL.md` entry point plus any reference material, scripts, or assets it needs. The 85 indexed listings span creative apps (Affinity, Blender, Krita, GIMP, Cavalry), GitHub workflows, development and analysis, macOS automation, 3D and CAD, and domain data such as ultramarathon statistics.

Most of the creative skills remote-control a running desktop application through a small local bridge, so they build real files without a paid generation API. Several skills, such as freecad, blender, gimp, krita and cavalry, drive their app by script and return rendered or exported results the agent can verify.

## Installation

Install straight from GitHub, no clone needed:

```bash
npx skills add jablonkai/skills
npx skills add jablonkai/skills --skill error-debugging
```

Pick interactively, add a single skill by name, or address it by path with `npx skills add https://github.com/jablonkai/skills/tree/main/skills/error-debugging`. Use `--global` to install into `~/.claude/skills/` instead of the current project. The GitHub CLI works too: `gh skill install jablonkai/skills`, a single skill with `gh skill install jablonkai/skills error-debugging`, or every skill user-wide with `gh skill install jablonkai/skills --all --agent claude-code --scope user`. Manage installs with `npx skills list`, `check`, `update` and `remove <name>`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| freecad | 88 | Remote-control a running FreeCAD by Python for parametric CAD modeling, viewport screenshots, and STEP/IGES/STL/OBJ export. |
| krita | 69 | Remote-control a running Krita by Python for painting, layer stacks, filters, animation frames, and PNG/JPEG/.kra export. |
| affinity | 68 | Remote-control Affinity by JavaScript through its local automation endpoint for document edits and batch operations. |
| markitdown | 64 | Convert PDF, Office, HTML, notebooks, e-books, audio and ZIP files to Markdown with Microsoft markitdown. |
| blender | 63 | Remote-control a running Blender by Python for 3D modeling, materials, animation, rendering, and glTF/FBX/USD/OBJ/STL export. |
| cavalry | 60 | Remote-control Cavalry by script for 2D motion-design scenes, keyframe animation, and PNG or video renders. |
| gimp | 57 | Remote-control a running GIMP by Python through Script-Fu for layer stacks, retouching, filters, and batch export. |
| rebelle | 53 | Remote-control Rebelle with JSON events for watercolor, oil and ink painting and batch-rendered animation frames. |
| github-do-issue | 52 | Fetch GitHub issues and implement them one at a time, each reviewed and shipped as its own PR. |
| github-commit-pr | 51 | Commit changes, open a pull request, wait for CI, and merge once checks go green. |
| error-debugging | 51 | Analyze a stack trace or crash log to the root cause, then propose a fix and a way to verify it. |
| duv | 51 | Search the DUV Ultramarathon Statistics database for runner results, records, rankings and race history. |
| github-issues | 50 | Create, label, triage and manage GitHub issues, including batch filing from audit reports. |
| emu-branding | 50 | Brand guidelines and visual identity for EMU, the Hungarian ultramarathon association. |
| documentation-generator | 50 | Generate and refresh docs from code: API reference, REST docs, changelogs and architecture diagrams. |
| code-analyzer | 50 | Read-only project audit for bugs, security issues, quality problems, missing tests and improvements. |

The remaining 69 indexed listings range from 6 to 43 installs.

## Why This Matters for Hermes Agents

Creative and CAD apps are scriptable but fiddly to drive correctly, and an agent that guesses their APIs produces broken files. This suite packages the bridging and scripting for each app as a small, task-scoped skill, so a Hermes agent gets the right automation endpoint, API reference and export step instead of inventing them per project.

The GitHub workflow skills close a loop most agents do poorly: fetch an issue, implement it, commit, open a PR and merge on green, one issue per PR. They pair with code-analyzer and error-debugging so a review or a crash report flows into filed issues and verified fixes.

For builders running locally, the value is leverage without a subscription: the creative skills remote-control desktop apps already installed on the machine, and the macOS skills automate Calendar, Mail, Notes, Photos, Reminders and Shortcuts through EventKit and JXA.

## Usage

| You say | What happens |
|---|---|
| "Model a mounting bracket in FreeCAD" | Loads freecad and builds a parametric part, then exports STEP or STL. |
| "Retouch and batch-export these photos" | Loads gimp or krita, applies edits in the live session, and exports the folder. |
| "Work through the open issues" | Loads github-do-issue and implements each issue as its own reviewed PR. |
| "Commit my changes and open a PR" | Loads github-commit-pr, waits for CI, and merges when green. |
| "Why does this crash" | Loads error-debugging and root-causes the trace, then proposes a verifiable fix. |
| "Audit this project for bugs and gaps" | Loads code-analyzer and writes a prioritized, file-referenced report. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jablonkai/skills/main/skills/freecad/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jablonkai/skills/main/skills/code-analyzer/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| freecad | Pass | Warn | Fail |
| krita | Pass | Warn | Fail |
| affinity | Pass | Pass | Warn |
| markitdown | Pass | Pass | Warn |
| blender | Pass | Warn | Fail |
| cavalry | Fail | Warn | Fail |
| gimp | Pass | Pass | Fail |
| rebelle | Pass | Pass | Warn |
| github-do-issue | Pass | Pass | Warn |
| github-commit-pr | Pass | Pass | Fail |
| error-debugging | Pass | Pass | Warn |
| duv | Fail | Pass | Warn |
| github-issues | Pass | Pass | Warn |
| emu-branding | Pass | Pass | Pass |
| documentation-generator | Pass | Pass | Warn |
| code-analyzer | Pass | Pass | Pass |
| test-generation | Pass | Pass | Pass |
| github-fix-action-error | Pass | Pass | Warn |
| refactoring-optimization | Pass | Pass | Pass |
| inkscape | Pass | Pass | Warn |

The sample covers 20 of 85 indexed listings, with 38 Pass, 14 Warn and 8 Fail across the three scanners. The Fail cells land on freecad, krita, blender, gimp, github-commit-pr and cavalry (Snyk), plus cavalry and duv (Gen Agent Trust Hub). The other 65 listings were not sampled, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 1,718 combined installs across 85 indexed listings; 8 GitHub stars; GPL-3.0; last pushed 2026-12-29. Counts drift over time.
- Only 20 of the 85 indexed listings carry a sampled security verdict above; the other 65 are unreviewed here.
- The creative skills remote-control a running desktop app through a local bridge, so the target application (FreeCAD, Blender, GIMP, Krita, Cavalry, Affinity and others) must be installed for them to do anything.
- The repository's last-pushed date (2026-12-29) reads one day after the Dec 28 snapshot date, a timezone artifact carried verbatim.
- Skill frontmatter records license GPL-3.0-only; bundled third-party assets keep their own licenses.

## Related

- [Blender Skills - MCP Production Pipeline](/hermes/skills/catalog/blender-skills-setup)
- [Flowful CAD Skill - 3D-Printable Model Setup Guide](/hermes/skills/catalog/flowful-ai-cad-skill-setup)
- [Animate - Procedural Animation in Code Setup](/hermes/skills/catalog/cth9191-animate-setup)
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Ask for the result, not the skill name; the agent picks the right skill from its description.
- Start the desktop app before the agent drives it; the creative skills bridge into a live session.
- Pair code-analyzer with github-issues to turn audit findings into filed issues in one run.
- If you fork or add skills, run the repo validator with `bash .github/scripts/validate.sh`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
