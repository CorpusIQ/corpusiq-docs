---
title: "SDD Starter - Agent-Agnostic Spec-Driven Development Setup"
description: "robertodiasduarte/sdd-starter: 6.5K combined installs across 21 listings; beginner-friendly, agent-agnostic Spec-Driven Development skills by RDD."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/robertodiasduarte-sdd-starter-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "claude code", "codex"]
---

# SDD Starter - Setup Guide

**Source:** [robertodiasduarte/sdd-starter](https://www.skills.sh/robertodiasduarte/sdd-starter) via skills.sh - 6.5K combined installs across 21 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-19, per-skill layout `skills/<name>/SKILL.md` with 21 self-contained skill directories, 340 files.
**Category:** Spec-Driven Development / agent workflows (brainstorm, define, design, build, handoff, governance)
**Quality Tier:** 🟠 Orange. 20 of 21 sampled skills, 3 scanners each: 48 Pass, 9 Warn, 3 Fail.

SDD Starter is a set of 21 beginner-friendly, agent-agnostic Spec-Driven Development skills by Roberto Dias Duarte (RDD), generated from the sibling SDD Open project. Skill content is currently written in Brazilian Portuguese, with English versions planned. Each skill folder is self-contained, carrying a `SKILL.md` with the full procedure, `references/` protocols, `assets/` templates, `scripts/`, and an `agents/openai.yaml` for OpenAI-based agents.

The skills chain four core phases (Brainstorm, Define, Design, Build, then Handoff), each phase producing a Markdown artifact that feeds the next, so you end with real requirements, a real architecture and working code instead of a one-shot prompt. Nine complementary skills cover knowledge base, prompts, security, database performance, governance, UX review and accounting-standards review, and five more prepare the environment and isolated worktrees.

## Installation

The README gives one command per agent engine. For Claude Code:

```bash
npx skills add robertodiasduarte/sdd-starter -a claude-code -y
```

For Codex, swap the agent flag:

```bash
npx skills add robertodiasduarte/sdd-starter -a codex -y
```

Adding `-g` installs globally (`~/.claude/skills/` or `~/.agents/skills/`) instead of per-project. Cursor, Kimi and Gemini CLI use the same command with their agent name in `-a`; without Node.js you can clone the repo and copy the folders under `skills/`. For claude.ai or ChatGPT on the web, download the per-skill `.zip` files attached to the latest Release and upload them to your agent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sdd-handoff | 409 | Close a session: write a per-feature HANDOFF file plus a self-sufficient resume prompt with IDs, paths and commands. |
| sdd-design | 408 | Turn validated requirements into architecture, inline ADRs, a file manifest and code patterns. |
| sdd-brainstorm | 407 | Explore a vague idea by dialogue before it becomes a requirement; writes BRAINSTORM_{FEATURE}.md. |
| sdd-kb | 406 | Build a consultable knowledge base of domain concepts and recipes, with per-rule validity for norms. |
| sdd-define | 406 | Formalize requirements into EARS acceptance tests, a Clarity Score and an objective Verify Gate. |
| sdd-build | 406 | Implement a specified feature from the Brainstorm, Define and Design artifacts, then produce a BUILD_REPORT. |
| sdd-auditoria-harness | 399 | Read-only audit of an SDD harness for cleanup and drift, producing one AUDITORIA_SDD report. |
| sdd-prompt-builder | 396 | Generate and refine production LLM prompts with an explicit output contract and completeness criteria. |
| sdd-new-session | 374 | Open an isolated git worktree and branch from up-to-date production, recording empty config slots. |
| sdd-release | 372 | Close a workstream to production with a single approval point, then verify the deploy. |
| sdd-checar-ambiente | 370 | Diagnose whether the machine and repo are ready for SDD, without changing anything. |
| ux-review-builder | 350 | Interview to build a project UX standard plus a generated ux-review skill and template. |
| sdd-higiene-dado | 342 | Install a git pre-commit alarm that blocks secrets, CPF/CNPJ, .env files and A1 certificates. |
| sdd-governanca | 312 | Review a money, tax or personal-data DEFINE against a curated governance catalog and add EARS requirements. |
| sdd-iniciar-repo | 262 | Put a project into git and a private GitHub repo one step at a time, without leaking client data. |
| sdd-engenharia-reversa-saas | 211 | Study an existing SaaS from public sources and produce a classified reverse-engineering report. |

The remaining 5 indexed listings range from 16 to 200 installs.

## Why This Matters for Hermes Agents

Spec-Driven Development skills fix the weakest part of autonomous coding: the gap between a vague ask and a verified result. Instead of one prompt and a prayer, the flow forces a requirement document, a design, and an implementation with an executable Verify Gate, so an agent has a checklist of what done means before it writes code. A Hermes agent can load only the phases it needs rather than carrying a large style guide in context.

The environment skills (sdd-checar-ambiente, sdd-iniciar-repo, sdd-new-session, sdd-release) are unusually practical for agents that work across machines: they check git, remotes, credentials and exposed secrets before a task, isolate work in worktrees, and gate a production push behind one explicit approval. The governance and security skills bring curated catalogs of money-handling and app-security pitfalls, which is exactly the domain knowledge generic tooling leaves out.

## Usage

| You say | What happens |
|---|---|
| "I want to build something but I don't know what" | Runs the Brainstorm phase, asking one question at a time and writing BRAINSTORM_{FEATURE}.md. |
| "Transform this brainstorm into requirements" | Runs Define, producing EARS acceptance tests, a Clarity Score and a Verify Gate. |
| "Architect the solution from these artifacts" | Runs Design, producing architecture, ADRs and a file manifest. |
| "Implement the specified feature" | Runs Build, implementing only the planned code and emitting a BUILD_REPORT with evidence. |
| "Check the environment before I start" | Runs sdd-checar-ambiente and reports readiness or the exact missing command. |
| "Release this workstream to production" | Runs sdd-release, showing once what ships and publishing only after your OK. |
| "I'm out of context, document this" | Runs sdd-handoff, writing a HANDOFF file with a resume prompt. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/robertodiasduarte/sdd-starter/main/skills/sdd-handoff/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/robertodiasduarte/sdd-starter/main/skills/sdd-design/SKILL.md | head -12
```

After installing, confirm the skill directories landed in your agent's skills folder and read each `SKILL.md` frontmatter `description` to confirm the trigger wording. The README recommends verifying each downloaded `.zip` with `gh attestation verify` against the repository before trusting it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sdd-handoff | Pass | Pass | Pass |
| sdd-design | Pass | Pass | Pass |
| sdd-brainstorm | Pass | Pass | Pass |
| sdd-kb | Pass | Pass | Warn |
| sdd-define | Pass | Pass | Pass |
| sdd-build | Pass | Pass | Warn |
| sdd-auditoria-harness | Pass | Pass | Pass |
| sdd-prompt-builder | Pass | Pass | Pass |
| sdd-new-session | Pass | Pass | Fail |
| sdd-release | Pass | Pass | Warn |
| sdd-checar-ambiente | Pass | Pass | Fail |
| ux-review-builder | Pass | Pass | Warn |
| sdd-higiene-dado | Pass | Pass | Warn |
| sdd-governanca | Pass | Pass | Pass |
| sdd-iniciar-repo | Pass | Pass | Warn |
| sdd-engenharia-reversa-saas | Pass | Pass | Warn |
| sdd-seguranca | Pass | Pass | Warn |
| sdd-loop-builder | Pass | Pass | Pass |
| sdd-desempenho-banco | Pass | Pass | Warn |
| sdd-investigar | Pass | Pass | Fail |

The sample covers 20 of 21 indexed listings. Three listings carry a Snyk Fail (sdd-new-session, sdd-checar-ambiente, sdd-investigar) and nine carry a Snyk Warn; every Gen Agent Trust Hub and Socket verdict is Pass. These are prompt-and-workflow skills with no installable dependencies, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 6,490 combined installs across 21 indexed listings; 2 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- Skill content is written in Brazilian Portuguese; the README states English skill versions are planned but not yet shipped.
- The skills are generated from the SDD Open project and are not edited in this repository; improvements happen upstream and arrive with the next generation.
- Install commands assume Claude Code, Codex or a compatible agent's skill directory; a Hermes agent can read the skills as guidance but the scripts target those agents' layouts.
- Every published release is signed; the README recommends verifying the Sigstore attestation before installing a downloaded `.zip`.

## Related

- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)
- [AI Factory Skills - Spec-Driven Dev Environment Setup](/hermes/skills/catalog/lee-to-ai-factory-setup)
- [Open SDD Skills - Spec-Driven Development Setup](/hermes/skills/catalog/open-skilled-sdd-setup)
- [Qt Agent Skills - QML, C++ and Figma Setup](/hermes/skills/catalog/qt-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with sdd-brainstorm and sdd-define for the core flow, then add complementary skills only when a phase needs them.
- Use `-a claude-code` or `-a codex` to target the right skills directory, and `-g` for a global install.
- Before trusting a downloaded `.zip`, verify the Sigstore attestation with `gh attestation verify`.
- For features that handle money, tax or personal data, run sdd-governanca after Define and before the UX review.
- Read each `SKILL.md` frontmatter `description` before relying on a skill, since the trigger wording is what loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
