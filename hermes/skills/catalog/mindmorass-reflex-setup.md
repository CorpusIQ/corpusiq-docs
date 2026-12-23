---
title: "Reflex - Claude Code Plugin Marketplace Setup"
description: "mindmorass/reflex: 2.2K combined installs across 42 listings; a Claude Code plugin of development, RAG, harvesting and infrastructure skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mindmorass-reflex-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "rag", "automation"]
---

# Reflex - Setup Guide

**Source:** [mindmorass/reflex](https://www.skills.sh/mindmorass/reflex) via skills.sh - 2.2K combined installs across 42 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-02-12, single plugin layout `plugins/reflex/skills/<name>/SKILL.md` with 42 skill directories plus 15 commands and 2 agents, 114 files.
**Category:** Application development / data engineering (RAG, harvesting, media, infrastructure, automation)
**Quality Tier:** 🟠 Orange. 20 of 42 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

Reflex is a Claude Code plugin marketplace by mindmorass covering application development, infrastructure and data-engineering workflows. It ships 40 skill definitions, 15 slash commands (under `/reflex:`) and 2 sub-agents (rag-proxy and workflow-orchestrator), plus Docker Compose services for Qdrant (vector database) and LangFuse (LLM observability) that back the RAG skills.

The skills break into clear clusters: crawling and harvesting (site-crawler, pdf-harvester, youtube-harvester, github-harvester), media production (ffmpeg-patterns, ai-video-generation, podcast-production, streaming-patterns, video-upload-patterns), RAG and knowledge (rag-builder, rag-wrapper, qdrant-patterns, knowledge-ingestion-patterns, embedding-comparison), publishing (obsidian-publisher, joplin-publisher), and infrastructure patterns (kubernetes, docker, terraform, aws, azure). The top listings by installs are the crawler, FFmpeg and PDF-harvesting skills.

## Installation

Install through the Claude Code plugin marketplace:

```text
/plugin marketplace add mindmorass/reflex
/plugin install reflex
```

For the RAG and observability features, start the optional Docker services first:

```bash
cd docker/qdrant
cp .env.example .env
docker compose up -d
```

LangFuse (for observability) is optional and started the same way under `docker/langfuse`. The skills are also discoverable through the skills CLI:

```bash
npx skills add mindmorass/reflex
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| site-crawler | 361 | Crawl and extract content from websites. |
| ffmpeg-patterns | 348 | Transcode, clip, filter and merge video and audio, or batch-process media. |
| pdf-harvester | 290 | Extract text and data from PDF documents. |
| ai-video-generation | 164 | Generate video with Sora, Runway, Pika and other AI video tools. |
| n8n-patterns | 83 | Design and implement n8n workflow automations. |
| graphviz-diagrams | 60 | Create complex graph visualizations with Graphviz DOT. |
| image-to-diagram | 40 | Convert screenshots, photos and whiteboards into Mermaid or DOT diagrams. |
| podcast-production | 34 | Record, edit, transcribe and distribute podcast episodes. |
| iconset-maker | 33 | Create multi-OS icon sets with sips, iconutil, ImageMagick and rsvg-convert. |
| streaming-patterns | 32 | Set up YouTube, Twitch and OBS live streams, RTMP and multi-platform broadcast. |
| rag-builder | 32 | Build Retrieval-Augmented Generation systems with vector databases. |
| joplin-publisher | 31 | Import markdown and Mermaid diagrams into Joplin via its CLI. |
| knowledge-ingestion-patterns | 30 | Ingest knowledge into vector databases and RAG systems. |
| video-upload-patterns | 28 | Upload videos to YouTube, TikTok and Vimeo with metadata and scheduling. |
| task-decomposition | 28 | Break complex tasks into atomic steps for individual agents. |
| youtube-harvester | 26 | Extract transcripts and metadata from YouTube videos. |

The remaining 26 indexed listings range from 13 to 24 installs.

## Why This Matters for Hermes Agents

Reflex is a broad pattern library rather than a single workflow, which makes it a good grab-bag for agents that do media, research or infrastructure work. The harvesting skills turn web pages, PDFs, GitHub and YouTube into structured inputs for a RAG pipeline, and the ingestion, Qdrant and embedding skills carry that pipeline through to retrieval, so an agent can build a research or knowledge workflow end to end.

The media skills cover the long tail agents stumble on most: FFmpeg flag combinations, icon format conversion across operating systems, and platform-specific upload and streaming setup. Each skill is a self-contained `SKILL.md` under the plugin, so a Hermes agent can pull one pattern without inheriting the whole marketplace.

## Usage

| You say | What happens |
|---|---|
| "Crawl this site and give me the content" | Runs site-crawler and extracts the pages. |
| "Extract the text from this PDF" | Runs pdf-harvester and returns structured text and data. |
| "Make a transcript searchable" | Runs youtube-harvester to pull the transcript and metadata. |
| "Build a RAG index over these docs" | Runs knowledge-ingestion-patterns with Qdrant as the vector store. |
| "Turn this screenshot into a diagram" | Runs image-to-diagram to produce Mermaid or DOT. |
| "Compress and clip this video" | Runs ffmpeg-patterns to transcode and trim. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mindmorass/reflex/main/plugins/reflex/skills/site-crawler/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mindmorass/reflex/main/plugins/reflex/skills/ffmpeg-patterns/SKILL.md | head -12
```

After installing, confirm the plugin directory exists and read each `skills/<name>/SKILL.md` frontmatter `description` to confirm the trigger scenario. Start Qdrant before using the RAG skills.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| site-crawler | Pass | Pass | Warn |
| ffmpeg-patterns | Pass | Pass | Pass |
| pdf-harvester | Pass | Pass | Warn |
| ai-video-generation | Pass | Pass | Pass |
| n8n-patterns | Pass | Pass | Pass |
| graphviz-diagrams | Pass | Pass | Pass |
| image-to-diagram | Pass | Pass | Pass |
| podcast-production | Pass | Pass | Pass |
| iconset-maker | Pass | Pass | Pass |
| streaming-patterns | Pass | Pass | Pass |
| rag-builder | Pass | Pass | Pass |
| joplin-publisher | Pass | Pass | Pass |
| knowledge-ingestion-patterns | Pass | Pass | Warn |
| video-upload-patterns | Pass | Pass | Pass |
| task-decomposition | Pass | Pass | Pass |
| youtube-harvester | Pass | Pass | Warn |
| workflow-builder | Fail | Pass | Pass |
| router-builder | Pass | Pass | Pass |
| qdrant-patterns | Pass | Pass | Warn |
| obsidian-publisher | Pass | Pass | Pass |

The sample covers 20 of 42 indexed listings. One listing carries a Gen Agent Trust Hub Fail (workflow-builder) and five carry a Snyk Warn (site-crawler, pdf-harvester, knowledge-ingestion-patterns, youtube-harvester, qdrant-patterns). Re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 2,180 combined installs across 42 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2026-02-12. Counts drift over time.
- The README states MIT, but no LICENSE file appears in the repository tree and GitHub reports no license; confirm terms before redistributing.
- The RAG and observability skills depend on the Docker services (Qdrant, LangFuse) being running, so they are not purely prompt-and-workflow.
- The plugin targets Claude Code's marketplace and slash-command format; a Hermes agent can read the skills as guidance but the commands and hooks assume Claude Code.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Honeycomb Agent Skill - Observability Setup](/hermes/skills/catalog/honeycomb-agent-skill-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [Arcmira MCP - YouTube Research for Agents](/hermes/skills/catalog/arcmira-mcp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install Qdrant first if you plan to use the RAG, ingestion or embedding skills.
- Use the harvesting skills as a chain: crawl or download first, then ingest, then query through Qdrant.
- Reach for iconset-maker before hand-generating favicon and app-icon sizes.
- Start a new session after installing so the plugin loads its skills and commands.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
