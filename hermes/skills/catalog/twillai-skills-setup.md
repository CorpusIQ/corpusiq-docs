---
title: "Twill AI Skills - Cloud Coding Agent Setup"
description: "Setup guide for twillai/skills: 1.6K combined installs across 2 listings; Twill Cloud Coding Agent API and Linux computer-use CLI skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/twillai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "cloud coding", "computer use"]
---

# Twill AI Skills - Cloud Coding Agent Setup

**Source:** [twillai/skills](https://www.skills.sh/twillai/skills) via skills.sh - 1.6K combined installs across 2 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 9 stars, no LICENSE file, `main` branch, last pushed 2026-09-26. Each skill is a single `<name>/SKILL.md` at the repository root; the README also documents a video-recording group (video-recording and webreel skills) that has no indexed listing.

**Category:** Cloud coding agent skills

**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

twillai/skills is a small repository of agent skills extracted from Twill workflows: one skill for driving the Twill Cloud Coding Agent through its public v1 API, and one for automating Linux desktop apps through an X11 session. Both indexed listings scan clean across all three security scanners.

The cloud coding skill covers task, job, schedule, repository, and Claude teleport workflows, while the computer-use skill bundles CLI helpers for screenshot, mouse, and keyboard control with coordinate scaling. The README lists an install URL of https://twill.ai/skill.md for the cloud coding agent skill.

## Installation

Each skill is a single SKILL.md file. For the Twill Cloud Coding Agent skill, the README points to an install URL:

```text
https://twill.ai/skill.md
```

For a manual install, clone the repository and copy the skill folder into your agent's skills directory:

```bash
git clone https://github.com/twillai/skills.git
cp -r twillai/skills/twill-cloud-coding-agent <agent-skills-dir>/
cp -r twillai/skills/computer-use-cli <agent-skills-dir>/
```

The computer-use skill ships a scripts/ directory of small executables (screenshot, mouse, keyboard, drag, scroll) that must stay next to its SKILL.md to work.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| twill-cloud-coding-agent | 1,633 | Managing Twill public v1 API workflows: tasks, jobs, schedules, repositories and Claude teleport sessions. |
| computer-use-cli | 8 | Automating and testing Linux desktop apps (Electron, Tauri, React Native Desktop) in an X11 session with screenshot, mouse and keyboard helpers. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Most agent skills stop at the model boundary, but Twill's two listings cover the other half of the job: driving a hosted coding agent and controlling a real Linux desktop. The cloud coding skill turns the Twill public v1 API into plain tasks an agent can create, stream, and cancel, while the computer-use skill gives it screenshot, mouse, and keyboard control over an X11 session with coordinate scaling. For a builder testing desktop apps or wiring a cloud coding agent into a workflow, both skills are small, single-file, and scan clean across all three security scanners. The repository carries no license, so review the SKILL.md files and the install URL before shipping anything.

## Usage

| You say | What happens |
|---|---|
| "Create a task on Twill" | The cloud coding skill calls the Twill v1 API to create and track the task. |
| "Stream a job's output" | The skill streams the job and can cancel it. |
| "List my repositories" | The skill lists the account's repositories. |
| "Export a Claude teleport session" | The skill exports the session from the API. |
| "Click at these coordinates" | The computer-use skill drives the mouse and keyboard in the X11 session. |
| "Screenshot the desktop" | The computer-use skill captures the screen with coordinate scaling. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls twill-cloud-coding-agent/ computer-use-cli/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/twillai/skills/main/twill-cloud-coding-agent/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| twill-cloud-coding-agent | Pass | Pass | Pass |
| computer-use-cli | Pass | Pass | Pass |

The sample covers 2 of 2 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,641 combined installs across 2 indexed listings; 9 GitHub stars; no LICENSE file; last pushed 2026-09-26. Counts drift over time.
- No LICENSE file in the repository; treat it as unlicensed rather than permissive open source until a license is added.
- The repository also ships a video-recording group (video-recording and webreel skills) that is documented in the README but has no indexed listing in this snapshot.
- The repository has been quiet since the September 2026 push, so the skills are stable but no recent additions are reflected.

## Related

- [Replicas Agent Skill - Cloud Workspace Coding Agent Setup](/hermes/skills/catalog/replicas-agent-skill-setup)
- [Paseo Skills - A Fleet of Coding Agents](/hermes/skills/catalog/paseo-orchestration-skills-setup)
- [Open Computer Use - Codex Alternative Setup Guide](/hermes/skills/catalog/ifuryst-open-computer-use-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the computer-use skill with its scripts/ directory intact; the screenshot and input helpers live there.
- Point the cloud coding skill at the Twill install URL (https://twill.ai/skill.md) before first use.
- Keep the X11 session and coordinate scaling in mind when scripting clicks from screenshots.
- Review the SKILL.md files on the `main` branch before installing, since the repository has no license to fall back on.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
