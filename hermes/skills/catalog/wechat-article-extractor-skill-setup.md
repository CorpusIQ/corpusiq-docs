---
title: "WeChat Article Extractor - Article Extraction Setup"
description: "freestylefly/wechat-article-extractor-skill: 3.9K installs across 1 listing; extracts WeChat article metadata and content from mp.weixin.qq.com URLs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wechat-article-extractor-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "wechat", "content extraction", "node.js"]
---

# WeChat Article Extractor - Setup Guide

**Source:** [freestylefly/wechat-article-extractor-skill](https://www.skills.sh/freestylefly/wechat-article-extractor-skill) via skills.sh - 3.9K combined installs across 1 indexed listing; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [freestylefly/wechat-article-extractor-skill](https://github.com/freestylefly/wechat-article-extractor-skill), 146 stars, no LICENSE file, branch master, last pushed 2026-02-19, not archived. A single SKILL.md at the repo root with scripts/extract.js and scripts/errors.js carrying the extraction logic.

**Category:** WeChat content extraction - pull article title, author, content and cover image metadata from mp.weixin.qq.com URLs, including search result and error-handling cases.

**Quality Tier:** 🟡 Yellow - the sampled skills carry Warn verdicts but no Fail.

wechat-article-extractor is a Claude Code skill that turns a WeChat Official Account article link into structured metadata and content. Given an mp.weixin.qq.com URL, it returns the article title, author, summary, publish time, the account name, alias, avatar and description, plus the article HTML content and cover image URL. It handles the article types WeChat serves: regular posts, video, image sets, voice, plain text and republished articles.

The extractor is a Node.js package that wraps cheerio for server-side HTML parsing, dayjs for date formatting, request-promise for HTTP, qs for query strings and lodash.unescape for entity decoding. It covers a wide error surface with a numbered code table (expired links, deleted content, migrated accounts, rate limiting and 18 more) and can also parse WeChat search results from weixin.sogou.com.

## Installation

In Claude Code, install the skill directly:

```
/skill install wechat-article-extractor
```

Or install from a directory path:

```
/skill install /path/to/wechat-article-extractor-skill
```

Manual clone and dependency install:

```bash
git clone https://github.com/freestylefly/wechat-article-extractor-skill.git
cd wechat-article-extractor-skill
npm install
```

The repo is also indexed on skills.sh, so the standard CLI works:

```bash
npx skills add freestylefly/wechat-article-extractor-skill
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wechat-article-extractor | 3,938 | Extract title, author, summary, publish time, account info, HTML content and cover image from a WeChat article URL. |

No indexed listings fall below the 500-install threshold; the single listing appears above.

## Why This Matters for Hermes Agents

WeChat articles live behind a mobile-first page structure that changes over time, and a naive scraper breaks on deleted content, migrated accounts, rate limits or republished posts. This skill bundles that operational knowledge into one loadable contract: a single extract function, a stable response schema, and a numbered error code table the agent can branch on instead of guessing. For an agent that needs to summarize, archive or repurpose WeChat articles, the value is a deterministic parse that also reports why it failed, which is what makes the difference between a silent miss and a recoverable error. The skill also follows transfer links and can pull the source metadata for republished articles, which a plain HTML fetch would silently drop.

## Usage

| You say | What happens |
|---|---|
| "Extract this WeChat article" | The skill fetches and parses the mp.weixin.qq.com URL into title, author, content and metadata. |
| "What did this WeChat article say?" | The skill returns the HTML content plus summary and publish time for downstream reading. |
| "Save this WeChat article as Markdown" | The skill's example flow writes title, author, publish time and content to a .md file. |
| "Extract several WeChat articles in a row" | The batch example loops over URLs with a delay to avoid rate limiting. |
| "This article moved to a new account" | The follow-transfer option resolves the migrated account link automatically. |
| "Parse a Sogou WeChat search result" | The skill handles weixin.sogou.com result pages in addition to article pages. |

## Verification

```bash
# Read the skill contract before installing
curl -fsSL https://raw.githubusercontent.com/freestylefly/wechat-article-extractor-skill/master/SKILL.md | head -n 12
# Inspect the core extraction entry point
curl -fsSL https://raw.githubusercontent.com/freestylefly/wechat-article-extractor-skill/master/scripts/extract.js | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wechat-article-extractor | Warn | Pass | Warn |

The single sampled skill carries a Gen Agent Trust Hub Warn and a Snyk Warn, with no Fail verdict.

## Limitations

- Snapshot data, verified December 7, 2026: 3,938 combined installs across 1 indexed listing; 146 GitHub stars; no LICENSE file; last pushed 2026-02-19. Counts drift over time.
- The repo default branch is master, not main; keep master in every raw URL.
- The README declares an MIT license and links a LICENSE file, but no LICENSE file exists in the repo (GitHub reports no license).
- The README's manual clone snippet uses a placeholder owner (yourusername); the real repo is freestylefly/wechat-article-extractor-skill.
- WeChat page structure can change and some articles require login; the README advises rate limiting and checking for the latest version.

## Related

- [GZH Design - WeChat Article Layout Skill Setup](/hermes/skills/catalog/gzh-design-skill-setup)
- [WeChat Pay Skills - Chinese Payments Setup](/hermes/skills/catalog/wechatpay-skills-setup)
- [WeChat Skyline Skills - Mini Program Rendering Setup](/hermes/skills/catalog/wechat-skyline-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add a delay between batch requests; frequent calls can get the IP temporarily blocked.
- Keep shouldReturnContent true by default so downstream steps get the article HTML.
- Let the follow-transfer option resolve migrated accounts instead of failing on the old link.
- Branch on the numbered error codes (expired, deleted, rate-limited) rather than treating every failure as generic.
- Respect WeChat's terms of use; the README itself flags the anti-scraping risk.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
