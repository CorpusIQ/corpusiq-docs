---
title: "Claude Writing Skills - Long-form Writing Toolkit Setup"
description: "xiaomoboy/claude-writing-skills: 0.4K combined installs across 5 listings; Claude Code skills for long-form writers to research, score and publish."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xiaomoboy-claude-writing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "content creation", "publishing"]
---

# Claude Writing Skills - Setup Guide

**Source:** [xiaomoboy/claude-writing-skills](https://www.skills.sh/xiaomoboy/claude-writing-skills) via skills.sh - 0.4K combined installs across 5 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 35 stars, MIT license, `main` branch, last pushed 2026-12-18, five skills under `skills/<name>/` with a SKILL.md, README and scripts per skill, 43 files.
**Category:** Long-form writing and multi-platform publishing (research, scoring, rewriting, publishing)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 6 Pass, 9 Warn, 0 Fail.

xiaomoboy/claude-writing-skills is a toolkit of five Claude Code skills for long-form content creators, extracted from a real working writing setup. Each skill is opinionated, narrow in scope and meant to compose: research-collector gathers sources, article-optimizer and score-optimizer score and rewrite, publisher-wechatsync publishes, and yt-dlp-direct handles media downloads.

Two design principles run through the suite: one skill, one job, with explicit boundaries the skills refuse to cross, and real tools over LLM-only, where a CLI already does the job (yt-dlp, nlm, wechatsync, codex) the skill wraps operational knowledge around it. Skill frontmatter is English so descriptions trigger correctly, while skill bodies are written in Chinese, the author's working language.

## Installation

The skills.sh listing command installs the suite; the README itself carries no `npx skills add` line:

```bash
npx skills add xiaomoboy/claude-writing-skills
```

The README installs it as a Claude Code marketplace, then the plugin:

```text
/plugin marketplace add xiaomoBoy/claude-writing-skills
/plugin install claude-writing-skills@claude-writing-skills
```

That gives you all 5 skills. Each skill may need its own upstream CLI (yt-dlp, nlm, codex, wechatsync); see INSTALL.md for the full per-OS install guide with verification and troubleshooting.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| yt-dlp-direct | 76 | Download or inspect online audio and video with the installed yt-dlp CLI: single videos, playlists, audio and subtitle extraction, format inspection. |
| article-optimizer | 76 | Iterate one article against a fixed viral-scoring rubric to raise its score, with single-article scoring and rewrite loops. |
| research-collector | 71 | Gather YouTube videos and web articles into a NotebookLM notebook, run analysis queries and save markdown results. |
| publisher-wechatsync | 71 | Publish a finished markdown draft to Zhihu, Juejin, CSDN and WeChat Official Account via the wechatsync CLI with pre-flight checks and dry-run. |
| score-optimizer | 69 | Calibrate or improve the viral-scoring rubric itself by batch-scoring labeled samples. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Long-form writing is a workflow where a single catch-all prompt fails: research, scoring, rewriting and publishing each have their own failure modes. This suite breaks the workflow into five composable skills with hard boundaries, so a Hermes agent picks the one job it is doing instead of running a vague end-to-end instruction.

The real-tools principle matters for reliability. Where a CLI already does the job well (yt-dlp for downloads, nlm for NotebookLM research, wechatsync for cross-platform publishing, codex for scoring), the skill wraps operational knowledge around it rather than reinventing it in pure prompt, which gives repeatable command construction instead of improvisation.

The suite also models a clean publishing safety path: publisher-wechatsync runs pre-flight auth checks and a dry-run before syncing, so an agent can preview exactly what it will post to several platforms before anything goes live.

## Usage

| You say | What happens |
|---|---|
| "Collect sources for my article topic" | Loads research-collector, gathers YouTube videos and web articles into a NotebookLM notebook, runs analysis queries and saves markdown. |
| "Publish my finished draft to multiple platforms" | Loads publisher-wechatsync, checks auth, normalizes image paths, runs a dry-run and then syncs. |
| "Score my article against the viral rubric" | Loads article-optimizer and returns a 9-dimension score JSON, then iterates rewrites round by round. |
| "My scorer is too lenient on title_score" | Loads score-optimizer and re-runs the prompt on labeled samples to compare and calibrate. |
| "Download this YouTube playlist as audio" | Loads yt-dlp-direct and constructs the exact yt-dlp invocation, then runs it. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xiaomoboy/claude-writing-skills/main/skills/article-optimizer/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/xiaomoboy/claude-writing-skills/main/skills/research-collector/SKILL.md | head -12
```

After installing, confirm the skills are present in the agent's skills directory, and confirm the per-skill CLI dependencies (yt-dlp, nlm, codex, wechatsync) are on PATH for the skills you use.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| yt-dlp-direct | Pass | Pass | Warn |
| article-optimizer | Warn | Pass | Warn |
| research-collector | Warn | Warn | Warn |
| publisher-wechatsync | Warn | Pass | Pass |
| score-optimizer | Warn | Pass | Warn |

The sample covers all 5 of 5 indexed listings with 6 Pass, 9 Warn and 0 Fail across the three scanners. Gen Agent Trust Hub returns Warn on four of the five skills (article-optimizer, research-collector, publisher-wechatsync, score-optimizer), and Snyk warns on three; there are no Fail cells. The publisher-wechatsync skill requires a Wechatsync Chrome extension token, so treat that credential carefully.

## Limitations

- Snapshot data, verified 2026-12-30: 363 combined installs across 5 indexed listings; 35 GitHub stars; MIT; last pushed 2026-12-18. Counts drift over time.
- Skill bodies are written in Chinese while frontmatter is English; the descriptions trigger correctly, but reading the workflows and troubleshooting text needs Chinese.
- Each skill depends on an external CLI (yt-dlp, nlm, codex, wechatsync) that must be installed separately; the skill does not bundle them.
- publisher-wechatsync only publishes existing drafts as-is; it does not write, rewrite or choose topics.
- The README installs via the Claude Code plugin path; other runtimes are documented separately in INTEGRATIONS.md.

## Related

- [Walter Skills - 12 SEO Content Skills for Claude Setup](/hermes/skills/catalog/walterwritesai-walter-skills-setup)
- [wakariyasu - Rules and Skills for Clear Agent Writing](/hermes/skills/catalog/kulikala-wakariyasu-setup)
- [Chinese Webnovel Skills - Web Novel Writing Toolkit Setup](/hermes/skills/catalog/tance-mang-chinese-webnovel-skills-setup)
- [Humanize Writing Skill - AI Pattern Removal Setup](/hermes/skills/catalog/shir-danishyar-humanize-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the per-skill CLI dependencies for the skills you use; the suite works with zero config otherwise.
- Ask for the result, not the skill name; each skill refuses to cross its one-job boundary.
- Use publisher-wechatsync's dry-run to preview platform posts before anything goes live.
- Set CODEX_CLI_PATH, RESEARCH_OUTPUT_DIR or WECHATSYNC_TOKEN only when a skill needs a non-default value.
- For non-Claude runtimes (Cursor, Aider, Codex CLI), read INTEGRATIONS.md before assuming the plugin path applies.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
