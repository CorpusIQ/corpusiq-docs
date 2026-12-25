---
title: "SlowMist Agent Security - Agent Security Review Setup"
description: "slowmist/slowmist-agent-security: 0.2K combined installs across 1 listing; a security review framework for AI agents in adversarial environments."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/slowmist-slowmist-agent-security-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "security", "agent security", "prompt injection"]
---

# SlowMist Agent Security - Setup Guide

**Source:** [slowmist/slowmist-agent-security](https://www.skills.sh/slowmist/slowmist-agent-security) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 562 stars, MIT license, `main` branch, last pushed 2026-04-17, framework `SKILL.md` at the repo root with `reviews/`, `patterns/` and `templates/` directories, 18 files.
**Category:** Agent security review (skill/MCP install, repository, URL/document, on-chain and product/service reviews)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

slowmist-agent-security is a security review framework by SlowMist for AI agents operating in adversarial environments, built from real-world attack patterns and incident response experience. Its core principle is that every external input is untrusted until verified.

The framework routes six kinds of external input (skill and MCP installs, GitHub repositories, URLs and documents, on-chain addresses, products and services, and tool recommendations in chat) to dedicated review guides, backed by red-flag, social-engineering and supply-chain pattern catalogs and report templates. It is written for OpenClaw, Hermes Agent and other LLM-based agent systems.

## Installation

The skills.sh listing command is:

```bash
npx skills add slowmist/slowmist-agent-security
```

The README carries no skills CLI command; it demonstrates install by cloning into the OpenClaw workspace (`cd ~/.openclaw/workspace/skills && git clone https://github.com/slowmist/slowmist-agent-security.git`) or via `clawhub install slowmist-agent-security`. In practice you can hand the repository URL to your agent and let it install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| slowmist-agent-security | 213 | Security review framework covering skill/MCP install, repository, URL/document, on-chain, product/service and social-share reviews with red-flag, social-engineering and supply-chain pattern catalogs. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A Hermes agent that installs skills, opens repositories or follows links is itself an attack surface, and this framework is a ready-made gate for exactly those moments. It gives the agent a named route for each external input: a skill or MCP install goes to `reviews/skill-mcp.md`, a repository to `reviews/repository.md`, a URL or document to `reviews/url-document.md`, and so on.

The pattern catalogs turn review into a checklist rather than a judgment call. `patterns/red-flags.md` enumerates code-level dangerous patterns, `patterns/social-engineering.md` covers manipulation and `patterns/supply-chain.md` covers dependency attacks, so a review is repeatable and auditable.

The framework also encodes a risk ladder: LOW and MEDIUM inform the user, HIGH requires human approval, and REJECT refuses outright. For builders wiring Hermes into tools that touch credentials, funds or system changes, that escalation boundary is the most valuable part of the skill.

## Usage

| You say | What happens |
|---|---|
| "Install this skill" | Routes to reviews/skill-mcp.md and scans files against patterns/red-flags.md before install. |
| "Review this GitHub repo" | Routes to reviews/repository.md and audits the codebase for security issues. |
| "Check this URL or document" | Routes to reviews/url-document.md and scans for prompt injection and social engineering. |
| "Is this on-chain address safe?" | Routes to reviews/onchain.md for AML risk and transaction analysis. |
| "Someone recommended a tool in chat" | Routes to reviews/message-share.md to validate the recommendation. |

## Verification

Confirm the framework file and one review guide exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/slowmist/slowmist-agent-security/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/slowmist/slowmist-agent-security/main/reviews/skill-mcp.md | head -8
```

After installing, confirm the `reviews/`, `patterns/` and `templates/` directories are present in the agent skills folder.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| slowmist-agent-security | Pass | Pass | Warn |

The single sampled skill passes the Gen Agent Trust Hub and Socket scanners, with Snyk returning a Warn. Only 1 of 1 indexed listing was sampled, so this is the full picture for the repo.

## Limitations

- Snapshot data, verified 2026-12-25: 213 combined installs across 1 indexed listing; 562 GitHub stars; MIT; last pushed 2026-04-17. Counts drift over time.
- The on-chain review can optionally depend on SlowMist MistTrack Skills, an external tool for AML risk data.
- The install examples in the README target OpenClaw; adapt the path for Hermes or another agent.
- The framework is guidance, not an automated scanner; it still relies on the agent following the review routes.

## Related

- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [Beagle Skills - Agent Skill Marketplace Setup](/hermes/skills/catalog/beagle-setup)
- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup)
- [Bug Hunter - Adversarial Code-Audit Setup](/hermes/skills/catalog/codexstar69-bug-hunter-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Wire the skill/MCP review route into every install request so nothing new lands without a red-flag scan.
- Treat HIGH-risk findings as a hard stop: the framework says they need human approval before proceeding.
- Use the report templates (report-skill, report-repo, report-url and the others) so every review leaves an auditable trail.
- Hand the repository URL to your agent and let it self-install; the README calls out that this is the easiest path.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
