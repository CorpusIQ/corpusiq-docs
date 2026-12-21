---
title: "Josh Thomas Agent Skills - Engineering Craft Setup"
description: "joshuadavidthomas/agent-skills: 1.6K combined installs across 30 listings; 30 engineering craft skills from Rust to planning and docs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/joshuadavidthomas-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "software engineering", "rust", "svelte", "planning"]
---

# Josh Thomas Agent Skills - Setup Guide

**Source:** [joshuadavidthomas/agent-skills](https://www.skills.sh/joshuadavidthomas/agent-skills) via skills.sh - 1.6K combined installs across 30 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 73 stars, MIT license, `main` branch, last pushed 2026-12-18, skills at top-level `<name>/SKILL.md` directories (522 files).
**Category:** Software engineering craft / agent skills
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 55 Pass, 5 Warn, 0 Fail.

Josh Thomas's agent-skills is a collection of 30 skills for agentic LLM tools that follow the Agent Skills specification. The set spans Rust and Svelte 5/SvelteKit guidance, codebase research and planning workflows, documentation and error-message writing, plus a skill-authoring kit that synthesizes guidance from Anthropic, Every, Sentry, Obra and others.

The collection is opinionated about engineering craft: design review that prefers deletion, an adversarial Grug-voice simplification interrupt, and plan artifacts sized for a fresh, weaker executor to run without the author's context. Install paths cover Claude Code, OpenCode, dotagents, OpenSkills and skills.sh.

## Installation

The README documents several routes. For Claude Code, add the plugin marketplace then install a single skill or the whole bundle:

```bash
/plugin marketplace add joshuadavidthomas/agent-skills
/plugin install reducing-entropy@joshthomas-agent-skills
/plugin install all@joshthomas-agent-skills
```

The CLI equivalent:

```bash
claude plugin install reducing-entropy@joshthomas-agent-skills --scope project
```

For OpenCode, clone the repo and symlink the skills you want:

```bash
git clone https://github.com/joshuadavidthomas/agent-skills.git
cd agent-skills
mkdir -p ~/.config/opencode/skills
ln -s "$PWD/reducing-entropy" ~/.config/opencode/skills/reducing-entropy
```

Package manager routes include `npx @sentry/dotagents add joshuadavidthomas/agent-skills`, `npx openskills install joshuadavidthomas/agent-skills`, and the skills.sh command:

```bash
npx skills add joshuadavidthomas/agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-design-principles | 213 | Domain-specific visual design direction for web apps and marketing sites. |
| diataxis | 87 | Diataxis documentation framework; this listing has no SKILL.md in the current tree, covered by writing-documentation. |
| crafting-effective-readmes | 80 | README authoring guidance; this listing has no SKILL.md in the current tree, covered by writing-documentation. |
| improving-prompts | 79 | Diagnose and tighten CLAUDE.md, AGENTS.md and system prompts. |
| reducing-entropy | 78 | Deletion-biased design review and refactoring. |
| rust | 65 | Idiomatic Rust mental model across ownership, errors, traits, async and unsafe. |
| sveltekit | 61 | SvelteKit app-boundary model: routes, load functions, actions, auth. |
| svelte5 | 61 | Svelte 5 runes, ownership and migration from Svelte 4. |
| writing-error-messages | 59 | Human-facing error copy for UI, CLI and API failures. |
| jj | 59 | Jujutsu (jj) version control for Git-compatible repos. |
| grug-brained-dev | 56 | Grug-voice adversarial simplification interrupt against complexity. |
| researching-codebases | 53 | Parallel subagents for multi-file codebase research. |
| writing-plans | 49 | Self-contained PR-sized implementation plans for a fresh executor. |
| writing-cli-skills | 49 | Author agent skills that wrap a CLI binary. |
| coolify-compose | 48 | Convert Docker Compose files to Coolify templates. |
| skill-authoring | 47 | Create, synthesize, review, test and refine agent skills. |

The remaining 14 indexed listings range from 3 to 46 installs.

## Why This Matters for Hermes Agents

Most agent skill packs solve one domain. This one solves the meta-problem of how a coding agent should think, plan and write. reducing-entropy and grug-brained-dev push the agent toward less code, and writing-plans produces plan files that a cheaper executor can run independently, which is exactly the handoff discipline a Hermes builder needs when splitting work across models.

The Rust and Svelte 5 skills are deep mental-model resets rather than API cheatsheets, with dozens of reference files each, so an agent can reason about ownership, borrow checking, runes and reactivity instead of pattern-matching syntax. The researching-codebases skill coordinates locator, analyzer and pattern-finder subagents for multi-file questions.

For a builder who maintains agent skills, skill-authoring is the standout: it synthesizes the authoring rules of several teams, routes to the right workflow by job, and covers progressive disclosure, provenance and activation testing, the same concerns this catalog guide exercises.

## Usage

| You say | What happens |
|---|---|
| "Review this refactor with a bias toward deletion" | reducing-entropy applies the three-questions framework and proposes a smaller end state. |
| "Write an implementation plan for this design" | writing-plans emits PR-sized plan files with verification gates and STOP conditions. |
| "Is this Rust borrow-checker error real?" | rust explains the ownership invariant and the idiomatic fix. |
| "Migrate this Svelte 4 component to runes" | svelte5 rewrites export let, on: and slots into Svelte 5 runes. |
| "Research where this field is used across the repo" | researching-codebases dispatches subagents and files notes under .research/. |
| "Why does my code feel painful to change?" | grug-brained-dev answers in Grug voice and points at the real seams. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/joshuadavidthomas/agent-skills/main/frontend-design-principles/SKILL.md | head -12
```

After installing, confirm the skill directory (or symlink) is present in the agent skills directory and contains its SKILL.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-design-principles | Pass | Pass | Pass |
| diataxis | Pass | Pass | Pass |
| crafting-effective-readmes | Pass | Pass | Pass |
| improving-prompts | Pass | Pass | Pass |
| reducing-entropy | Pass | Pass | Pass |
| rust | Pass | Warn | Pass |
| sveltekit | Pass | Warn | Pass |
| svelte5 | Pass | Pass | Pass |
| writing-error-messages | Pass | Pass | Pass |
| jj | Pass | Pass | Pass |
| grug-brained-dev | Pass | Pass | Pass |
| researching-codebases | Pass | Warn | Warn |
| writing-plans | Pass | Pass | Pass |
| writing-cli-skills | Pass | Pass | Pass |
| coolify-compose | Pass | Warn | Pass |
| skill-authoring | Pass | Pass | Pass |
| roadmap | Pass | Pass | Pass |
| html-artifacts | Pass | Pass | Pass |
| coding-standards | Pass | Pass | Pass |
| improve | Pass | Pass | Pass |

The sample covers 20 of 30 indexed listings: 55 Pass, 5 Warn and 0 Fail across three scanners. The Warn cells sit on Socket (rust, sveltekit, coolify-compose) and both Socket and Snyk for researching-codebases, which ships scripts for managing research notes; review those before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,594 combined installs across 30 indexed listings; 73 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- Two listings (diataxis, crafting-effective-readmes) carry install counts but have no matching SKILL.md in the current tree; the README's writing-documentation skill covers both topics.
- The skills are model-invoked by description, so an agent only loads a skill when a request matches; explicit invocation by name is the reliable path.
- Some skills adapt upstream material (Anthropic frontend-design, shadcn improve, Matt Pocock writing-for-agents); attribution and licenses are recorded in the README acknowledgements.

## Related

- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Game Developer Plugin - 21 Game Dev Skills Setup](/hermes/skills/catalog/custom-plugin-game-developer-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install individual skill plugins (`reducing-entropy@joshthomas-agent-skills`) rather than the whole bundle to keep context lean.
- The skills are model-invoked, so name the skill explicitly in the request ("use the reducing-entropy skill") when you want a specific one.
- researching-codebases needs its agent definitions installed to your CLI tool; read its agents README first.
- skill-authoring is the reference for writing your own skills: it routes by job and covers progressive disclosure and provenance.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
