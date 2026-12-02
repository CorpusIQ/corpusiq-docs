---
title: "Factory Plugins - Official Plugin Marketplace Setup"
description: "factory-ai/factory-plugins: 5.3K combined installs across 37 indexed listings. Factory's official Droid plugin marketplace."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/factory-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "droid", "security", "typescript"]
---

# Factory Plugins - Setup Guide

**Source:** [factory-ai/factory-plugins](https://www.skills.sh/factory-ai/factory-plugins) via skills.sh - 5.3K combined installs across 37 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [factory-ai/factory-plugins](https://github.com/factory-ai/factory-plugins), 133 stars, no LICENSE file, branch master, last pushed 2026-11-18, not archived. Plugins live under `plugins/<plugin>/skills/<name>/SKILL.md`, with a `.factory-plugin/marketplace.json` at the repo root.

**Category:** Agent Tooling - Droid plugin marketplace for coding, security, and browser automation

**Quality Tier:** 🟡 Yellow. 12 of 37 sampled: 32 Pass, 4 Warn, 0 Fail verdicts; the Warns sit on security-review (Snyk), visual-design (Snyk), autoresearch (Socket), and vulnerability-validation (Socket). The repo carries no LICENSE file.

factory-ai/factory-plugins is Factory's official plugin marketplace for Droid, their coding agent. Factory builds and maintains every plugin here, organized as eight plugins: core, droid-control, security-engineer, typescript, debugging, code-review, droid-evolved, and autoresearch. Each plugin groups related skills, and the droid-control plugin routes to finer-grained atoms for terminal, browser, and desktop automation.

Installation is Droid-native: you add this repository as a marketplace, then install plugins individually. Note that the skills.sh install index (37 listings) and the current tree do not fully line up, since some indexed listings are droid-control atoms and one listing (simplify) has no matching skill in the tree or README.

## Installation

```bash
droid plugin marketplace add https://github.com/Factory-AI/factory-plugins
```

Then install plugins:

```bash
droid plugin install security-engineer@factory-plugins
```

Or browse available plugins via the UI with `/plugins`. To publish your own plugins, any Git repository with a `.factory-plugin/marketplace.json` works and is added the same way.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| no-use-effect | 1,081 | Enforce the no-useEffect rule in React with five replacement patterns |
| human-writing | 641 | Remove signs of AI-generated writing to make text sound human |
| simplify | 240 | Indexed by skills.sh with no matching skill in the current tree or README |
| frontend-design | 173 | Build good-looking web interfaces and frontends |
| security-review | 170 | Scan code changes for security vulnerabilities using STRIDE threat modeling |
| visual-design | 168 | Image generation (nanobanana CLI) and presentations (Slidev) |
| ban-type-assertions | 155 | Ban `as` type assertions via a lint rule with compiler-verified alternatives |
| threat-model-generation | 152 | Generate STRIDE-based security threat models for a repository |
| fix-knip-unused-exports | 148 | Fix knip unused-export violations across all categories |
| skill-creation | 144 | Create, improve, and manage Droid skills |
| autoresearch | 140 | Autonomous experiment loop for optimization research |
| vulnerability-validation | 137 | Validate security findings and generate proof-of-concept exploits |
| commit-security-scan | 127 | Scan commits and PRs for security vulnerabilities |
| http-toolkit-intercept | 126 | Intercept and debug HTTP traffic via HTTP Toolkit |
| browser-navigation | 122 | Browser automation with agent-browser |

The remaining 22 indexed listings range from 1 to 119 installs.

## Why This Matters for Hermes Agents

Factory Plugins is a clean reference for how a vendor packages a marketplace of narrow, opinionated skills rather than one broad pack. The TypeScript plugin shows a focused stance worth borrowing: ban `as` assertions, replace useEffect with five named patterns, and fix knip export violations, each as a small skill a reviewer can invoke directly. The security-engineer plugin is a full pipeline in micro-steps, from commit scan to threat model to vulnerability validation to patch, which models how to decompose a review workflow into repeatable stages. human-writing and frontend-design are transferable to any agent that produces prose or UI, not just Droid. The main caveat is that this marketplace targets Droid, so installation flows through the `droid` CLI rather than a generic skills tool.

## Usage

| You say | What happens |
|---|---|
| "Review this PR for security issues" | security-review runs STRIDE analysis and outputs structured findings |
| "Write this product copy more naturally" | human-writing removes AI-writing patterns from the text |
| "Enable the no-useEffect rule in this package" | no-use-effect applies the rule and its replacement patterns |
| "Fix our knip unused exports" | fix-knip-unused-exports resolves every violation category |
| "Threat-model this repository" | threat-model-generation produces a STRIDE threat model |
| "Optimize this build time metric" | autoresearch runs a try-measure-keep experiment loop |

## Verification

After installing, confirm the plugin registered:

```bash
droid plugin install security-engineer@factory-plugins
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/factory-ai/factory-plugins/master/plugins/typescript/skills/no-use-effect/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| no-use-effect | Pass | Pass | Pass |
| human-writing | Pass | Pass | Pass |
| simplify | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| security-review | Pass | Pass | Warn |
| visual-design | Pass | Pass | Warn |
| ban-type-assertions | Pass | Pass | Pass |
| threat-model-generation | Pass | Pass | Pass |
| fix-knip-unused-exports | Pass | Pass | Pass |
| skill-creation | Pass | Pass | Pass |
| autoresearch | Pass | Warn | Pass |
| vulnerability-validation | Pass | Warn | Pass |

Four sampled skills carry a Warn (security-review and visual-design on Snyk, autoresearch and vulnerability-validation on Socket); none failed. The repo carries no LICENSE file, so confirm licensing before production use or redistribution.

## Limitations

- Snapshot data, verified 2026-12-01: 5,320 combined installs across 37 indexed listings; 133 GitHub stars; no license; last pushed 2026-11-18. Counts drift over time.
- No LICENSE file: treat as source-available and confirm before redistribution or embedding.
- The install index does not fully match the tree: simplify carries installs with no matching skill, and several droid-control atoms are indexed as their own listings.
- This marketplace targets Droid specifically; installation and commands flow through the `droid` CLI.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Clanker Discipline - Agent Coding Discipline Setup](/hermes/skills/catalog/clanker-discipline-setup)
- [CodeStable Skills - AI Coding Workflow Setup](/hermes/skills/catalog/codestable-skills-setup)
- [Agentic Coding - Agent Rules and Skills Setup](/hermes/skills/catalog/sammcj-agentic-coding-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the security-engineer plugin as one pipeline, then invoke its skills stage by stage from commit scan through patch.
- Keep the TypeScript plugin as a standing style gate: ban-type-assertions and no-use-effect encode decisions, not just advice.
- human-writing is useful beyond Droid; point any prose-drafting agent at its checklist.
- Before depending on an indexed listing, confirm the skill directory exists in the current tree, since the index can outrun the repository.
- The repo has no LICENSE file; confirm licensing before redistributing or embedding it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
