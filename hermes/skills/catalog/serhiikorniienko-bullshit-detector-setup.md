---
title: "Bullshit Detector Skills - Fact-Check Setup Guide"
description: "serhiikorniienko/bullshit-detector: 0.6K combined installs across 7 listings; agent skills that fact-check the internet with a 0-10 BS score."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/serhiikorniienko-bullshit-detector-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "fact checking", "claim verification", "content analysis"]
---

# Bullshit Detector Skills - Setup Guide

**Source:** [serhiikorniienko/bullshit-detector](https://www.skills.sh/serhiikorniienko/bullshit-detector) via skills.sh - 0.6K combined installs across 7 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 180 stars, MIT license, `main` branch, last pushed 2026-09-29, skills grouped under `skills/<category>/<skill>/SKILL.md` (analysis/, ingestion/, publishing/), 151 files.
**Category:** Fact-checking and content analysis (claim verification, BS scoring, summarization, explanation, publishing)
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 16 Pass, 5 Warn, 0 Fail.

serhiikorniienko/bullshit-detector is a set of portable Agent Skills that fact-check the internet. Point an agent at a YouTube video, article, tweet or PDF and it extracts every claim, verifies each against independent sources via web search, and produces a report card with per-claim verdicts and a 0-10 BS score instead of taking the content at face value.

The skills split fetching from judging: ingestion scripts do the deterministic work of turning any source into clean text with metadata, while analysis skills reason over that normalized text. Self-contained Python scripts keep the suite portable across Claude Code, Codex, Copilot, Cursor, Gemini CLI, OpenCode and Zed.

## Installation

Run the skills.sh installer and pick the skills and agents you want:

```bash
npx skills@latest add SerhiiKorniienko/bullshit-detector
```

As a Claude Code plugin, run `/plugin marketplace add SerhiiKorniienko/bullshit-detector` then `/plugin install bullshit-detector@serhii-korniienko`. Pick one install method, not both, or Claude Code ends up with two copies of every skill. The fetch-content script needs uv to self-resolve its dependencies.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bullshit-detector | 110 | Fact-check content claim by claim, verify each against sources, and score it 0-10 on a BS scale. |
| fetch-content | 97 | Fetch and normalize any content into clean text with metadata: YouTube, TikTok, articles, PDFs, tweets and files. |
| explain | 97 | Explain content or concepts at ELI5, practitioner or expert depth with a jargon glossary. |
| summarize | 95 | Produce a structured summary with TLDR, timestamped key points, quotes and a worth-it call. |
| share | 91 | Turn a report into ready-to-paste posts for X, LinkedIn, Facebook, Reddit, Hacker News or a newsletter. |
| coverage-check | 69 | Count independent origins behind news coverage, collapsing reprints and wire copy into single sources. |
| report-card | 65 | Render a finished report as a self-contained HTML page that prints to PDF. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Viral content rewards confidence and production value, neither of which is evidence, and an agent that repeats a claim from model memory is doing the same thing. This suite forces a discipline Hermes agents need: extract every discrete claim, verify each against an independent source, and refuse a verdict when no source exists.

The fetch-and-judge separation also makes the tool durable: analysis skills only ever see normalized text, so adding a new source type touches no reasoning logic. The suite ships honest limits too, including a measured 70 percent claim-recovery rate on its own evaluation corpus, which is exactly the kind of self-reporting a fact-checking tool should publish.

## Usage

| You say | What happens |
|---|---|
| "Is this video bullshit?" | Loads fetch-content then bullshit-detector and returns a report card with verdicts and a BS score. |
| "Summarize this article" | Loads summarize and returns a TLDR with timestamped key points and notable quotes. |
| "Explain the part at 12:30" | Loads explain and walks through the concept at the depth you ask for. |
| "How many outlets really reported this?" | Loads coverage-check and collapses reprints and wire copy into single origins. |
| "Make this shareable" | Loads share and produces posts for X, LinkedIn or a newsletter plus an image carousel. |
| "Give me an HTML report I can send" | Loads report-card and renders a self-contained page that prints to PDF. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/serhiikorniienko/bullshit-detector/main/skills/analysis/bullshit-detector/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/serhiikorniienko/bullshit-detector/main/skills/ingestion/fetch-content/SKILL.md | head -8
```

After installing, confirm the skills are present in the agent's skills directory and that uv is available for the fetch-content script.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bullshit-detector | Pass | Pass | Warn |
| fetch-content | Pass | Pass | Warn |
| explain | Pass | Pass | Warn |
| summarize | Pass | Pass | Warn |
| share | Pass | Pass | Pass |
| coverage-check | Pass | Pass | Warn |
| report-card | Pass | Pass | Pass |

All 7 indexed listings were sampled, with 16 Pass, 5 Warn and 0 Fail across the three scanners. The five Warn cells all land on Snyk, and no skill carries a Fail verdict.

## Limitations

- Snapshot data, verified 2027-01-02: 624 combined installs across 7 indexed listings; 180 GitHub stars; MIT; last pushed 2026-09-29. Counts drift over time.
- The suite checks premises, not reasoning: a bad inference drawn from true facts is not caught.
- It can only cite what it can reach; outlets that block agent crawlers never appear, and SEO content can fill the gap.
- Verdicts vary between runs because web search is non-deterministic; treat a single report as one reading, not a measurement.
- The install commands use the README's SerhiiKorniienko casing while the skills.sh source is lowercase serhiikorniienko.

## Related

- [Deep Research Skill - Citation-Tracked Research Setup](/hermes/skills/catalog/claude-deep-research-skill-setup)
- [Grounded Citations - Skill Setup Guide](/hermes/skills/catalog/grounded-citations-setup)
- [Tavily Research - AI-Powered Deep Research with Citations](/hermes/skills/catalog/tavily-research-setup)
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask "is this bullshit?" with a URL rather than pasting a summary; the fetch step pulls the real text and metadata.
- Read the eval results before trusting the score: the suite reports its own 70 percent claim-recovery rate openly.
- Use coverage-check when a claim looks confirmed by many outlets; it separates origins from reprints.
- Pick the plugin or the skills.sh install, not both, to avoid duplicate skill copies in Claude Code.
- Run the detector on your own drafts before publishing to catch the claims a hostile reader would attack first.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
