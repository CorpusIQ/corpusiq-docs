---
title: "Dalestudy Skills - Web and DevOps Skill Library"
description: "dalestudy/skills: 5.4K combined installs. Web and DevOps agent skills for React, Storybook, Bun, TypeScript, testing, GitHub Actions, and Cloudflare."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dalestudy-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "frontend", "devops", "react", "typescript"]
---

# Dalestudy Skills - Setup Guide

**Source:** [dalestudy/skills](https://www.skills.sh/dalestudy/skills) via skills.sh - 5.4K combined installs across 11 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)

**GitHub:** [dalestudy/skills](https://github.com/dalestudy/skills) - 4 stars, MIT license, branch main, last pushed 2026-11-05; skills live under `skills/<name>/SKILL.md` (the mcp-server listing maps to `skills/mcp/SKILL.md`), with reference docs under `skills/react/references/` and `skills/testing/references/` and asset templates under `skills/typescript/assets/` and `skills/testing/assets/`.

**Category:** Developer Workflows - frontend (React, Storybook, Bun, TypeScript) and DevOps (GitHub Actions, testing, MCP, Cloudflare)

**Quality Tier:** 🟡 Yellow - all eleven listings pass Gen Agent Trust Hub and Socket, and ten pass Snyk; github is the single Warn on Snyk.

dalestudy/skills is a collection of agent skills maintained by the DaleStudy community, a Korean study group whose public contributions are led by Dale Seo. The suite encodes the group's recurring engineering judgment across two lanes: frontend work (React performance optimization, Storybook CSF 3.0 stories, the Bun runtime, and TypeScript) and DevOps (GitHub Actions security, Vitest and React Testing Library, Git workflow, GitHub CLI, MCP server authoring, and Cloudflare Workers). A skill-creator skill documents how to author, modify and validate skills inside the repository itself.

The GitHub description ("agent skills") and every SKILL.md are written in Korean. The guidance is complete and actionable regardless of language, and the reference filenames and code samples carry most of the value for readers who do not read Korean.

## Installation

Install the full suite from skills.sh:

```bash
npx skills add dalestudy/skills
```

Or with Bun:

```bash
bunx skills add dalestudy/skills
```

Install a single skill by name:

```bash
npx skills add dalestudy/skills --skill bun
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| storybook | 1,029 | Write Storybook stories in CSF 3.0 with typed Args, Decorators for theme/router/provider context, and Parameters and ArgTypes control. |
| github-actions | 787 | Write secure GitHub Actions workflows, pin action versions, apply least-privilege and secret handling, and avoid pull_request_target pitfalls. |
| bun | 556 | Use the Bun runtime instead of Node.js, mapping npm/yarn commands to bun, initializing projects, and migrating existing Node.js projects. |
| skill-creator | 551 | Create, edit and validate new skills in the repository, following the SKILL.md format and the six-step authoring process. |
| typescript | 477 | Write type-safe TypeScript with generics, utility and mapped types, type guards, narrowing, and recommended tsconfig settings. |
| testing | 457 | Write React Testing Library and Vitest tests with correct query priority, userEvent patterns, async handling, and MSW setup. |
| git | 421 | Apply Conventional Commits, GitHub Flow branching, history cleanup (rebase, squash, cherry-pick), and merge conflict resolution. |
| github | 395 | Drive the GitHub platform through the gh CLI with scoped subcommands, read/write separation, and issue, PR, release and label management. |
| react | 377 | Optimize React performance with async waterfall removal, bundle size reduction, re-render control, and rendering patterns from Vercel Engineering. |
| mcp-server | 228 | Build MCP servers by registering tools/resources/prompts, wiring inputSchema handlers, and configuring stdio, SSE or HTTP transports. |
| cloudflare | 96 | Follow Cloudflare rules for Workers deploys, secret injection, PR previews, and URL and trailing-slash conventions. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

dalestudy/skills is a compact example of a community distilling its recurring engineering judgment into agent-consumable form. The frontend skills cover the surfaces where an agent most often goes wrong: the storybook skill encodes CSF 3.0 story structure, the react skill carries 61 reference files on rendering, re-rendering, bundling and async patterns drawn from Vercel Engineering guidance, and the testing skill fixes the query-priority and userEvent habits that produce flaky component tests. The DevOps lane is equally prescriptive: github-actions enforces least-privilege and input-injection prevention, cloudflare bans wrangler secret put in favor of a secrets file, and git pins Conventional Commits plus GitHub Flow. For builders shipping their own skill libraries, skill-creator is the worked example, documenting the SKILL.md format, a six-step authoring process, and validation. The suite is a useful reference for any team turning internal checklists into skills that agents actually load.

## Usage

| You say | What happens |
|---|---|
| "Write a Storybook story for this Button component" | Uses storybook to produce a CSF 3.0 story with typed Args and appropriate Decorators. |
| "Set up a new React project with Bun" | Uses bun to map npm/yarn commands to bun, initialize the project, and configure CI. |
| "Create a GitHub Actions workflow that deploys my Worker" | Uses github-actions and cloudflare to write a least-privilege workflow with secret injection. |
| "Write component tests for my React app" | Uses testing to apply getByRole priority, userEvent, and Vitest plus MSW setup. |
| "Optimize my React component's re-renders" | Uses react to apply functional setState, memo and startTransition patterns. |
| "Add a new skill to this repository" | Uses skill-creator to scaffold and validate a SKILL.md through the six-step process. |
| "Review my pull requests with the gh CLI" | Uses github to run scoped read/write subcommands for issues, PRs and releases. |

## Verification

The skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/dalestudy/skills/main/skills/bun/SKILL.md
```

After a clone, list the skill directories to confirm the set:

```bash
git clone --depth 1 https://github.com/dalestudy/skills.git /tmp/dalestudy-skills
ls /tmp/dalestudy-skills/skills/
```

Note that the indexed mcp-server listing corresponds to the `skills/mcp/SKILL.md` directory in the tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| storybook | Pass | Pass | Pass |
| github-actions | Pass | Pass | Pass |
| bun | Pass | Pass | Pass |
| skill-creator | Pass | Pass | Pass |
| typescript | Pass | Pass | Pass |
| testing | Pass | Pass | Pass |
| git | Pass | Pass | Pass |
| github | Pass | Pass | Warn |
| react | Pass | Pass | Pass |
| mcp-server | Pass | Pass | Pass |
| cloudflare | Pass | Pass | Pass |

Ten of the eleven listings pass all three scanners; github carries the single Warn on Snyk, and no listing carries a Fail. Review the github skill's Snyk page before relying on it in production.

## Limitations

- Snapshot data, verified 2026-11-30: 5,374 combined installs across 11 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-11-05. Counts drift over time.
- The GitHub description and every SKILL.md are written in Korean; readers who do not read Korean may need to rely on reference filenames and code samples rather than prose.
- The indexed mcp-server listing maps to the `skills/mcp` directory in the repository tree.
- Install counts are front-loaded: storybook (1,029) and github-actions (787) together account for about a third of the 5,374 total, while cloudflare (96) is the smallest listing.
- The react skill carries 61 reference files across rendering, re-rendering, bundling and async patterns, far more depth than a typical single skill.

## Related

- [AI Engineering from Scratch - Course Tutor Skills Setup](/hermes/skills/catalog/ai-engineering-from-scratch-setup)
- [Vercel Workflow SDK Skills - Durable Workflows Setup](/hermes/skills/catalog/vercel-workflow-setup)
- [Agent Toolkit - 44 Skills for Coding Agents Setup](/hermes/skills/catalog/agent-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a SKILL.md before installing; the curl command above pulls the full bun skill for review.
- Install the whole suite with npx skills add dalestudy/skills, then pull individual skills with --skill <name> as needed.
- The SKILL.md files are written in Korean, but the reference filenames and code samples are language-neutral, so map intent to filenames when skimming.
- Use skill-creator as the template when adding skills back to your own repository, not just this one.
- For MCP work, remember the indexed mcp-server listing lives at skills/mcp in the tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
