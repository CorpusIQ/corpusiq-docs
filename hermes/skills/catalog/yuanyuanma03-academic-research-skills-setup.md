---
title: "Academic Research Skills - Literature to Manuscript Setup"
description: "yuanyuanma03/academic-research-skills: 1.5K combined installs across 59 listings; academic search, download, citation and Nature-style writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yuanyuanma03-academic-research-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "academic research", "literature search", "manuscript", "citations"]
---

# Academic Research Skills - Setup Guide

**Source:** [yuanyuanma03/academic-research-skills](https://www.skills.sh/yuanyuanma03/academic-research-skills) via skills.sh - 1.5K combined installs across 59 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 80 stars, MIT license, `main` branch, last pushed 2026-12-01, skills at `plugins/<name>/skills/<name>/SKILL.md` (481 files).
**Category:** Academic research, literature search and manuscript writing
**Quality Tier:** 🟠 Orange. 20 of 59 sampled skills, 3 scanners each: 44 Pass, 11 Warn, 5 Fail.

Academic Research Skills is a Claude Code and Codex plugin marketplace for the full academic workflow, from literature search to manuscript. It bundles 16 plugins: one per search platform (CNKI, ScienceDirect, Web of Science, PubMed), an 11-skill Nature writing suite, and the scansci-pdf retrieval hub that handles download, citation export and Zotero push.

The suite is split by platform and by stage. The platform plugins search and parse one database each, the nature-* skills cover writing, polishing, figures, citation and review, and scansci-pdf handles retrieval with legal-only download strategies and multi-route racing. The publisher documents a real end-to-end run on a clean machine, from search through a full literature review and manuscript skeleton with zero fabricated citations.

## Installation

The README installs via Claude Code marketplace commands, not `npx skills`; the skills.sh listing command is `npx skills add yuanyuanma03/academic-research-skills`. The Claude Code path:

```bash
/plugin marketplace add YuanyuanMa03/academic-research-skills
/plugin install cnki-search@academic-research-skills
/plugin install nature-writing@academic-research-skills
```

Other agents clone and copy the plugin skill directories, for example `cp -R academic-research-skills/plugins/*/skills/* ~/.claude/skills/`. Browser platform skills (CNKI, Google Scholar, ScienceDirect, Web of Science, IEEE) require Chrome DevTools MCP, bundled in each plugin's `.mcp.json`; PubMed search runs standalone via the NCBI API; scansci-pdf needs Python 3.11+.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nature-figure | 33 | Submission-grade Nature figures in Python or R: multi-panel plots, charts and journal-ready SVG/PDF/TIFF. |
| cnki-search | 31 | Full CNKI workflow: keyword and advanced search, paper detail, result parsing, paging and journal search. |
| wos-search | 29 | Web of Science search via internal API with SID fallback, paper detail, result parsing and DOM reference. |
| nature-citation | 29 | Adds Nature/CNS citations to text, filtered by flagship and subjournal titles, exported to reference managers. |
| nature-academic-search | 29 | Multi-source literature search, citation verification and reference management via MCP tools (PubMed, CrossRef, arXiv). |
| gs-search | 29 | Google Scholar search; the plugin was removed from the current tree, documented in docs/REFERENCE.md migration tables. |
| sd-search | 28 | Full ScienceDirect workflow: keyword and advanced search, paper detail, parsing, paging and journal browse. |
| ieee-search | 28 | IEEE Xplore search; the plugin was removed from the current tree, documented in docs/REFERENCE.md migration tables. |
| cnki-download | 27 | CNKI paper download, now routed through the scansci-pdf retrieval hub. |
| wos-parse-results | 26 | Parse Web of Science result pages, including the offline snapshot mode. |
| wos-paper-detail | 26 | Parse a Web of Science paper detail page. |
| wos-navigate-pages | 26 | Paging across Web of Science result pages. |
| wos-export | 26 | Export Web of Science results. |
| wos-dom | 26 | Web of Science DOM structure reference for the browser automation. |
| sd-parse-results | 26 | Parse ScienceDirect result pages. |
| sd-navigate-pages | 26 | Paging across ScienceDirect result pages. |
| sd-export | 26 | Export ScienceDirect results. |
| pm-search | 26 | Search PubMed by keyword and return PMID, title, authors, journal, date and DOI. |
| nature-writing | 26 | Draft and restructure Nature-style manuscript sections from claims, results, figures or Chinese drafts. |
| nature-reader | 26 | Build full-paper Chinese-English side-by-side, figure-aware, source-grounded Markdown readers. |
| nature-polishing | 26 | Polish finished manuscript prose into Nature-style sections. |
| nature-paper2ppt | 26 | Turn a paper into presentation slides. |
| nature-data | 26 | Prepare Nature-style data availability statements and metadata. |
| ieee-export | 26 | Export IEEE Xplore results; part of the removed ieee-search plugin. |
| ieee-advanced-search | 26 | IEEE Xplore advanced search; part of the removed ieee-search plugin. |
| cnki-journal-search | 26 | CNKI journal search. |
| cnki-journal-index | 26 | CNKI journal index. |
| cnki-export | 26 | CNKI citation and result export, now routed through scansci-pdf. |
| cnki-advanced-search | 26 | CNKI advanced search with author, journal, date and core-library filters. |

The remaining 30 indexed listings range from 3 to 25 installs.

## Why This Matters for Hermes Agents

Academic research is a long chain of small, error-prone steps: search, parse, download, cite, write, polish. An agent that improvises each step fabricates citations and mangles formats; an agent that loads a platform skill gets the exact search syntax, the exact result-page parser and the exact export format for one database. This suite is the second thing.

The browser-first design is the right call for paywalled publishers. CNKI, ScienceDirect and Web of Science expose no public API, so the plugins drive Chrome DevTools MCP and parse the DOM. The publisher split the per-action skills (advanced-search, paper-detail, parse-results, navigate-pages) into references under one platform plugin precisely to cut context cost, and documents the migration from the old per-action listings in docs/REFERENCE.md.

The honesty about boundaries is worth copying. The README states plainly that without the optional camoufox backend, downloads cover repository-direct-link open access only, and that the GS and IEEE plugins were removed. For a builder shipping a research agent, that kind of documented limitation is more useful than a claim of total coverage.

## Usage

| You say | What happens |
|---|---|
| "Search CNKI for papers on neural rendering" | cnki-search runs the keyword search and parses the result pages. |
| "Find citing papers on Google Scholar" | The gs-search workflow is referenced; the plugin itself was removed, so route through scansci-pdf or another source. |
| "Download this ScienceDirect paper" | scansci-pdf fetches it with a legal-only strategy and reports the actual source. |
| "Help me write a Nature-style introduction" | nature-writing drafts the section from your claims, results and notes. |
| "Add Nature citations to this paragraph" | nature-citation splits into citable segments and exports reference-manager-ready output. |
| "Turn this paper into slides" | nature-paper2ppt builds the deck, and nature-figure renders the figures. |

## Verification

Confirm two core skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/YuanyuanMa03/academic-research-skills/main/plugins/cnki-search/skills/cnki-search/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/YuanyuanMa03/academic-research-skills/main/plugins/wos-search/skills/wos-search/SKILL.md | head -12
```

Each platform plugin carries a `.mcp.json` for Chrome DevTools MCP and a references directory for the sub-workflows; the publisher's docs/test-evidence directory holds dated snapshots of real extraction runs.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nature-figure | Pass | Pass | Pass |
| cnki-search | Pass | Pass | Fail |
| wos-search | Pass | Pass | Fail |
| nature-citation | Pass | Pass | Warn |
| nature-academic-search | Pass | Pass | Warn |
| gs-search | Pass | Pass | Warn |
| sd-search | Pass | Warn | Warn |
| ieee-search | Pass | Pass | Warn |
| cnki-download | Pass | Pass | Pass |
| wos-parse-results | Pass | Pass | Pass |
| wos-paper-detail | Pass | Pass | Warn |
| wos-navigate-pages | Pass | Pass | Pass |
| wos-export | Pass | Pass | Pass |
| wos-dom | Pass | Pass | Fail |
| sd-parse-results | Pass | Pass | Warn |
| sd-navigate-pages | Pass | Pass | Fail |
| sd-export | Pass | Warn | Warn |
| pm-search | Pass | Pass | Warn |
| nature-writing | Pass | Fail | Pass |
| nature-reader | Pass | Pass | Pass |

The sample covers 20 of 59 indexed listings. Every skill passes the Gen Agent Trust Hub; the five Fails are spread across Socket (nature-writing) and Snyk (cnki-search, wos-search, wos-dom, sd-navigate-pages), with 11 Warns across the rest. The browser skills drive an external Chrome session and the downloader executes network requests, so read the scripts and the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 1,463 combined installs across 59 indexed listings; 80 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- The install index outruns the plugin tree: the gs-search and ieee-search plugins and their sub-skills were removed, and the per-action skills were folded into the platform plugins' references directories.
- Browser platform skills need Chrome DevTools MCP in the host; without it, CNKI, ScienceDirect, Web of Science, Google Scholar and IEEE automation does not run.
- Without the optional camoufox extra, scansci-pdf downloads cover repository-direct-link open access only; publisher-site OA and institutional login need it.

## Related

- [CNKI Skills - Academic Search, Download & Zotero Setup](/hermes/skills/catalog/cookjohn-cnki-skills-setup)
- [Nature Paper Skills - Manuscript Workflow Setup](/hermes/skills/catalog/boom5426-nature-paper-skills-setup)
- [WoS Skills - Web of Science Research Setup](/hermes/skills/catalog/cookjohn-wos-skills-setup)
- [Claude Scholar - Research Pipeline for Agents](/hermes/skills/catalog/claude-scholar-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one platform plugin and its references rather than the old per-action listings; the platform plugin routes to sub-workflows with lower context cost.
- Configure an email in scansci-pdf before the first download; a missing email is the documented first failure.
- Use `scansci-pdf get --strategy legal_only` to stay within legal download paths and report the real source.
- Prefer the nature-* suite for writing, but keep your raw recording, transcript and draft history as provenance against any detector score.
- Read docs/PLAYBOOK.md for the documented failure signatures and docs/REFERENCE.md for the migration tables before extending the suite.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
