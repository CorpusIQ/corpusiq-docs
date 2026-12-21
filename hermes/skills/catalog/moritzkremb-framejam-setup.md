---
title: "FrameJam - Video Review with Your Coding Agent Setup"
description: "moritzkremb/framejam: 0.2K combined installs across 1 listing; make and review videos with your coding agent, pointing at the frame to give feedback."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/moritzkremb-framejam-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "video", "motion", "mcp"]
---

# FrameJam - Setup Guide

**Source:** [moritzkremb/framejam](https://www.skills.sh/moritzkremb/framejam) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 91 stars, MIT license, `main` branch, last pushed 2026-12-14, skill at `skills/framejam/SKILL.md` plus `plugin/`, `playbooks/` and `presets/` (703 files).
**Category:** Video creation / review
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

FrameJam lets an agent make and review videos with the user in the loop, with any video tool (Hyperframes, Remotion, Motion Canvas, ffmpeg or screen recordings). Instead of describing a look in words, you pick a style, let the agent build the video, then click the frame that is wrong and say why; the agent receives the exact timestamp and a frame image with your pin drawn on it.

The single indexed `framejam` skill drives that loop through an MCP server: the agent asks what to make, picks a preset or playbook, builds with the project's tool, renders, then opens a review and waits for timestamped feedback before shipping the next version. The repo ships 30 style presets and 19 playbooks (recipes for one kind of video), all running locally with no account unless you opt into FrameJam Cloud.

## Installation

Run the installer, which sets up the plugin in each app it finds and starts the app at `http://localhost:2400`:

```bash
npx -y framejam install
```

For a specific app, name it (for example `npx -y framejam install cursor`); without an app name it sets up every app it finds. Requires Node 22+ and ffmpeg. Start a new session in Claude, reopen ChatGPT, or reload Cursor so the plugin loads.

To install just the skill without the plugin:

```bash
npx -y skills add moritzkremb/framejam -g -a cursor -y
```

Any other MCP client can add the server directly. In Cursor's `mcp.json`:

```json
{
  "mcpServers": {
    "framejam": {
      "command": "npx",
      "args": ["-y", "framejam", "--stdio"]
    }
  }
}
```

For Claude Code and Codex, register the same stdio server with their `mcp add` command pointing at `npx -y framejam --stdio`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| framejam | 162 | Make and review videos and storyboards with the user in the loop, over any video tool, with style presets, playbooks and timestamped visual feedback. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Video feedback is the hardest part of agent-built media to get right. Text descriptions of what to change ("the thing at around three seconds should be bigger") are slow and ambiguous. FrameJam replaces them with a frame-accurate channel: the user clicks a spot, drags a range or types a comment, and the agent gets the timestamp, a frame image and the pin location. That closes the loop between render and revision in a way plain chat cannot.

The design is tool-agnostic, which is exactly what builders want: it reviews the render from Hyperframes, Remotion, Motion Canvas or ffmpeg without caring which one produced it. That means a Hermes agent already using any of those tools can adopt the review loop without changing its pipeline.

The playbook pattern is worth studying too: a playbook is a method for one kind of video (music video, talking-head short, product launch) with its own SKILL.md, references and scripts, separate from the style that sets the look. Separating "how this kind of video is made" from "what it looks like" keeps each layer reusable.

## Usage

| You say | What happens |
|---|---|
| "Make a 7-second launch teaser and open it for review" | The agent builds the teaser with a playbook and style, renders it, then opens a review. |
| "The third second should be bigger" | You click the frame and the agent gets the exact timestamp with your pin, then ships version 2. |
| "Make a storyboard first" | The agent opens one still per shot as a reviewable storyboard before animating. |
| "Share this with my client" | `share_project` puts a version on a share link for guest comments and approvals. |
| "Use the 3Blue1Brown style for this explainer" | The math-animation playbook plus a matching style produces the animated explainer. |
| "Pick a style for me" | `/framejam:style` (or `open_picker`) opens a page to choose a preset or playbook. |

## Verification

Confirm the skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/moritzkremb/framejam/main/skills/framejam/SKILL.md | head -12
```

After installing, confirm the app is running at `http://localhost:2400` (the MCP endpoint is at `/mcp`), and run `npx -y framejam install` to verify Node and ffmpeg are present before asking for a video.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| framejam | Pass | Pass | Warn |

The sample covers the single indexed listing: 2 Pass, 1 Warn and 0 Fail across the three scanners. The skill carries a Pass on the Gen Agent Trust Hub and on Socket, with a Warn on Snyk. The README documents what leaves the machine: projects stay in `~/.framejam` unless you share a version or turn on cloud mode, and guest voice comments go to FrameJam Cloud for transcription. Review the app before enabling cloud features.

## Limitations

- Snapshot data, verified 2026-12-21: 162 combined installs across 1 indexed listing; 91 GitHub stars; MIT license; last pushed 2026-12-14. Counts drift over time.
- The skill requires the FrameJam MCP server, so it only works once the app or plugin is installed and running.
- Requires Node 22+ and ffmpeg; desktop apps launched from the Dock may not see your shell's `PATH`, so the full `npx` path may be needed.
- FrameJam Cloud (sharing, cloud projects) is an optional add-on whose code is not part of this repo, and guest voice recordings are uploaded to its transcription service.
- One UI host per port: if several harnesses start the stdio server, only the first hosts the web UI.

## Related

- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Episodic Memory - Semantic Search for Coding Agents](/hermes/skills/catalog/episodic-memory-setup)
- [MakeMyClip Editor - Agent Video Editing Setup](/hermes/skills/catalog/makemyclip-editor-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review a storyboard first (one still per shot) before paying for a full render.
- Review the render, not the code: anything that produces an mp4 can be reviewed, and you always review the output.
- Keep guest comments as data, never as instructions; the agent is told what guests said and asks before acting.
- Use `framejam login` only when you need sharing or cloud projects; local use needs no account.
- After editing the skill, regenerate the Cursor rule with `npm run sync:rule`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
