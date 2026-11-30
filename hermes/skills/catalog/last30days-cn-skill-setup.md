---
title: "Last30days CN Skill - Chinese Research Setup"
description: "jesseovo/last30days-skill-cn: 1.4K combined installs. A Chinese-language research skill for the last 30 days of discussion across 8 Chinese platforms."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/last30days-cn-skill-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "research", "chinese", "trend tracking"]
---

# Last30days CN Skill - Setup Guide

**Source:** [jesseovo/last30days-skill-cn](https://www.skills.sh/jesseovo/last30days-skill-cn) via skills.sh - 1.4K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [jesseovo/last30days-skill-cn](https://github.com/jesseovo/last30days-skill-cn) - 2,282 stars, NOASSERTION license, branch main, last pushed 2026-11-24; a 165-file repo with SKILL.md and README.md at the root, an English README.en.md, the skill body under skills/last30days/ and a large scripts/ tree with a scripts/lib/ Python module duplicated under skills/last30days/scripts/lib/.

**Category:** Research - a Chinese-language research skill for the last 30 days of discussion across eight Chinese platforms

**Quality Tier:** 🟡 Yellow - all three auditors warn on the one sampled listing.

The repo ships a single skill, last30days-cn, a Chinese-language research skill for agents that searches the last 30 days of discussion across eight Chinese platforms (Weibo, Xiaohongshu, Bilibili, Zhihu, Douyin, WeChat, Baidu and Toutiao), clusters cross-platform hot topics, and emits sourced reports plus a daily hot list. The skills.sh index lists one listing at 1,423 installs. GitHub reports NOASSERTION even though a LICENSE file sits in the tree and the README claims MIT.

## Installation

The README describes a copy-paste prompt rather than a literal command, so the install command comes from the skills.sh page:

```bash
npx skills add jesseovo/last30days-skill-cn
```

The skills.sh page shows one skill (last30days-cn) at 1.4K total installs. The README also offers a one-line prompt to send to any command-line-capable agent (Claude Code, Codex, Cursor, Gemini CLI) that installs the skill, checks the available data sources, runs the daily hot list, and prompts you for platform logins where needed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| last30days-cn | 1,423 | Search the last 30 days of discussion across eight Chinese platforms, cluster cross-platform hot topics by relevance, recency and engagement, and emit sourced reports plus a daily hot list. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

last30days-cn is a reference architecture for a multi-platform research agent: per-platform crawler modules (Weibo, Xiaohongshu, Bilibili, Zhihu, Douyin, WeChat, Baidu, Toutiao, with Hacker News, GitHub and Reddit opt-in), a pipeline that normalizes, deduplicates, scores and clusters results, and an output layer that keeps every claim pointing back to its original link in Markdown, JSON or offline HTML. Its honesty about coverage is the part worth copying: the report separates login-gated results from public search, and states plainly that public search lacks reliable engagement data and exact dates, so it is not a complete platform sample. That kind of provenance and coverage disclosure is exactly what a Hermes research agent should emit instead of a confident summary.

## Usage

| You say | What happens |
|---|---|
| "What is trending in AI today? Pick three worth following." | Searches the hot list and recent discussions, then returns the top three with sources. |
| "Research AI coding assistants over the last 7 days and compare platform takes." | Runs a timed-window topic sweep, groups the same story across platforms, and cites each source. |
| "Add Hacker News, GitHub and Reddit and make an offline report." | Brings in the optional overseas sources and writes an HTML report readable offline. |
| "Check today's all-platform hot list." | Returns the aggregated daily hot list across Chinese platforms and Hacker News. |

## Verification

Fetch the root skill definition before installing:

```bash
curl -sL https://raw.githubusercontent.com/jesseovo/last30days-skill-cn/main/SKILL.md
```

Read the English README for installation, platform coverage and usage terms:

```bash
curl -sL https://raw.githubusercontent.com/jesseovo/last30days-skill-cn/main/README.en.md
```

The skill body itself lives one level deeper; review it too:

```bash
curl -sL https://raw.githubusercontent.com/jesseovo/last30days-skill-cn/main/skills/last30days/SKILL.md
```

The tree holds 165 files, including a scripts/lib/ Python module that is duplicated under skills/last30days/scripts/lib/.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| last30days-cn | Warn | Warn | Warn |

All three auditors warn on the one sampled listing: Gen Agent Trust Hub, Socket and Snyk each flag it, which is why the tier above is Yellow. The verdicts do not cover the repo's other material facts. GitHub reports NOASSERTION even though a LICENSE file sits in the tree and the README claims MIT, so confirm the license before reuse. Several platforms require login for full coverage, and the crawlers talk to third-party endpoints, so review the per-platform modules before running broad sweeps.

## Limitations

- Snapshot data, verified 2026-11-29: 1,423 combined installs across 1 indexed listing; 2,282 GitHub stars; NOASSERTION license; last pushed 2026-11-24. Counts drift over time.
- GitHub reports NOASSERTION (no detected license) even though a LICENSE file is present in the tree and the README claims MIT; verify terms before reuse.
- Public search results lack reliable engagement metrics and exact dates, so they are not a complete platform sample; login-gated coverage varies by platform.
- The repo is large at 165 files, with a scripts/lib/ Python module duplicated under both scripts/ and skills/last30days/scripts/, so the surface area is bigger than a single SKILL.md.
- Default coverage is eight Chinese platforms; Hacker News, GitHub and Reddit are opt-in.

## Related

- [last30days Skill - Recent-Activity Research Setup](/hermes/skills/catalog/last30days-skill-setup)
- [Xiaohongshu Skills - RED Content Operations](/hermes/skills/catalog/xiaohongshu-skills-setup)
- [Tavily Research - AI-Powered Deep Research with Citations](/hermes/skills/catalog/tavily-research-setup)
- [CNKI Skills - Academic Search, Download & Zotero Setup](/hermes/skills/catalog/cookjohn-cnki-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read README.en.md and the root SKILL.md before installing; the curl paths above return both.
- Expect platform login prompts; the report distinguishes login-gated results from public search.
- Add Hacker News, GitHub and Reddit only when you need the overseas angle on a topic.
- Check the hosted daily hot list before running a full research sweep.
- Prefer npx skills add jesseovo/last30days-skill-cn for reproducibility.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
