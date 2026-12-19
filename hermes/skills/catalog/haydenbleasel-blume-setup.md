---
title: "Blume Skills - Docs Framework Setup Guide"
description: "haydenbleasel/blume: 2.2K combined installs across 4 listings; build and maintain markdown-first docs sites for humans and agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/haydenbleasel-blume-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "documentation", "markdown", "astro", "docs framework"]
---

# Blume Skills - Setup Guide

**Source:** [haydenbleasel/blume](https://www.skills.sh/haydenbleasel/blume) via skills.sh - 2.2K combined installs across 4 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 1,879 stars, MIT license, `main` branch, last pushed 2026-12-19; four skills at `skills/<name>/SKILL.md` inside a 2,140-file monorepo whose package lives in `packages/blume`.
**Category:** Documentation sites / markdown tooling
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 10 Pass, 1 Warn, 1 Fail.

Blume is a markdown-first documentation framework built on Astro and Vite. Drop Markdown or MDX into a folder, run the dev server, and it generates a production docs site with navigation, search, theming, Open Graph images and a component library, while a hidden Astro project does the build work behind the scenes.

The four indexed skills map onto the full lifecycle of a Blume site: `blume` scaffolds, configures and maintains the site; `blume-migrate` ports existing docs frameworks onto it; `blume-update-docs` keeps the site in sync with the product it documents; and `blume-write-skill` writes the agent-facing SKILL.md that teaches a coding agent to use the product. The framework itself is explicitly agent-oriented, shipping llms.txt, raw Markdown endpoints, a JSON docs API and a hosted MCP server.

## Installation

The repository README documents the framework CLI (`npx blume init`, then `npm run dev` and `npm run build`) and carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add haydenbleasel/blume
```

Blume requires Node.js 22.19 or newer and a content folder with at least one Markdown or MDX file. Scaffold a site with `npx blume init`, then run `npm run dev` for hot reload and `npm run build` to emit static HTML with a local search index into `dist/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| blume | 826 | Build and maintain docs sites: scaffolding, `blume.config.ts`, Markdown/MDX content, navigation, search, theming, SEO and the CLI. |
| blume-update-docs | 741 | Keep a docs site in sync with the product: audit merged PRs, changelogs and APIs against docs, then open or update a maintenance PR. |
| blume-migrate | 569 | Migrate Mintlify, Docusaurus, GitBook, MkDocs, ReadMe and other docs frameworks to Blume. |
| blume-write-skill | 66 | Write the SKILL.md that teaches a coding agent to use a product, grounded in its Blume docs. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Documentation is one of the few artifacts that must serve two audiences at once: humans who read it and agents that crawl it. Blume is built for that split, generating llms.txt, raw Markdown at every page URL, a JSON API and an MCP server alongside the normal human-facing site. For an agent that maintains docs, those surfaces are the difference between scraping HTML and reading structured content directly.

The skills close the loop. `blume` and `blume-migrate` cover authoring and migration, while `blume-update-docs` turns doc maintenance into a repeatable audit: diff the product's PRs, changelogs and API surface against the docs, update only what is stale, and open a maintenance PR. `blume-write-skill` is the standout for builders, producing the same kind of SKILL.md that this catalog indexes, but derived from a product's own docs.

For a Hermes agent that owns a product's documentation, this is a one-stop stack: scaffold, author, keep fresh and hand a usable skill back to the coding agent.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new docs site for my project" | Runs `npx blume init`, creating `docs/index.mdx` and `blume.config.ts`. |
| "Migrate my Docusaurus docs to Blume" | Uses blume-migrate to translate config and restructure content into Blume's filesystem navigation. |
| "Check the docs for drift after the last release" | Uses blume-update-docs to audit PRs and changelogs, then opens a maintenance PR. |
| "Add local search to the site" | Uses blume to configure the search adapter in `blume.config.ts`. |
| "Write a skill so Claude Code can use my product" | Uses blume-write-skill to produce a SKILL.md grounded in the docs. |
| "Render my OpenAPI spec as reference pages" | Uses blume to wire the spec through the `openapi()` reference helper. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/haydenbleasel/blume/main/skills/blume/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/haydenbleasel/blume/main/skills/blume-migrate/SKILL.md | head -12
```

Both return 200. After installing, run `npx blume doctor` to diagnose config and content, and `npx blume validate` to check links before treating a site as done.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| blume | Pass | Pass | Pass |
| blume-update-docs | Pass | Pass | Warn |
| blume-migrate | Pass | Pass | Fail |
| blume-write-skill | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings. All four pass the Gen Agent Trust Hub and Socket; blume-update-docs carries a Snyk Warn and blume-migrate a Snyk Fail, while blume and blume-write-skill are clean across all three scanners. The skills run build and git operations on a local repo, so review blume-migrate in particular before pointing it at a production docs repository.

## Limitations

- Snapshot data, verified 2026-12-18: 2,202 combined installs across 4 indexed listings; 1,879 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- Blume is a fast-moving project; the framework requires Node.js 22.19+, and the CLI surface changes between major versions.
- blume-migrate carries a Snyk Fail and blume-update-docs a Snyk Warn; re-check the security pages before running migrations on production repos.
- The skills are Claude Code and Codex oriented; a Hermes or other SKILL.md-capable agent can read the skill layer, but migration commands hand work to Claude Code or Codex by design.
- The framework's hidden `.blume/` directory is regenerated on each run; treat it as generated state until you run `npx blume eject` to own the Astro project.

## Related

- [GPT Researcher - Autonomous Deep Research Agent Setup](/hermes/skills/catalog/gpt-researcher-setup)
- [Arize Phoenix Skills - LLM Observability for Agents](/hermes/skills/catalog/arize-phoenix-skills-setup)
- [Book-to-Skill - Book to Agent Skill Converter Setup](/hermes/skills/catalog/book-to-skill-setup)
- [Full Stack Skills - 788-Skill Catalog for Agents](/hermes/skills/catalog/full-stack-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx blume eject` when you outgrow the hidden runtime and want a standalone Astro app you fully own.
- Use `blume-write-skill` to generate the agent skill first, then maintain it alongside the docs it describes.
- Run `npx blume audit` before shipping a site; it checks SEO and health issues the build alone will not catch.
- Keep the skills CLI copy and the repo in sync when the indexed listings change, since the README installs the framework rather than the skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
