---
title: "WilmAI Skills - Finnish School System Setup"
description: "aikarjal/wilmai: 4.0K combined installs across 2 listings; MCP server, CLI and agent skills for Finland's Wilma school system."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aikarjal-wilmai-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "education", "school", "family admin", "finland"]
---

# WilmAI Skills - Setup Guide

**Source:** [aikarjal/wilmai](https://www.skills.sh/aikarjal/wilmai) via skills.sh - 4.0K combined installs across 2 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 94 stars, MIT license, `main` branch, last pushed 2026-12-21, one skill per folder under `skills/` (with a `scripts/` helper) inside a monorepo that also holds the MCP server, CLI and desktop app, 569 files.
**Category:** Education and family admin (Finland's Wilma school system: schedules, homework, exams, grades, messages and daily triage)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 0 Warn, 2 Fail.

WilmAI connects Wilma, the system Finnish schools use for schedules, homework, exams, grades and messages, to the AI assistant or agent you already use. The suite is an MCP server, a command-line tool and two agent skills, free and open source, with a companion desktop app (WilmAI Home) for students and parents. Everything runs on your computer: no WilmAI server, no account and no telemetry, and the login goes only to your own school's Wilma.

The two indexed skills split the job: `wilma` teaches an agent the tools and commands, and `wilma-triage` turns them into a morning briefing that flags what needs doing and puts exams in the family calendar. MCP starts read-only; guardians can enable writes for their login.

## Installation

Install the two skills with the skills CLI:

```bash
npx skills add aikarjal/wilmai
```

The README also documents the other installers. For the CLI and MCP server:

```bash
npm i -g @wilm-ai/wilma-cli
npx -y @wilm-ai/wilma-cli@2 mcp
```

Codex adds it as a plugin:

```bash
codex plugin marketplace add aikarjal/wilmai
codex plugin add wilma@wilmai
```

Claude Code adds the same MCP server with `claude mcp add` scoped to user and pointing at the wilma CLI; `--scope user` makes it available in every project. On first use, a local login page opens in the browser so you can pick your school's Wilma and log in.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wilma | 2,024 | Access Finland's Wilma school system: fetch schedules, homework, exams, grades, lesson notes, absences, messages, news and printouts through the WilmAI MCP tools or the wilma CLI, with optional writes for replies and absence reporting. |
| wilma-triage | 1,999 | Turn Wilma data into a daily briefing: filter actionable items, download and read bulletin attachments, sync exams to the family calendar and report via chat. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

School admin is a daily, repetitive chore with a lot of unstructured input: messages, bulletins, homework and exam notes scattered across a school portal. WilmAI turns that into structured JSON an agent can act on, so a Hermes agent can answer "what do the kids have tomorrow" or post one family briefing every morning without scraping a website by hand. The separation of concerns matters for builders: the `wilma` skill exposes the tools and commands, while `wilma-triage` composes them into a routine, which is the same skill-plus-workflow pattern Hermes favors. It runs entirely on your computer, so no third-party WilmAI server sits between the agent and the school, and the password is entered on a local login page rather than in chat. MCP starts read-only, which is the right default for an agent touching a child's school data; writes are opt-in per guardian login.

## Usage

| You say | What happens |
|---|---|
| "What do the kids have at school tomorrow?" | Loads wilma and returns each child's lessons, homework and exams from the school Wilma. |
| "Any new messages from school this week?" | Lists messages without opening threads, and reads attached bulletins when asked. |
| "Give me a school briefing every weekday at 7." | Loads wilma-triage and posts a per-child briefing that flags what needs doing and syncs exams to the family calendar. |
| "Has any teacher left a note about Eino?" | Pulls lesson notes and absence summaries and surfaces recent teacher feedback. |
| "How did the last exams go?" | Reads grades and the gradebook for a report on recent results. |
| "Reply to this teacher about the trip." | Uses the wilma CLI or MCP write tools to send the reply once writes are enabled. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/aikarjal/wilmai/main/skills/wilma/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/aikarjal/wilmai/main/skills/wilma-triage/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wilma | Pass | Pass | Fail |
| wilma-triage | Pass | Pass | Fail |

Both indexed listings were sampled, with 4 Pass and 2 Fail across the three scanners. The two Fail cells land in Snyk (one per skill); the Gen Agent Trust Hub and Socket scanners return Pass on both.

## Limitations

- Snapshot data, verified 2026-12-25: 4,023 combined installs across 2 indexed listings; 94 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- MCP starts read-only; sending messages, replying, managing invitations and reporting absences need writes enabled per guardian login.
- Wilma allows one session per account, so logging in through WilmAI logs the browser out and vice versa; run `wilma logout` to keep using Wilma in the browser.
- The suite targets Finland's Wilma school system specifically; it is not a general school-data connector.
- The project is an independent open-source effort by a parent, not affiliated with Visma or the official Wilma service.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Open Computer Use - Codex Alternative Setup Guide](/hermes/skills/catalog/ifuryst-open-computer-use-setup)
- [pstack Skills - CLI-Agnostic Community Port Setup](/hermes/skills/catalog/mdsmithaustin-pstack-setup)
- [MobileBuildMCP - iOS and macOS Build Suite Setup](/hermes/skills/catalog/mobilebuildmcp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add both skills: `wilma-triage` requires the `wilma` skill (WilmAI MCP tools or the wilma CLI), so install the pair together.
- Keep MCP in read-only mode until a job genuinely needs to send messages or report absences.
- Let the agent fetch news attachments on request instead of downloading every bulletin automatically.
- On a server or cloud computer, keep the config file rather than the OS keychain, which can be locked when nobody is logged in.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
