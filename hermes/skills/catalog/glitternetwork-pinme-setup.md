---
title: "PinMe Skills - One-Command Frontend Deploy Setup"
description: "Setup guide for glitternetwork/pinme: 3.1K combined installs across 8 listings; deploy skills for Cloudflare Workers, IPFS, auth, and payments."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/glitternetwork-pinme-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "deployment", "cloudflare workers", "ipfs"]
---

# PinMe Skills - Setup Guide

**Source:** [glitternetwork/pinme](https://www.skills.sh/glitternetwork/pinme) via skills.sh - 3.1K combined installs across 8 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)
**GitHub:** 3,764 stars, MIT license, `main` branch, last pushed 2026-09-12. Seven skills under `skills/` (pinme, pinme-auth, pinme-email, pinme-llm, pinme-r2, pinme-share, pinme-uniwebpay), each a SKILL.md; pinme-api has no directory in the current tree.
**Category:** One-command full-stack deployment (Cloudflare Workers, IPFS, storage)
**Quality Tier:** 🟡 Beta - no Fail cells; 2 Warn cells (pinme-llm and pinme-uniwebpay on Snyk) across 8 sampled verdicts.

PinMe is a zero-config deployment CLI focused on one-command creation and deployment of full-stack projects: an integrated frontend, a Worker backend, and a database. The repo ships a set of skills that guide an AI agent to generate correct Worker TypeScript code and drive the `pinme` CLI.

The skills map to the platform's features: the core `pinme` skill for uploads, IPFS storage, and site creation; auth, email, OpenRouter-backed LLM calls, R2 object storage, share-page publishing, and UniwebPay payments.

## Installation

Install the skills via skills.sh, then install the CLI:

```bash
npx skills add glitternetwork/pinme
npm install -g pinme
pinme login
```

Create and deploy a new project:

```bash
pinme create my-app
cd my-app
pinme save
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pinme | 744 | Upload files, store to IPFS, and create, publish, and deploy websites and full-stack services, including frontend pages, backend APIs, database storage, and email. |
| pinme-auth | 537 | Integrate user authentication into a Worker TypeScript project: email/password users, id_tokens, user info, and user listing via Identity Platform auth proxy APIs. |
| pinme-share | 535 | Share, publish, or upload a static result by generating a static HTML share page that ends with a pinme upload. |
| pinme-email | 530 | Integrate email sending (send_email) into a Worker TypeScript project. |
| pinme-llm | 529 | Call OpenRouter-backed LLM APIs from a Worker, including models, chat/completions, streaming, and OpenRouter web search. |

The remaining 3 indexed listings range from 14 to 120 installs.

## Why This Matters for Hermes Agents

The PinMe workflow is stateful: `pinme create` provisions platform resources, downloads the Worker template, writes `pinme.toml`, installs dependencies, and builds and uploads Worker code, SQL, and the frontend in one pass. An agent that guesses at that sequence will drift; the `pinme` skill pins the order and the guardrails (never upload `src/`, `node_modules`, `.git`, or `.env`, and never run `update-*` outside a project root).

The satellite skills handle the code an agent writes inside a PinMe Worker. pinme-auth, pinme-email, pinme-llm, pinme-r2, and pinme-uniwebpay each generate correct Worker TypeScript against PinMe's injected bindings, so an agent adds login, email, LLM calls, storage, or payments without inventing Cloudflare or SDK idioms from memory.

## Usage

| You say | What happens |
|---|---|
| "Deploy this frontend" | pinme uploads the build directory to IPFS and returns the URL. |
| "Create a full-stack app with a database" | pinme runs the create-and-save workflow: Worker, SQL migrations, and frontend. |
| "Add user login to my PinMe Worker" | pinme-auth guides email/password auth through the Identity Platform proxy APIs. |
| "Send email from my Worker" | pinme-email wires the send_email call into Worker TypeScript. |
| "Add LLM calls to my Worker" | pinme-llm sets up OpenRouter-backed models and streaming. |
| "Publish a share page for this result" | pinme-share generates a static HTML share page and runs pinme upload. |

## Verification

Confirm skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/glitternetwork/pinme/main/skills/pinme/SKILL.md
```

```bash
pinme --version
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Two of the 8 sampled skills carry a Warn cell on Snyk (pinme-llm and pinme-uniwebpay), so review those pages before relying on the skills in production.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pinme | Pass | Pass | Pass |
| pinme-auth | Pass | Pass | Pass |
| pinme-share | Pass | Pass | Pass |
| pinme-email | Pass | Pass | Pass |
| pinme-llm | Pass | Pass | Warn |
| pinme-uniwebpay | Pass | Pass | Warn |
| pinme-r2 | Pass | Pass | Pass |
| pinme-api | Pass | Pass | Pass |

The sample covers all 8 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 3,122 combined installs across 8 indexed listings; 3,764 GitHub stars; MIT license; last pushed 2026-09-12. Counts drift over time.
- pinme-api carries an install count but has no directory in the current tree, so its behavior is not documented in the repository.
- Two of 8 sampled verdicts carry a Warn cell on Snyk (pinme-llm and pinme-uniwebpay).
- The CLI requires Node.js 16.13.0 or later.
- Upload limits apply: 100 MB per single file and 500 MB per directory, configurable via environment variables.

## Related

- [Vinext - Next.js on Vite Migration Skill Setup](/hermes/skills/catalog/cloudflare-vinext-setup)
- [Upstash Skills - Serverless Backend Setup](/hermes/skills/catalog/upstash-skills-setup)
- [Convex Skills - Backend and Agent Skills Setup](/hermes/skills/catalog/convex-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the project workflow (create and save) when the user wants a frontend plus backend plus database.
- Run `update-worker`, `update-db`, and `update-web` only from a PinMe project root that contains `pinme.toml`.
- Never upload `src/`, `node_modules`, `.git`, or `.env`.
- Use `pinme set-appkey <AppKey>` for automation instead of the interactive browser login.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
