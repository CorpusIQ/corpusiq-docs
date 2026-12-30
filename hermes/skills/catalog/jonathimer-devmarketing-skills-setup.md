---
title: "Dev Marketing Skills - Developer Marketing Suite Setup"
description: "jonathimer/devmarketing-skills: 4.2K combined installs across 34 listings; developer marketing skills for SEO, docs, Reddit, HN and SDK design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jonathimer-devmarketing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "developer marketing", "devrel", "developer seo"]
---

# Dev Marketing Skills - Setup Guide

**Source:** [jonathimer/devmarketing-skills](https://www.skills.sh/jonathimer/devmarketing-skills) via skills.sh - 4.2K combined installs across 34 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 88 stars, MIT license, `main` branch, last pushed 2026-03-03, one skill per folder under `skills/` (each `SKILL.md` with a `README.md`), 73 files.
**Category:** Developer marketing and developer relations (developer SEO, docs, community, content, pricing and retention)
**Quality Tier:** 🟡 Yellow. 20 of 34 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

jonathimer/devmarketing-skills is an open-source catalog of 34 skills for marketing to developers, inspired by coreyhaines31/marketingskills. The skills give coding agents such as Claude Code, Cursor and Windsurf specialized knowledge for developer-focused marketing tasks, from content and community to pricing and retention.

The README groups the suite into Foundation, Content and Community, Distribution and Discovery, Developer Experience, Growth and Acquisition, Competitive and Market Intelligence, Conversion and Activation, and Lifecycle and Retention. developer-audience-context is the starting skill the others reference.

## Installation

Install with the skills CLI, or clone and copy into your agent's skills directory. The README's recommended command is `npx add-skill jonathimer/devmarketing-skills` (the skills.sh listing command is `npx skills add jonathimer/devmarketing-skills`):

```bash
npx add-skill jonathimer/devmarketing-skills
```

Clone and copy into `.agents/skills/`:

```bash
git clone https://github.com/jonathimer/devmarketing-skills.git
cp -r devmarketing-skills/skills/* .agents/skills/
```

As a Claude Code plugin, add the skills directory with `claude config add skills ~/path/to/devmarketing-skills/skills`. For Cursor or Windsurf, add the skills directory to `.cursorrules` or include the skill files in context. You can also add the repository as a git submodule and reference skills from `.agents/devmarketing-skills/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| developer-audience-context | 160 | Establish the developer persona, technical level, pain points and channels before any other dev-marketing skill runs. |
| docs-as-marketing | 157 | Turn documentation into a marketing channel that ranks in search, converts visitors and accelerates adoption. |
| open-source-marketing | 154 | Market an open source project authentically, grow stars and attract contributors without marketing-speak. |
| devrel-content | 152 | Write technical blog posts, tutorials and documentation developers actually read. |
| reddit-engagement | 149 | Engage developer subreddits authentically while staying inside self-promotion rules. |
| developer-seo | 149 | Rank for technical queries: how-to searches, error messages and long-tail developer keywords. |
| sdk-dx | 147 | Design SDKs developers love to use, with native-feeling APIs and guiding error messages. |
| dev-to-hashnode | 145 | Publish and cross-post on Dev.to, Hashnode and other developer blogging platforms with canonical URLs. |
| dev-tool-directory-listings | 143 | Get listed on developer tool directories and awesome lists, then track referral traffic. |
| developer-lead-gen | 142 | Generate developer leads with free tools, code generators and ungated resources. |
| alternatives-pages | 140 | Build honest comparison and "[Competitor] alternative" pages that rank for competitive terms. |
| usage-based-pricing | 139 | Design usage-based and metered pricing developers understand, accept and can predict. |
| changelog-updates | 138 | Write release notes, changelogs and deprecation notices developers care about. |
| hacker-news-strategy | 135 | Plan Show HN launches and HN promotion that gets upvotes without getting flagged. |
| technical-tutorials | 134 | Write step-by-step tutorials, quickstarts and code walkthroughs. |
| api-onboarding | 131 | Cut time-to-first-API-call by smoothing authentication, sandboxes and onboarding friction. |

The remaining 18 indexed listings range from 96 to 122 installs.

## Why This Matters for Hermes Agents

Developer marketing is the one audience that punishes marketing-speak: developers skip landing pages, distrust hype, and read Hacker News comments, Reddit threads and GitHub issues before buying. These skills encode that reality as task-scoped workflows, so a Hermes agent produces technically accurate, transparent material instead of generic promotional copy.

The catalog maps cleanly to the work: developer-audience-context loads first to establish the persona, then content, distribution and growth skills fire per task. For builders driving adoption of a developer tool or API, the suite covers the full loop from SEO and docs through Reddit and Hacker News to pricing, onboarding and churn, with each skill carrying the specific framework a generalist agent would otherwise improvise.

## Usage

| You say | What happens |
|---|---|
| "Help me write a Show HN post for our CLI" | Loads hacker-news-strategy and plans a Show HN launch with timing and tone. |
| "Write a getting started guide for our Python SDK" | Loads technical-tutorials and docs-as-marketing for a quickstart developers can follow. |
| "Find Reddit threads where devs are frustrated with Competitor X" | Loads developer-listening and surfaces complaint threads across Reddit and HN. |
| "Optimize our signup flow, too many devs dropping off" | Loads developer-signup-flow and audits the signup to first API call. |
| "Make our docs rank for how to X in Python" | Loads developer-seo for technical keyword and error-message content. |
| "Design pricing developers will actually accept" | Loads usage-based-pricing for a predictable, transparent pricing model. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jonathimer/devmarketing-skills/main/skills/developer-audience-context/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jonathimer/devmarketing-skills/main/skills/sdk-dx/SKILL.md | head -8
```

After installing, check the skills are present in the agent's skills directory and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| developer-audience-context | Pass | Pass | Pass |
| docs-as-marketing | Pass | Pass | Pass |
| open-source-marketing | Pass | Pass | Pass |
| devrel-content | Pass | Pass | Warn |
| reddit-engagement | Pass | Pass | Pass |
| developer-seo | Pass | Pass | Pass |
| sdk-dx | Pass | Pass | Pass |
| dev-to-hashnode | Pass | Pass | Pass |
| dev-tool-directory-listings | Pass | Pass | Pass |
| developer-lead-gen | Pass | Pass | Pass |
| alternatives-pages | Pass | Pass | Warn |
| usage-based-pricing | Pass | Pass | Pass |
| changelog-updates | Pass | Pass | Pass |
| hacker-news-strategy | Pass | Pass | Pass |
| technical-tutorials | Pass | Pass | Warn |
| api-onboarding | Pass | Pass | Pass |
| linkedin-technical | Pass | Pass | Pass |
| community-building | Pass | Pass | Pass |
| x-devs | Pass | Pass | Pass |
| competitor-tracking | Pass | Pass | Warn |

The sample covers 20 of 34 indexed listings, with 56 Pass, 4 Warn and 0 Fail across the three scanners. The four Warn cells land in devrel-content, alternatives-pages, technical-tutorials and competitor-tracking (all Snyk). The other 14 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-29: 4,242 combined installs across 34 indexed listings; 88 GitHub stars; MIT; last pushed 2026-03-03. Counts drift over time.
- Only 20 of the 34 indexed listings carry a sampled security verdict above; the other 14 are unreviewed here.
- These are markdown workflows with no bundled code, so they provide guidance rather than automation; you supply the tools the README references (Ahrefs, Beehiiv, Buffer and others).
- The README's recommended npx command is spelled `npx add-skill`; the skills.sh listing command is `npx skills add`.

## Related

- [Superamped AI Marketing Skills - 18 Skill Suite Setup](/hermes/skills/catalog/superamped-ai-marketing-skills-setup)
- [Walter Skills - 12 SEO Content Skills for Claude Setup](/hermes/skills/catalog/walterwritesai-walter-skills-setup)
- [Creator Skills - Human-Sounding Content Skills Setup](/hermes/skills/catalog/novincode-creator-skills-setup)
- [UnifAPI Agents - Marketing Agent Skills Suite Setup](/hermes/skills/catalog/unifapi-agent-agents-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load developer-audience-context first: every other skill references the persona it establishes.
- Ask for the outcome, not the skill name, and let the agent pick from the descriptions.
- Pair developer-seo with alternatives-pages to win competitive search terms.
- Use the clone-and-copy path to keep a fork you can customize for your specific developer audience.
- Approve docs and posts before they go out: the audience is the one with the finely tuned BS detector.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
