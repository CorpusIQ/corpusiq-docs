---
title: "LibreUIUX Claude Code - UI/UX Plugin Marketplace Setup"
description: "ormus-solutions/libreuiux-claude-code: 6.1K combined installs across 75 listings; 72 plugins, 153 agents and 74 skills for modern UI/UX design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ormus-solutions-libreuiux-claude-code-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "ui ux", "design systems", "accessibility"]
---

# LibreUIUX Claude Code - Setup Guide

**Source:** [ormus-solutions/libreuiux-claude-code](https://www.skills.sh/ormus-solutions/libreuiux-claude-code) via skills.sh - 6.1K combined installs across 75 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 137 stars, MIT license, main branch, last pushed 2026-12-25, skills under plugins/<plugin>/skills/<name>/SKILL.md with .claude/agents and .claude/commands at the root, 626 files.
**Category:** UI/UX and full-stack development for Claude Code (design mastery, accessibility, frontend, backend, DevOps and domain plugins)
**Quality Tier:** 🟠 Orange. 20 of 75 sampled skills, 3 scanners each: 54 Pass, 4 Warn, 2 Fail.

LibreUIUX Claude Code is a plugin marketplace for Claude Code and Grok Build focused on UI/UX, shipping 72 plugins, 153 agents, 81 commands, 74 skills and 3 optional hooks. The plugins span design mastery, archetypal design, accessibility, frontend and mobile development, backend, testing, DevOps, security and domain work such as game development and blockchain.

The suite layers a progressive learning system (beginner, intermediate, advanced) on top of 66 plugins derived from the wshobson/agents marketplace by Seth Hobson (MIT); LibreUIUX adds the UI/UX layer, the archetypal design plugins, the learning paths and the templates. The README counts 74 skills while skills.sh indexes 75 listings, a one-listing drift worth noting before install.

## Installation

Install the marketplace and any plugin from Claude Code, then repeat the install step for each plugin you want:

```bash
claude plugin marketplace add Ormus-Solutions/LibreUIUX-Claude-Code
claude plugin install design-mastery@libreuiux
```

Inside Claude Code the same steps are slash commands (/plugin marketplace add and /plugin install). Grok Build loads the same plugin folders:

```bash
grok plugin marketplace add Ormus-Solutions/LibreUIUX-Claude-Code
grok plugin install design-mastery@LibreUIUX-Claude-Code
```

From a clone, ./setup.sh installs every plugin through the Claude Code CLI (use --list to see them, --only design-mastery,accessibility-compliance for a subset, --scope project for one project, or --uninstall to remove them). The optional hooks are one more plugin, libreuiux-hooks@libreuiux. ./bootstrap.sh drops a LibreUIUX CLAUDE.md template and config into a project instead. Restart Claude Code after installing.

The README carries no npx skills add command; the skills.sh listing command is `npx skills add ormus-solutions/libreuiux-claude-code`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| premium-saas-design | 424 | The Define, Build, Review, Refine loop and seven context artifacts for a premium SaaS marketing site. |
| design-principles | 110 | Core visual design principles (hierarchy, Gestalt, composition, color, typography) with a checklist and fixes. |
| design-masters | 110 | Working profiles of Saul Bass, Dieter Rams, Paula Scher and other masters with how to apply each in UI work. |
| brand-systems | 100 | Brand identity building blocks: positioning, personality, archetypes, logo systems, color palettes and type pairing. |
| prompt-engineering-ui | 97 | Prompt patterns for consistent UI generation: precise design intent, component specs and refinement loops. |
| design-movements | 96 | Design movements from Arts and Crafts through Bauhaus and Swiss Style to flat design, with UI tokens for each. |
| design-system-context | 92 | Keeping a design system in an LLM's context: compact tokens, persisting decisions and budgeting the context window. |
| typescript-advanced-types | 87 | TypeScript's advanced type system: generics, conditional and mapped types, template literals and utility types. |
| ui-agent-patterns | 86 | Patterns for delegating UI work to agents: synthesis versus specialized agents and clean handoffs. |
| stripe-integration | 86 | Stripe payments with checkout, subscriptions and webhooks in PCI-compliant flows. |
| slo-implementation | 86 | SLIs and SLOs with error budgets and alerting for reliability targets. |
| k8s-security-policies | 86 | Kubernetes NetworkPolicy, PodSecurityPolicy and RBAC for production-grade cluster security. |
| gitlab-ci-patterns | 86 | GitLab CI/CD pipelines with multi-stage workflows, caching and distributed runners. |
| bats-testing-patterns | 86 | Bash Automated Testing System (Bats) patterns for testing shell scripts and CI pipelines. |
| async-python-patterns | 86 | Python asyncio, concurrency and async/await patterns for high-performance applications. |
| workflow-orchestration-patterns | 86 | Durable Temporal workflows with saga patterns, state management and determinism constraints. |

The remaining 59 indexed listings range from 12 to 85 installs.

## Why This Matters for Hermes Agents

The suite's core claim is that Claude Code generates repetitive, Bootstrap-era UI unless it is given precise design vocabulary, and the plugins package that vocabulary as installable, task-scoped skills and agents. A Hermes agent can load design-principles or design-movements to name a visual decision instead of guessing, then run the design-mastery plugin's audit command to score a UI against eight dimensions.

The marketplace also covers far more than visuals: Stripe integration, Kubernetes security, GitLab CI, Temporal workflows and Python asyncio each ship as a dedicated skill, so the same install covers backend and DevOps work. The Define-Build-Review-Refine loop in premium-saas-design writes design context down before any code, which is the discipline most AI-generated landing pages skip.

The three-level learning path makes the suite usable at any depth: beginner prompts give immediate results, intermediate workflows build a design system, and advanced setups add MCP servers and custom slash commands.

## Usage

| You say | What happens |
|---|---|
| "Install the design-mastery plugin" | Adds the plugin and its 9 skills and 3 agents through the libreuiux marketplace. |
| "Audit my landing page" | Runs /design-mastery:design-audit against a screenshot or URL and returns scored findings with fixes. |
| "Add Stripe checkout to my app" | Loads stripe-integration and applies PCI-compliant checkout, subscription and webhook patterns. |
| "Make my generated UI more consistent" | Loads design-system-context and keeps tokens and decisions in the agent's context across sessions. |
| "Set up error budgets for my service" | Loads slo-implementation and defines SLIs, SLOs and alerting. |
| "Improve my TypeScript types" | Loads typescript-advanced-types for generics, conditional types and utility types. |

## Verification

Confirm two skill files exist on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Ormus-Solutions/LibreUIUX-Claude-Code/main/plugins/design-mastery/skills/design-principles/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Ormus-Solutions/LibreUIUX-Claude-Code/main/plugins/design-mastery/skills/premium-saas-design/SKILL.md | head -8
```

After installing, run /plugin to list the plugins and read a skill's SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| premium-saas-design | Pass | Pass | Pass |
| design-principles | Pass | Pass | Pass |
| design-masters | Pass | Pass | Pass |
| brand-systems | Pass | Pass | Pass |
| prompt-engineering-ui | Pass | Pass | Pass |
| design-movements | Pass | Pass | Pass |
| design-system-context | Pass | Pass | Pass |
| typescript-advanced-types | Fail | Pass | Pass |
| ui-agent-patterns | Pass | Pass | Pass |
| stripe-integration | Pass | Pass | Warn |
| slo-implementation | Pass | Pass | Warn |
| k8s-security-policies | Pass | Pass | Warn |
| gitlab-ci-patterns | Pass | Pass | Fail |
| bats-testing-patterns | Pass | Pass | Pass |
| async-python-patterns | Pass | Pass | Pass |
| workflow-orchestration-patterns | Pass | Pass | Pass |
| sql-optimization-patterns | Pass | Pass | Warn |
| microservices-patterns | Pass | Pass | Pass |
| llm-evaluation | Pass | Pass | Pass |
| error-handling-patterns | Pass | Pass | Pass |

The sample covers 20 of 75 indexed listings, with 54 Pass, 4 Warn and 2 Fail across the three scanners. The two Fail cells sit in typescript-advanced-types (Gen Agent Trust Hub) and gitlab-ci-patterns (Snyk); all four Warn cells are Snyk, on stripe-integration, slo-implementation, k8s-security-policies and sql-optimization-patterns. The other 55 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-30: 6,143 combined installs across 75 indexed listings; 137 GitHub stars; MIT; last pushed 2026-12-25. Counts drift over time.
- Only 20 of the 75 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README counts 74 skills while skills.sh indexes 75 listings, so the exact catalog size differs by source.
- Install runs through the Claude Code or Grok CLI, not a bare skills directory; the libreuiux-hooks plugin has not been verified in a live Grok session.
- Install commands use the Ormus-Solutions casing, while the skills.sh source and URL use lowercase ormus-solutions.

## Related

- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [SaaS UI Master - SaaS Design System Skill Setup](/hermes/skills/catalog/shovonsheikh-saas-ui-master-setup)
- [Lucian UX/UI Skills - Interactive UI Elements Setup](/hermes/skills/catalog/seokwoooo-lucian-uxui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install plugins one at a time with /plugin install <plugin>@libreuiux; a short list keeps the agent routing focused.
- Ask for the outcome, not the skill name: the agent picks design-mastery or accessibility-compliance from the description.
- Copy a CLAUDE.md template with ./bootstrap.sh for projects that need a design system written down before code.
- Pair the design-mastery audit command with any generated UI so findings come back scored with fixes.
- Keep the libreuiux-hooks plugin optional; it adds pre-tool and post-tool hooks you may not want in every project.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
