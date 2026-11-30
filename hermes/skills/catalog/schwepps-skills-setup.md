---
title: "Schwepps Skills - SEO, LinkedIn and Music"
description: "schwepps/skills: 2.9K combined installs. Documentation-based skills for SEO audits, AI search optimization, LinkedIn branding, and music creation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/schwepps-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "seo audit", "linkedin branding", "suno music", "solidity"]
---

# Schwepps Skills - Setup Guide

**Source:** [schwepps/skills](https://www.skills.sh/schwepps/skills) via skills.sh - 2.9K combined installs across 8 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)

**GitHub:** [schwepps/skills](https://github.com/schwepps/skills) - 17 stars, MIT license, branch main, last pushed 2026-01-19. Skills live as top-level folders in the repo tree, each with a SKILL.md plus a references/ directory.

**Category:** Marketing and Creative - SEO/AEO audits, LinkedIn personal branding, Suno music, and Solidity auditing.

**Quality Tier:** 🟡 Yellow - two sampled listings warn on Snyk while all sampled listings pass Gen Agent Trust Hub and Socket.

schwepps/skills is a documentation-based skills marketplace for Claude Code, Claude Desktop, and any tool that accepts markdown skills. Its eight skills span SEO audits, AI search optimization, music creation, smart contract security, LinkedIn personal branding, and LinkedIn roasts, with no code and no dependencies: each skill is pure markdown with a SKILL.md trigger file plus a references/ directory of checklists and templates.

The SEO and AI visibility loop is covered by seo-technical-audit, seo-content-audit, and geo-aeo-optimization, while suno-music-creator targets Suno AI V5 production and solidity-auditor covers smart contract security against the OWASP Smart Contract Top 10 (2025). The two LinkedIn skills split the same domain into a structured branding audit and a comedic roast, and install-skill automates unpacking .skill files from dist/ and registering them in the marketplace.

## Installation

Add the marketplace from Claude Code:

```bash
/plugin marketplace add schwepps/skills
```

For Claude Desktop or other tools, clone and build:

```bash
git clone https://github.com/schwepps/skills.git
cd skills && ./scripts/build-skills.sh
```

The build script writes the finished skills into dist/, then add them to your tool's skills directory. It can also build a single skill:

```bash
./scripts/build-skills.sh seo-technical-audit
```

Each skill folder includes a references/ directory; you need the entire skill folder, not just SKILL.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| suno-music-creator | 1,496 | Professional music creation with Suno AI V5 and Suno Studio |
| linkedin-personal-branding | 836 | LinkedIn profile analysis, branding audit, and visibility optimization |
| solidity-auditor | 196 | Smart contract security, gas, and storage audits with OWASP coverage |
| geo-aeo-optimization | 132 | Optimizing content for AI search engines and featured snippets |
| linkedin-roast | 83 | Savage but friendly LinkedIn profile roasts |
| seo-technical-audit | 79 | Crawlability, Core Web Vitals, and AI crawler audits |
| seo-content-audit | 58 | On-page SEO scoring and content quality review |
| install-skill | 51 | Unpacking .skill files and marketplace registration |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

schwepps/skills is a clean example of documentation-only skills: every listing is pure markdown with a SKILL.md trigger file and a references/ directory, no code and no dependencies, so each skill is trivial to inspect, audit, and adapt. The three SEO and AI visibility skills cover the full loop from crawlability and Core Web Vitals through on-page scoring and Generative/Answer Engine Optimization, a useful template for any agent that produces SEO reports. suno-music-creator bundles reference material for Suno AI V5 - bpm guides, metatags, style libraries, and distribution - showing how a skill can capture vendor-specific production knowledge. solidity-auditor is the security heavyweight, mapping OWASP Smart Contract Top 10 (2025) and real-world exploit patterns across all Solidity versions. The two LinkedIn skills demonstrate opposite tones on the same domain, a structured branding audit versus a comedic roast, which is useful for calibrating agent voice. install-skill and the build-skills.sh script close the loop by showing how skills get built and registered, a pattern any builder shipping skill collections can reuse.

## Usage

| You say | What happens |
|---|---|
| "Perform a technical SEO audit on my site" | Loads seo-technical-audit to check crawlability, Core Web Vitals, and AI crawler configuration. |
| "Score this content for E-E-A-T signals" | Runs seo-content-audit to review title tags, headers, readability, and content scoring. |
| "Optimize my site for AI answer engines" | Loads geo-aeo-optimization to structure content for ChatGPT, Perplexity, and Google AI Overviews. |
| "Create an upbeat pop track for a product video" | Uses suno-music-creator to compose with Suno AI V5 style and metatag references. |
| "Audit this Solidity contract for vulnerabilities" | Loads solidity-auditor for security, gas, and storage review with version-specific checks. |
| "Audit my LinkedIn profile for personal branding" | Runs linkedin-personal-branding to analyze headline, About section, and engagement. |
| "Roast this LinkedIn profile" | Loads linkedin-roast for a savage but friendly comedic critique. |

## Verification

Skills live as top-level folders on branch main. Fetch a SKILL.md directly to review its frontmatter and workflow before installing:

```bash
curl -sL https://raw.githubusercontent.com/schwepps/skills/main/seo-technical-audit/SKILL.md
```

After cloning, each skill folder contains SKILL.md plus a references/ directory; the entire skill folder is required for a working install.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| suno-music-creator | Pass | Pass | Pass |
| linkedin-personal-branding | Pass | Pass | Pass |
| solidity-auditor | Pass | Pass | Pass |
| geo-aeo-optimization | Pass | Pass | Pass |
| linkedin-roast | Pass | Pass | Warn |
| seo-technical-audit | Pass | Pass | Warn |
| seo-content-audit | Pass | Pass | Pass |
| install-skill | Pass | Pass | Pass |

Across the 8 sampled listings, all pass Gen Agent Trust Hub and Socket, and 2 warn on Snyk.

## Limitations

- Snapshot data, verified 2026-11-30: 2,931 combined installs across 8 indexed listings; 17 GitHub stars; MIT license; last pushed 2026-01-19. Counts drift over time.
- The skills are pure markdown, but some reference third-party services such as Suno AI, which require their own accounts and may be paid.
- linkedin-personal-branding depends on Claude for Chrome browser tools and will not run fully in a plain agent environment.
- The repository is not archived but was last pushed 2026-01-19, so updates may be infrequent.
- Security verdicts cover all 8 indexed listings, but re-check each skill's page on skills.sh before production use.

## Related

- [Aaron Marketing Skills - Full Marketing Department Setup](/hermes/skills/catalog/aaron-marketing-skills-setup)
- [Swan GTM Skills - Go-to-Market Suite Setup](/hermes/skills/catalog/swan-gtm-skills-setup)
- [Threads Growth Skill Setup](/hermes/skills/catalog/threads-growth-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Fetch a SKILL.md with the raw curl before installing; the whole skill is one fetch away.
- Install only the skills you need; each skill activates only on relevant requests.
- For browser-free setups, skip linkedin-personal-branding, which expects Claude for Chrome.
- Individual skills can be downloaded as ZIPs without git via the direct-download links in the README.
- Use ./scripts/build-skills.sh <skill> to build one skill instead of the full set.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
