---
title: "Founder Skills - Startup Strategy From Your Terminal Setup"
description: "emotixco/claude-skills-founder: 1.6K combined installs across 14 listings; startup founder skills for briefs, pricing, decks and GTM plans."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/emotixco-claude-skills-founder-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "startup", "founder", "go-to-market", "pricing"]
---

# Founder Skills - Setup Guide

**Source:** [emotixco/claude-skills-founder](https://www.skills.sh/emotixco/claude-skills-founder) via skills.sh - 1.6K combined installs across 14 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 1,068 stars, MIT license, `main` branch, last pushed 2026-12-17, skills at `plugin/skills/<name>/SKILL.md` with a shared conventions file, evals and runnable examples (144 files).
**Category:** Startup strategy / founder workflows
**Quality Tier:** 🟡 Yellow. 14 of 14 sampled skills, 3 scanners each: 34 Pass, 8 Warn, 0 Fail.

This is a suite of Claude Code skills for the founder sitting in a repo, built by Emotix while running their own startup. It encodes the frameworks, questions and patterns the team wished they had on day one: idea validation, product briefs, competitor research, pricing, go-to-market, pitch decks and fundraising.

Two design choices set it apart. First, skills build on each other through a `founder/` folder: each saves its output and reads what earlier skills saved, so pricing reuses sourced competitor prices instead of starting over. Second, it is explicitly honest about evidence: outside-world facts come with source links, estimates are labeled, and your own metrics, quotes and testimonials are never invented, they show up as placeholders for you to fill in.

## Installation

The README recommends the Claude Code plugin:

```text
/plugin marketplace add emotixco/claude-skills-founder
/plugin install founder@emotix
```

Skills then run as `/founder:validate-idea`, `/founder:pricing-strategy` and so on. Update later with `/plugin marketplace update emotix`. The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add emotixco/claude-skills-founder
```

As a clone (update with git pull):

```bash
git clone https://github.com/emotixco/claude-skills-founder.git ~/.claude/skills/founder
git -C ~/.claude/skills/founder pull
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pricing-strategy | 149 | Design pricing: compare 6 models, propose 3 tiers with real prices, check unit economics. |
| validate-idea | 138 | Stress-test an idea on 7 dimensions with 3 validation experiments and a build, pivot or kill verdict. |
| pitch-deck | 126 | Outline a 12-slide investor deck with a per-slide headline, content, visual and speaker notes. |
| mvp-scope | 120 | Cut a feature wishlist to the smallest MVP with must, should and won't triage and a critical flow. |
| competitor-matrix | 120 | Research 5-8 competitors into a sourced feature matrix with gaps, threat ranking and a niche. |
| user-interviews | 116 | Write a 25-minute Mom Test interview script with screening, exact wording and an analysis framework. |
| persona-gen | 113 | Create 3 user personas with a day in the life, pain points and a priority matrix. |
| go-to-market | 113 | Plan a launch from pre-launch audience building to a 90-day growth plan with a budget. |
| product-brief | 111 | Turn a one-sentence idea into a structured brief with problem, audience, MVP and metrics. |
| fundraise-prep | 111 | Assess raise readiness, size the round, build a 50-investor list and a 12-week timeline. |
| landing-page | 110 | Write landing page copy section by section from hero to CTA with FAQ and SEO metadata. |
| metrics-dashboard | 109 | Pick the 5 metrics that matter at your stage with targets and a weekly review template. |
| email-sequence | 108 | Write a 5-7 email onboarding or re-engagement sequence with A/B variants and timing. |
| status | 50 | Read the founder/ folder and show where the company stands in one screen. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

The founder workflow is a gap most agent skill catalogs ignore: they target developers, while this targets the person deciding what to build at all. The value is not the individual prompts but the cross-skill memory, each skill writes to a `founder/` folder and reads what earlier skills saved, so a pricing decision made in week one survives into the pitch deck in week six.

The honesty design is the part worth copying for any agent that touches the outside world. Competitor prices, funding rounds and market sizes carry source links; unknown facts are labeled "Estimate" or "Not found"; invented testimonials are banned and missing numbers become placeholders. That is a concrete, testable set of rules, and the repo ships evals that verify them.

The `status` skill is a small but high-leverage idea: it reads the project folder and reports where the company stands, what has gone stale and what to run next, turning a pile of saved files into a working memory across sessions.

## Usage

| You say | What happens |
|---|---|
| "/founder:validate-idea An AI tool that analyzes pitch decks" | Scores the idea on 7 dimensions and returns build, pivot or kill with 3 experiments. |
| "/founder:competitor-matrix Project management tools for solo founders" | Researches 5-8 competitors into a sourced feature matrix. |
| "/founder:pricing-strategy B2B SaaS for restaurant inventory" | Designs 3 tiers with real prices anchored to sourced competitors. |
| "/founder:pitch-deck Pre-seed, $500K, 200 beta users, $2K MRR" | Outlines the 12-slide deck with placeholders for missing numbers. |
| "/founder:evidence We called 20 owners, 3 paid the deposit" | Grades your assumptions against the pass marks you set earlier. |
| "/founder:status" | Reads the founder/ folder and reports what each skill decided and what is next. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/emotixco/claude-skills-founder/main/plugin/skills/validate-idea/SKILL.md | head -20
```

After installing, run `/founder:status` in a fresh project to confirm the folder loads, then run one skill with no input to see it prompt for what it needs.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pricing-strategy | Pass | Pass | Warn |
| validate-idea | Pass | Pass | Pass |
| pitch-deck | Pass | Pass | Warn |
| mvp-scope | Pass | Pass | Pass |
| competitor-matrix | Pass | Pass | Warn |
| user-interviews | Pass | Pass | Pass |
| persona-gen | Pass | Pass | Pass |
| go-to-market | Pass | Pass | Warn |
| product-brief | Pass | Pass | Pass |
| fundraise-prep | Pass | Pass | Warn |
| landing-page | Pass | Pass | Pass |
| metrics-dashboard | Pass | Pass | Warn |
| email-sequence | Pass | Pass | Warn |
| status | Pass | Pass | Warn |

The sample covers 14 of 14 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; eight carry a Snyk Warn and none carry a Fail. The skills pre-approve only `Read`, so file writes and web searches prompt the agent for permission on first use.

## Limitations

- Snapshot data, verified 2026-12-18: 1,594 combined installs across 14 indexed listings; 1,068 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- The skills target Claude Code and its `/founder:` command and plugin conventions; Hermes and other agents can read the SKILL.md layer but the slash-command and `allowed-tools` fields are Claude-specific.
- The `evidence` skill is present in the plugin tree but not in the indexed listings; the skills.sh index tracks 14 listings while the README documents 15.
- Installing the plugin adds about 1,100 tokens of skill descriptions to each session; a skill's full instructions load only when you run it.
- The skill descriptions and commands are written for founders, not engineers, so the output is strategy documents rather than code.

## Related

- [Solo Founder Skills - Bootstrapped SaaS Setup](/hermes/skills/catalog/whawkinsiv-solo-founder-skills-setup)
- [Startup Founder Skills - 50 Founder Tasks Setup](/hermes/skills/catalog/startup-founder-skills-setup)
- [Founder Playbook Skills - Business Book Frameworks](/hermes/skills/catalog/founder-playbook-setup)
- [Founder Skills - Validate Your Business Before Launch](/hermes/skills/catalog/founder-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/founder:validate-idea` first; it sets the pass marks that later evidence checks grade against.
- Be specific up front; facts you give once are saved to `founder/facts.md` and reused by every later skill.
- Commit the `founder/` folder to keep a history of your thinking, or gitignore it to keep it private.
- Read `examples/` before installing to see five ideas run end to end, including one the skills told the team to kill.
- If a skill invents a number, report it as a bug; the evals assert against exactly that failure.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
