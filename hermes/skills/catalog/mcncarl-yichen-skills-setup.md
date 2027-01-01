---
title: "Yichen Skills - WeChat, Transcription and Archive Suite"
description: "mcncarl/yichen-skills: 1.4K combined installs across 39 listings; WeChat, WeCom and QQ data skills for archiving, transcription and publishing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mcncarl-yichen-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "wechat", "transcription", "archiving"]
---

# Yichen Skills - Setup Guide

**Source:** [mcncarl/yichen-skills](https://www.skills.sh/mcncarl/yichen-skills) via skills.sh - 1.4K combined installs across 39 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 5,633 stars, NOASSERTION license (the repository restricts use to personal, non-commercial use), `main` branch, last pushed 2026-12-25, standalone skills at the repo root plus one Codex plugin under `plugins/`, 207 files.
**Category:** WeChat, WeCom and QQ data, archiving, transcription and publishing
**Quality Tier:** 🟠 Orange. 20 of 39 sampled skills, 3 scanners each: 34 Pass, 19 Warn, 7 Fail.

mcncarl/yichen-skills ships 9 standalone skills and one Codex plugin for creators and developers using Claude Code, Codex and other compatible agents. The skills cover WeChat, WeCom and QQ local data vaults, WeChat article reading and archiving, transcription, bookmark export and X Articles publishing. Research starts with a separate open-source project, Yichen Research.

The repository is licensed for personal learning and non-commercial personal use, with commercial use requiring prior written permission. skills.sh indexes 39 listings, but many lower-count entries are retired or consolidated: the README maps yichen-unified-search, yichen-web-research and yichen-wechat-mp-batch-exporter to their current replacements, and several listings have no counterpart in the current tree.

## Installation

The first command lists every skill; the second installs the WeChat article reader as an example:

```bash
npx skills add mcncarl/yichen-skills --list
npx skills add mcncarl/yichen-skills --skill yichen-wechat-reader
```

The Grok consult plugin installs through the included Codex marketplace:

```bash
codex plugin marketplace add mcncarl/yichen-skills --ref main
codex plugin add yichen-grok-consult@yichen-skills
```

External services, accounts and paid quotas require separate setup. Cloud transcription uploads audio to the chosen provider, so sensitive recordings should use local Whisper.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| yichen-wechat-local-vault | 162 | Read, decrypt and query local WeChat databases on macOS and Windows into a private vault: chats, contacts, Favorites, Moments and media. |
| yichen-content-archive | 113 | Save public links from ten platforms into a local, searchable library of text, images, video and transcripts. |
| yichen-unified-search | 100 | Retired; the README directs social-platform search to Yichen Research and ordinary web pages to the agent's own search. |
| yichen-web-research | 95 | Retired; the README folds web research into Yichen Research. |
| yichen-asr | 93 | Transcribe local audio and video to text, timestamps or SRT via StepFun, Doubao or local Whisper. |
| yichen-bookmarks-export | 92 | Export your own Douyin, Xiaohongshu or X bookmarks to a local link list, read-only. |
| yichen-wechat-mp-batch-exporter | 69 | Retired; the README directs to yichen-wechat-reader for one article or the local edition for account archives. |
| yichen-jianying-edit | 55 | Retired; the README says the page has been taken down and points to yichen.ai. |
| yichen-wecom-local-vault | 54 | Read, decrypt and query local WeCom 5.x desktop databases on macOS into a private read-only vault. |
| yichen-agent-memory | 52 | Share local memory across agents via Mote: Markdown records and search indexes. |
| x-article-draft-uploader | 48 | Save Markdown as an X Articles draft with covers, inline images and tables. |
| yichen-x-slicer | 42 | No counterpart in the current tree; not described in the README. |
| yichen-codex-chatgpt | 39 | No counterpart in the current tree; the README lists the yichen-chatgpt family as no longer maintained. |
| yichen-mac-wechat-dual-open | 37 | No longer maintained per the README. |
| yichen-chatgpt-web-research | 37 | No counterpart in the current tree; web research folds into Yichen Research per the README. |
| yichen-volc-asr | 35 | No counterpart in the current tree; Volcengine (Doubao) transcription is documented inside yichen-asr. |

The remaining 23 indexed listings range from 3 to 31 installs.

## Why This Matters for Hermes Agents

Local chat data is valuable and easy to mishandle, and the hard part is not reading a database but doing it read-only, decrypting keys without leaking them, and staying inside the user's own data. These skills package that discipline as a private vault, so a Hermes agent queries chats, contacts, Favorites and Moments without pushing private data to a third party.

The companion skills round out a creator workflow: archive public links, transcribe recordings, export bookmarks, and draft X Articles, each with a clear boundary for what data leaves the machine. The license is the main caveat for builders: it is non-commercial by default, so internal or client work needs the author's written permission.

## Usage

| You say | What happens |
|---|---|
| "Transcribe this recording" | Loads yichen-asr and routes to StepFun, Doubao or local Whisper. |
| "Export my Douyin favorites" | Loads yichen-bookmarks-export and notes the links from a signed-in browser. |
| "Archive these public links" | Loads yichen-content-archive and saves text, images and video locally. |
| "Search my local WeChat chats" | Loads yichen-wechat-local-vault and queries the private vault read-only. |
| "Save this WeChat article as Markdown" | Loads yichen-wechat-reader and saves the article with its images. |
| "Draft an X Article from this Markdown" | Loads x-article-draft-uploader and saves a draft with covers and tables. |
| "Share memory across my agents" | Loads yichen-agent-memory and manages Mote records and indexes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mcncarl/yichen-skills/main/yichen-asr/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/mcncarl/yichen-skills/main/yichen-wechat-local-vault/SKILL.md | head -8
```

After installing, open a fresh session and check the client's active skills folder and the `name` in `SKILL.md` if a skill does not load.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| yichen-wechat-local-vault | Pass | Warn | Warn |
| yichen-content-archive | Pass | Pass | Warn |
| yichen-unified-search | Fail | Warn | Warn |
| yichen-web-research | Pass | Pass | Warn |
| yichen-asr | Pass | Warn | Fail |
| yichen-bookmarks-export | Pass | Pass | Fail |
| yichen-wechat-mp-batch-exporter | Pass | Warn | Pass |
| yichen-jianying-edit | Pass | Pass | Pass |
| yichen-wecom-local-vault | Pass | Warn | Fail |
| yichen-agent-memory | Pass | Pass | Fail |
| x-article-draft-uploader | Pass | Fail | Pass |
| yichen-x-slicer | Pass | Pass | Warn |
| yichen-codex-chatgpt | Pass | Warn | Warn |
| yichen-mac-wechat-dual-open | Pass | Pass | Pass |
| yichen-chatgpt-web-research | Pass | Warn | Pass |
| yichen-volc-asr | Pass | Warn | Pass |
| yichen-wecom-operations | Pass | Warn | Warn |
| wechat-daily | Warn | Warn | Fail |
| yichen-jianying-editor | Pass | Pass | Pass |
| yichen-video-content | Pass | Pass | Warn |

The sample covers 20 of 39 indexed listings with 34 Pass, 19 Warn and 7 Fail across the three scanners. Fail cells land on yichen-unified-search (Gen Agent Trust Hub), x-article-draft-uploader (Socket) and five Snyk Fails (yichen-asr, yichen-bookmarks-export, yichen-wecom-local-vault, yichen-agent-memory, wechat-daily). The other 19 listings were not sampled.

## Limitations

- Snapshot data, verified 2027-01-01: 1,388 combined installs across 39 indexed listings; 5,633 GitHub stars; NOASSERTION (personal, non-commercial license); last pushed 2026-12-25. Counts drift over time.
- Only 20 of the 39 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The repository license forbids commercial use without prior written permission; GitHub reports NOASSERTION while the repo LICENSE spells out the non-commercial terms.
- The install index outruns the tree: yichen-x-slicer, yichen-volc-asr, yichen-chatgpt-web-research and yichen-codex-chatgpt have no counterpart in the current tree, and several older entries are retired.
- Cloud transcription uploads audio to the chosen provider; the Volcengine (Doubao) route first uploads to your own bucket, so sensitive recordings should use local Whisper.

## Related

- [Codex Claude Academic Skills - Chinese Research Suite](/hermes/skills/catalog/codex-claude-academic-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Claude Video Watch Skill - Agent Video Input Setup](/hermes/skills/catalog/claude-video-watch-skill-setup)
- [Second Brain - Obsidian Vault Maintained by Agents Setup](/hermes/skills/catalog/second-brain-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Confirm the license scope before commercial use; it is not a standard permissive OSI license.
- Use `--list` to see every available skill before installing one.
- For sensitive audio, pick local Whisper inside yichen-asr rather than a cloud provider.
- Keep chat databases, exports and private configuration outside the repository.
- Prefer Yichen Research for social-platform search; the unified-search entry is retired.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
