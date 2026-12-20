---
title: "iGrant.io Agent Skills - EUDI Wallet Integration Setup"
description: "l3-igrant/skills: 1.8K combined installs across 81 listings; EUDI and European Business Wallet skills for credential issuance, verification, and consent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/l3-igrant-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "digital identity", "eudi wallet", "eidas", "verifiable credentials"]
---

# iGrant.io Agent Skills - Setup Guide

**Source:** [l3-igrant/skills](https://www.skills.sh/l3-igrant/skills) via skills.sh - 1.8K combined installs across 81 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 1 star, Apache-2.0 license, `main` branch, last pushed 2026-12-15, skills across `ows/`, `apis/`, `consent/`, `credential-schemas/`, `presentation-definitions/`, `workflows/`, and `trust-list/` (263 files).
**Category:** Digital identity / EUDI Wallet / eIDAS 2.0
**Quality Tier:** 🟠 Orange. 20 of 81 sampled skills, 3 scanners each: 42 Pass, 15 Warn, 3 Fail.

The iGrant.io Agent Skills repository teaches agents to build European Digital Identity (EUDI) Wallet and European Business Wallet integrations on the iGrant.io Organisation Wallet Suite and Consent Building Block under eIDAS 2.0. It spans credential issuance (OpenID4VCI 1.0), verification (OpenID4VP 1.0 plus DCQL, including the same-device Digital Credentials API), credential holding, and consent management.

The 81 indexed listings map to a layered structure: an overview skill, issuer and verifier backends and frontends, composable building blocks (proxy, webhooks, SSE, frontend client), one skill per API group, per credential schema, per DCQL query, plus end-to-end workflow recipes. Issuer, verifier, holder, and consent building blocks ship runnable TypeScript reference implementations.

## Installation

Install with any Agent Skills-compatible agent:

```bash
npx skills add L3-iGrant/skills
```

The command lets you pick which skills to install. Update installed skills to the latest release with `npx skills update`.

Prerequisites: an iGrant.io Organisation Wallet Suite (OWS) API key from support@igrant.io for the environment you integrate with (demo, the default; staging; or production). Issuers and verifiers also register their certificate in the trust list. The skills use per-environment hosts: `demo-api.igrant.io` (demo), `staging-api.igrant.io` (staging), and `api.igrant.io` (production).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| igrantio-ows-overview | 32 | OWS architecture, glossary, and shared API contracts; read first. |
| igrantio-verifier-backend | 31 | OpenID4VP plus DCQL verifier backend with proxy, webhooks, and SSE. |
| igrantio-issuer-backend | 31 | OpenID4VCI issuer backend with proxy, webhooks, and SSE. |
| igrantio-verifier-frontend | 30 | Verifier UI: presentation request, QR or DC API, disclosed claims. |
| igrantio-issuer-frontend | 30 | Issuer UI: request issuance, render the QR or deep link, live status. |
| igrantio-backend-webhooks | 30 | Register, receive, and HMAC-verify OWS webhook events. |
| igrantio-backend-sse | 30 | Stream webhook events to the browser over Server-Sent Events. |
| igrantio-backend-proxy | 30 | Tenant-aware reverse proxy that hides per-organisation API keys. |
| igrantio-frontend-client | 29 | Dependency-free typed OWS browser client plus React hooks. |
| igrantio-consent-records | 29 | Record and manage individual consents against a data agreement. |
| igrantio-individuals | 28 | Onboard users as Consent Building Block individuals. |
| igrantio-usecase-ui | 27 | Default iGrant.io look and feel for EUDI and EUBW use-case frontends. |
| igrantio-qr-code | 27 | Wallet QR code panel at the demonstrator look for credential offers. |
| igrantio-eu-age-verification | 24 | EU Age Verification: issue and verify the age_over_18 attestation. |
| igrantio-dcql-kyc | 24 | DCQL KYC pattern combining a Photo ID and a proof of address. |
| igrantio-dcapi-android | 24 | Android Digital Credentials API verification, same-device and cross-device. |
| igrantio-api-verifier | 24 | Verifier group of the OpenID4VC API with DCQL and transaction data. |

The remaining 64 indexed listings range from 8 to 23 installs.

## Why This Matters for Hermes Agents

eIDAS 2.0 credential flows are protocol-dense: OpenID4VCI issuance, OpenID4VP with DCQL, the Digital Credentials API, mdoc and SD-JWT formats, plus trust lists and HMAC-verified webhooks. An agent that writes this from memory produces a plausible but non-interoperable wallet integration. These skills pin the exact endpoint, payload, and field reference for each step, with the iGrant.io docs declared the source of truth.

The structure is deliberately composable. The issuer and verifier skills build on shared building blocks (proxy, webhooks, SSE, frontend client), so an agent installs only what the task needs and reuses one API-key-hiding proxy instead of inventing a new one per service. Each skill opens with a prerequisite interview, so setup assumptions get locked before code is written.

For a builder targeting regulated identity work, the reference implementations matter: the runnable TypeScript in each building block's `references/` folder means the agent adapts working code rather than generating an integration from scratch, and the trust-list reminder keeps certificates registered before issuance or verification is attempted.

## Usage

| You say | What happens |
|---|---|
| "Build an OpenID4VCI issuer backend with per-tenant API keys" | Uses `igrantio-issuer-backend` composed with the proxy, webhooks, and SSE building blocks. |
| "Add OpenID4VP plus DCQL verification to my Express app" | Uses `igrantio-verifier-backend` for the relying-party side of the flow. |
| "Onboard my users into the Consent Building Block" | Uses `igrantio-individuals` then `igrantio-consent-records` for allow/withdraw handling. |
| "Render the wallet QR exactly like the iGrant.io demo" | Uses `igrantio-qr-code` at the demonstrator look with the open-in-wallet button. |
| "Issue a European Business Wallet Owner ID" | Uses `igrantio-ebw-owner-id` for OpenID4VCI deferred issuance per EWC RFC005. |
| "Build a KYC check with Photo ID plus address proof" | Uses `igrantio-dcql-kyc` to combine two required credential groups in one verification. |

## Verification

Confirm the overview skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/L3-iGrant/skills/main/ows/igrantio-ows-overview/SKILL.md | head -12
```

Skills live in per-domain directories (`ows/`, `apis/`, `consent/`, `credential-schemas/`, `presentation-definitions/`, `workflows/`, `trust-list/`), so an indexed skill's path is not always the repo root plus name.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| igrantio-ows-overview | Pass | Pass | Warn |
| igrantio-verifier-backend | Pass | Pass | Warn |
| igrantio-issuer-backend | Pass | Pass | Warn |
| igrantio-verifier-frontend | Pass | Pass | Warn |
| igrantio-issuer-frontend | Pass | Pass | Warn |
| igrantio-backend-webhooks | Pass | Pass | Warn |
| igrantio-backend-sse | Pass | Pass | Fail |
| igrantio-backend-proxy | Pass | Pass | Warn |
| igrantio-frontend-client | Pass | Pass | Warn |
| igrantio-consent-records | Pass | Pass | Fail |
| igrantio-individuals | Pass | Pass | Fail |
| igrantio-usecase-ui | Pass | Pass | Pass |
| igrantio-qr-code | Pass | Pass | Pass |
| igrantio-eu-age-verification | Pass | Pass | Warn |
| igrantio-dcql-kyc | Pass | Pass | Warn |
| igrantio-dcapi-android | Pass | Pass | Warn |
| igrantio-api-verifier | Pass | Pass | Warn |
| igrantio-ebw-owner-id | Pass | Pass | Warn |
| igrantio-dcql-trusted-authority | Pass | Pass | Warn |
| igrantio-dcql-student-pass | Pass | Pass | Warn |

The sample covers 20 of 81 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; Snyk flags 3 Fails (igrantio-backend-sse, igrantio-consent-records, igrantio-individuals) and 15 Warns, with 2 clean Passes (igrantio-usecase-ui, igrantio-qr-code).

## Limitations

- Snapshot data, verified 2026-12-20: 1,782 combined installs across 81 indexed listings; 1 GitHub star; Apache-2.0 license; last pushed 2026-12-15. Counts drift over time.
- The skills require an iGrant.io OWS API key obtained from support@igrant.io; without it the agent can only read references, not integrate.
- Snyk flags 3 sampled skills with Fail and 15 with Warn; re-check the security pages before production use.
- Skills are interactive and open with a prerequisite interview, so the agent asks before assuming setup details.
- The iGrant.io documentation is the source of truth; when a skill and a linked page disagree, the agent follows the page.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Kanon Repo - PR & Code Review Skills Setup](/hermes/skills/catalog/kanon-repo-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)
- [Webflow Agent Skills - Designer API and Components Setup](/hermes/skills/catalog/224-industries-webflow-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read `igrantio-ows-overview` first before building an OWS issuer or verifier; it holds the shared contracts.
- Install only what the task needs; the issuer and verifier skills compose the proxy, webhooks, and SSE blocks.
- Register your certificate in the trust list before issuing or verifying credentials.
- Keep the API key off the frontend; route through `igrantio-backend-proxy` for per-tenant key hiding.
- Adapt the runnable TypeScript in each building block's `references/` folder instead of generating an integration from scratch.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
