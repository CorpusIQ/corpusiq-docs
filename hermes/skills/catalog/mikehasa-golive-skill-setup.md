---
title: "GoLive - Take Agent-Built Products Live Setup"
description: "mikehasa/golive-skill: 0.2K combined installs across 1 listing; detect, plan, approve, apply and verify shipping an agent-built app to production."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mikehasa-golive-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "deployment", "infrastructure", "go live", "devops"]
---

# GoLive - Setup Guide

**Source:** [mikehasa/golive-skill](https://www.skills.sh/mikehasa/golive-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 1,724 stars, MIT license, `main` branch, last pushed 2026-10-11, one skill at `skills/golive/SKILL.md` with a bundled Node CLI and provider references (232 files).
**Category:** Deployment, going live and infrastructure
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

GoLive is an open-source Agent Skill plus a zero-dependency Node CLI for taking an agent-built product live: hosting, database, domain, email and payments, all on the user's own accounts. It detects what the app needs, plans the exact changes, asks for approval, applies them with the user's own logins, and verifies what actually works, then records what it created and can remove it again.

The trust model is the differentiator. Nothing reaches a real account without a plan the user has seen and approved; `apply` refuses without the plan id and `--yes`, and it re-checks the plan's identity before writing. DNS writes, deletions and live-mode steps carry extra gates (`--confirm-dns`, `--confirm-destroy`, `--confirm-live`), and a run stops at the first failed check rather than pushing on. It is early alpha, and the README separates what is live-tested from what is only mock-covered.

## Installation

Install once for all projects:

```bash
npx skills add https://github.com/mikehasa/golive-skill --skill golive --global
```

Skip the agent picker by naming your agent, for example `--agent codex --yes` or `--agent claude-code --yes`. The same skill is published to npm, which installs it offline:

```bash
npx golive@alpha install --agent codex
```

ClawHub users can install via `npx clawhub@latest install golive`. You need Node.js 20+, npm/npx, Git and a coding agent that can load skills and run commands. Installation does not connect accounts or deploy anything.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| golive | 203 | Detect, plan, approve, apply and verify taking an agent-built app to live production on the user's own accounts, covering hosting, database, auth, domain, email and payments. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A coding agent can build an app in minutes, but getting it to real users still means accounts, hosting, databases, domains, secrets and connected services. GoLive is built for exactly that gap: it turns a stream of disconnected provider setup conversations into one detect, plan, approve, apply and verify loop, and it writes the evidence down.

The approval design is the part worth studying. Every write is gated by an approved plan id, and changing the installed release invalidates old approvals. Extra flags gate DNS, deletion and live-mode steps, and the first production deploy now needs `--confirm-live` because approving a plan alone used to be enough to write production. That is a concrete answer to the question of how much production access an agent should get.

GoLive also separates what it can prove from what it cannot. Its report marks pass, fail, warning and skipped results, and "skipped is not passed" is stated plainly. For a builder shipping an agent that touches infrastructure, that honesty about verification limits is the difference between a tool and a liability.

## Usage

| You say | What happens |
|---|---|
| "Take this app live on my own accounts" | golive detects the stack, plans the changes and shows destinations for approval before applying. |
| "Use test resources and Supabase for now" | It plans a test frontend and database, wires the env vars and deploys. |
| "Wire up auth with signup and recovery" | It configures Supabase Auth and proves the signup, confirmation, login and recovery journey. |
| "Set up transactional email via Resend" | It writes the DNS records and SMTP settings, then sends through the app's own key. |
| "Tear down the test project" | golive teardown plans removal and deletes only what it provably created, after confirmation. |
| "Has anything drifted since I deployed?" | golive status compares recorded baselines against the providers as they are now. |

## Verification

Confirm the skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mikehasa/golive-skill/main/skills/golive/SKILL.md | head -12
```

After installing, verify the runtime with `node <installed-skill-dir>/scripts/golive.mjs version --json`, then reload skills or start a new session so the skill is picked up.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| golive | Pass | Pass | Pass |

The single sampled skill passes all three scanners. GoLive handles real credentials and writes to real provider accounts, so read docs/TRUST.md for the credential boundary and docs/RECOVERY.md before handing it production access; it never prints credential values, and keys live in a mode-0600 file outside the repo.

## Limitations

- Snapshot data, verified 2026-12-21: 203 combined installs across 1 indexed listing; 1,724 GitHub stars; MIT license; last pushed 2026-10-11. Counts drift over time.
- The project is early alpha (0.1.0-alpha.9); the README marks many capabilities as mock-covered rather than live-validated.
- Live-tested paths cover Vercel and Netlify hosting, Supabase and Neon databases, Porkbun and GoDaddy DNS, Resend email, Stripe test payments and Supabase Auth; Cloudflare DNS and other auth providers stay guided.
- Verified installs cover Codex and Claude Code; other clients are unverified.

## Related

- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup)
- [Open Computer Use - Codex Alternative Setup Guide](/hermes/skills/catalog/ifuryst-open-computer-use-setup)
- [10x CLI Skills - Course Content for Agents](/hermes/skills/catalog/10x-cli-skills-setup)
- [Book-to-Skill - Book to Agent Skill Converter Setup](/hermes/skills/catalog/book-to-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install once with `--global` so the skill is available across projects; omit it to install into a single project.
- Run `golive status` read-only after any provider change to surface drift; it exits 2 when something needs action.
- Keep credentials out of chat; the CLI reads them in-process and stores them at mode 0600 outside the repo.
- Approve the plan before apply; `apply` refuses without the plan id and `--yes`, and a changed release invalidates the approval.
- Read docs/VALIDATION.md to see what has been live-tested versus mock-covered before trusting a path.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
