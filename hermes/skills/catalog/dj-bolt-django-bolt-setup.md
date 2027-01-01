---
title: "Django-Bolt Skills - Django API Server Skill Setup"
description: "dj-bolt/django-bolt: 0.2K combined installs across 2 listings; skills for high-performance Django APIs on the Rust Django-Bolt server."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dj-bolt-django-bolt-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "django", "api", "rust"]
---

# Django-Bolt Skills - Setup Guide

**Source:** [dj-bolt/django-bolt](https://www.skills.sh/dj-bolt/django-bolt) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 1,832 stars, no LICENSE file (the README declares MIT), `master` branch, last pushed 2027-01-01, one skill under `.agents/` (`<skill>/SKILL.md` plus a references folder), 937 files.
**Category:** Django API development on a Rust server
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

dj-bolt/django-bolt is an API framework and an HTTP server for Django. You write typed handlers in Python in a normal Django project; a Rust server (Actix Web) receives each request and runs routing, authentication, CORS and rate limits before calling your handler. Models, admin, migrations and settings do not change.

The repository ships an agent skill for building BoltAPI routes, plus an indexed performance-optimization listing with no counterpart in the current tree. Benchmarks report 324,493 requests per second, with no gunicorn or uvicorn.

## Installation

Install the framework, then start the server:

```bash
pip install django-bolt
python manage.py runbolt --dev
```

The README documents the framework install, not a skills install; the agent skill lives at `.agents/django-bolt/SKILL.md`. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add dj-bolt/django-bolt`. Django-Bolt needs Python 3.12+ and Django 5.2+.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| django-bolt | 135 | Build high-performance APIs with Django-Bolt: BoltAPI routes, typed validation, msgspec serialization, auth guards, middleware, OpenAPI, streaming, SSE, WebSockets and testing. |
| performance-optimization | 28 | No counterpart in the current tree; carries a clean verdict but is not described in the repository. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Django APIs on a Rust server is a real speed trade: you keep the full Django ORM, admin and auth while Actix Web handles routing, CORS and rate limits before Python runs. For a builder, that means the same typed-handler style as FastAPI, but on top of Django models that do not change.

The agent skill packages the migration path, so a Hermes agent can scaffold BoltAPI routes, wire auth guards and generate OpenAPI docs without guessing the framework's specifics. The caveat is maturity: Django-Bolt is at 0.x, so an API can shift on a minor release.

## Usage

| You say | What happens |
|---|---|
| "Create a new bolt endpoint" | Loads django-bolt and scaffolds a BoltAPI route with typed validation. |
| "Set up a Django-Bolt project" | Loads django-bolt and wires settings and runbolt. |
| "Add JWT or API key auth" | Loads django-bolt and applies auth guards. |
| "Generate OpenAPI docs" | Loads django-bolt and exposes the docs at /docs. |
| "Migrate from FastAPI to django-bolt" | Loads django-bolt and maps handlers to BoltAPI routes. |
| "Write TestClient tests" | Loads django-bolt and uses the Rust-pipeline test client. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dj-bolt/django-bolt/master/.agents/django-bolt/SKILL.md | head -8
```

After installing, open `http://localhost:8000/docs` to confirm the OpenAPI docs load.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| django-bolt | Pass | Pass | Pass |
| performance-optimization | Pass | Pass | Pass |

The sample covers both indexed listings with 6 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2027-01-01: 163 combined installs across 2 indexed listings; 1,832 GitHub stars; no LICENSE file (README declares MIT); last pushed 2027-01-01. Counts drift over time.
- The repository has no LICENSE file even though the README declares MIT; treat the license as source-declared only.
- Django-Bolt is at version 0.x; a minor release can change an API, so read the changelog before upgrading.
- Bolt routes run only in runbolt; a WSGI or ASGI host needs a different setup.
- The performance-optimization listing has no counterpart in the current tree.

## Related

- [Claude Code Django - Django and HTMX Setup](/hermes/skills/catalog/waldencui-claude-code-django-setup)
- [Vinta Django AI Plugins - Django and Celery Setup](/hermes/skills/catalog/vintasoftware-django-ai-plugins-setup)
- [Souliane Skills - Python, Django and Codebase Review Setup](/hermes/skills/catalog/souliane-skills-setup)
- [ElysiaJS Skill - Bun Web Framework Setup](/hermes/skills/catalog/elysiajs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the changelog before upgrading; the 0.x API can shift on a minor release.
- Use runbolt as both the dev and production server; no gunicorn or uvicorn needed.
- Use the MCP add-on (`pip install "django-bolt[mcp]"`) to serve tools to LLM clients.
- Open /docs for OpenAPI docs after starting the server.
- Check the benchmark page for reproducible numbers before claiming throughput.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
