---
title: "Resend Design Skills - Brand Identity Assets Setup"
description: "resend/design-skills: 1.2K combined installs across 5 indexed listings, Resend brand colors, typography, logo assets, and layout patterns for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/resend-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "resend", "brand identity", "design"]
---

# Resend Design Skills - Setup Guide

**Source:** [resend/design-skills](https://www.skills.sh/resend/design-skills) via skills.sh - 1.2K combined installs across 5 indexed listings

**GitHub:** [resend/design-skills](https://github.com/resend/design-skills), 43 stars, no LICENSE file (the README states MIT), branch main, last pushed 2026-07-13, not archived. A root SKILL.md index routes design requests to the resend-brand skill under resend-brand/SKILL.md.

**Category:** Design - Resend brand identity, typography, colors, and logo assets

**Quality Tier:** 🟢 Green. 5 of 5 skills sampled: 15 Pass, 0 Warn, 0 Fail verdicts across the three scanners.

resend/design-skills ships Resend's official brand identity as an agent skill collection. The root SKILL.md is a small index that routes design requests to resend-brand, which holds the brand colors, typography scale, logo assets, gradients, and layout patterns an agent needs to produce on-brand marketing materials, social graphics, and presentations.

The five indexed listings carry 1,214 combined installs, almost all on the main resend-design-skills listing. Four sibling listings (resend-brand, resend-design-system, design-audit, and marketing-pages) sit at 2 to 3 installs each, and of the siblings only resend-brand has a SKILL.md in the current repository tree; the other three are indexed on skills.sh but have no counterpart directory.

## Installation

```bash
npx skills add resend/design-skills
```

This is the one-command install from the README. The skill set loads in any Agent Skills-compatible agent; the README notes that Claude applies the brand skill automatically when a request matches.

## What It Provides

skills.sh publishes install counts for all 5 indexed listings. The main resend-design-skills listing carries nearly all installs; the four siblings sit at 2 or 3 each.

| Skill | Installs | Use For |
|---|---|---|
| resend-design-skills | 1,205 | Index skill that routes design requests to the brand guidelines |
| resend-brand | 3 | Brand colors, typography, logos, and visual identity for marketing and social content |
| resend-design-system | 2 | Indexed listing with no counterpart SKILL.md in the current tree |
| design-audit | 2 | Indexed listing with no counterpart SKILL.md in the current tree |
| marketing-pages | 2 | Indexed listing with no counterpart SKILL.md in the current tree |

All 5 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Brand work is where agents most often go wrong silently: they pick a hex value from memory, substitute a generic font, or stretch a logo. resend-design-skills removes that guessing by putting Resend's official, versioned guidelines where the agent already looks. The brand skill states concrete tokens rather than adjectives: exact hex values, a token naming scheme, a typography scale with sizes and letter spacing, and explicit logo restrictions such as never rotating, outlining, or combining the wordmark and lettermark. Because the root SKILL.md is only an index that routes to resend-brand, context stays small until a design request actually matches, and the full guideline file loads only when it is needed. The layout patterns give an agent a concrete answer to what a page should look like, with a small set of named scenes rather than free-form composition.

## Usage

| You say | What happens |
|---|---|
| "What are Resend's brand colors?" | resend-brand returns the core black and white plus the semantic color scales with exact hex values |
| "What's the Resend color for error states?" | resend-brand returns the red scale background and foreground values |
| "What font should headings use?" | resend-brand returns Favorit with the typography scale and rules (sentence case, no Domaine in bold) |
| "Design a Resend social graphic. What layout pattern should I use?" | resend-brand returns the named layout scenes such as Right Object Scene, Interface Scene, and Big Number |
| "Give me the Resend logo assets" | resend-brand returns the CDN wordmark and lettermark links plus clearspace and minimum-size rules |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md files before relying on them:

```bash
curl -sL https://raw.githubusercontent.com/resend/design-skills/main/SKILL.md
curl -sL https://raw.githubusercontent.com/resend/design-skills/main/resend-brand/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| resend-design-skills | Pass | Pass | Pass |
| resend-brand | Pass | Pass | Pass |
| resend-design-system | Pass | Pass | Pass |
| design-audit | Pass | Pass | Pass |
| marketing-pages | Pass | Pass | Pass |

All 5 sampled skills returned Pass from all three scanners.

## Limitations

- Snapshot data, verified 2026-12-02: 1,214 combined installs across 5 indexed listings; 43 GitHub stars; no LICENSE file; last pushed 2026-07-13. Counts drift over time.
- The README states MIT, but the repository tree contains no LICENSE file, so the license is not formally confirmed.
- Three of the five indexed listings (resend-design-system, design-audit, and marketing-pages) have no SKILL.md in the current repository tree and are not documented in the README; only the root index and resend-brand are present.
- Nearly all installs sit on the resend-design-skills index listing; the four sibling listings carry 2 to 3 installs each.
- The suite covers Resend brand identity only, so it is of no use for non-Resend design work.
- The repository has not been pushed since 2026-07-13.

## Related

- [React Email Skill - Template Authoring for Agents](/hermes/skills/catalog/react-email-skill-setup)
- [Bergside Design Skills - Design Systems Setup](/hermes/skills/catalog/bergside-awesome-design-skills-setup)
- [Logo Design Skill - Brand Mark Generation Framework](/hermes/skills/catalog/logo-design-skill-setup)
- [Email Best Practices Skill - Deliverability for Agents](/hermes/skills/catalog/email-best-practices-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole collection and let the index route requests; the full brand guidelines load only when a design request matches.
- Reference the CDN logo URLs directly from the skill instead of re-exporting or recoloring them.
- Ask for the token name (for example bg-brand) rather than asking the agent to pick a color; the skill pins exact tokens.
- For social graphics, ask for a named layout pattern rather than a free-form layout.
- Check the skill version before assuming current brand values; the root index and resend-brand carry separate versions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
