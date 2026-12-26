---
title: "md2wechat - WeChat Official Account Publishing Setup"
description: "geekjourneyx/md2wechat-skill: 2.5K combined installs across 1 listing; a WeChat Official Account CLI for Markdown layout, AI images and drafts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/geekjourneyx-md2wechat-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "wechat", "markdown", "content publishing"]
---

# md2wechat - Setup Guide

**Source:** [geekjourneyx/md2wechat-skill](https://www.skills.sh/geekjourneyx/md2wechat-skill) via skills.sh - 2.5K combined installs across 1 indexed listing; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 3,867 stars, Source Available license (based on Business Source License 1.1; GitHub reports NOASSERTION), main branch, last pushed 2026-12-25, one skill at skills/md2wechat/SKILL.md plus an OpenClaw variant at platforms/openclaw/md2wechat/SKILL.md, 375 files.
**Category:** WeChat Official Account publishing (Markdown to WeChat HTML, AI cover and image generation, preview, draft upload, multi-platform draft sync)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

geekjourneyx/md2wechat-skill is a single-skill repo for md2wechat, a CLI that turns Markdown into a WeChat Official Account article: layout, cover and inline images, preview, and draft upload. skills.sh indexes one listing (md2wechat) with 2,527 combined installs. The repo ships the skill in two layouts, skills/md2wechat/SKILL.md and an OpenClaw variant under platforms/openclaw/md2wechat/SKILL.md.

The CLI installs via npm, Homebrew or go install, then runs discovery commands (capabilities, doctor, themes, layout, providers) and content commands (write, humanize, title suggest, generate_cover, generate_infographic). Conversion runs in a paid API mode for final HTML and images, or a free AI mode that emits prompts for a host agent. It also prepares multi-platform drafts for Zhihu, CSDN, Toutiao and Tencent Cloud Developer Community through a logged-in browser.

## Installation

The README installs the md2wechat CLI rather than a skills package. Pick one install path:

```bash
npm install -g @geekjourneyx/md2wechat@3.10.0
brew install geekjourneyx/tap/md2wechat
go install github.com/geekjourneyx/md2wechat-skill/cmd/md2wechat@v3.10.0
md2wechat config init --json
```

The README carries no npx skills add line; the skills.sh listing command is:

```bash
npx skills add geekjourneyx/md2wechat-skill
```

Preview and convert write HTML to a local file, and only the draft variants upload images or create a WeChat draft:

```bash
md2wechat inspect article.md --json
md2wechat preview article.md --output preview.html
md2wechat convert article.md --output article.html
md2wechat convert article.md --draft --cover cover.jpg
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| md2wechat | 2,527 | Convert Markdown to WeChat Official Account HTML: preview, image upload, cover and infographic generation, image posts, writer-style drafting, title suggestions, AI-trace removal, and draft upload. Also prepares unpublished Zhihu, CSDN, Toutiao and Tencent Cloud drafts through a logged-in browser. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

WeChat Official Account publishing is a long, fiddly chain: Markdown has to become valid WeChat HTML, layout and images must be generated, and the result must be checked before it reaches the draft box. This skill turns that chain into small, verifiable CLI commands an agent can run and check step by step instead of one opaque publish.

The inspect command matters for builders who want a pre-publish gate: it reports title, summary, images, cover and draft readiness as JSON, so an agent can fail the job before anything reaches the account. Conversion and image generation are explicit side effects; preview and plain convert never upload or create drafts until the agent asks for them.

The free AI mode matters for cost control: instead of paying for final HTML, the agent gets prompts it hands to its own host LLM, so layout and image spend stay optional. Multi-platform draft sync extends the same idea to Zhihu, CSDN, Toutiao and Tencent Cloud, where the agent prepares content locally and reuses the user's logged-in browser rather than holding credentials.

## Usage

| You say | What happens |
|---|---|
| "Convert my Markdown into a WeChat article" | Runs md2wechat convert article.md --output article.html and writes the styled HTML locally. |
| "Preview my article before I publish" | Runs md2wechat preview article.md --output preview.html so you can check the layout first. |
| "Check my article before it goes to drafts" | Runs md2wechat inspect article.md --json and reports title, summary, images, cover and draft readiness. |
| "Create the WeChat draft with a cover" | Runs md2wechat convert article.md --draft --cover cover.jpg to upload images and save a draft. |
| "Suggest a title for this post" | Runs md2wechat title suggest on the article. |
| "Make the writing sound less AI-generated" | Runs md2wechat humanize with a humanizer preset. |
| "Prepare this for Zhihu and CSDN too" | Runs md2wechat sync prepare article.md, then the host agent fills each draft through a logged-in browser. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/geekjourneyx/md2wechat-skill/main/skills/md2wechat/SKILL.md | head -8
```

After a CLI install, md2wechat version --json prints the installed version and confirms the binary is on PATH.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| md2wechat | Pass | Pass | Warn |

The single sampled skill carries 2 Pass and 1 Warn across the three scanners; the Warn sits in Snyk. Review that Snyk finding before production use.

## Limitations

- Snapshot data, verified 2026-12-26: 2,527 combined installs across 1 indexed listing; 3,867 GitHub stars; Source Available (BUSL 1.1 based, GitHub reports NOASSERTION); last pushed 2026-12-25. Counts drift over time.
- The license is Source Available, not a standard permissive license: free use is limited to personal non-commercial content creation, learning, research and evaluation.
- Paid API mode needs an md2wechat API key; the free AI mode emits prompts for a host agent instead of returning final HTML.
- Multi-platform draft sync relies on the host agent reusing a logged-in browser; the CLI does not start or drive a browser itself.
- skills.sh indexes a single listing; the repo also ships an OpenClaw variant under platforms/openclaw.

## Related

- [GZH Design - WeChat Article Layout Skill Setup](/hermes/skills/catalog/gzh-design-skill-setup)
- [WeChat Studio - Official Account Publishing Setup](/hermes/skills/catalog/chouheiwa-wechat-studio-setup)
- [WeChat Article Extractor - Article Extraction Setup](/hermes/skills/catalog/wechat-article-extractor-skill-setup)
- [OpenClaw WeChat - WeCom Channel Plugin Setup](/hermes/skills/catalog/xueheng-li-openclaw-wechat-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pin a version with @3.10.0 so the npm package does not drift to latest.
- Run md2wechat inspect article.md --json before convert so a missing cover or image is caught early.
- Try the free AI mode first to see the generated prompts before paying for API layout.
- Pass the same --wechat-account name to inspect and convert when managing multiple accounts.
- Keep image generation for jobs that need it; the discovery commands work without any key.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
