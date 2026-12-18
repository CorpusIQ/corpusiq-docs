---
title: "Email HTML MJML - Cross-Client Email Skill Setup"
description: "framix-team/skill-email-html-mjml: 1.2K combined installs. One skill for cross-client HTML email via MJML, Outlook-safe, Gmail-optimized, WCAG 2.1 AA."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/framix-team-skill-email-html-mjml-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "email", "mjml", "html email"]
---

# Email HTML MJML - Setup Guide

**Source:** [framix-team/skill-email-html-mjml](https://www.skills.sh/framix-team/skill-email-html-mjml) via skills.sh - 1.2K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** [framix-team/skill-email-html-mjml](https://github.com/framix-team/skill-email-html-mjml) (91 stars; MIT; pushed 2026-08-10; branch master; one skill folder `email-html-mjml/` with SKILL.md, compilation.md, mjml-reference.md, components/ and assets/examples/, 16 files total)
**Category:** Email / MJML Templating
**Quality Tier:** 🟢 Green. 1 of 1 sampled skill, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Framix publishes a single Claude Code skill that turns a plain-language description into production-ready HTML email. The skill generates valid MJML 5.x source and compiles it to cross-client HTML, handling the parts of email rendering that break by default: Outlook's Word engine, Gmail's head-CSS stripping and 102KB clip threshold, and iOS/Android column stacking.

The skill treats MJML as a structural reliability framework rather than a convenience layer, so Ghost Tables, VML injection and hybrid-fluid column math are the default output, not hand-authored. It also enforces WCAG 2.1 AA basics at generation time, which is rare in email tooling.

## Installation

```bash
npx skills add framix-team/skill-email-html-mjml
```

Requires the vercel-labs/skills CLI and installs into `~/.claude/skills/`. The README also documents a clone path:

```bash
git clone https://github.com/framix-team/skill-email-html-mjml
cp -r skill-email-html-mjml/email-html-mjml ~/.claude/skills/
```

Then add MJML per project (never globally):

```bash
npm install -D mjml
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| email-html-mjml | 1,182 | Generate responsive, cross-client HTML email from MJML 5.x and compile to production HTML |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Email HTML is the hardest HTML an agent will ever emit, because it is rendered by four incompatible engines and there is no preview that predicts all of them. A model that writes semantic HTML will produce an email that works in a browser and collapses in Outlook. This skill makes the correct structure the default by generating MJML and letting the compiler emit the deeply nested table HTML, MSO conditional comments and VML that each client actually needs.

The second gain is that correctness is encoded as rules. The skill enforces nine engineering rules, from `<mj-group>` to prevent mobile stacking to `--config.minify=true` to stay under Gmail's clip, so an agent produces a compliant template on the first pass instead of iterating against a broken render.

The third is the two-file deliverable. Every job ends in a version-controllable `.mjml` source and a minified `.html` ready to paste into an ESP, so the editable artifact and the sendable artifact never drift apart.

## Usage

| You say | What happens |
|---|---|
| "Create a welcome email for our app" | The skill gathers requirements and generates a full MJML document with a complete head |
| "Compile this MJML to HTML" | It compiles with minify and strict validation and returns the production HTML |
| "Make a promotional blast with a hero" | It uses mj-hero for the full-bleed VML background and mj-social for the footer |
| "This email looks broken in Outlook" | It troubleshoots the render and applies the VML and font-fallback fixes |
| "Build a transactional order confirmation" | It uses the Handlebars-guarded mj-raw pattern and an include for the shared footer |

## Verification

Read the skill definition before relying on it, then confirm the install landed. The URLs below returned HTTP 200 when checked with curl on Dec 18, 2026:

```bash
curl -sL https://raw.githubusercontent.com/framix-team/skill-email-html-mjml/master/email-html-mjml/SKILL.md
curl -sL https://raw.githubusercontent.com/framix-team/skill-email-html-mjml/master/README.md
```

The README's own install check:

```bash
ls ~/.claude/skills/email-html-mjml/
# Should show: SKILL.md  compilation.md  mjml-reference.md  components/  assets/
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| email-html-mjml | Pass | Pass | Pass |

All three scanners pass the single skill. The main security consideration is structural rather than dependency-based: the README notes MJML 5 disables `<mj-include>` by default to prevent path traversal via crafted include paths, and templates that use includes must compile with an includePath allowlist. The skill checks compiled output for missing content when includes are involved.

## Limitations

- Single-skill scope: it covers email generation and compilation only, not sending, list management or ESP integration, which stay outside the skill.
- Node.js 20 or newer is required; MJML 5 targets Node LTS 20/22/24 and does not support 16 or 18.
- MJML is installed per project, not globally, so each project pins its own version and a bare skill install without the npm dependency cannot compile.
- The repository defaults to the `master` branch, so keep `master` in any raw-file or clone references rather than `main`.
- Snapshot data, verified 2026-12-18: 1,182 combined installs across 1 indexed listing; 91 GitHub stars; MIT; last pushed 2026-08-10. Counts drift over time.

## Related

- [React Email Skill - Template Authoring for Agents](/hermes/skills/catalog/react-email-skill-setup)
- [Email Marketing Bible - Campaign Safety-Gate Setup](/hermes/skills/catalog/cosmoblk-email-marketing-bible-setup)
- [Claude Marketing Skills - Marketer Agent Suite Setup](/hermes/skills/catalog/dgtldept-claude-marketing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pin MJML to a 5.x release per project and never install it globally; the skill relies on the project's own version for minify and validation behaviour.
- Deliver the pair, not just the HTML. The `.mjml` is the editable artifact and the `.html` is the sendable one, and treating them as one artifact is how templates drift.
- Always compile with `--config.minify=true`; it is the fix for the iOS/Android stacking bug and keeps output under Gmail's 102KB clip.
- Keep `<mj-group>` for social bars, logo rows and icon grids so they do not stack on mobile.
- For templating engines, wrap Handlebars, Liquid and Jinja tags in `<mj-raw>` so the MJML parser leaves them intact for your ESP.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
