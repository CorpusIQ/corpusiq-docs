---
title: "Descope Skills - Authentication Agent Suite Setup"
description: "descope/skills: 0.6K combined installs across 14 listings; official Descope auth skills for integrating, reviewing and migrating authentication."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/descope-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "authentication", "authorization", "identity migration"]
---

# Descope Skills - Setup Guide

**Source:** [descope/skills](https://www.skills.sh/descope/skills) via skills.sh - 0.6K combined installs across 14 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 20 stars, MIT license, `main` branch, last pushed 2026-12-24, skills under `skills/<name>/SKILL.md` with per-skill reference docs, 68 files.
**Category:** Authentication, authorization and identity migration (Descope)
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 31 Pass, 6 Warn, 5 Fail.

descope/skills is the official collection of Descope authentication skills for AI coding agents. It covers three jobs: integrating Descope auth (login, signup, passwordless, OAuth, SSO, MFA), reviewing auth for vulnerabilities, and migrating apps from other identity providers (Auth0, WorkOS, Okta CIS, Stytch, PingOne, Frontegg, Azure AD B2C and FusionAuth) to Descope.

The repo is plugin-shaped, shipping Claude Code and Cursor manifests so it installs as a single bundle. skills.sh indexes 14 listings, while the repo tree and README also document a fifteenth skill (cognito-to-descope) that carries no install count.

## Installation

Install every skill with the skills CLI, or install the Claude Code or Cursor plugin:

```bash
npx skills add descope/skills
```

As a Claude Code plugin, run `/plugin marketplace add descope/skills` then `/plugin install descope-skills`. In Cursor, run `/add-plugin descope-skills` or install from the Cursor Marketplace. The migration and Terraform skills need a Descope Project ID from the Descope console and, for live work, the Descope MCP Server.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| auth-review | 106 | Static security review of authn and authz: enumerate routes, build an authorization matrix, and write a triage report for IDOR/BOLA and access control. |
| descope-auth | 100 | Integrate Descope auth (login, signup, passwordless, OAuth, SSO, MFA) with framework detection across Next.js, React, React Native, Swift, Kotlin and Node/Python backends. |
| descope-terraform | 64 | Manage Descope projects as infrastructure-as-code with the official Terraform provider, generating HCL for auth methods, RBAC, connectors and settings. |
| descope-byos-builder | 60 | Build React Bring Your Own Screen custom UI on top of a Descope flow, grounded in the exported flow JSON rather than guessed interaction IDs. |
| descope-fga-schema | 57 | Author, edit and apply Descope FGA authorization schemas with the ReBAC/ABAC DSL, with dry-run validation and data-loss guards. |
| auth0-to-descope | 49 | Migrate an app from Auth0 to Descope, producing a reviewed migration plan before any SDK replacement. |
| workos-to-descope | 38 | Migrate from WorkOS to Descope, mapping AuthKit, Enterprise SSO, Directory Sync and RBAC to Descope equivalents. |
| okta-cis-to-descope | 37 | Migrate from Okta Customer Identity Service (CIS) to Descope, including Sign-On Policy and Authorization Server mappings. |
| stytch-to-descope | 35 | Migrate from Stytch to Descope, covering consumer auth, B2B organizations, enterprise SSO and Connected Apps. |
| pingone-to-descope | 31 | Migrate PingOne CIAM to Descope, with a CIAM scope guard before any plan or execution. |
| descope-flows | 10 | Build a new Descope flow from a template through the Descope MCP, with a dry run and human confirmation before import. |
| frontegg-to-descope | 9 | Migrate from Frontegg to Descope, mapping the self-service portal, Accounts, RBAC and ReBAC. |
| azure-ad-b2c-to-descope | 9 | Migrate from Azure AD B2C to Descope, replacing MSAL with the Descope SDK or a standard OIDC library. |
| fusionauth-to-descope | 3 | Migrate from FusionAuth to Descope, including password hash export and scheme-by-scheme mapping. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Authentication is high-risk, high-blast-radius work, and an agent that writes auth from memory will repeat the classic mistakes: missing JWT validation, weak password handling, IDOR and BOLA bugs, and account enumeration. auth-review turns that into a structured static review that enumerates every route and produces a triage report ready for issues. The integration skill descope-auth detects the framework and routes to the right guidance, so the same request lands correctly whether the app is Next.js or React Native. The migration skills follow a fixed MCP check, plan, execution workflow, with a human-reviewed migration plan before any code changes. For builders moving off a legacy provider, that guardrail matters because a botched migration is worse than a slow one.

## Usage

| You say | What happens |
|---|---|
| "Add Descope login to my Next.js app" | Loads descope-auth, detects the framework and wires login with the right SDK. |
| "/auth-review" | Loads auth-review and produces a triage report of authn and authz findings. |
| "Migrate my app from Auth0 to Descope" | Loads auth0-to-descope and produces a MIGRATION-PLAN.md for review before changes. |
| "Set up Terraform for my Descope project" | Loads descope-terraform and generates HCL for auth methods and RBAC. |
| "Define roles and permissions for team access" | Loads descope-fga-schema and authors an FGA schema with dry-run validation. |
| "Build a sign-in flow with email OTP and Google" | Loads descope-flows and builds the flow from a template, then imports after confirmation. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/descope/skills/main/skills/descope-auth/SKILL.md | head -5
curl -fsSL https://raw.githubusercontent.com/descope/skills/main/skills/auth-review/SKILL.md | head -5
```

After installing, check the skills are present in the agent's skills directory and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| auth-review | Pass | Pass | Pass |
| descope-auth | Pass | Pass | Warn |
| descope-terraform | Pass | Pass | Pass |
| descope-byos-builder | Pass | Pass | Warn |
| descope-fga-schema | Pass | Pass | Pass |
| auth0-to-descope | Pass | Pass | Fail |
| workos-to-descope | Pass | Pass | Warn |
| okta-cis-to-descope | Pass | Pass | Fail |
| stytch-to-descope | Pass | Pass | Fail |
| pingone-to-descope | Pass | Pass | Warn |
| descope-flows | Pass | Pass | Warn |
| frontegg-to-descope | Pass | Pass | Warn |
| azure-ad-b2c-to-descope | Pass | Pass | Fail |
| fusionauth-to-descope | Pass | Pass | Fail |

All 14 indexed listings were sampled, with 31 Pass, 6 Warn and 5 Fail across the three scanners. Every skill passes the Gen Agent Trust Hub and Socket; the 5 Fail cells are all Snyk, landing on auth0-to-descope, okta-cis-to-descope, stytch-to-descope, azure-ad-b2c-to-descope and fusionauth-to-descope.

## Limitations

- Snapshot data, verified 2026-12-25: 608 combined installs across 14 indexed listings; 20 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- The repo tree and README document a fifteenth skill (cognito-to-descope) that skills.sh does not index, so it carries no install count here.
- Five migration skills carry a Snyk Fail in the sampled verdict; re-check the skills.sh security page before relying on any of them.
- The Terraform, FGA and flows skills need a Descope Project ID and the Descope MCP Server, and some features require a paid Descope license.

## Related

- [WorkOS Skills - AuthKit, SSO, and Reference Router](/hermes/skills/catalog/workos-skills-setup)
- [Cerbos Skills - Authorization Policy Agent Suite Setup](/hermes/skills/catalog/cerbos-skills-setup)
- [Better Auth Skills - Setup Guide](/hermes/skills/catalog/better-auth-skills-setup)
- [Directus Agent Skills - Official CMS Agent Setup](/hermes/skills/catalog/directus-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run auth-review as a read-only static pass; it does not run the app or file issues itself.
- Let every migration skill produce its MIGRATION-PLAN.md and pause for human review before touching code.
- Connect the Descope MCP Server so the skills can verify SDK method names instead of recalling them.
- Use descope-fga-schema's dry run before applying any live schema change.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
