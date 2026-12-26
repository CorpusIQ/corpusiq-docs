---
title: "AI Skill Scholar - OpenAlex Research Skills Setup"
description: "dsebastien/ai-skill-scholar: 0.4K combined installs across 3 listings; key-free literature search and review skills built on the OpenAlex API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dsebastien-ai-skill-scholar-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "literature review", "openalex", "academic research", "citations"]
---

# AI Skill Scholar - Setup Guide

**Source:** [dsebastien/ai-skill-scholar](https://www.skills.sh/dsebastien/ai-skill-scholar) via skills.sh - 0.4K combined installs across 3 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 20 stars, MIT license, `main` branch, last pushed 2026-04-16, each skill is `skills/<name>/SKILL.md` with a `scripts/` directory, 9 files.
**Category:** Academic research (paper discovery, citations and literature review via OpenAlex)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 3 Warn, 0 Fail.

dsebastien/ai-skill-scholar is a suite of three Agent Skills for research paper discovery and literature review across arXiv, conferences, journals and books, built on the OpenAlex Graph API. It needs no API key and uses only stdlib Python, so it runs with zero dependencies. It complements the sibling dsebastien/ai-skill-arxiv suite, which covers preprints only.

The suite exists because preprint search misses journal articles, conference proceedings and books, and carries no citation counts, which are the first-order quality signal in a field. OpenAlex supplies both the breadth and the citation graph for free. The literature-review skill is where the three compose: it orchestrates scholar-search and, optionally, arxiv-search into a single two-pass review.

## Installation

Install all three skills, or pick one by name:

```bash
npx skills add dsebastien/ai-skill-scholar --skill '*'
npx skills add dsebastien/ai-skill-scholar --skill scholar-search
npx skills add dsebastien/ai-skill-scholar --skill scholar-citations
npx skills add dsebastien/ai-skill-scholar --skill literature-review
```

For a manual install, copy the folders into the agent's skills directory:

```bash
git clone https://github.com/dsebastien/ai-skill-scholar.git
cp -r ai-skill-scholar/skills/scholar-search ~/.claude/skills/
```

Note that literature-review invokes scholar-search as a subprocess, so install them together. It also integrates with arxiv-search and arxiv-analyze from ai-skill-arxiv if those are installed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scholar-search | 152 | Search OpenAlex by topic, venue, year, citations and concepts; returns metadata with reconstructed abstracts and external IDs. |
| scholar-citations | 128 | Citation graph: fetch a paper's references and citing papers, filtered by year and minimum citations. |
| literature-review | 112 | Two-pass review orchestrator: wide search, title/abstract screening, full-text on a shortlist and a structured synthesis. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Citation counts are the first-order quality signal when wading into a field, and preprint-only search misses journals, conferences and books. OpenAlex provides both the breadth and the citation graph, free and with no API key, so a Hermes agent can run discovery without provisioning credentials. The skills are stdlib-only Python, which means no dependency install beyond Python 3.11.

The literature-review skill is where they compose: it orchestrates scholar-search and optionally arxiv-search into a single two-pass review with deduplication, screening and structured synthesis, persisting state so a long review can pause and resume. For a builder, that turns a broad research question into a repeatable, staged workflow instead of a one-off prompt.

## Usage

| You say | What happens |
|---|---|
| "Find high-citation papers on mechanistic interpretability" | Loads scholar-search and returns ranked works with abstracts and open-access links. |
| "What papers cite 1706.03762?" | Loads scholar-citations and returns the citing papers with a minimum-year filter. |
| "Do a literature review on sparse autoencoders" | Loads literature-review, runs the two-pass search and screening, then writes a structured synthesis. |
| "Search papers from ICLR and NeurIPS" | Loads scholar-search and filters results by venue and year. |
| "What does 1706.03762 build on?" | Loads scholar-citations and returns the paper's references. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dsebastien/ai-skill-scholar/main/skills/scholar-search/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dsebastien/ai-skill-scholar/main/skills/scholar-citations/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scholar-search | Pass | Pass | Warn |
| scholar-citations | Pass | Pass | Warn |
| literature-review | Pass | Pass | Warn |

The sample covers all 3 indexed listings, with 6 Pass, 3 Warn and 0 Fail across the three scanners. Each skill carries a single Warn from Snyk, and no scanner reported a Fail.

## Limitations

- Snapshot data, verified 2026-12-26: 392 combined installs across 3 indexed listings; 20 GitHub stars; MIT; last pushed 2026-04-16. Counts drift over time.
- OpenAlex reference lists can be sparse for very recent preprints (last ~6 months); if references return empty, use arxiv-analyze on the paper instead.
- The skills self-throttle at 5 requests per second, below OpenAlex's 10 req/sec public ceiling.
- literature-review depends on scholar-search as a subprocess, so they must be installed together.
- The suite is a companion to ai-skill-arxiv, which is needed for broader preprint coverage.

## Related

- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [HKUSTDial Supervisor Skills - Setup Guide](/hermes/skills/catalog/hkustdial-supervisor-skills-setup)
- [CCFA Skills - Academic Paper and Research Suite](/hermes/skills/catalog/ccfa-skills-setup)
- [Exa Agent Skills - Neural Search API Setup](/hermes/skills/catalog/exa-labs-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set OPENALEX_EMAIL to join OpenAlex's polite pool for priority routing on large searches.
- Install scholar-search together with literature-review, since the review skill calls it as a subprocess.
- Reconstructed abstracts come free: OpenAlex stores them inverted and the scripts rebuild normal prose.
- For very recent preprints with empty references, fall back to arxiv-analyze --tier tex to parse the bibliography.
- Pass arXiv IDs, DOIs or OpenAlex W-ids directly to scholar-citations; it accepts all three.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
