---
title: "Composio OpenCode Skills - Setup Guide"
description: "composio-community/opencode-skills: 2.4K combined installs; a curated collection of 27 practical skills for OpenCode and agentic coding workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/composio-opencode-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "opencode", "composio", "agent workflows"]
---

# Composio OpenCode Skills - Setup Guide

**Source:** [composio-community/opencode-skills](https://www.skills.sh/composio-community/opencode-skills) via skills.sh - 2.4K combined installs across 27 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [composio-community/opencode-skills](https://github.com/composio-community/opencode-skills), 19 stars, no LICENSE file (the README carries an MIT badge), branch master, last pushed 2026-05-19, not archived. 27 skills at skills/<name>/SKILL.md, one directory per skill.

**Category:** OpenCode workflows: a curated collection of reusable instruction bundles for agentic coding, spanning development, planning, cloud, business, and creative media tasks.

**Quality Tier:** 🟡 Beta. 10 of 27 listings sampled: Gen Agent Trust Hub and Socket Pass on all 10, Snyk Pass on 9 and Warn on playwright-mcp-workflows; no LICENSE file in the repository.

This is a curated collection of practical skills for OpenCode and agentic coding workflows. Each skill is a reusable instruction bundle that teaches an agent a repeatable task: write tests first, package repo context, run browser QA, design frontends, automate SaaS tools, build Remotion videos, or operate Blender workflows. OpenCode reads each skill's metadata up front, then loads the full instructions only when the task matches the description, so the description itself is the trigger.

The composio-cli skill is the standout: it lets OpenCode perform real actions across 1000+ apps through the Composio CLI, from sending email and creating issues to posting in Slack and updating Notion. Beyond that, the collection is a breadth play, grouping development, planning, cloud, business, creative, and skill-authoring workflows under one roof, so a builder can copy only the folders they need.

## Installation

```bash
git clone https://github.com/composio-community/opencode-skills.git
cd opencode-skills
mkdir -p .opencode/skills
cp -r skills/composio-cli .opencode/skills/
```

For a global install, copy to `~/.config/opencode/skills/` instead. To use composio-cli's app actions, install and log in to the Composio CLI:

```bash
curl -fsSL https://composio.dev/install | bash
composio login
composio whoami
```

For the other workflows, copy any folder from `skills/` into the same skills directory, then restart OpenCode so it reloads skill metadata.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-design-systems | 187 | Generating production-quality React, Tailwind CSS, and shadcn/ui interfaces with strong spacing, alignment, readability, and non-generic visual design. |
| playwright-mcp-workflows | 128 | Automating browsers, testing applications, performing UI validation, and running reliable end-to-end workflows through Playwright MCP. |
| blender-rigging-animation | 115 | Setting up Blender, rigging a character, and creating a simple rendered animation. |
| multi-agent-orchestration | 109 | Splitting a large task across parallel sub-agents with clean role boundaries and a merge step. |
| blender-hard-surface-modeling | 100 | Creating precise hard-surface models in Blender with clean topology, subdivision workflows, and bevel systems. |

The remaining 22 listings (repo-context-packaging, vercel-react-best-practices, blender-python-integration, tdd-workflow, context-engineering, powerpoint-generation, structured-project-execution, remotion-animation-rules, remotion-creative-storytelling, composio-cli, idea-to-plan, blender-geometry-nodes, memory-management, remotion-image-video-masking, remotion-layout-debugging, skill-doc-authoring, claude-subconscious-workflows, marketing-skills-workflows, claude-seo-workflows, azure-observability-workflows, skill-improvement-opportunity-logger, azure-messaging-workflows) each hold between 64 and 96 installs and are not tabled here.

## Why This Matters for Hermes Agents

The load-on-demand model is the transferable idea. Each SKILL.md keeps a name and description always available, then pulls in the full procedure only when the task matches, which keeps context lean while giving the agent a broad library to draw from. The quality bar sits in the descriptions: a skill that says when to use it gets triggered correctly, and one that does not gets ignored. For a builder, the collection doubles as a set of templates, showing how to organize skills by directory, write trigger metadata, and keep execution steps separate from reference material. The breadth also means one clone covers real-world tasks from TDD and frontend design to browser QA and multi-agent orchestration, with the Composio CLI as the bridge to external apps.

## Usage

| You say | What happens |
|---|---|
| Build a production frontend | frontend-design-systems loads and applies React, Tailwind, and shadcn/ui standards. |
| Write tests first for this feature | tdd-workflow drives the red-green-refactor loop. |
| Parallelize this task across agents | multi-agent-orchestration splits the work with role boundaries and a merge step. |
| Package this repo for an LLM | repo-context-packaging builds a compact, structured context bundle. |
| Automate a browser flow | playwright-mcp-workflows runs Playwright MCP for UI validation and end-to-end work. |
| Create a GitHub issue from this failing test | composio-cli guides a safe loop: search, get schema, link, dry-run, execute. |

## Verification

```bash
ls .opencode/skills
curl -sL https://raw.githubusercontent.com/composio-community/opencode-skills/master/skills/frontend-design-systems/SKILL.md | head -12
curl -sL https://raw.githubusercontent.com/composio-community/opencode-skills/master/skills/playwright-mcp-workflows/SKILL.md | head -12
```

The raw SKILL.md paths return 200. After copying, restart OpenCode and confirm the skill's frontmatter still has a name and a description.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-design-systems | Pass | Pass | Pass |
| playwright-mcp-workflows | Pass | Pass | Warn |
| blender-rigging-animation | Pass | Pass | Pass |
| multi-agent-orchestration | Pass | Pass | Pass |
| blender-hard-surface-modeling | Pass | Pass | Pass |
| repo-context-packaging | Pass | Pass | Pass |
| vercel-react-best-practices | Pass | Pass | Pass |
| blender-python-integration | Pass | Pass | Pass |
| tdd-workflow | Pass | Pass | Pass |
| context-engineering | Pass | Pass | Pass |

10 of 27 listings sampled carry real verdicts; the single Warn is playwright-mcp-workflows on Snyk.

## Limitations

- Snapshot data, verified December 11, 2026: 2,385 combined installs across 27 indexed listings; 19 GitHub stars; no LICENSE file; last pushed 2026-05-19. Counts drift over time.
- Only 10 of 27 listings were sampled for security verdicts; the other 17 are unverified.
- No LICENSE file in the repository despite an MIT badge in the README; confirm licensing before reuse.
- Skills are copied manually into .opencode/skills or ~/.config/opencode/skills; there is no package manager or version pinning.
- OpenCode discovers skills from its skill directories; other agent hosts need the SKILL.md files copied into their own layout.
- Several skills target niche toolchains (Blender, Remotion, Azure), so many will be inert outside those stacks.

## Related

- [Composio Skills - Tool Router and Trigger Patterns](/hermes/skills/catalog/composio-community-skills-setup)
- [Skills for OpenCode - Engineering Workflow Suite Setup](/hermes/skills/catalog/skills-for-open-code-setup)
- [OpenCode Skills - Interface Design and Review Suite Setup](/hermes/skills/catalog/opencode-skills-setup)
- [OpenCode Workflows - Command and Agent Template Suite Setup](/hermes/skills/catalog/opencode-workflows-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep skill descriptions specific; the description is the trigger OpenCode uses to decide when to load full instructions.
- Copy only the skills you need into .opencode/skills; a smaller surface loads less and matches more accurately.
- Restart OpenCode after copying so it reloads skill metadata.
- Verify a skill's frontmatter name and description after install before relying on it.
- Use composio-cli with a dry-run before any write so the agent previews the action.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
