---
title: "Content Operating System - Research and Cardiology Setup"
description: "drshailesh88/integrated_content_os: 4,011 combined installs across 96 indexed listings. Research, drafting, social and scientific tooling skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/integrated-content-os-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "content", "research", "scientific"]
---

# Content Operating System - Research and Cardiology Setup

**Source:** [drshailesh88/integrated_content_os](https://www.skills.sh/drshailesh88/integrated_content_os) via skills.sh - 4,011 combined installs across 96 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [drshailesh88/integrated_content_os](https://github.com/drshailesh88/integrated_content_os), 6 stars, no license, branch main, last pushed 2026-06-18, not archived. The 200 SKILL.md files live under `skills/cardiology/` and `skills/scientific/`, alongside a vendored `awesome-llm-apps` collection, a `pubmed-mcp-server`, and `pipelines/`, `research-engine` and `rag-pipeline` code.

**Category:** Content - a cardiology content and scientific research operating system

**Quality Tier:** 🟠 Orange. 10 of 96 skills sampled: 19 Pass, 9 Warn, 2 Fail verdicts across the three scanners. Snyk returned seven Warns, the Gen Agent Trust Hub two Warns and two Fails, and Socket passed all ten sampled skills.

drshailesh88/integrated_content_os is Dr. Shailesh Singh's single source of truth for content creation, research and writing, indexed on skills.sh as 96 skills. The top skills form a cardiology content engine: social-media-trends-research uses pytrends, yars and Perplexity MCP for trending topics, deep-researcher produces multi-layered research with PubMed MCP citations, and medical-newsletter-writer writes Topol-style evidence-based newsletters for interventional cardiologists.

The mechanism that makes it credible is local-first pipelines built on a mandatory PubMed MCP server: setup creates a `.env` with `NCBI_API_KEY` and runs `npm install` inside `pubmed-mcp-server`, and the quick-start commands run Twitter-content, research-engine and rag-pipeline scripts against that data. Beneath the content layer sit 200 SKILL.md files across `skills/cardiology` and `skills/scientific`, covering Python scientific libraries (rdkit, deepchem, polars, plotly), database connectors (chembl, kegg, pubchem, drugbank) and document tooling (markitdown, latex-posters, citation-management).

## Installation

```bash
# Install the skill collection from the skills.sh index
npx skills add drshailesh88/integrated_content_os
```

The README's fresh-machine setup requires more than the install command:

```bash
cp .env.example .env              # set NCBI_API_KEY (plus other keys)
cd pubmed-mcp-server && npm install
```

Then run a pipeline to confirm it works:

```bash
python pipelines/twitter-content/generate.py "What are statin side effects?"
python research-engine/run_pipeline.py --quick
python rag-pipeline/src/knowledge_pipeline.py --query "SGLT2 heart failure"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| social-media-trends-research | 737 | pytrends, yars and Perplexity MCP for trending topics and Reddit monitoring |
| influencer-analyzer | 80 | Track cardiology creators (Topol, Attia, York Cardiology) for gap opportunities |
| deep-researcher | 78 | Multi-layered research with PubMed MCP citations and parallel threads |
| medical-newsletter-writer | 76 | Topol-style evidence-based newsletters for interventional cardiologists |
| academic-chapter-writer | 64 | Full textbook chapter (5,000-15,000 words) with a section word-count TOC |
| viral-content-predictor | 62 | Predict viral potential of medical content ideas from PDFs and DOCX |
| youtube-script-master | 59 | Hinglish cardiology YouTube scripts via research engine, RAG and PubMed |
| quick-topic-researcher | 50 | Topic to 5 research questions to a McKinsey-style brief in minutes |
| cardiology-visual-system | 47 | Routes visuals to Fal.ai, Gemini, Mermaid, Marp and Plotly |
| browser-automation | 47 | Playwright MCP for ChatGPT Plus and Gemini Advanced without API costs |
| infographic-generator | 45 | Infographic generation |
| authentic-voice | 45 | Authentic voice drafting |
| content-os | 44 | Content operating system orchestration |
| content-seo-optimizer | 43 | SEO optimisation for content |

The table lists the top 14 of 96 indexed skills by installs; the remaining 82 skills ship in the same repository.

## Why This Matters for Hermes Agents

A Hermes agent tasked with cardiology or scientific content gains one operating system that turns a topic into research, a draft and a scheduled piece, using the local PubMed MCP server for citations instead of an external search API. It fits the research and content lanes, so a request for a statin explainer can route through quick-topic-researcher, deep-researcher and medical-newsletter-writer rather than being assembled by hand. It removes the manual step of wiring NCBI access: setup is a `.env` with `NCBI_API_KEY` plus `npm install` in pubmed-mcp-server, and research outputs are required to cite PubMed MCP. The verifiable property that keeps answers grounded is that citations come from PubMed through the bundled MCP server rather than from the model's memory. For visual work, cardiology-visual-system routes to Fal.ai, Gemini, Mermaid, Marp and Plotly deterministically, so Hermes does not guess which renderer to use.

## Usage

| You say | What happens |
|---|---|
| "Find trending cardiology topics on Reddit and X" | social-media-trends-research runs pytrends, yars and Perplexity MCP |
| "Research statin side effects with citations" | deep-researcher runs PubMed MCP and returns cited findings |
| "Write this week's cardiology newsletter" | medical-newsletter-writer drafts a Topol-style evidence-based issue |
| "Turn my idea into a 15-minute YouTube script" | youtube-script-master runs the research engine plus RAG and PubMed |
| "Make a flowchart and a slide deck from this paper" | cardiology-visual-system routes to Mermaid and Marp |
| "Use ChatGPT Plus without burning API credits" | browser-automation drives the web UI through Playwright MCP |

## Verification

```bash
npx skills add drshailesh88/integrated_content_os
cp .env.example .env                            # set NCBI_API_KEY
cd pubmed-mcp-server && npm install
python research-engine/run_pipeline.py --quick
curl -s https://raw.githubusercontent.com/drshailesh88/integrated_content_os/main/skills/cardiology/deep-researcher/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| social-media-trends-research | Pass | Pass | Warn |
| influencer-analyzer | Pass | Pass | Pass |
| deep-researcher | Pass | Pass | Warn |
| medical-newsletter-writer | Pass | Pass | Warn |
| academic-chapter-writer | Pass | Pass | Warn |
| viral-content-predictor | Pass | Pass | Warn |
| youtube-script-master | Fail | Pass | Pass |
| quick-topic-researcher | Warn | Pass | Warn |
| cardiology-visual-system | Warn | Pass | Pass |
| browser-automation | Fail | Pass | Warn |

Across the ten sampled skills, 19 cells are Pass, 9 Warn and 2 Fail; Snyk returned seven Warns, the Gen Agent Trust Hub two Warns and two Fails (youtube-script-master and browser-automation), and Socket passed all ten.

## Limitations

- Snapshot data, verified 2026-12-04: 4,011 combined installs (4.0K) across 96 indexed listings; 6 GitHub stars; no license; last pushed 2026-06-18. Counts drift over time.
- Setup is not one command: it needs a `.env` with `NCBI_API_KEY` and `npm install` inside pubmed-mcp-server before the pipelines run.
- Research outputs are gated on the PubMed MCP server, so the skills are not fully offline.
- The tree is large (4,286 files) and vendors third-party collections such as awesome-llm-apps and pubmed-mcp-server; the 96 indexed listings are a slice of the 200 SKILL.md files.
- No license file is present at the repository root.

## Related

- [Content Strategy - Full Planning Framework for Hermes](/hermes/skills/catalog/content-strategy-setup) - the planning side of a content workflow
- [Research Workflow Skills - Academic Research Setup](/hermes/skills/catalog/research-workflow-skills-setup) - the literature and citation side
- [Scientific Agent Skills - Research Workflow Setup](/hermes/skills/catalog/scientific-agent-skills-setup) - the scientific tooling side
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set up `.env` and the PubMed MCP server before running any research skill, since the pipelines expect `NCBI_API_KEY`.
- Run `python research-engine/run_pipeline.py --quick` first to confirm the research engine works end to end.
- Start with social-media-trends-research for topic discovery, then hand the winner to youtube-script-master or medical-newsletter-writer.
- Keep the two Fail-verdict skills (youtube-script-master and browser-automation) out of unattended runs until you review them.
- Browse the `skills/cardiology` and `skills/scientific` folders rather than the vendored awesome-llm-apps tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
