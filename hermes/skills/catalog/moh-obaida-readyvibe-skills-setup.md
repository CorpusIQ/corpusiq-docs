---
title: "ReadyVibe Skills - Pre-Launch Website Checks Setup"
description: "moh-obaida/readyvibe-skills: 1.4K combined installs across 55 listings; inspect, fix and verify vibe-coded sites before launch."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/moh-obaida-readyvibe-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "launch readiness", "compliance", "web quality"]
---

# ReadyVibe Skills - Setup Guide

**Source:** [moh-obaida/readyvibe-skills](https://www.skills.sh/moh-obaida/readyvibe-skills) via skills.sh - 1.4K combined installs across 55 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 2 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-01; 55 skills under `skills/<category>/<name>/SKILL.md`, 536 files total.
**Category:** Web launch readiness / compliance
**Quality Tier:** 🟡 Yellow. 20 of 55 sampled skills, 3 scanners each: 42 Pass, 18 Warn, 0 Fail.

ReadyVibe-Skills, by moh-obaida, teaches an AI coding agent to find what still stands between a vibe-coded site and a responsible launch. It inspects what the project actually does, fixes what is safe to fix, verifies each change, and reports plainly what needs a human or a lawyer. There is no CLI, package, account or service to install beyond the skills themselves.

The suite is organized as 40 launch checks in five families (compliance, discoverability, trust, accessibility and responsive quality, and forms/communications/security/performance) plus 12 conditional compliance domains. Skills share a "facts, not suspicion" contract: claims are labeled observed, source-indicated, declared, inferred, unknown or review required, and legal specifics are looked up at official sources rather than remembered.

## Installation

The README's install commands:

```bash
npx skills add moh-obaida/ReadyVibe-Skills
```

Install a single skill with `--skill <name>` (for example `--skill launch-all` or `--skill compliance-all`), list every skill with `--list`, or install all of them by omitting the flag. Add `--agent <name>` (for example `--agent claude-code`) to install for one agent only. Pin to a release so the skills do not change underneath you:

```bash
npx skills add moh-obaida/ReadyVibe-Skills#v1.1.0
```

The README notes these commands were verified against Skills CLI 1.7.0. Some browser-based checks use Playwright if your project has it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cookie-and-storage-audit | 29 | Map what a site stores in the browser and which third parties it contacts, and whether the disclosure matches. |
| admin-dashboard | 28 | Build a complete admin tailored to the product and its design system, with server-side authorization and only real data. |
| user-content-safety | 27 | Check reporting routes, moderation hooks, abuse controls and stored-content risks for user-published content. |
| policy-consistency | 27 | Compare what the site says about data with what the product does, reporting contradictions as evidence-backed mismatches. |
| third-party-privacy | 26 | Map every third-party host the site loads and who receives visitor data, and whether it is disclosed. |
| terms-of-service | 26 | Draft or align terms with what the product actually does, marking owner-only facts as gaps. |
| social-sharing | 26 | Check Open Graph and Twitter card tags and repair missing or placeholder preview copy. |
| privacy-policy | 26 | Draft a privacy notice from evidence about what is collected, marking owner facts as gaps. |
| legal-identity-notices | 26 | Find missing or inconsistent operator identity, license and takedown notices, marking owner-only facts. |
| jurisdiction-applicability | 26 | Record markets and audience from evidence and see which official sources to consult; never picks a jurisdiction. |
| faq-readiness | 26 | Work out real questions from the product and build an FAQ with verified answers in the existing design. |
| data-flow-mapping | 26 | Map what personal data a site collects and where it goes, from fields to recipients. |
| consent-management | 26 | Verify reject, accept and withdraw behavior for a consent control, and whether gating applies. |
| compliance-all | 26 | Work out which of the 12 compliance domains apply from evidence, activate specialists, and state what needs legal review. |
| web-security | 25 | Find launch-blocking security mistakes: exposed secrets, missing authorization, reachable private routes, unsafe rendering. |
| wcag-readiness | 25 | Check keyboard, screen reader, contrast, focus and reduced-motion usability and fix what is clearly wrong. |
| trust-all | 25 | Coordinate the trust-related specialists on unclear CTAs, dead buttons, placeholder text and unverifiable claims. |
| structured-data | 25 | Validate JSON-LD markup and confirm it matches what visitors actually see. |
| site-reconnaissance | 25 | Build an evidence-labeled picture of what a site actually is and does before reviewing or changing it. |
| seo-readiness | 25 | Check titles, meta descriptions, canonicals, robots.txt, sitemap and indexing directives and their agreement. |
| security-headers | 25 | Inspect HTTPS, redirects, HSTS and response security headers, and draft a CSP from the origins the site actually loads. |
| search-console-readiness | 25 | Prepare search engine verification and sitemap submission steps the owner must authorize. |
| rtl-readiness | 25 | Check dir attribute, logical CSS, mirrored navigation, bidi text and forms for right-to-left languages. |
| regulated-domain-triggers | 25 | Detect whether a product touches a regulated domain (health, finance, children) and route to human review. |
| quality-all | 25 | Run a combined accessibility and responsive-quality review and route to the accessibility and mobile specialists. |
| production-all | 25 | Run a shared pre-launch sweep over forms, email, secrets, staging leftovers, security headers and performance. |
| performance-readiness | 25 | Find high-impact waste: oversized images, huge bundles, render-blocking scripts and heavy above-the-fold content. |
| payments-readiness | 25 | Check integration mode, key handling, webhook verification and checkout flow without touching card data. |
| multilingual-readiness | 25 | Check locale routing, html lang, hreflang, untranslated fallbacks and per-language trust and legal pages. |
| mobile-readiness | 25 | Gather rendered-layout evidence at small viewports: viewport meta, overflow, navigation, forms and touch targets. |
| minors-readiness | 25 | Check who a product is evidently for and whether age collection or behavior contradicts the stated audience. |
| link-integrity | 25 | Resolve navigation, footer, CTA, canonical and sitemap targets, separating confirmed 404s from transient failures. |
| legal-navigation | 25 | Ensure footer, signup, checkout and cookie surfaces link only to legal pages that actually exist. |
| launch-verification | 25 | Re-check behavior after a fix, confirm a blocker is gone, and separate verified from review-required items. |
| launch-identity | 25 | Remove generator and template leftovers and align name, titles, icons and manifest with the owner's identity. |
| launch-all | 25 | Inspect the real product, decide which of the 40 launch checks apply, fix what is safe and report what needs a human. |
| forms-readiness | 25 | Verify forms are labeled, validated, submit to a working endpoint and handle loading, error and duplicate submission. |
| failure-resilience | 25 | Check loading, empty, error and recovery states so data-fetching UI never blanks or swallows errors. |
| error-pages | 25 | Verify unknown URLs return a real 404 in the product's design with useful recovery and no debug details. |
| discoverability-all | 25 | Run one coordinated review of titles, descriptions, canonicals, robots, sitemaps, social previews and indexing. |
| design-system-reconnaissance | 25 | Record the design tokens, components and copy tone in use before creating or changing visible UI. |
| deployment-cleanup | 25 | Find development, staging and test artifacts before launch: localhost URLs, debug routes, source maps, test data. |
| dependency-security | 25 | Read manifests and lockfiles for known-vulnerable, abandoned or suspicious dependencies and propose minimal upgrades. |
| data-rights | 25 | Trace deletion, export and opt-out through code and state to verify what access and erasure really do. |
| content-trust | 25 | Remove or flag fake metrics, testimonials and placeholder text and confirm the primary call to action works. |
| consumer-protection-readiness | 25 | Check that pricing, fees, renewal, cancellation, refund and merchant identity are shown clearly and consistently. |
| compliance-diff | 25 | Read a pull request or release and list the new vendors, data fields, routes and behavior that need rechecking. |
| analytics-privacy | 25 | Inventory analytics, pixels and replay vendors, what they collect, when they fire, and whether disclosure matches. |

The remaining 7 indexed listings range from 24 to 24 installs.

## Why This Matters for Hermes Agents

The suite encodes a launch discipline that most agent-built sites skip. Each skill inspects the real product instead of assuming, fixes only what is safe, verifies the fix, and reports a status of READY, FIXED, BLOCKERS, REVIEW REQUIRED, UNVERIFIED or NEXT ACTION. That is a checklist an agent can actually execute and a human can actually audit.

Two design decisions stand out. First, claims are evidence-labeled: "a vendor appears in source" is not "it loaded before consent", and "no horizontal scrollbar" is not "works on a phone". Second, nothing is invented: no fake testimonials, metrics, legal terms, addresses or retention periods, and regulated domains, exposed credentials and unresolved legal facts are escalated to a human in proportion to the risk. For builders, that means the skill output can be treated as input to a review rather than a rewrite.

The companion mechanism is also worth copying: skills that rely on another skill's method declare it as a companion, use the full method when the companion is installed, and otherwise fall back to a reduced-depth inline path that is reported, never silent.

## Usage

| You say | What happens |
|---|---|
| "Make this ready to launch" | launch-all inspects the project, applies the checks that fit and reports READY, FIXED, BLOCKERS, REVIEW REQUIRED and next actions. |
| "Is our privacy policy accurate?" | privacy-policy and data-flow-mapping inspect collection and recipients and draft only evidence-supported sections. |
| "Does this site handle consent correctly?" | consent-management verifies reject, accept and withdraw behavior against the current rule. |
| "Is our site accessible?" | wcag-readiness or quality-all checks keyboard, contrast, focus and reduced motion and fixes what is clearly wrong. |
| "Are our pages found in search?" | seo-readiness or discoverability-all checks titles, canonicals, robots and sitemap consistency. |
| "Build me an admin panel" | admin-dashboard reads the data model and builds a product-specific admin with real data. |
| "What does this site actually do?" | site-reconnaissance builds an evidence-labeled context from the repository, config and running site. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/moh-obaida/ReadyVibe-Skills/main/skills/core/launch-all/SKILL.md | head -12
```

After installing, run `npx skills add moh-obaida/ReadyVibe-Skills --list` to confirm the skills are registered, then ask your agent to "make this ready to launch" inside the project.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cookie-and-storage-audit | Pass | Pass | Pass |
| admin-dashboard | Pass | Pass | Warn |
| user-content-safety | Pass | Pass | Pass |
| policy-consistency | Pass | Pass | Pass |
| third-party-privacy | Pass | Pass | Pass |
| terms-of-service | Pass | Pass | Pass |
| social-sharing | Pass | Pass | Warn |
| privacy-policy | Warn | Pass | Warn |
| legal-identity-notices | Warn | Pass | Warn |
| jurisdiction-applicability | Pass | Pass | Warn |
| faq-readiness | Warn | Pass | Warn |
| data-flow-mapping | Warn | Pass | Pass |
| consent-management | Pass | Pass | Warn |
| compliance-all | Pass | Pass | Pass |
| web-security | Warn | Pass | Warn |
| wcag-readiness | Pass | Pass | Pass |
| trust-all | Pass | Pass | Warn |
| structured-data | Pass | Pass | Warn |
| site-reconnaissance | Warn | Pass | Warn |
| seo-readiness | Pass | Pass | Warn |

The sample covers 20 of 55 indexed listings, all with a Socket Pass and no Fails. Six skills carry a Gen Agent Trust Hub Warn (privacy-policy, legal-identity-notices, faq-readiness, data-flow-mapping, web-security, site-reconnaissance) and twelve carry a Snyk Warn. The helper scripts are zero-dependency Node and call no model, but review them before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 1,389 combined installs across 55 indexed listings; 2 GitHub stars; Apache-2.0 license; last pushed 2026-11-01. Counts drift over time.
- Only 20 of 55 listings carry security verdicts; the other 35 are indexed with install counts but no scanner results.
- This is not a lawyer, a WCAG conformance audit or a penetration test; the skills will not say "compliant", "accessible" or "secure" unqualified.
- Browser-based checks use Playwright if the project has it, and a skill reports when it cannot run one; helper scripts need Node 22 or newer.
- Skills are instructions your agent runs with your project's permissions; read a skill before you install it.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Claude Marketing Skills - Marketer Agent Suite Setup](/hermes/skills/catalog/dgtldept-claude-marketing-setup)
- [dotnet-agent-kit - .NET 10 and C# 14 Agent Skills](/hermes/skills/catalog/dotnet-agent-kit-setup)
- [Elastic Integration Skills - Agent Workflows Setup](/hermes/skills/catalog/elastic-integration-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with launch-all as the broad entry point, or compliance-all for a privacy/consent/legal review; install --all or the specialists you care about when depth matters.
- Pin the install to a release (for example #v1.1.0) so the skills do not change underneath you between runs.
- Install companion skills for the deepest result; without them, a skill falls back to a reduced-depth inline path and says so in its report.
- Use --agent <name> to install for one agent only, and re-check against Skills CLI 1.7.0 if a command behaves unexpectedly.
- The marketplace bundle (pnpm marketplace:bundle) merges all 55 skills into one Agensi zip for marketplaces that detect a single SKILL.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
