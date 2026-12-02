---
title: "dtctl - Dynatrace Platform CLI Skills Setup"
description: "dynatrace/dtctl: 2.8K combined installs across 3 indexed listings. dtctl CLI plus agent skills for operating the Dynatrace platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dynatrace-dtctl-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "dynatrace", "observability", "cli"]
---

# dtctl - Setup Guide

**Source:** [dynatrace/dtctl](https://www.skills.sh/dynatrace/dtctl) via skills.sh - 2.8K combined installs across 3 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [dynatrace/dtctl](https://github.com/dynatrace/dtctl), 208 stars, Apache-2.0 license, branch main, last pushed 2026-12-02, not archived. The CLI skill lives in skills/dtctl/SKILL.md; dtctl-release and pr-review live in .agents/skills/<name>/SKILL.md.

**Category:** Observability - Dynatrace platform operations via a CLI

**Quality Tier:** 🟡 Yellow. 3 of 3 skills sampled: 7 Pass, 2 Warn, 0 Fail verdicts across the three scanners. Warn skills: dtctl and pr-review (Snyk).

dynatrace/dtctl is the CLI for Dynatrace SaaS, built for humans and AI agents alike. It wraps Dynatrace platform resources (workflows, dashboards, DQL queries, SLOs, settings, and more) behind a predictable verb-noun syntax modeled on kubectl, so a get, describe, apply, or delete reads the same way across resources. Three skills are indexed: the main dtctl skill, plus dtctl-release and pr-review.

The tool is aimed squarely at agents: structured output via the --agent flag, a machine-readable command catalog (dtctl commands), environment discovery (dtctl inventory), and a bundled agent skill that teaches assistants how to operate Dynatrace. The repo ships install.sh and install.ps1, and the skills install through skills.sh, through dtctl itself, or by manual copy.

## Installation

Install the CLI:

```bash
# Homebrew (macOS/Linux)
brew install dynatrace-oss/tap/dtctl
```

```bash
# Shell script (macOS/Linux)
curl -fsSL https://raw.githubusercontent.com/Dynatrace/dtctl/main/install.sh | sh
```

```powershell
# PowerShell (Windows)
irm https://raw.githubusercontent.com/Dynatrace/dtctl/main/install.ps1 | iex
```

Install the agent skills:

```bash
npx skills add Dynatrace/dtctl

# or install with dtctl itself
dtctl skills install
dtctl skills install --for claude
dtctl skills install --global

# or copy manually
cp -r skills/dtctl ~/.agents/skills/
```

Authenticate and verify:

```bash
dtctl auth login --context my-env --environment "https://abc12345.apps.dynatrace.com"
dtctl doctor
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dtctl | 1,433 | Operating Dynatrace resources (incidents, logs, dashboards, SLOs) via the dtctl CLI |
| dtctl-release | 715 | Operating the dtctl release process automated by release-please |
| pr-review | 689 | Quality review of a pull request or feature branch before merge |

All 3 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

dtctl is a model of a CLI designed for both human and agent operators. Instead of a web console, it exposes every Dynatrace resource behind verbs an agent already knows, and it optimizes for machine consumption with structured output, a compact command catalog an agent can bootstrap from, and inventory discovery that answers what is actually there to query with evidence for every absent capability. The bundled agent skill is the interesting part for a Hermes builder: it is a worked example of teaching an assistant to operate a SaaS platform through a SKILL.md. The pairing with dynatrace-for-ai is also instructive, since that suite supplies the domain knowledge (DQL syntax, observability patterns) while dtctl is the operational tool that acts on it. The same command surface can be embedded in-process via pkg/engine for services and workflow actions.

## Usage

| You say | What happens |
|---|---|
| "List all our workflows" | dtctl get workflows returns the configured workflows |
| "Query logs from the last hour" | dtctl query runs a DQL query and spills large results to a file |
| "What is there to query in this environment?" | dtctl inventory probes for data objects, buckets, segments, and capabilities |
| "Cut a release" | the dtctl-release skill walks through the release-please process |
| "Review this PR before we merge" | the pr-review skill checks quality, docs, and production readiness |
| "Is data arriving for this source right now?" | dtctl inventory arrivals reports per-signal ingest state |

## Verification

After installing the CLI, confirm it is wired up:

```bash
dtctl doctor
```

Confirm the agent skills landed:

```bash
ls ~/.agents/skills/   # or ls ~/.claude/skills/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/dynatrace/dtctl/main/skills/dtctl/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dtctl | Pass | Pass | Warn |
| dtctl-release | Pass | Pass | Pass |
| pr-review | Pass | Pass | Warn |

dtctl and pr-review each carry a single Snyk Warn; dtctl-release returned Pass from all three scanners.

## Limitations

- Snapshot data, verified 2026-12-01: 2,837 combined installs across 3 indexed listings; 208 GitHub stars; Apache-2.0 license; last pushed 2026-12-02. Counts drift over time.
- The last-pushed date (2026-12-02) is one day after the snapshot date, a likely timezone artifact carried verbatim.
- Some commands and flags remain experimental or development tier; see docs/STABILITY.md for what each tier promises.
- dtctl serve http is a development-tier feature with no built-in authentication; do not expose it beyond localhost.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Dynatrace for AI - Observability Skills Setup](/hermes/skills/catalog/dynatrace-for-ai-setup)
- [Dalestudy Skills - Web and DevOps Skill Library](/hermes/skills/catalog/dalestudy-skills-setup)
- [Bagelhole DevOps Security Skills - Setup](/hermes/skills/catalog/bagelhole-devops-security-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pair dtctl with dynatrace-for-ai: the domain skills teach DQL and observability patterns, and dtctl is the operational tool that acts on them.
- Use --agent for structured output and dtctl commands for a compact overview an agent can bootstrap from at runtime.
- Run dtctl inventory before writing a single DQL query; it answers what is there to query with evidence for every absent capability.
- Keep dtctl serve http on localhost only; it ships without its own authentication.
- For Dynatrace Managed use dtmgd, and for setup and onboarding use dtwiz.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
