---
title: "MinerU Skill - PDF to Markdown Parser Setup"
description: "nebutra/mineru-skill: 0.5K combined installs across 1 listing; parse PDF, Office and image files into clean Markdown for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nebutra-mineru-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "document parsing", "pdf", "ocr", "markdown"]
---

# MinerU Skill - Setup Guide

**Source:** [nebutra/mineru-skill](https://www.skills.sh/nebutra/mineru-skill) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 142 stars, MIT license, `main` branch, last pushed 2026-09-24, repo is Nebutra/MinerU-Skill with the skill at `skills/mineru/SKILL.md` plus a root SKILL.md and `scripts/` (89 files).
**Category:** Document parsing and PDF to Markdown
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

MinerU Skill by Nebutra is an AI-native document parser that turns PDF, Office and image files into clean Markdown with LaTeX formulas, structured tables and OCR, for AI agents and the terminal. It runs with zero API key, zero install and zero runtime dependencies on the free Agent API, and auto-upgrades to the Standard API (with a token) for large files, parallel batches and DOCX/HTML/LaTeX export.

It is a convenience layer over MinerU's cloud API, not a new parsing engine: a pure-stdlib CLI with `--stdout` Markdown and `--json` status, auto-routing between the Agent and Standard backends, resume and parallel batch support, and 17 turnkey delivery sinks (Obsidian, Notion, Confluence, Slack, Linear, Airtable and more). The README is explicit that it is not an offline option and not the most accurate parser.

## Installation

The README's recommended path is Vercel Skills:

```bash
npx skills add Nebutra/MinerU-Skill
```

It also ships Smithery, ClawHub, OpenClaw and plain git routes:

```bash
npx -y skills add https://smithery.ai/skills/nebutra/mineru-skill
clawhub install mineru-skill
git clone https://github.com/Nebutra/MinerU-Skill.git ~/.claude/skills/mineru/
```

No token is needed to start; set `MINERU_TOKEN` only when you want the Standard API. The README lists Claude Code, Antigravity, Codex, Cursor, OpenClaw and Hermes Agent among the 35+ supported hosts.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mineru | 485 | Parse PDF, Office and image files into Markdown with MinerU: convert PDF/Word/PPT/Excel/images, extract text, tables and formulas, run OCR, or batch process. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents choke on unstructured documents: a PDF that is not a clean text layer becomes a wall of noise. MinerU Skill gives an agent a one-command route from any PDF, Office file or image to clean Markdown on stdout, which is exactly the shape an agent wants to feed into its own context or a downstream tool.

The zero-token start is the unusual part. The free Agent API needs no key, no account and no pip install, so an agent can begin parsing in seconds, and a single `MINERU_TOKEN` export flips the same command onto the higher-capacity Standard API for big files and batches.

The delivery sinks complete the loop: parse once, then fan out into Obsidian, Notion, Confluence or Slack with `--to`, instead of hand-writing a conversion per tool. For a builder, that is a clean template for an ingest pipeline.

## Usage

| You say | What happens |
|---|---|
| "Parse these exam PDFs into my Obsidian" | Parses each PDF, auto-upgrades large files to the Standard API, and saves the Markdown into the Obsidian vault. |
| "Parse everything in ./papers/ in parallel, skip done, save to Obsidian" | Runs a batch with `--workers 8 --resume` and writes results into Obsidian. |
| `python3 scripts/mineru.py paper.pdf --stdout` | Streams clean Markdown to stdout for an agent to read directly. |
| `python3 scripts/mineru.py scan.pdf --ocr --lang en --format docx --format latex` | Runs OCR on a scanned doc and exports DOCX and LaTeX (auto-routes to the Standard API). |
| `python3 scripts/mineru.py paper.pdf --to obsidian --to notion --to slack` | Parses once and fans the Markdown out to three tools. |

## Verification

Confirm the skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Nebutra/MinerU-Skill/main/skills/mineru/SKILL.md | head -12
```

Then try the zero-config path against the README's demo PDF:

```bash
python3 scripts/mineru.py https://cdn-mineru.openxlab.org.cn/demo/example.pdf --stdout
```

That needs no account, key or dependencies. Run `python3 scripts/mineru.py --doctor` for an environment self-check (Python, API, token, extras and sinks).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mineru | Pass | Warn | Pass |

The sample covers 1 of 1 indexed listings. The skill carries Pass on the Gen Agent Trust Hub and Snyk, and a Warn on Socket. The core script is pure Python standard library, but note that parsing uploads every file to MinerU's cloud, so treat the content accordingly.

## Limitations

- Snapshot data, verified 2026-12-19: 485 combined installs across 1 indexed listing; 142 GitHub stars; MIT license; last pushed 2026-09-24. Counts drift over time.
- Every file is uploaded to MinerU's cloud, so confidential, regulated or air-gapped documents are out of scope; the README points to self-hosted engines for those.
- It is a cloud wrapper, not an offline parser: accuracy is whatever MinerU's cloud serves, and it is not the most accurate option on the market.
- The free Agent API has size and page caps; larger files and DOCX/HTML/LaTeX export need a Standard API token (200 MB / 200 pages).
- As a third-party wrapper it can lag the official MinerU MCP server and API changes, and it ships no first-party MCP server of its own.

## Related

- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup)
- [Groove - Compound Engineering Workflow](/hermes/skills/catalog/groove-setup)
- [PDF Converter (MinerU) - PDF to Markdown Skill Setup](/hermes/skills/catalog/pdf-converter-mineru-setup)
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `python3 scripts/mineru.py <file> --stdout` to prove the pipeline works before adding any token or install.
- Export `MINERU_TOKEN` only when you need the Standard API for large files, batches or extra export formats.
- Use `--workers` and `--resume` together for directory batches so re-runs skip what is already parsed.
- Fan out with `--to` (Obsidian, Notion, Slack) instead of converting per tool afterwards.
- Run `--doctor` first in a new environment to catch Python, token or sink configuration problems.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
