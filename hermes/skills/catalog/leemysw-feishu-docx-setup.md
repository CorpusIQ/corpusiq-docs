---
title: "Feishu Docx - Feishu and Lark Docs Markdown Setup"
description: "leemysw/feishu-docx: 0.4K combined installs across 1 listing; Feishu/Lark docs, sheets and bitable to Markdown export and write tool."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/leemysw-feishu-docx-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "feishu", "lark", "markdown export"]
---

# Feishu Docx - Setup Guide

**Source:** [leemysw/feishu-docx](https://www.skills.sh/leemysw/feishu-docx) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 280 stars, MIT license, `main` branch, last pushed 2026-11-15, the skill lives at .skills/feishu-docx/SKILL.md inside a PyPI package tree.
**Category:** Feishu/Lark documents / Markdown export and write
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

leemysw/feishu-docx is a PyPI package (Python 3.11+) with a CLI, a Textual-based TUI and OAuth 2.0 authentication that lets an agent read, write and manage a Feishu or Lark knowledge base. It exports docx, sheets, bitable and wiki nodes to Markdown, imports and exports WeChat articles, manages cloud-space files and permissions, and supports browser-based export for public docs.

The Claude skill at `.skills/feishu-docx/SKILL.md` wraps the same tool for agents, covering document reading, search, creation and block-level updates.

## Installation

The README installs the PyPI package directly (it has no `npx skills` line); use the skills.sh listing command to install the agent skill:

```bash
npx skills add leemysw/feishu-docx
```

Install the CLI (uv recommended) and configure credentials:

```bash
uv tool install feishu-docx
feishu-docx config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET
```

Optional extras: `feishu-docx[pdf]` for branded PDF export, and `feishu-docx[browser]` plus `playwright install chromium` for browser-based export.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| feishu-docx | 413 | Export, write and manage Feishu/Lark docs, sheets, bitable and wiki to Markdown, with OAuth 2.0 auth and a CLI/TUI. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Feishu and Lark documents are walled off from agents behind API scopes and proprietary block formats. This tool closes that gap in both directions: export to Markdown for reading and analysis, and write back to create docs, append content or update specific blocks.

For Hermes agents the value is a two-way bridge into a real knowledge base. Tenant mode automates token refresh with no user interaction, while OAuth mode grants user-level access to private documents. The same tool exports a whole wiki space with hierarchy, so an agent can pull an entire workspace into local Markdown and act on it.

## Usage

| You say | What happens |
|---|---|
| `feishu-docx export "URL"` | Exports a document to Markdown. |
| `feishu-docx export "URL" --pdf` | Exports with a branded PDF (needs the pdf extra). |
| `feishu-docx export-wiki-space <id> -o ./backup` | Batch-exports a wiki space preserving hierarchy. |
| `feishu-docx create --url "wechat-url"` | Creates a Feishu doc from a WeChat article. |
| `feishu-docx drive ls --type docx` | Lists app cloud-space documents. |
| `feishu-docx tui` | Launches the Textual terminal UI. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch and carries the `feishu-docx` name:

```bash
curl -fsSL https://raw.githubusercontent.com/leemysw/feishu-docx/main/.skills/feishu-docx/SKILL.md | head -8
```

The repo also ships AGENTS.md and CLAUDE.md agent guides, a docs/ tree (drive management, resources) and a test suite with end-to-end export snapshots.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| feishu-docx | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. feishu-docx passes the Gen Agent Trust Hub and Socket, with a Warn on Snyk. Review the Snyk findings on the skills.sh page before production use.

## Limitations

- Snapshot data, verified 2026-12-16: 413 combined installs across 1 indexed listing; 280 GitHub stars; MIT license; last pushed 2026-11-15. Counts drift over time.
- Requires a Feishu Open Platform app with the right permission scopes (document, wiki, drive, sheet, bitable and contact read, plus offline access).
- Tenant mode accesses only documents the app can see; OAuth mode is needed for a user's private documents.
- Browser-based export needs the browser extra and a Playwright Chromium install.
- Snyk verdict is Warn, so review the security page before production use.

## Related

- [Lark & Feishu Skills - Office Suite Automation Setup](/hermes/skills/catalog/lark-feishu-skills-setup)
- [ClawDBot Feishu Suite Setup Guide](/hermes/skills/catalog/clawdbot-feishu-setup)
- [Obsidian Agent Skills - Markdown, Bases and Canvas](/hermes/skills/catalog/obsidian-skills-setup)
- [PDF Converter (MinerU) - PDF to Markdown Skill Setup](/hermes/skills/catalog/pdf-converter-mineru-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use tenant mode for server automation and OAuth mode (`feishu-docx config set --auth-mode oauth` then `feishu-docx auth`) for private docs.
- Quote extras like `'feishu-docx[pdf]'` in zsh to avoid glob expansion.
- Use `--sheet-value-mode display` or `formula` to choose which sheet values get exported.
- Batch-export a whole wiki with `export-wiki-space --max-depth 5` for a full local Markdown mirror.
- Prefer `uv tool install` over `pip install` to avoid PEP 668 externally-managed-environment errors.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
