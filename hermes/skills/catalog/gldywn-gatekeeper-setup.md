---
title: "Gatekeeper - Database Harness for AI Agents Setup"
description: "gldywn/gatekeeper: 0.2K combined installs across 3 listings; a database harness that gates agent SQL behind human approval."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gldywn-gatekeeper-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "database", "security"]
---

# Gatekeeper - Setup Guide

**Source:** [gldywn/gatekeeper](https://www.skills.sh/gldywn/gatekeeper) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 11 stars, MIT license, `main` branch, last pushed 2026-12-22, skills at `skills/<name>/SKILL.md` (482 files; repo name Gldywn/gatekeeper).
**Category:** Database safety / agent guardrails
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 1 Warn, 2 Fail.

Gatekeeper is the database harness for AI agents. Its tagline is direct: stop gambling with your production database. An agent proposes SQL over MCP, and Gatekeeper runs approved statements on your database connection, returning results without the agent ever seeing your credentials.

Reads are the default. Every query sits in a Queue for review by default, where you approve it, reject it, or ask for a change. Writes require switching the connection to Write mode and approving each statement; destructive statements require Destructive mode. With Auto mode on, a read runs automatically only if it passes local checks and your decision model clears it, and every change is recorded in an Audit Trail.

The surface is a signed and notarized macOS desktop app that hosts a Beekeeper Studio plugin. PostgreSQL is supported today, with MySQL and SQLite listed as coming soon.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add gldywn/gatekeeper
```

The README's own path is the desktop app. On macOS 13.5 or later, download Gatekeeper, drag it to Applications, open it, and choose Add connection. Then open Connect an agent, choose your client, and paste the "Ask your agent" prompt into its chat. Restart the agent session and ask it to run `SELECT 1` through Gatekeeper; allow access to the connection, then approve the query in the Queue.

The companion `install-gatekeeper` skill registers the MCP server through your client's own command, or hands you the entry to paste, and walks the human through installing the plugin and typing the one-time pairing code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gatekeeper | 62 | Propose SQL that Gatekeeper runs in Beekeeper Studio; reads are default, writes need approval. |
| install-gatekeeper | 54 | Install Gatekeeper end to end, register the MCP server, and pair the plugin. |
| update-gatekeeper | 35 | Update Gatekeeper (listing with no matching directory in the current tree; the install-gatekeeper skill covers the update flow). |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

The moment an agent gets database access, the failure modes multiply: a plausible-looking UPDATE, a DROP on the wrong table, a query that leaks rows it should never have read. Gatekeeper's answer is to make every statement a reviewed artifact, with the agent proposing SQL and a human approving what actually runs.

The read/write/destructive ladder is the design worth copying. An agent can read freely, but a write needs a mode switch plus approval, and a delete needs a higher bar still. That is a concrete, enforceable guardrail rather than a plea to "be careful."

Auto mode is the second idea a builder should note: a read runs automatically only when local checks and a decision model clear it, and the model sees SQL structure and identifiers but never literal values or result rows. That is a principled way to keep read-heavy agent workflows fast without handing over data.

For a Hermes-style agent, the audit trail is the third piece: every change is recorded with its outcome, so an agent's database actions are reviewable after the fact, which is what production accountability actually requires.

## Usage

| You say | What happens |
|---|---|
| "How many invoices are overdue?" | Proposes a SELECT, which runs once you approve it in the Queue (or automatically in Auto mode). |
| "Void these two duplicate invoices" | Proposes an UPDATE, which is blocked until you switch the connection to Write mode and approve it. |
| "Set up Gatekeeper on this machine" | Runs install-gatekeeper, registers the MCP server, and walks you through pairing the plugin. |
| "Run SELECT 1 through Gatekeeper" | Proposes the query and, after you allow access and approve, returns the result. |
| "Mark the billing email as personal data" | Updates the decision model so requests for that field wait for review. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Gldywn/gatekeeper/main/skills/gatekeeper/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/Gldywn/gatekeeper/main/skills/install-gatekeeper/SKILL.md | head -12
```

Then confirm the desktop app opens and shows an Add connection option. The `update-gatekeeper` listing has no matching directory in the current tree, so there is no raw SKILL.md to fetch for it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gatekeeper | Pass | Pass | Warn |
| install-gatekeeper | Pass | Pass | Fail |
| update-gatekeeper | Pass | Pass | Fail |

The sample covers all 3 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; install-gatekeeper and update-gatekeeper carry a Snyk Fail and gatekeeper carries a Warn. The bigger surface is the desktop app and its MCP server, so review SECURITY.md and the release before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 151 combined installs across 3 indexed listings; 11 GitHub stars; MIT license; last pushed 2026-12-22. Counts drift over time.
- The `update-gatekeeper` listing carries an install count but has no matching directory in the current tree; the install-gatekeeper skill's description covers updating Gatekeeper.
- The desktop app is macOS-only today; Windows is listed as coming soon, and the only supported database is PostgreSQL.
- The skills are the agent-facing layer for a larger desktop app and MCP service, so most of the product's behavior sits outside the SKILL.md files.
- Auto mode delegates some read decisions to a decision model, so keep an eye on what it clears before relying on it for sensitive data.

## Related

- [Production Grade Skills - Agent Engineering Setup](/hermes/skills/catalog/production-grade-skills-setup)
- [Robotics Agent Skills - Production-Grade ROS1/ROS2 Skills](/hermes/skills/catalog/robotics-agent-skills-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)
- [Astral Plugins - Python uv, ruff and ty Setup](/hermes/skills/catalog/astral-sh-claude-code-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep each connection in Read mode by default and switch to Write or Destructive only for the specific statement you are approving.
- Mark personal or sensitive columns as Personal data so requests for those fields always wait for review.
- Use Auto mode for read-heavy workflows, but remember the decision model sees structure and identifiers, not values or result rows.
- Check the Audit Trail after a session to review every change and its outcome.
- Treat the one-time pairing code as a secret and type it only into the plugin, never into a prompt or a shared note.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
