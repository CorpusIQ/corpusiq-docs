---
title: "Svelte Skills - Svelte 5 and SvelteKit Setup"
description: "Setup guide for full-stack-skills/svelte-skills: 2.0K combined installs across 21 indexed listings; Svelte 5 framework skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/full-stack-skills-svelte-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "svelte", "sveltekit", "frontend"]
---

# Svelte Skills - Setup Guide

**Source:** [full-stack-skills/svelte-skills](https://www.skills.sh/full-stack-skills/svelte-skills) via skills.sh - 2.0K combined installs across 21 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 6 stars, Apache-2.0 license, `main` branch, last pushed 2026-10-03. The 16 Svelte and SvelteKit skills live under `skills/<name>/SKILL.md`; the four OpenSpec workflow skills are mirrored under `.agents/skills/`, `.kimi-code/skills/` and `.zcode/skills/`.

**Category:** Svelte 5 and SvelteKit development skills (frontend framework)

**Quality Tier:** 🟡 Yellow. 20 of 21 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

full-stack-skills/svelte-skills is a curated collection of Agent Skills for AI coding agents, part of the Full Stack Skills ecosystem maintained by PartMe.AI. Each skill is a self-contained `SKILL.md` that an agent loads on demand, spanning Svelte 5 runes, template syntax, lifecycle, runtime and styling, plus SvelteKit data loading, routing, configuration and the `sv` CLI.

The skills.sh index lists 21 listings from this repo: 16 Svelte and SvelteKit skills under `skills/`, four OpenSpec workflow skills (propose, explore, apply, archive) mirrored across three agent layouts, and a top-level `svelte` listing with no matching directory in the current tree. The README documents the 16 core skills.

## Installation

Install the full suite with the skills CLI:

```bash
npx skills add full-stack-skills/svelte-skills
```

Or install a single skill:

```bash
npx skills add full-stack-skills/svelte-skills --skill <skill-name>
```

Manual installation copies every `SKILL.md` into the Claude Code skills directory:

```bash
git clone https://github.com/full-stack-skills/svelte-skills.git
cp -r svelte-skills/skills/* .claude/skills/
```

The skills work with Claude Code, Codex, Cursor, OpenCode, Gemini CLI, GitHub Copilot, Windsurf and 70+ other clients.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| svelte-runes | 167 | Use Svelte 5 runes: $state, $derived, $effect, $props, $bindable, $inspect and $host for reactive state. |
| svelte-template-syntax | 162 | Use block syntax ({#if}, {#each}, {#await}, {#snippet}), {@render}, {@html}, bind:, use:, transition: and style:/class: directives. |
| svelte-legacy-apis | 141 | Maintain or migrate Svelte 4 code using legacy APIs such as export let, $:, slots, createEventDispatcher and $$props. |
| svelte-lifecycle | 138 | Use lifecycle hooks (onMount, onDestroy, tick), writable/derived stores, createContext and Vitest or Playwright testing. |
| svelte-reference | 125 | Look up the svelte/action, svelte/store, svelte/transition, svelte/animate and svelte/easing APIs. |
| svelte-runtime | 117 | Use stores, context, lifecycle hooks, the imperative mount/unmount/render/hydrate API and Vitest tests. |
| sveltekit-data | 98 | Load data with +page.js/+page.server.js, run form actions and configure prerender/ssr/csr page options. |
| sveltekit-advanced | 98 | Handle state management, remote functions, env vars, hooks, errors and service workers in SvelteKit. |
| svelte-cli | 98 | Run the sv CLI: sv create, sv add, sv check and sv migrate, or develop custom sv add-ons. |
| sveltekit-config | 97 | Configure adapters (node/static/cloudflare/netlify/vercel), advanced routing, images, accessibility and SEO. |
| sveltekit-overview | 96 | Create SvelteKit apps, choose render modes (SSR/SSG/SPA/MPA) and follow +page/+layout/+server file conventions. |
| svelte-special-elements | 96 | Use svelte:boundary, svelte:window, svelte:head, svelte:element and svelte:options special elements. |

The remaining 9 indexed listings range from 8 to 93 installs.

## Why This Matters for Hermes Agents

Svelte 5's runes system is a major break from Svelte 4: an agent that falls back on export let, $: labels or createEventDispatcher will write code that only works in legacy mode. svelte-runes and svelte-legacy-apis together give an agent the new $state/$derived/$effect model plus explicit guidance for migrating and reading Svelte 4 code.

The SvelteKit half splits cleanly: sveltekit-overview and sveltekit-config cover project setup, routing, adapters and SEO, while sveltekit-data and sveltekit-advanced cover load functions, form actions, hooks, remote functions and service workers. An agent can load only the skill it needs rather than a monolithic guide.

svelte-cli documents the `sv` CLI (create, add, check, migrate), and svelte-ai covers MCP servers, prompts and subagents for Svelte coding assistants. The OpenSpec skills add a spec-first change workflow (propose, explore, apply, archive) for planning before writing code.

One caveat: these are Agent Skills spec skills installed through the skills.sh CLI, not native Hermes skills; a Hermes agent reads the SKILL.md files as reference material.

## Usage

| You say | What happens |
|---|---|
| "Explain how to use $state and $derived" | svelte-runes returns the runes reference with patterns for state, derived, effect, props and bindable. |
| "Migrate this Svelte 4 component" | svelte-legacy-apis explains legacy APIs and migration steps, or legacy mode with runes=false. |
| "Set up a new SvelteKit project" | sveltekit-overview covers project creation, render modes and file conventions. |
| "Add a form with server actions" | sveltekit-data walks through load functions, form actions and use:enhance. |
| "Add Tailwind to this project" | svelte-cli runs sv add with the Tailwind (or drizzle, playwright, vitest) integration. |
| "Animate this transition" | svelte-reference or svelte-template-syntax returns the transition:/animate: directive docs. |
| "Propose a change plan" | openspec-propose generates a proposal with design, specs and tasks in one step. |

## Verification

Confirm the skills landed in the agent skills directory, then probe a shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls -l .claude/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/full-stack-skills/svelte-skills/main/skills/svelte-runes/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| svelte-runes | Pass | Pass | Pass |
| svelte-template-syntax | Pass | Pass | Pass |
| svelte-legacy-apis | Pass | Pass | Pass |
| svelte-lifecycle | Pass | Pass | Pass |
| svelte-reference | Pass | Pass | Pass |
| svelte-runtime | Pass | Pass | Pass |
| sveltekit-data | Pass | Warn | Pass |
| sveltekit-advanced | Pass | Pass | Pass |
| svelte-cli | Pass | Pass | Pass |
| sveltekit-config | Pass | Pass | Pass |
| sveltekit-overview | Pass | Warn | Pass |
| svelte-special-elements | Pass | Pass | Pass |
| svelte-awesome | Pass | Pass | Pass |
| svelte-misc | Pass | Warn | Pass |
| svelte-ai | Pass | Pass | Pass |
| svelte-styling | Pass | Pass | Pass |
| openspec-propose | Pass | Pass | Pass |
| openspec-explore | Pass | Pass | Pass |
| openspec-archive-change | Pass | Pass | Pass |
| openspec-apply-change | Pass | Pass | Pass |

The sample covers 20 of the 21 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 1,988 combined installs across 21 indexed listings; 6 GitHub stars; Apache-2.0; last pushed 2026-10-03. Counts drift over time.
- The security verdicts cover 20 of the 21 indexed listings; the top-level svelte listing has no published verdicts here.
- The install index lists a svelte entry (8 installs) with no matching skills/svelte/ directory in the current tree; it is not one of the 16 README-documented skills.
- The four OpenSpec skills are mirrored across .agents/skills/, .kimi-code/skills/ and .zcode/skills/, so the same workflow ships in multiple agent layouts.
- These are Agent Skills spec skills for the skills.sh CLI and Claude Code, not standalone Hermes skills; a Hermes agent reads them as reference material.

## Related

- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)
- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only what you need: `npx skills add full-stack-skills/svelte-skills --skill sveltekit-data` pulls one skill instead of all 16.
- Load svelte-awesome first as the entry point; it routes to the eight sub-skills and points to the SvelteKit, CLI and AI skills.
- Pair these skills with the official docs: the README links Svelte 5, SvelteKit, CLI and AI llms.txt files for LLM-friendly reference.
- Use sveltekit-config's adapter comparison reference before choosing a deploy target (node, static, cloudflare, netlify, vercel).
- Keep the OpenSpec skills in mind for plan-first changes; they cover propose, explore, apply and archive as a full loop.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
