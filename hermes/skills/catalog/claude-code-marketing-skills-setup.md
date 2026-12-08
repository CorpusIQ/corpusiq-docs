---
title: "Claude Code Marketing Skills - SEO and Ads Suite Setup"
description: "cognyai/claude-code-marketing-skills - 2.8K combined installs across 63 indexed listings: SEO audits, ad analysis, and marketing agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/claude-code-marketing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "seo", "paid ads"]
---

# Claude Code Marketing Skills - Setup Guide

**Source:** [cognyai/claude-code-marketing-skills](https://www.skills.sh/cognyai/claude-code-marketing-skills) via skills.sh - 2.8K combined installs across 63 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [cognyai/claude-code-marketing-skills](https://github.com/cognyai/claude-code-marketing-skills), 120 stars, MIT license, branch main, last pushed 2026-12-03, not archived. Skills live under `skills/<name>/SKILL.md`, with two audit skills (`google-ads-audit`, `meta-ads-audit`) under `skill-pipeline/` instead.

**Category:** Marketing Agent Skills - SEO and content audits, paid search and social audits, GA4 and GTM implementation, email and CRM automation, and a beta Marketing Engineer stack.

**Quality Tier:** 🟡 Yellow. 8 Pass, 1 Warn, 0 Fail across 3 sampled skills; ga4-measurement-plan carries a Snyk Warn.

Cogny's Claude Code Marketing Skills is a marketing automation suite that runs from the terminal: audit SEO and paid campaigns, research competitors, qualify leads, build GA4 and GTM tracking plans, and write email and launch-video creative. Free skills use WebFetch and WebSearch against public data and need no account; premium skills route through Cogny's hosted MCP gateway to live ad, analytics, CRM and email accounts, free for 15 MCP calls a month and $9/mo without that limit.

The repository ships 23 free skills, 22 premium skills, and a beta Marketing Engineer stack of 12 skills that wire a shared brain, a campaign ledger and a review queue into a weekly experimentation loop. The install index covers 63 listings; most skills carry a slash command and a `skills/<name>/SKILL.md` contract, while the launch-video and brand-kit skills live only in the tree and are described in their own SKILL.md frontmatter rather than the README tables.

## Installation

The README's quick install is a one-line installer that detects your AI tool and copies skills to the right location:

```bash
curl -sSL https://raw.githubusercontent.com/cognyai/claude-code-marketing-skills/main/install.sh | bash
```

Manual copy into Claude Code:

```bash
git clone https://github.com/cognyai/claude-code-marketing-skills.git
cp -r claude-code-marketing-skills/skills/* .claude/skills/
```

For Codex, copy into the Codex skills directory:

```bash
git clone https://github.com/cognyai/claude-code-marketing-skills.git
cp -r claude-code-marketing-skills/skills/* "${CODEX_HOME:-$HOME/.codex}/skills/"
```

For Cursor and Claude Code there is also a plugin that adds the Cogny MCP server and a starter set of skills in one step: [cognyai/cogny-plugin](https://github.com/cognyai/cogny-plugin). Premium skills require a [cogny.com](https://cogny.com) account and the Cogny MCP server added to `.mcp.json` (see the README's "Setting up Premium Skills" section).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| meta-capi | 74 | Meta Conversions API setup: server-side events, hashing, deduplication and event match quality. |
| ga4-events | 65 | GA4 event implementation reference: taxonomy, parameters, gtag/GTM patterns and validation. |
| ga4-measurement-plan | 63 | Build a GA4 measurement plan and key-event spec from a site URL. |
| landing-page-review | 62 | CRO review of a landing page with specific conversion recommendations. |
| brand-kit | 60 | Build a portable brand-kit.json (colors, typography, voice) other skills consume. |
| ad-copy-writer | 60 | Generate ad copy variations for Google, Meta and LinkedIn. |
| competitor-analysis | 59 | Research competitor positioning, ads and market gaps. |
| website-migration-audit | 57 | Compare production vs staging for SEO parity and launch readiness. |
| ga4-bigquery-schema | 57 | GA4 BigQuery export schema reference with query patterns. |
| pmax-launch-kit | 55 | Build a full Performance Max campaign from a brand URL. |
| cwv-audit | 55 | Core Web Vitals diagnosis and fixes with CrUX BigQuery queries. |
| pmax-audit | 54 | Deep Performance Max audit: asset groups, search themes, audience signals. |
| lead-qualification | 54 | Research and qualify business leads against an ICP. |
| gtm-setup | 54 | GTM dataLayer, triggers, variables and debug mode configuration. |
| google-ads-scripts | 54 | Google Ads Scripts automation patterns with Sheets and MCC. |
| gaql-reference | 54 | Google Ads Query Language syntax, fields and report queries. |
| tiktok-launch-video | 53 | Produce a 9:16 TikTok-native launch video with HyperFrames. |
| structured-data | 53 | Schema.org JSON-LD templates for rich results. |
| linkedin-launch-video | 53 | Produce a LinkedIn-native 1:1 launch video, sound-off B2B register. |
| ga4-audit | 53 | GA4 configuration and data-quality audit, PII and attribution checks. |
| conversion-debug | 53 | Cross-platform conversion tracking troubleshooting across GTM, GA4 and ads. |
| welcome-series | 52 | Generate a 5-email welcome series from a brand URL. |
| utm-builder | 52 | UTM naming conventions, channel grouping and validation queries. |
| seo-monitor | 52 | Track rankings, queries, indexing and core web vitals. |
| non-commodity-content | 52 | Interview for real client stories, then draft a non-commodity SEO brief. |
| gtm-tracking-plan | 52 | GTM tags, triggers, variables and dataLayer snippets from a site URL. |
| deliverability-check | 52 | Audit SPF, DKIM, DMARC and BIMI with a prioritized fix order. |
| cogny | 52 | Full autonomous agent across all connected Cogny integrations. |
| winback-engine | 51 | Find dormant subscribers, tier by value and draft winback series. |
| video-to-gif | 51 | Convert MP4 to a high-quality GIF via FFmpeg's two-pass palette method. |
| seo-audit | 51 | Full technical and content SEO analysis, enhanced with live data when connected. |
| reddit-launch-video | 51 | Produce a Reddit-native launch video, text-first and subreddit-aware. |
| linkedin-micro-campaigns | 51 | Precision-targeted LinkedIn campaigns built from ICP data. |
| linkedin-ads-audit | 51 | LinkedIn Ads audit: structure, targeting, creative and spend efficiency. |
| google-ads-audit | 51 | Account-wide Google Ads audit ranked by estimated dollar impact. |
| revenue-audit | 50 | Email growth audit: missing flows, dormant subscribers, under-segmented blasts. |
| pre-send-qa | 50 | Pre-flight email QA: fallbacks, broken links, spam triggers, CAN-SPAM. |
| crm-sales-momentum | 50 | Pipeline velocity, stage conversions and stuck-deal patterns. |
| community-pulse | 50 | Weekly community digest from Discord, Crisp and YouTube. |

The remaining 24 indexed listings range from 1 to 49 installs.

## Why This Matters for Hermes Agents

Marketing work is where a generic agent stalls without a concrete playbook: a GA4 audit needs the exact custom dimensions and key events to check, a Performance Max campaign needs asset groups and audience signals assembled in the right shape, and a deliverability fix needs SPF, DKIM and DMARC evaluated in priority order. This suite turns that knowledge into 63 discrete, citable skills, each with a slash command, a YAML contract and a numbered workflow, so an agent can route a request to the right skill and follow steps instead of improvising. The free skills encode a useful default for any agent: use WebFetch and WebSearch on public data first, and only touch live accounts through a hosted MCP gateway that holds credentials. The beta Marketing Engineer stack is the most instructive part for builders: it wires a shared brain, a campaign ledger that joins spend to calls to deals, and a review queue into a weekly loop, with guardrails such as ads created paused and outreach drafted but never sent. The read-only allowed-tools lists are a concrete model for scoping agent permissions, and the routing rules document how skills stay provider-agnostic by targeting jobs rather than vendors.

## Usage

| You say | What happens |
|---|---|
| "Audit this site's SEO" | seo-audit runs a technical and content pass, using live Search Console and Bing data when connected. |
| "Review this landing page" | landing-page-review gives CRO recommendations with specific conversion fixes. |
| "Set up GA4 tracking" | ga4-measurement-plan builds an event and key-event spec, then ga4-events supplies the implementation reference. |
| "Audit my Google Ads account" | google-ads-audit reviews structure, budget and wasted spend, ranked by estimated dollar impact. |
| "Write my welcome email series" | welcome-series generates a 5-email series from the brand URL. |
| "Make a launch video for TikTok" | tiktok-launch-video produces a 9:16 HyperFrames video and can hand off to TikTok Ads. |

## Verification

Confirm the README and representative skill contracts resolve on the main branch before installing:

```bash
curl -sL https://raw.githubusercontent.com/cognyai/claude-code-marketing-skills/main/README.md | head -40
curl -sL https://raw.githubusercontent.com/cognyai/claude-code-marketing-skills/main/skills/seo-audit/SKILL.md | head -12
curl -sL https://raw.githubusercontent.com/cognyai/claude-code-marketing-skills/main/skills/meta-capi/SKILL.md | head -12
```

All three URLs return 200, as does the skills.sh source page at https://www.skills.sh/cognyai/claude-code-marketing-skills.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| meta-capi | Pass | Pass | Pass |
| ga4-events | Pass | Pass | Pass |
| ga4-measurement-plan | Pass | Pass | Warn |

ga4-measurement-plan carries a Snyk Warn; the other two sampled skills pass all three scanners. Only 3 of 63 listings carry a sampled verdict; the rest are unscanned. Premium skills hold live marketing credentials behind Cogny's hosted MCP gateway, so review the gateway's own security posture before connecting production accounts.

## Limitations

- Snapshot data, verified December 7, 2026: 2,771 combined installs across 63 indexed listings; 120 GitHub stars; MIT license; last pushed 2026-12-03. Counts drift over time.
- The install index (63 listings) outruns the README's documented tables: brand-kit, video-to-gif, tiktok-launch-video, linkedin-launch-video and reddit-launch-video carry install counts but are described only in their own SKILL.md frontmatter, not the README.
- google-ads-audit and meta-ads-audit live under `skill-pipeline/` rather than `skills/`; a manual `cp -r skills/*` copy will not include them.
- Only 3 of 63 listings carry a skills.sh security verdict; 60 are unscanned.
- Premium skills need a Cogny account and MCP connection; free skills work with no account but only against public data.
- The Marketing Engineer stack is beta and tested live on a subset of the listed integrations.

## Related

- [AI Marketing Skills - GTM and Content Suite](/hermes/skills/catalog/brianrwagner-ai-marketing-skills-setup)
- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup)
- [SE Ranking SEO Skills - 32 SEO Workflow Skills Setup](/hermes/skills/catalog/seo-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install free skills first and validate their output against your own data before paying for the Cogny MCP tier.
- Start premium setup from the README's "Setting up Premium Skills" section: account, connected integrations, then the `.mcp.json` server entry.
- Use `skills/marketing-engineer/references/mcp-routing.md` to understand how skills pick a provider from a job rather than a vendor.
- The launch-video and brand-kit skills are HyperFrames-aware; brand-kit builds the brand-kit.json those video skills consume.
- For the beta stack, follow the README's start-here order: `/marketing-engineer setup`, then `/marketing-brain`, then `/customer-language`.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
