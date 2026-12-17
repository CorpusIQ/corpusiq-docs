---
title: "Midtrans Agent Skills - Payment Gateway Integration Setup"
description: "veritrans/midtrans-agent-skills: 0.5K combined installs across 1 listing; official Midtrans payment gateway integration skill for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/veritrans-midtrans-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "payments", "midtrans", "e-commerce"]
---

# Midtrans Agent Skills - Setup Guide

**Source:** [veritrans/midtrans-agent-skills](https://www.skills.sh/veritrans/midtrans-agent-skills) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 17 stars, BSD-3-Clause license, `main` branch, last pushed 2026-12-08, a single skill at integrate-midtrans-payments/SKILL.md with references/, scripts/, and assets/.
**Category:** Payment gateway integration / e-commerce
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

veritrans/midtrans-agent-skills is the official Midtrans (Indonesian payment gateway) skill for AI-assisted merchant payment integrations, designed for Claude Code, Codex, Copilot, Cursor, OpenCode, and any agent that loads Markdown skills. It is the skill-first phase: no MCP server ships yet, so the skill is a lightweight, no-credentials guidance path while authenticated live API tools are planned for a separate MCP phase.

The single skill, integrate-midtrans-payments, is an adaptive router plus product playbooks. It first classifies the merchant's need, then loads only the relevant reference: Snap checkout, BI-SNAP, GoPay tokenization, subscriptions, refunds, operations and go-live, or sandbox interaction, among others.

## Installation

Install with the skills CLI:

```bash
npx skills add https://github.com/veritrans/midtrans-agent-skills --yes
```

Manual copy works everywhere else. For Claude Code:

```bash
mkdir -p .claude/skills
cp -R integrate-midtrans-payments .claude/skills/
```

Codex-compatible agents use `.codex/skills/` or the vendor-neutral `.agents/skills/`, and OpenCode uses `.opencode/skills/`. Copilot reads `.github/skills/`. Claude Code auto-discovers the folder via the SKILL.md frontmatter and activates on requests matching Midtrans, Snap, BI-SNAP, QRIS, VA, GoPay, GoPayLater, webhook, signature, or payment.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| integrate-midtrans-payments | 503 | End-to-end Midtrans payment integration: Snap checkout, Core API, BI-SNAP, QRIS, virtual accounts, GoPay, GoPayLater, ShopeePay, DANA, card and 3DS, OTC, Payment Link, subscriptions, refunds, webhooks, and signature verification. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Midtrans has a large product surface (Snap, Core API, BI-SNAP, QRIS, many e-wallet methods, card with 3DS, over-the-counter channels, Payment Link, and recurring billing), and each flow has its own authentication, signature, and callback requirements. A coding agent improvising an integration will reliably get signature verification, webhook handling, or go-live readiness wrong.

The skill encodes those gotchas as playbooks and blocks unsafe output: it will not generate Midtrans code without first establishing account, sandbox, method, and flow assumptions and reading the merchant repo (env files, payment routes, order persistence, callbacks, tests, deployment). It also ships signed webhook and BI-SNAP verification scripts, so signature checks use tested helpers instead of hand-rolled crypto.

For Hermes specifically, the skill is a drop-in reference that keeps the agent grounded against docs.midtrans.com/llms.txt, which it treats as the authoritative source and refreshes against at every engagement.

## Usage

| You say | What happens |
|---|---|
| `Add Midtrans Snap to this app` | Inspects the codebase, locks down sandbox and flow assumptions, then guides the Snap integration. |
| `Handle QRIS and virtual account payments` | Loads the BI-SNAP and virtual account playbooks to pick and implement the right flow. |
| `Verify a Snap webhook signature` | Uses scripts/verify_snap_signature.sh to validate the notification signature. |
| `Set up recurring billing` | Loads the subscriptions reference for the Subscription API and recurring flows. |
| `Debug a GoPay tokenization flow` | Loads the GoPay tokenization reference and tokenization scripts. |
| `Prepare this integration for go-live` | Runs the operations and go-live reference for callbacks, secrets, logs, and smoke checks. |

## Verification

Probe the skill before installing. The SKILL.md at integrate-midtrans-payments/SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/veritrans/midtrans-agent-skills/main/integrate-midtrans-payments/SKILL.md | head -20
```

The repo also publishes a machine-readable catalog at `/.well-known/skills/index.json` for agents that prefer JSON discovery over reading the repository.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| integrate-midtrans-payments | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. The single sampled skill carries Warn on Snyk and Pass on both the Gen Agent Trust Hub and Socket; there are no Fail cells.

## Limitations

- Snapshot data, verified 2026-12-16: 503 combined installs across 1 indexed listing; 17 GitHub stars; BSD-3-Clause license; last pushed 2026-12-08. Counts drift over time.
- Skill-first phase only: no MCP server ships yet, so there are no authenticated live API tools; that is planned for a separate MCP phase.
- Manually copied skills do not auto-update; refresh the folder before major payment work.
- A versioned `@midtrans/agent-skills` npm package is planned but not yet shipped, so pinned installs are not available yet.
- The skill refuses to emit Midtrans code until account, sandbox, method, and flow assumptions are established and the merchant repo is read.

## Related

- [Stripe Link CLI Skills - Agent Payments Setup](/hermes/skills/catalog/stripe-link-cli-setup)
- [Dodo Payments Skills - Billing and Checkout](/hermes/skills/catalog/dodopayments-skills-setup)
- [WeChat Pay Skills - Chinese Payments Setup](/hermes/skills/catalog/wechatpay-skills-setup)
- [Circle Skills - USDC and Arc Payments Setup](/hermes/skills/catalog/circlefin-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the merchant-readiness-preflight reference before implementing, to lock down account, sandbox, flow, and proof up front.
- Use the scripts/ helpers (verify_snap_signature.sh, sign_bisnap_transaction.py, verify_bisnap_notification.py) instead of hand-rolling signature crypto.
- Treat https://docs.midtrans.com/llms.txt as the authoritative API source; the skill refreshes against it on every engagement.
- For JSON-first discovery, point agents at the raw `/.well-known/skills/index.json` catalog manifest.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
