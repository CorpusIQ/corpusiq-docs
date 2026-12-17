---
title: "WeChat Studio - Official Account Publishing Setup"
description: "chouheiwa/wechat-studio: 0.4K combined installs across 1 listing; Markdown to WeChat HTML, image upload and draft publishing skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chouheiwa-wechat-studio-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "wechat", "publishing", "markdown", "content"]
---

# WeChat Studio - Setup Guide

**Source:** [chouheiwa/wechat-studio](https://www.skills.sh/chouheiwa/wechat-studio) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-03-13, SKILL.md at the repo root with lib/, scripts/ and themes/.
**Category:** WeChat Official Account publishing
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

chouheiwa/wechat-studio is a full publishing pipeline for a WeChat Official Account. The wechat-studio skill turns Markdown into WeChat-compatible HTML with inline styles via YAML themes, uploads images to the WeChat material library with caching, replaces placeholders, and publishes article drafts or image posts in one command.

The README is written in Chinese and deliberately keeps the skill thin: Node.js scripts handle rendering, file I/O and the WeChat API, while layout, style writing and AI-trace removal are left to the AI. Credentials come from environment variables or a config file.

## Installation

```bash
npm install
```

Requires Node.js 18+. Then set WeChat Official Account credentials:

```bash
export WECHAT_APP_ID=your_appid
export WECHAT_SECRET=your_secret
```

or use a config file at ./wechat-studio.yaml, ~/.wechat-studio.yaml or ~/.config/wechat-studio/config.yaml. The README carries no npx skills line; the skills.sh listing command is:

```bash
npx skills add chouheiwa/wechat-studio
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wechat-studio | 401 | Publish to a WeChat Official Account: Markdown to WeChat HTML via YAML themes, image upload with caching, placeholder replacement, article drafts and image posts. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

WeChat is where much of the Chinese-speaking market reads, but its editor wants inline-styled HTML, not Markdown, and its media uploads go through a material library rather than arbitrary URLs. An agent that tries to paste raw Markdown into the WeChat editor produces broken layout. This skill closes that gap by doing exactly the parts an AI does poorly: rendering, file I/O and the WeChat API.

For Hermes builders it is also a clean example of skill minimalism. The skill layer only exposes the operations that need a script; styling, voice and AI-trace removal stay in the model, so the same tool can produce very different articles depending on the prompt.

## Usage

| You say | What happens |
|---|---|
| `Convert this Markdown article to WeChat HTML.` | Renders the Markdown through a YAML theme into inline-styled WeChat HTML. |
| `Publish this article as a WeChat draft.` | Runs the Markdown to render to image-replace to final HTML pipeline and creates a draft. |
| `Post an image post.` | Creates an image message post with uploaded images. |
| `Upload these local images to the WeChat material library.` | Uploads images with caching for reuse. |
| `Write this in Dan Koe style.` | Applies the Dan Koe writing style guide, driven by the AI. |
| `Remove AI traces from this draft.` | Applies the 22 AI-writing-pattern detection and cleanup rules. |

## Verification

Probe the SKILL.md before installing. It sits at the repo root on the `main` branch and returns 200:

```bash
curl -fsSL https://raw.githubusercontent.com/chouheiwa/wechat-studio/main/SKILL.md | head -20
```

The repo also ships scripts/ for each pipeline step (convert, upload-image, replace-images, publish, create-draft, create-image-post), themes/ YAML files and a proxy-server build for remote publishing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wechat-studio | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. The wechat-studio skill passes all three scanners with no Fail cell; the Yellow tier reflects the missing license rather than a scanner finding.

## Limitations

- Snapshot data, verified 2026-12-16: 401 combined installs across 1 indexed listing; 5 GitHub stars; no LICENSE file; last pushed 2026-03-13. Counts drift over time.
- No license declared: the repo has no LICENSE file, so treat it as all-rights-reserved unless the owner grants terms.
- The README is in Chinese; non-Chinese readers should rely on SKILL.md and the script names.
- Upload and draft features require WeChat Official Account credentials; without them, only local rendering works.
- The README has no npx skills line; npm install plus the skills.sh listing command are the install paths.
- Single-maintainer repo with a 5-star profile and a March 2026 last push.

## Related

- [GZH Design - WeChat Article Layout Skill Setup](/hermes/skills/catalog/gzh-design-skill-setup)
- [WeChat Article Extractor - Article Extraction Setup](/hermes/skills/catalog/wechat-article-extractor-skill-setup)
- [WeRead Skills - Tencent WeChat Reading Agent Skill Setup](/hermes/skills/catalog/weread-skills-setup)
- [WeCom CLI Skills - Enterprise WeChat Agent Suite Setup](/hermes/skills/catalog/wecom-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use a config file (~/.config/wechat-studio/config.yaml) instead of exporting credentials per shell.
- Pick one theme (autumn-warm, spring-fresh, ocean-calm) and keep it consistent across posts.
- The proxy server (npm run build:proxy-server:sea) enables remote publishing and needs Node.js 25.5.0+ to build.
- The Dan Koe style and AI-trace removal are AI-driven, no scripts required; ask for them in the prompt rather than as a CLI flag.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
