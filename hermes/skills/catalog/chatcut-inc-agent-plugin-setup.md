---
title: "ChatCut Agent Plugin - AI Video Editor for Agents Setup"
description: "chatcut-inc/agent-plugin: 3.9K combined installs across 40 listings; AI video editor plugin and MCP server for editing footage by chat across agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chatcut-inc-agent-plugin-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "mcp", "video generation"]
---

# ChatCut Agent Plugin - Setup Guide

**Source:** [chatcut-inc/agent-plugin](https://www.skills.sh/chatcut-inc/agent-plugin) via skills.sh - 3.9K combined installs across 40 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 1,211 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-18, per-host plugin packages (codex, claude, grok, cursor, antigravity, kimi, workbuddy, doubao, qwen) each carrying `skills/<name>/SKILL.md` (522 files).
**Category:** Video editing / AI video production
**Quality Tier:** 🟠 Orange. 20 of 40 sampled skills, 3 scanners each: 48 Pass, 3 Warn, 9 Fail.

ChatCut is an AI video editor for agents: an MCP server and plugin that lets Codex, ChatGPT, Claude Code, Cursor, Grok Bot, Gemini CLI, Google Antigravity, Kimi Work, WorkBuddy, Doubao Work and Qwen Work edit footage by chatting. The agent imports media, changes a timeline, generates assets, transcribes audio, adds captions and exports an editable timeline.

The repository mirrors the same skill set into a plugin package per host, with host-specific adapters (chatcut-plugin-basics, chatcut-plugin-basics-claude) sitting beside shared craft skills such as video-gen, voice, shader-gen, talking-head-guide and create-motion-graphics. Generation consumes ChatCut credits, and the skill instructs the agent to ask before spending them.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add chatcut-inc/agent-plugin
```

ChatCut's own install routes are per host. Desktop setup (macOS, recommended, media stays local):

```bash
curl -fsSL https://chatcut.io/install.sh | sh
```

Claude Code web setup:

```bash
claude plugin marketplace add https://github.com/ChatCut-Inc/agent-plugin.git#main
claude plugin install chatcut@chatcut-inc
claude mcp login plugin:chatcut:chatcut
```

Gemini CLI installs the extension in one line:

```bash
gemini extensions install https://github.com/ChatCut-Inc/agent-plugin
```

Codex uses `codex plugin marketplace add https://github.com/ChatCut-Inc/agent-plugin.git --ref main` then `codex plugin add chatcut@<marketplace>`. Other MCP clients with OAuth can connect directly to `https://api.chatcut.io/api/external-mcp/mcp`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| asset-import | 268 | Import local or downloaded media into a ChatCut project. |
| chatcut-plugin-basics-claude | 266 | Install ChatCut and route video editing to the editor in Claude Code. |
| video-gen | 256 | Generate video clips from text or images via Seedance, Kling, Gemini Omni and MiniMax. |
| voice | 255 | Text-to-speech, voice cloning, voiceover and custom sound effects. |
| shader-gen | 248 | Generate WebGL shaders for effects, transitions, masks and color grading. |
| image-gen | 244 | Generate and edit images via GPT Image and Nano Banana. |
| talking-head-guide | 206 | Edit speech-led videos: cleanup, captions, motion graphics and B-roll. |
| create-motion-graphics | 204 | Add, author and place Motion Graphic JSX assets in a project. |
| export | 198 | Export or deliver a project as video, audio, subtitles or NLE XML. |
| verification | 193 | Verify plugin edits are reflected in project structure and the visible timeline. |
| transcription | 190 | Transcribe speech and add captions or subtitles. |
| product-help | 185 | Answer current ChatCut product questions from the official docs. |
| known-errors | 185 | Diagnose ChatCut plugin tool failures and blocked operations. |
| widget-forms | 184 | Adapt ChatCut questions to the host's supported form surface. |
| music | 182 | Generate music, soundtrack or a music bed for a video. |
| video-translation | 175 | Translate, dub and localize speech in an existing video. |

The remaining 24 indexed listings range from 1 to 130 installs.

## Why This Matters for Hermes Agents

Video work for agents is usually a one-shot render through a model, with no way to revise it. ChatCut inverts that: every edit lands on an editable timeline, so a cut, a caption style or a voiceover can be revisited instead of regenerated. The skills encode the loop of import, edit, generate, verify and export that a builder-facing agent can drive entirely by chat.

The per-host package layout is the practical lesson for Hermes. One canonical skill set is mirrored into nine host packages with relative symlinks, and only the host-specific adapters differ. That is a clean pattern for shipping one capability across many agent runtimes without forking the craft itself. The verification skill also forces the agent to confirm edits are visible in the editor before reporting success, which is worth copying for any tool that mutates external state.

## Usage

| You say | What happens |
|---|---|
| "Cut this talking-head video tighter and add captions" | talking-head-guide plans the speech edit, then transcription adds word-timed captions. |
| "Add a motion graphic overlay" | create-motion-graphics authors JSX and places it on the timeline. |
| "Generate a voiceover and background music" | voice and music generate narration and a music bed, then place them in sync. |
| "Translate this video to Spanish" | video-translation dubs the speech, optionally with lip sync. |
| "Export a vertical version" | export renders a 9:16 cut for TikTok, Reels or Shorts. |
| "Make a product video from this screenshot" | image-gen and video-gen build a clip from a still or a reference frame. |

## Verification

Confirm the skill files resolve on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ChatCut-Inc/agent-plugin/main/claude/skills/chatcut-plugin-basics-claude/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ChatCut-Inc/agent-plugin/main/claude/skills/video-gen/SKILL.md | head -12
```

After install, connect to a ChatCut project and ask a small edit; confirm the change appears in the editor timeline before larger work.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| asset-import | Pass | Pass | Fail |
| chatcut-plugin-basics-claude | Pass | Pass | Fail |
| video-gen | Pass | Pass | Pass |
| voice | Pass | Pass | Fail |
| shader-gen | Pass | Pass | Fail |
| image-gen | Pass | Pass | Pass |
| talking-head-guide | Pass | Pass | Warn |
| create-motion-graphics | Pass | Pass | Warn |
| export | Pass | Pass | Fail |
| verification | Pass | Pass | Pass |
| transcription | Pass | Pass | Pass |
| product-help | Pass | Pass | Pass |
| known-errors | Pass | Pass | Fail |
| widget-forms | Pass | Pass | Warn |
| music | Pass | Pass | Pass |
| video-translation | Pass | Pass | Fail |
| multicam-sync | Pass | Pass | Pass |
| digital-human | Pass | Pass | Fail |
| chatcut-plugin-basics | Pass | Pass | Fail |
| visual-analysis | Pass | Pass | Pass |

The sample covers 20 of 40 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; nine carry a Snyk Fail and three a Snyk Warn. The plugin authenticates against ChatCut's hosted API and runs Node scripts from the repository, so review the scripts and the SECURITY.md before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 3,941 combined installs across 40 indexed listings; 1,211 GitHub stars; Apache-2.0 license; last pushed 2026-12-18. Counts drift over time.
- Generation uses ChatCut credits; the agent is instructed to ask before spending them, and there is no free unlimited tier implied.
- Desktop setup needs a graphical macOS or Windows machine; a Linux or remote agent cannot install the Desktop app itself.
- The index outruns a single host: listings such as image-gen, lipsync and get-started live under specific packages (claude, grok, codex) rather than in every host directory, and four Chinese-language listings sit at 1 to 13 installs.
- Web projects and Desktop do not share media or migrate, and connecting Desktop to the same agent may replace its hosted connection.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer Desktop setup for media that must stay local; the recommended route keeps footage off the hosted service.
- Read the host's own basics skill first (chatcut-plugin-basics or chatcut-plugin-basics-claude) before any hosted editing session.
- Ask the agent to confirm a small edit appears in the timeline before committing to a long export.
- Reuse the verification skill after every batch of edits rather than only at the end.
- Keep generation jobs batched: the Desktop client handles up to 50 image, video, voice and music jobs in one step.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
