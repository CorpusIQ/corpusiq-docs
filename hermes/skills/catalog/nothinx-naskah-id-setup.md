---
title: "Naskah ID - Indonesian Academic Writing Skill Setup"
description: "nothinx/naskah-id: 0.3K combined installs across 1 listing; writing and editing Indonesian academic texts in natural, EYD V and KBBI Indonesian."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nothinx-naskah-id-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "academic writing", "indonesian", "proofreading", "research"]
---

# Naskah ID - Setup Guide

**Source:** [nothinx/naskah-id](https://www.skills.sh/nothinx/naskah-id) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 162 stars, MIT license (the GitHub license field reports NOASSERTION, but the LICENSE file is MIT with a CC BY-SA 4.0 exception for `contoh/korpus/`), `main` branch, last pushed 2026-10-23, a single `SKILL.md` at the repository root plus `references/`, `scripts/`, `agents/`, `evals/` and `contoh/`, 35 files.
**Category:** Indonesian academic writing and editing (journal articles, theses, proposals, reports)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

nothinx/naskah-id is a single agent skill for writing and editing Indonesian academic texts (journal articles, theses, dissertations, grant proposals and research reports) in natural, standard Indonesian following EYD V and KBBI. It never changes numbers, results or citations, never invents references, and marks missing data or unverified claims with explicit placeholders instead of filling gaps.

The skill enforces a responsibility contract (KONTRAK.md): it does not fabricate data or references, does not rewrite when only correction was asked, and refuses ghostwriting or requests to disguise AI output. It ships a regex-based checker with a before-and-after fact diff plus an OpenAlex and Crossref CLI that verifies whole bibliographies.

## Installation

```bash
npx skills add nothinx/naskah-id
npx skills add nothinx/naskah-id -g
```

The primary install is `npx skills add nothinx/naskah-id` (this project) or `-g` (all projects), which works for Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf, OpenCode and other Agent Skills hosts. As a Claude Code plugin, run `/plugin marketplace add nothinx/naskah-id` then `/plugin install naskah-id@naskah-id`. A manual clone into the agent's skills directory also works. Node.js 18 or newer is required for the `npx` path.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| naskah-id | 267 | Writing and editing Indonesian academic prose to EYD V and KBBI: corrects spelling and grammar, smooths stiff or translated phrasing, removes machine-writing patterns, and flags unsupported claims without touching numbers, results or citations. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Academic writing in Indonesian has specific correctness rules (EYD V spelling, KBBI vocabulary) that general-purpose models often get wrong, plus ethical constraints (no invented references, no changed data) that matter a great deal in research. This skill encodes both: a fixed correction-and-editing contract and a fact-checking pass that diffs the draft against the original to prove numbers, names and citations are unchanged.

For builders, the verification tooling is the notable part: `scripts/periksa.py` flags rule, style and machine-cliche patterns and compares an edited file against the original, and `scripts/openalex.py` checks bibliographies and measures whether a foreign term or its Indonesian equivalent is actually dominant in a field. The eval runner lets you measure the skill's effect on a weaker model with automatic checks.

## Usage

| You say | What happens |
|---|---|
| "Check the spelling in chapter 3, do not change the wording" | Loads naskah-id and reports spelling, punctuation and standard-vocabulary corrections one by one. |
| "Smooth the background section, it reads stiff" | Loads naskah-id and edits sentence structure and connectors without changing the content. |
| "Rewrite this literature-review paragraph without one-by-one citations" | Loads naskah-id and restructures the paragraph while keeping citations attached to their claims. |
| "Write an abstract from these results for a SINTA 2 health journal" | Loads naskah-id and drafts an abstract from your material, marking missing data. |
| "I used AI to polish chapter 2; what do I declare?" | Loads naskah-id and drafts an AI-use statement for your journal or campus policy. |
| "Check my bibliography" | Runs scripts/openalex.py to verify entries and flags doubtful or unfound references. |

## Verification

Confirm the single skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nothinx/naskah-id/main/SKILL.md | head -8
```

After installing, ask "Check the spelling in this sentence: Data di analisis dengan SPSS." and confirm the agent corrects "di analisis" to "dianalisis" without changing anything else.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| naskah-id | Pass | Pass | Pass |

The single sampled listing passes all three scanners (Gen Agent Trust Hub, Socket and Snyk) with 3 Pass, 0 Warn and 0 Fail. There are no other listings to sample.

## Limitations

- Snapshot data, verified 2026-12-27: 267 combined installs across 1 indexed listing; 162 GitHub stars; MIT (the GitHub license field reports NOASSERTION, but the LICENSE file is MIT with a CC BY-SA 4.0 exception for `contoh/korpus/`); last pushed 2026-10-23. Counts drift over time.
- The skill is deliberately not an AI-detector evasion tool and will refuse ghostwriting and requests to disguise AI output.
- It is scoped to Indonesian academic texts; English manuscripts are explicitly out of scope.
- The checker scripts need Python 3.7 or newer, and the OpenAlex and Crossref lookup needs network access.
- The corpus examples under `contoh/korpus/` are CC BY-SA 4.0, not MIT.

## Related

- [Academic Writing Skills - Evidence-Locked Manuscript Setup](/hermes/skills/catalog/wenyuchiou-academic-writing-skills-setup)
- [Nature Skills - Academic Writing Setup](/hermes/skills/catalog/nature-skills-setup)
- [Academic Research Skills - Paper Pipeline for Agents Setup](/hermes/skills/catalog/academic-research-skills-setup)
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Scope the job first (correction, edit, rewrite or write); when unclear, the skill defaults to the narrowest change.
- Run `python scripts/periksa.py --banding asli.md hasil.md` after editing to prove numbers, citations and quotes are unchanged.
- Provide the target journal or campus so the skill reads its template and citation style instead of guessing.
- For long manuscripts, work chapter by chapter and run the fact diff per chapter.
- Never paste respondent data or someone else's manuscript into the session.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
