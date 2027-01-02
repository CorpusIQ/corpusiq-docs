---
title: "Forminit Skills - Headless Form Backend Setup"
description: "forminit/skills: 0.1K combined installs across 1 listing; connects website and app forms to the Forminit headless form backend."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/forminit-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "forms", "backend", "headless"]
---

# Forminit Skills - Setup Guide

**Source:** [forminit/skills](https://www.skills.sh/forminit/skills) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-11-08, the single skill under `skills/forminit-setup/SKILL.md` with one reference per framework, 61 files.
**Category:** Headless form backend integration for static and AI-built sites.
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Forminit is a headless form backend: your site keeps its own form, and Forminit stores the submissions. The single skill, forminit-setup, connects an existing form to Forminit, creates a paste-ready HTML form when there is no code to edit, or fixes a broken integration, across HTML, React, Next.js, Vue, Nuxt, Svelte, SvelteKit and Astro.

The skill is intentionally scoped to contact, lead, quote, booking, RSVP, feedback, waitlist and job application forms, and explicitly excludes login, signup, password, payment and search forms. It ships one reference per framework plus a troubleshooting guide, and a Cursor plugin bundles the skill with the Forminit MCP server.

## Installation

Install the skill with the skills CLI:

```bash
npx skills add forminit/skills
```

As a Claude Code plugin:

```bash
claude plugin marketplace add forminit/skills
claude plugin install forminit@forminit
```

Then ask the agent to connect a form with its Form ID, or run `/forminit-setup <form-id>`. The Cursor plugin installs from the Cursor Marketplace and bundles the Forminit MCP server with no API key.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| forminit-setup | 128 | Connects a website or app form to Forminit, or fixes a broken integration, across HTML, React, Next.js, Vue, Nuxt, Svelte, SvelteKit and Astro. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Static and AI-built sites have a recurring gap: the front end ships, but form submissions have nowhere to go. Forminit closes that gap without a server, so a Hermes agent can wire a contact, lead, quote or RSVP form to a real backend that stores and surfaces submissions.

The skill's design is what makes it reliable for builders: it maps every input to a `fi-*` field name, wires the submit handler with the official SDK, disables the button while sending, and leaves the existing layout, styles and validation untouched. That means the agent changes only what is needed to deliver submissions and preserves the site's design.

The Cursor plugin adds an MCP layer that lets the agent list forms, read and triage submissions and surface delivery failures, which turns the backend from a black box into something the agent can inspect.

## Usage

| You say | What happens |
|---|---|
| "Connect my contact form to Forminit, Form ID abc12def345" | Loads forminit-setup and maps the inputs to fi-* fields with the SDK wired. |
| "I have no form, just a landing page" | Loads forminit-setup and creates a paste-ready HTML form. |
| "My form stopped delivering submissions" | Loads forminit-setup and fixes the broken integration. |
| "Show me this week's unread submissions" | Uses the Forminit MCP server to list and triage submissions. |
| "Why did I miss an email for yesterday's submission?" | Uses the MCP server to find failed email and workflow runs. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/forminit/skills/main/skills/forminit-setup/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its frontmatter for the trigger wording. The dashboard shows a setup prompt with the Form ID filled in for any agent or app builder.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| forminit-setup | Pass | Pass | Pass |

The single indexed listing was sampled and passes all three scanners. Submissions are stored on Forminit, so review Forminit's data handling before sending sensitive information through a form.

## Limitations

- Snapshot data, verified 2027-01-02: 128 combined installs across 1 indexed listing; 0 GitHub stars; MIT; last pushed 2026-11-08. Counts drift over time.
- The skill is scoped to non-sensitive forms and explicitly excludes login, signup, password, payment and search forms.
- Full API access, workflow editing and CSV exports stay in the Forminit dashboard rather than the skill or MCP server.
- Submissions live on Forminit's hosted backend, so the skill depends on Forminit's availability and plan limits.

## Related

- [next-safe-action Skills - Forms and Validation](/hermes/skills/catalog/next-safe-action-skills-setup)
- [Next.js Agent Skills - Official Vercel Skill Suite Setup](/hermes/skills/catalog/nextjs-agent-skills-setup)
- [Next.js App Architecture Skill - RSC App Setup Guide](/hermes/skills/catalog/aurorascharff-nextjs-app-architecture-skill-setup)
- [DigitalOcean App Platform Skills - Deployment and Ops](/hermes/skills/catalog/digitalocean-labs-do-app-platform-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Have the Form ID ready before starting; the skill asks for it to wire the form correctly.
- Ask the agent to send one test submission after wiring, so the integration is verified end to end.
- Use the MCP server (via the Cursor plugin) when you need the agent to read or triage submissions, not just connect forms.
- Keep payment and login flows off Forminit; the skill is scoped to non-sensitive forms.
- Approve the least permissions you can when the MCP server first signs in, and revoke from the dashboard if needed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
