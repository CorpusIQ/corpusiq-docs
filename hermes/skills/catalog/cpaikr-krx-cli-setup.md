---
title: "krx-cli - Korea Exchange Market Data CLI Setup"
description: "cpaikr/krx-cli: 0.2K combined installs across 1 listing; Korea Exchange market data for stocks, indices, ETFs, bonds, derivatives and ESG."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cpaikr-krx-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "krx", "stock market", "market data"]
---

# krx-cli - Setup Guide

**Source:** [cpaikr/krx-cli](https://www.skills.sh/cpaikr/krx-cli) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-29, skill at `skills/krx-cli/SKILL.md` alongside a Rust CLI, Node SDK and generated contracts, 211 files.
**Category:** Korea Exchange (KRX) market data (stocks, KOSPI/KOSDAQ, ETFs, bonds, derivatives, commodities, ESG) via a native CLI and Node SDK
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

cpaikr publishes krx-cli, a native CLI and Node.js SDK for the KRX (Korea Exchange) Open API, both backed by a shared Rust SDK for provider requests, credentials, caching, quota enforcement and errors. skills.sh indexes one listing for the agent skill that makes the CLI selectable automatically.

The repository ships the skill under `skills/krx-cli/` alongside generated contracts that keep the CLI, Node SDK and Rust surfaces in sync, plus a test suite that certifies releases on Node 22, 24 and 26.

## Installation

```bash
npx skills add cpaikr/krx-cli
```

The skill installs the full directory, including `agents/openai.yaml`, references and workflows. For a manual install from a checkout, copy `skills/krx-cli` into the client's skills directory (`$HOME/.agents/skills` for Codex, `$HOME/.claude/skills` for Claude Code). The native CLI installs separately from a platform release archive via pnpm on Node 22, 24 or 26; the skill only needs the CLI present when a query runs. Supply the API key through `KRX_API_KEY` or the operating-system credential store.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| krx-cli | 213 | Query and analyze KRX market data through the native krx CLI: Korean stock prices, KOSPI/KOSDAQ indices, ETF/ETN/ELW, bond, derivative, commodity and ESG data, plus authentication and service-approval status. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

KRX market data has exact shapes: YYYYMMDD dates, structured filters, and JSON output with explicit completeness status. It also needs per-service API approval. The skill encodes those rules so a Hermes agent formats a query correctly on the first try instead of sending a malformed request to the Korea Exchange.

The skill also draws a safe operating envelope: it routes status-only questions to a lookup and refuses general investing advice, non-KRX data, and credential or OTP entry. That keeps an agent useful for market data without wandering into areas it should not touch.

The repository pairs the skill with a generated contract and drift-gate setup that keeps the CLI, Node SDK and Rust surface in sync, and a shared Rust SDK that handles credentials, caching, quota and errors. For builders shipping a tool alongside an agent skill, it is a clean, testable pattern to copy.

## Usage

| You say | What happens |
|---|---|
| "Get Samsung Electronics stock prices" | Runs krx stock search and list with the Korean name and date range. |
| "Show today's KOSPI summary" | Runs krx market summary for the requested date. |
| "Check my API approval status" | Runs krx auth status and krx auth check for the service. |
| "List ETFs for a date" | Runs krx stock list with exchange-traded product filters. |
| "Submit a KRX service-access application" | Opens an authenticated browser tab, only when the user requests it. |
| "Query bond or ESG data" | Runs the matching krx operation for those instruments. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cpaikr/krx-cli/main/skills/krx-cli/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| krx-cli | Pass | Pass | Warn |

The single sampled skill carries Pass from Gen Agent Trust Hub and Socket, and Warn from Snyk.

## Limitations

- Snapshot data, verified 2026-12-30: 213 combined installs across 1 indexed listing; 0 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- Needs a KRX Open API key and per-service approval; the skill will not register accounts or enter credentials or OTPs.
- KRX market data only; it refuses general investing advice and non-KRX data.
- The native CLI is a separate install from a platform release archive (Node 22, 24 or 26 plus pnpm), not the repository root.
- Many data queries need an approved KRX service; status-only questions route to a lookup without approval.

## Related

- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup)
- [UZI Skill - Stock Deep Analysis Setup](/hermes/skills/catalog/wbh604-uzi-skill-setup)
- [Bithumb AI Trade Kit - Crypto Exchange Skills Setup](/hermes/skills/catalog/bithumb-official-bithumb-ai-trade-kit-setup)
- [China A-Share Research Skills - Agent Workflow Setup](/hermes/skills/catalog/spikehongg-china-stock-research-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use YYYYMMDD dates and redirect output to get JSON for scripts.
- Set `KRX_API_KEY` once and persist it with `krx auth set --stdin` so the agent does not re-enter it.
- Ask for the result, not the CLI; the skill routes matching requests automatically.
- Handle empty and partial results per docs/CLI-CONTRACT.md when scripting.
- Only submit a service-access application when the user explicitly asks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
