---
title: "Fullstack Development Agent Skills - Delivery Workflow Setup"
description: "vaquarkhan/fullstack-development-agent-skills: 1.0K combined installs across 72 listings; 72 cross-stack workflow skills for spec-first delivery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vaquarkhan-fullstack-development-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "fullstack", "microservices", "devops"]
---

# Fullstack Development Agent Skills - Setup Guide

**Source:** [vaquarkhan/fullstack-development-agent-skills](https://www.skills.sh/vaquarkhan/fullstack-development-agent-skills) via skills.sh - 1.0K combined installs across 72 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-09-05, 72 core skills under skills/ plus skill-packs/, presets/, starter-packs/ and tool adapters (495 files).
**Category:** Fullstack development / platform engineering
**Quality Tier:** 🟢 Green. 20 of 72 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

Fullstack Development Agent Skills is a 72-listing registry of cross-stack workflow skills for AI agents, covering frontend architecture, backend microservices, identity, edge delivery, cloud infrastructure, testing, observability, payments and platform operations. The repo also ships 45 stack-specific skill packs, 15 platform presets, 20 starter packs and multi-agent adapters.

The suite is spec-first: work routes through a lifecycle of /spec, /plan, /build, /validate, /review and /ship, and every skill carries evidence gates and exit criteria. The entry point skill, using-fullstack-agent-skills, routes work to the correct skill, preset, reference and template.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add vaquarkhan/fullstack-development-agent-skills
```

The repo's own installer targets per-tool adapters:

```bash
./scripts/install.sh cursor /path/to/project
./scripts/install.sh claude /path/to/project
./scripts/install.sh all /path/to/project
```

Supported tools: cursor, claude, gemini, kiro, opencode, windsurf, copilot, codex, generic and all. A Windows PowerShell installer (`scripts/install.ps1`) covers the same targets. Plugins are also published for the VS Code marketplace and JetBrains.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| api-gateway-and-edge-security | 479 | API gateway policies for auth, rate limits, WAF controls and zero-trust edge posture. |
| oauth2-oidc-and-token-lifecycle | 21 | OAuth 2.0 and OpenID Connect flows with secure token lifecycle handling. |
| authentication-and-authorization-fullstack | 11 | End-to-end auth and authorization with session design, token lifecycle and role enforcement. |
| fullstack-product-specification | 10 | Specifying product changes with UI journeys, API contracts and release constraints. |
| compliance-gdpr-and-data-privacy-fullstack | 10 | GDPR-oriented consent, retention, export and deletion controls across UI and backend. |
| nodejs-nestjs-backend-microservices | 10 | Node.js and NestJS microservices with contract-first APIs and secure defaults. |
| fullstack-testing-and-quality-gates | 9 | Layered test strategy and quality gates for UI behavior, API contracts and release readiness. |
| bff-architecture-and-api-aggregation | 9 | Backend-for-Frontend services that aggregate APIs for specific clients. |
| frontend-security-csp-and-xss-hardening | 9 | Hardening frontends against XSS, clickjacking and supply-chain risks with CSP and sanitization. |
| ui-engineering-and-design-systems | 9 | Component-driven UI with accessibility, performance and maintainability guardrails. |
| fullstack-observability-and-release-engineering | 8 | Observability, release safety controls, incident readiness and rollback discipline. |
| java-spring-boot-microservices | 8 | Java Spring Boot microservices with contract-first APIs and production-safe delivery. |
| react-nextjs-frontend-architecture | 8 | React and Next.js architecture with server and client boundaries and performance guardrails. |
| web-accessibility-wcag-compliance | 8 | WCAG-oriented UI with keyboard, screen reader and contrast validation. |
| nginx-edge-routing-and-security | 8 | NGINX reverse proxy routing, TLS termination, security headers and rate controls. |
| incident-triage-and-oncall-runbooks | 8 | Triage and stabilize production incidents with structured runbooks and rollback decisions. |
| distributed-monolith-detection-and-remediation | 8 | Detecting and remediating distributed monolith anti-patterns with decoupling and ownership realignment. |
| interservice-protocol-selection-rest-grpc-graphql | 8 | Selecting and governing REST, gRPC and GraphQL patterns by latency, coupling and consumer needs. |
| using-fullstack-agent-skills | 8 | The entry skill that routes fullstack work to the correct skill, preset and template. |
| cqrs-and-event-sourcing-patterns | 8 | CQRS and event sourcing for auditable, temporally queryable domains with scalable read models. |
| microservice-patterns-outbox-and-cdc | 8 | Reliable domain events via outbox and CDC patterns to avoid dual-write failures. |
| api-contract-first-development | 8 | Defining API contracts before implementation to reduce integration errors and preserve compatibility. |
| microservice-patterns-service-mesh-and-traffic-management | 8 | Service-to-service traffic policies for retries, timeouts, mTLS, canary and fault isolation. |

The remaining 49 indexed listings range from 7 to 7 installs.

## Why This Matters for Hermes Agents

The fullstack skill family exists to stop agents from taking the shortest path in production systems: skipping specification, treating a successful build as proof of correctness, and leaving auth, observability and rollback implicit. Each skill encodes an operating procedure instead of generic advice, with evidence gates and exit criteria.

For a builder agent, the value is the routing layer. One entry skill dispatches to the right skill, preset, reference and template, so a request about an API contract does not pull in unrelated frontend guidance. The reviewer personas and starter packs extend the same discipline to review and adoption.

## Usage

| You say | What happens |
|---|---|
| "Spec a new fullstack feature" | Loads using-fullstack-agent-skills and starts a spec-first workflow. |
| "Design an API gateway for my public API" | Loads api-gateway-and-edge-security for auth, rate limits and WAF policy. |
| "Set up OAuth login across frontend and backend" | Loads oauth2-oidc-and-token-lifecycle for the token lifecycle design. |
| "Fix N+1 queries in my NestJS backend" | Loads nodejs-nestjs-backend-microservices for contract-first backend guidance. |
| "Harden my React app against XSS" | Loads frontend-security-csp-and-xss-hardening with CSP and sanitization. |
| "I need an incident runbook for on-call" | Loads incident-triage-and-oncall-runbooks for triage and rollback decisions. |

## Verification

Confirm the entry skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vaquarkhan/Fullstack-development-agent-skills/main/skills/using-fullstack-agent-skills/SKILL.md | head -12
```

The repo also ships validation scripts that run offline:

```bash
python scripts/validate-skills.py
python scripts/validate-assets.py
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| api-gateway-and-edge-security | Pass | Pass | Pass |
| oauth2-oidc-and-token-lifecycle | Pass | Pass | Pass |
| authentication-and-authorization-fullstack | Pass | Pass | Pass |
| fullstack-product-specification | Pass | Pass | Pass |
| compliance-gdpr-and-data-privacy-fullstack | Pass | Pass | Pass |
| nodejs-nestjs-backend-microservices | Pass | Pass | Pass |
| fullstack-testing-and-quality-gates | Pass | Pass | Pass |
| bff-architecture-and-api-aggregation | Pass | Pass | Pass |
| frontend-security-csp-and-xss-hardening | Pass | Pass | Pass |
| ui-engineering-and-design-systems | Pass | Pass | Pass |
| fullstack-observability-and-release-engineering | Pass | Pass | Pass |
| java-spring-boot-microservices | Pass | Pass | Pass |
| react-nextjs-frontend-architecture | Pass | Pass | Pass |
| web-accessibility-wcag-compliance | Pass | Pass | Pass |
| nginx-edge-routing-and-security | Pass | Pass | Pass |
| incident-triage-and-oncall-runbooks | Pass | Pass | Pass |
| distributed-monolith-detection-and-remediation | Pass | Pass | Pass |
| interservice-protocol-selection-rest-grpc-graphql | Pass | Pass | Pass |
| using-fullstack-agent-skills | Pass | Pass | Pass |
| cqrs-and-event-sourcing-patterns | Pass | Pass | Pass |

The sample covers 20 of 72 indexed listings. All 20 sampled skills carry Pass across all three scanners, with no Warn or Fail verdicts in the sample.

## Limitations

- Snapshot data, verified 2026-12-17: 1,024 combined installs across 72 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-09-05. Counts drift over time.
- The install index carries 72 core-skill listings, while the repo also ships 45 stack packs, 15 presets and 20 starter packs that are not counted in the index.
- Install counts are small and flat: every listing outside the top row sits between 7 and 21 installs, so treat popularity as unproven.
- The repo is opinionated about production discipline; adopting only a few skills may not deliver the intended workflow.

## Related

- [Auth0 Agent Skills - Identity and OAuth Setup](/hermes/skills/catalog/auth0-agent-skills-setup)
- [MCP OAuth Remote Gateway - Official Hermes Skill Setup Guide](/hermes/skills/catalog/hermes-mcp-oauth-remote-gateway-setup)
- [Web Dev Agent Skills - Semantic HTML and Security Setup](/hermes/skills/catalog/schalkneethling-webdev-agent-skills-setup)
- [Security for Vibecoders - Web App Hardening Setup](/hermes/skills/catalog/afu-it-security-for-vibecoders-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with using-fullstack-agent-skills; it routes to the right skill, preset and template.
- Pick the closest platform preset from presets/ before writing any code.
- Use a starter pack to reduce guessing on your first project.
- Treat a successful build as necessary but not sufficient; run the evidence gates before ship.
- Regenerate AGENTS.md and indexes with the sync scripts after adding skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
