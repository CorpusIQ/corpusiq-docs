---
title: "Jim60105 Copilot Prompt - Personal Coding Skills Setup"
description: "jim60105/copilot-prompt: 2.0K combined installs across 73 listings; personal AI coding tool prompts for docs, security, CI/CD and Chinese content."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jim60105-copilot-prompt-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "document tooling", "security", "ci/cd", "chinese content"]
---

# Jim60105 Copilot Prompt - Setup Guide

**Source:** [jim60105/copilot-prompt](https://www.skills.sh/jim60105/copilot-prompt) via skills.sh - 2.0K combined installs across 73 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 22 stars, GFDL-1.3 license, `master` branch, last pushed 2026-12-20, skills at `skills/<name>/SKILL.md` with references, scripts and shared office XSD schemas (665 files).
**Category:** Personal coding assistant skills and document tooling
**Quality Tier:** 🟡 Yellow. 20 of 73 sampled skills, 3 scanners each: 51 Pass, 9 Warn, 0 Fail.

jim60105's copilot-prompt is a personal GitHub Copilot prompt repository, consumed as a submodule of jim60105/dotfiles and managed across systems with chezmoi. It is a personal configuration, and the README asks you to fork it and replace the author's name and markers before applying it.

The skills span Office document tooling (docx, pdf, pptx, xlsx), security checklists, GitHub Actions and CI/CD helpers, OpenSpec change management, Bruno API testing, draw.io diagrams, Stable Diffusion WebUI image generation, and Traditional Chinese content guidelines. Six indexed listings (create-copilot-instructions, write-local-report, find-skills, csharp-project-init, create-plan, create-local-plan) carry install counts but no longer appear in the current `master` tree; their SKILL.md files were retrieved from historical commits for this guide.

## Installation

The README carries no `npx skills` line; it frames the repo as a personal Copilot prompt directory consumed through VSCode settings (`chat.agentSkillsLocations` pointing at `~/copilot-prompt/skills`). The skills.sh listing command is:

```bash
npx skills add jim60105/copilot-prompt
```

The README's own setup points VSCode at the checked-out directory:

```jsonc
"chat.agentSkillsLocations": {
    "~/copilot-prompt/skills": true
}
```

It is a personal configuration, so fork it first and replace the author's name and markers before applying anything.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| chinese-content-writing-guideline | 845 | Enforce Traditional Chinese (zh-TW) style, punctuation and Taiwan terminology. |
| docx | 284 | Create, read and edit Word documents with tracked changes and comments. |
| pdf | 204 | Read, merge, split, fill and OCR PDF files. |
| image-prompt-builder-nl | 116 | Write natural-language image prompts for text-to-image models. |
| image-generator-sd-webui | 113 | Generate images via the Stable Diffusion WebUI/Forge HTTP API. |
| rewrite-meeting-audio-transcription | 43 | Rewrite raw meeting transcriptions into clean minutes in Traditional Chinese. |
| drawio-diagrams-enhanced | 20 | Create draw.io diagrams (flowcharts, WBS, RACI) via MCP. |
| bump-version | 18 | Bump versions and changelogs following semver and Keep a Changelog. |
| rewrite-rustdoc | 17 | Rewrite Rust doc comments to English following rustdoc guidelines. |
| create-new-wiki-page | 17 | Create Azure DevOps wiki pages with mermaid diagrams. |
| create-copilot-instructions | 17 | Create a project AGENTS.md with coding-assistant instructions. |
| add-artifact-attestations-to-workflow | 16 | Add SLSA build-provenance attestations to GitHub Actions workflows. |
| update-github-actions-version | 15 | Update GitHub Actions versions (major changes only). |
| skill-creator | 15 | Guide for creating and updating skills. |
| write-local-report | 13 | Write work reports in Traditional Chinese from project templates. |
| find-skills | 11 | Discover and install agent skills for a requested capability. |
| csharp-project-init | 11 | Scaffold a C# ASP.NET Core Web API with Entity Framework Core. |
| create-plan | 11 | Draft a development plan and GitHub issues with task breakdowns. |
| bruno-api-testing | 11 | Create and run Bruno API test collections. |

The remaining 54 indexed listings range from 1 to 10 installs.

## Why This Matters for Hermes Agents

This suite is a useful study in how one engineer's personal prompt library generalizes into a catalog. The most-installed skill is a language guideline, not a code tool, which is a reminder that content and localization rules are as reusable as build automation. The office document skills (docx, pdf, pptx, xlsx) share a common OOXML schema and scripting layer, so a builder can see how to package heavy document tooling as skills. The OpenSpec group shows how to break one spec-driven workflow into propose, apply, verify, archive and sync steps. The drift between the install index and the current tree is itself instructive: skills get retired, and the index outruns the tree until it is cleaned up.

## Usage

| You say | What happens |
|---|---|
| "Create a Word document from this content" | Uses docx to build a formatted .docx. |
| "Merge these PDFs and fill this form" | Uses pdf to merge, split, fill and OCR. |
| "Review this Chinese article for style" | Uses chinese-content-writing-guideline for zh-TW punctuation, spacing and terminology. |
| "Add SLSA attestations to this workflow" | Uses add-artifact-attestations-to-workflow to edit the GitHub Actions file. |
| "Create a development plan with issues" | Uses create-plan to draft the plan and GitHub issues. |
| "Scaffold a C# Web API" | Uses csharp-project-init to set up an ASP.NET Core project with EF Core. |

## Verification

Confirm two representative skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jim60105/copilot-prompt/master/skills/docx/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/jim60105/copilot-prompt/master/skills/chinese-content-writing-guideline/SKILL.md | head -12
```

After installing, ask your agent which skills are available to confirm the skill directory is discoverable.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| chinese-content-writing-guideline | Pass | Pass | Warn |
| docx | Warn | Warn | Pass |
| pdf | Pass | Pass | Warn |
| image-prompt-builder-nl | Pass | Pass | Pass |
| image-generator-sd-webui | Pass | Pass | Warn |
| rewrite-meeting-audio-transcription | Pass | Pass | Pass |
| drawio-diagrams-enhanced | Pass | Pass | Pass |
| bump-version | Pass | Pass | Warn |
| rewrite-rustdoc | Pass | Pass | Pass |
| create-new-wiki-page | Pass | Pass | Pass |
| create-copilot-instructions | Pass | Pass | Pass |
| add-artifact-attestations-to-workflow | Pass | Pass | Pass |
| update-github-actions-version | Pass | Pass | Warn |
| skill-creator | Pass | Pass | Pass |
| write-local-report | Pass | Pass | Pass |
| find-skills | Pass | Pass | Warn |
| csharp-project-init | Pass | Warn | Pass |
| create-plan | Pass | Pass | Pass |
| bruno-api-testing | Pass | Pass | Pass |
| create-local-plan | Pass | Pass | Pass |

The sample covers 20 of 73 indexed listings. None carry a Fail; nine carry a Warn (docx carries two, on the Gen Agent Trust Hub and Socket; the rest are single Warns, mostly on Snyk, plus a Socket Warn on csharp-project-init).

## Limitations

- Snapshot data, verified 2026-12-20: 2,032 combined installs across 73 indexed listings; 22 GitHub stars; GFDL-1.3 license; last pushed 2026-12-20. Counts drift over time.
- The GFDL-1.3 license is the GNU Free Documentation License, unusual for code.
- This is a personal configuration; fork it and replace the author's name and markers before applying.
- Six indexed listings have no matching directories in the current `master` tree; their descriptions here come from historical commits.
- The repo is on the `master` branch (not `main`).

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Proseify - Anti-Prose-Slop Book Writing Setup](/hermes/skills/catalog/proseify-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Fork and replace the author's markers before applying anything.
- Wire skills via VSCode `chat.agentSkillsLocations` or install via `npx skills add`.
- The office document skills bundle large ISO XSD schemas, so the repo is heavy.
- Apply chinese-content-writing-guideline and writing-style-guideline together for zh-TW content.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
