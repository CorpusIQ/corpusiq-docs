---
title: "mdapi.io - Content Transformation Layer Setup"
description: "mdapiio/mdapi.io: 0.9K combined installs across 1 listing; transforms files and webpages into AI-ready Markdown and structured data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mdapiio-mdapi-io-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "content transformation", "markdown", "document parsing"]
---

# mdapi.io - Setup Guide

**Source:** [mdapiio/mdapi.io](https://www.skills.sh/mdapiio/mdapi.io) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-30, a single skill at `skills/mdapi-conversion/SKILL.md` alongside an MCP server at `mcp/mdapi/server.js`, 6 files.
**Category:** Content transformation and document parsing (files and webpages to AI-ready Markdown)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

mdapi.io is a minimal data API I/O layer for AI systems: a content transformation primitive that converts files and webpages into AI-ready Markdown and structured data, tuned for LLM efficiency and token use. The single indexed listing, mdapi-conversion, wraps that conversion as an agent skill, and the repository also ships an MCP server so the same core is reachable over REST, MCP, ACP, A2A and OpenAI-compatible APIs.

The conversion path is deterministic: every format is read by its own native reader with no model in the loop, so text costs no tokens to produce, and model work is a separate opt-in step (a prompt, a schema, or OCR). A paid request stores nothing unless the caller names a `ttl`.

## Installation

The GitHub README carries no `npx skills add` line. The skills.sh listing command is `npx skills add mdapiio/mdapi.io`, and the README instead documents the hosted service: call the conversion endpoint directly, or connect the MCP server at `https://mdapi.io/mcp` and use the skill definition at `https://mdapi.io/.well-known/skill.md`.

```bash
curl 'https://mdapi.io/?input=https://example.com'
```

The answer is the page as Markdown. Add `prompt` for a question over the document, `schema` for structured data, or `part` and `find` for a large document. A prompt is the paid stage; a conversion starts at 0.01 USD.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mdapi-conversion | 941 | Transforms files and webpages into AI-ready Markdown and structured data, optimized for LLM efficiency and token usage. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents routinely meet files they cannot parse: a PDF, a spreadsheet or an office format with no clean text layer. This skill gives a Hermes agent a deterministic conversion layer for those cases, plus RAG over public documents with a caller-chosen `ttl`, and reading webpages, images and large documents by parts. Because the conversion runs at the edge with native readers and no model, results are reproducible and do not burn tokens to produce text. Model work is isolated into a separate, opt-in stage, which keeps costs predictable for builders who pay per request.

## Usage

| You say | What happens |
|---|---|
| "Turn this PDF into Markdown" | Loads mdapi-conversion and returns the document as clean Markdown with no model in the loop. |
| "Summarize this web page for me" | Runs the conversion, then adds a prompt stage over the Markdown for the summary. |
| "Extract a schema from this page" | Requests structured data from the document via the `schema` parameter. |
| "Read a long document in parts" | Pages through the document with `part` and `find` instead of one oversized read. |
| "Set up RAG over these docs" | Uses the conversion endpoint with a `ttl` so reused documents are cached by the caller's choice. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mdapiio/mdapi.io/main/skills/mdapi-conversion/SKILL.md | head -8
```

The README also lists a hosted AI discovery endpoint at `https://mdapi.io/.well-known/ai-discovery.json` for checking the live service.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mdapi-conversion | Pass | Pass | Fail |

The single sampled listing passes the Gen Agent Trust Hub and Socket but fails Snyk. Re-check the skills.sh security page for mdapi-conversion before production use.

## Limitations

- Snapshot data, verified 2026-12-29: 941 combined installs across 1 indexed listing; 1 GitHub star; MIT; last pushed 2026-12-30. Counts drift over time.
- A single, lightly used listing: 1 star and one skill, so review the code and service before relying on it.
- Conversion results depend on the hosted mdapi.io edge service, which is an external dependency.
- The `pushed 2026-12-30` timestamp falls one day after the sweep date, a likely timezone artifact in the repository metadata.

## Related

- [ComPDF Skills - PDF Processing for Agents Setup](/hermes/skills/catalog/compdfkit-compdf-skills-setup)
- [AppAutomaton Document Skills - PDF and Office Setup](/hermes/skills/catalog/appautomaton-document-skills-setup)
- [HasData Agent Skills - Web Data API Skills Setup](/hermes/skills/catalog/hasdata-agent-skills-setup)
- [LLM Wiki Skills - Compounding Knowledge Wiki Setup](/hermes/skills/catalog/vanillaflava-llm-wiki-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the conversion endpoint for plain text extraction; add a prompt or schema only when the job needs reasoning.
- Pass a `ttl` for documents you reuse so repeat reads are cached instead of re-fetched.
- Use `part` and `find` for large documents to avoid one oversized read.
- Check the AI discovery endpoint to confirm the hosted service is live before wiring it into a pipeline.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
