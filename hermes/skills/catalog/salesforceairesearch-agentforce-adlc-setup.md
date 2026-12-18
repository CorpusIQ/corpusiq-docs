---
title: "Agentforce ADLC Skills - Build, Test and Observe Agents"
description: "salesforceairesearch/agentforce-adlc: 2.1K combined installs across 8 indexed listings; build, deploy, test and optimize Agentforce agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/salesforceairesearch-agentforce-adlc-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "salesforce", "agentforce", "agent lifecycle"]
---

# Agentforce ADLC Skills - Setup Guide

**Source:** [salesforceairesearch/agentforce-adlc](https://www.skills.sh/salesforceairesearch/agentforce-adlc) via skills.sh - 2.1K combined installs across 8 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 126 stars, NOASSERTION license, `main` branch, last pushed 2026-12-08, three consolidated skills at `skills/agentforce-{generate,test,observe}/SKILL.md` plus agents, hooks, scripts and reference docs (186 files).
**Category:** Salesforce / agent lifecycle tooling
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 17 Pass, 5 Warn, 2 Fail.

Agentforce ADLC (Agent Development Life Cycle) is Salesforce AI Research's toolchain for building, deploying, testing and optimizing Agentforce agents using Claude Code skills and the Agent Script DSL. The coding agent writes `.agent` files directly, then discovers targets in the org, scaffolds missing Flow and Apex stubs, deploys, runs functional and security tests, and analyzes production session traces.

The install index carries 8 listings: three consolidated skills (agentforce-generate, agentforce-test, agentforce-observe) plus five legacy names (developing-agentforce, testing-agentforce, observing-agentforce, agentforce-secure, securing-agentforce) that are kept as routing aliases rather than registered slash commands. Safety is built into the lifecycle through an LLM-driven seven-category review, and the repo ships a plugin manifest plus a file-copy installer for Claude Code, Codex and Cursor.

## Installation

The README's recommended path is the Claude Code plugin:

```bash
git clone https://github.com/SalesforceAIResearch/agentforce-adlc.git
claude --plugin-dir ./agentforce-adlc
```

Or install via marketplace:

```bash
claude plugin marketplace add SalesforceAIResearch/agentforce-adlc
claude plugin install agentforce-adlc@agentforce-adlc
```

A file-copy installer also targets Claude Code, Codex and Cursor:

```bash
curl -sSL https://raw.githubusercontent.com/SalesforceAIResearch/agentforce-adlc/main/tools/install.sh | bash
python3 tools/install.py --target claude
python3 tools/install.py --target codex
python3 tools/install.py --target cursor
```

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add salesforceairesearch/agentforce-adlc
```

Prerequisites are Python 3.9+, Salesforce CLI v2.x, one of Claude Code, Codex or Cursor, and a Salesforce org with Agentforce enabled.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agentforce-generate | 348 | Author, review, audit, repair, optimize, debug and deploy Agentforce `.agent` files and Agent Script DSL source. |
| agentforce-test | 336 | Write and run functional and security test suites, including OWASP LLM Top 10 and red-teaming. |
| agentforce-observe | 336 | Analyze production agent behavior via the semantic model, session traces and Agent Health Monitoring alerts. |
| developing-agentforce | 270 | Legacy routing alias for agentforce-generate, not a registered slash command. |
| testing-agentforce | 258 | Legacy routing alias for agentforce-test, not a registered slash command. |
| observing-agentforce | 255 | Legacy routing alias for agentforce-observe, not a registered slash command. |
| agentforce-secure | 185 | Legacy routing alias for the security testing mode of agentforce-test. |
| securing-agentforce | 66 | Legacy routing alias for the security testing mode of agentforce-test. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

The ADLC skills are a worked example of a lifecycle-shaped skill suite: one skill owns authoring and deployment, one owns testing and security, one owns production observability, and each declares exactly which triggers belong to it and which belong to its siblings. That boundary discipline is directly reusable by builders composing multi-skill agent toolchains.

The Agent Script DSL is the differentiator. Rather than converting markdown into agent definitions, the skill authors `.agent` files with deterministic control flow (conditionals, guards, transitions), which gives code-level guarantees that a free-form prompt cannot. A builder shipping Salesforce-facing automation gets a toolchain that scaffolds, validates and gates every step.

The safety design is notable beyond Salesforce: the seven-category review runs at authoring, deploy, test and optimize phases, and the test skill auto-generates adversarial probe utterances for every run. That pattern transfers to any agent workflow where a model is writing instructions for another system.

## Usage

| You say | What happens |
|---|---|
| "Build a service agent that checks order status and verifies identity before showing details" | agentforce-generate authors the `.agent` file, discovers org targets, scaffolds missing stubs and deploys. |
| "Smoke test OrderService against my-org with these utterances" | agentforce-test runs preview sessions and reports topic routing accuracy and action success rates. |
| "Analyze the last 50 sessions and find routing failures" | agentforce-observe extracts STDM session traces and suggests fixes to the `.agent` file. |
| "Run a security scan on my agent" | Routes to agentforce-test Mode C, the OWASP LLM Top 10 security suite with an A-F grade. |
| "Just discover targets for OrderService.agent" | Runs the discover phase of agentforce-generate without the full author-deploy loop. |
| "Upgrade my Einstein Bot to Agent Script" | Uses agentforce-generate's migration path for BotDefinition and BotVersion assets. |

## Verification

Confirm the three consolidated skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/SalesforceAIResearch/agentforce-adlc/main/skills/agentforce-generate/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/SalesforceAIResearch/agentforce-adlc/main/skills/agentforce-test/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/SalesforceAIResearch/agentforce-adlc/main/skills/agentforce-observe/SKILL.md | head -12
```

After installing, confirm the CLI and org prerequisites (`sf --version`, `python3 --version`), then run the bundled test suite with `pytest tests/ -v`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agentforce-generate | Pass | Warn | Warn |
| agentforce-test | Pass | Pass | Fail |
| agentforce-observe | Pass | Pass | Warn |
| developing-agentforce | Pass | Pass | Pass |
| testing-agentforce | Pass | Pass | Pass |
| observing-agentforce | Pass | Pass | Pass |
| agentforce-secure | Pass | Warn | Pass |
| securing-agentforce | Pass | Warn | Fail |

The sample covers all 8 indexed listings: 17 Pass, 5 Warn and 2 Fail. Every listing passes the Gen Agent Trust Hub; the two Fails are Snyk flags on agentforce-test and securing-agentforce. The toolchain runs generated Python and Node scripts against your Salesforce org, so review the scripts and the Snyk findings before production use.

## Limitations

- Snapshot data, verified 2026-12-17: 2,054 combined installs across 8 indexed listings; 126 GitHub stars; NOASSERTION license; last pushed 2026-12-08. Counts drift over time.
- GitHub metadata reports the license as NOASSERTION, while the repo's LICENSE.txt declares CC BY-NC 4.0, a non-commercial license; treat it as source-available with a non-commercial restriction rather than a standard permissive license.
- Five of the 8 listings are legacy routing aliases with no counterpart in the current `skills/` tree; typing a retired slash command literally does not resolve.
- The toolchain is Salesforce-specific and needs Python 3.9+, Salesforce CLI and an Agentforce-enabled org, which is heavy for teams outside the Salesforce ecosystem.
- Two listings carry a Snyk Fail (agentforce-test, securing-agentforce); review those before relying on the security suite.

## Related

- [Salesforce Skills Library (sf-skills) - 330+ Agent Skills](/hermes/skills/catalog/salesforce-sf-skills-setup)
- [Jaganpro SF Skills - Salesforce Agent Suite](/hermes/skills/catalog/jaganpro-sf-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep source review inside agentforce-generate even when the user only asks for findings, not edits.
- Run the standalone discover and scaffold scripts without installing the skills when you only need to inspect an org.
- Use Mode C of agentforce-test for a security grade; it authors adversarial cases from the agent's own script and business domain.
- Prefer the plugin install for Claude Code; it is self-contained and copies nothing into `~/.claude/`.
- Treat the LLM safety review as an intent check, not a keyword filter; it catches proxy discrimination and dark patterns.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
