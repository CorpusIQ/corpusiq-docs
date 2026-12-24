---
title: "Zero Slop Skills - AI Writing Cleanup Setup"
description: "manavmishra/zeroslop: 0.3K combined installs across 1 listing; an open-source skill that finds and removes AI slop from drafts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/manavmishra-zeroslop-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "editing", "anti-slop"]
---

# Zero Slop Skills - Setup Guide

**Source:** [manavmishra/zeroslop](https://www.skills.sh/manavmishra/zeroslop) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 202 stars, MIT license, `main` branch, last pushed 2026-12-12, one skill at `SKILL.md` in the repo root plus a duplicate under `skills/zero-slop/SKILL.md` and references, 965 files.
**Category:** AI writing cleanup and anti-slop editing for agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

manavmishra/zeroslop is an open-source agent skill that finds and removes AI writing patterns from drafts without losing the core message. It runs inside your existing assistant for Claude Code, Cursor and Codex, supplying a local 0 to 100 writing score, source-detail checks, and a final comparison against the original so the key details survive the edit.

The scorer uses 294 weighted patterns and a 96-term lexicon to catch canned openers, vague attribution, significance inflation and promotional wording. It is an eight-stage workflow spanning scorer, interpreter, rewriter, fact gate, copy desk, read-aloud editor, verifier and fresh-eyes finalizer, with some stages running in Python tools and others in the user's AI app.

## Installation

Install from the skills.sh listing:

```bash
npx skills add manavmishra/ZeroSlop --global
```

Then use `/zero-slop (your writing)` to edit, or `/zero-slop inspect (your writing)` to see flagged passages without an edit. In Claude.ai, upload the skill ZIP from the releases page. Other install paths include Gemini CLI (`gemini extensions install https://github.com/manavmishra/ZeroSlop --auto-update`) and the hosted MCP endpoint `https://mcp.zero-slop.ai/mcp`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| zero-slop | 269 | Edit drafts into natural prose, inspect AI-sounding patterns, or run a simulated reader review while preserving facts and voice. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

AI-generated prose has a recognizable shape: binary contrast formulas, canned openers, vague attribution and significance inflation. A Hermes agent that drafts marketing copy, release notes or outreach will reproduce that shape unless something checks it. Zero Slop supplies the checker: a local scorer with an eight-stage editing workflow that flags the patterns, guides the edit, and then verifies the source details survived.

The context-preservation design is the part worth studying: the editor keeps the original draft as its reference for claims, conditions, certainty, technical terms and voice, and its fact gate checks names, numbers, quotations, links, code, tables and paths locally. The README is honest about the boundary, that the local checks protect source details but cannot certify that every paraphrase means the same thing, so the assistant must still compare complete claims rather than invent missing substance.

For builders, the repo is also a reference implementation of an anti-slop pipeline with a reproducible benchmark, a hosted MCP server, a REST API, and a single-file bundle for assistants that only take file uploads.

## Usage

| You say | What happens |
|---|---|
| "/zero-slop (my launch post)" | The skill scores the draft, flags slop patterns, and guides the rewrite. |
| "/zero-slop inspect (my email)" | The skill shows the flagged passages without editing the text. |
| "Humanize this product update but keep the numbers exact." | The workflow strips stock language and runs the fact gate on names and numbers. |
| "How would a skeptical reviewer read this research summary?" | A simulated reader review runs passage by passage, treated as a hypothesis, not human feedback. |
| "Score this draft locally without a model call." | The offline scorer returns a writing score for a file. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/manavmishra/zeroslop/main/SKILL.md | head -12
```

After installing, confirm the skill registered by running `/zero-slop inspect` on a short draft, and note the optional update check can be disabled with `ZS_NO_UPDATE_CHECK=1`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| zero-slop | Pass | Pass | Warn |

The single indexed listing carries 2 Pass, 1 Warn and 0 Fail across the three scanners, with the Warn coming from Snyk. The local scorer runs in Python and sends no draft by default; the hosted MCP and REST API are separate services with their own privacy policy.

## Limitations

- Snapshot data, verified 2026-12-24: 269 combined installs across 1 indexed listing; 202 GitHub stars; MIT; last pushed 2026-12-12. Counts drift over time.
- The writing score finds patterns worth reviewing; it cannot tell who wrote the text, and detectors can misclassify non-native English.
- Local checks protect source details but cannot certify that every paraphrase means the same thing, so the assistant must still verify meaning.
- The CLI (`npx zero-slop deslop`) sends text to a hosted editor and needs Node.js 22+; offline scoring also needs Python 3.
- Only one indexed listing was sampled for the security verdicts above.

## Related

- [Book-to-Skill - Book to Agent Skill Converter Setup](/hermes/skills/catalog/book-to-skill-setup)
- [GPT Researcher - Autonomous Deep Research Agent Setup](/hermes/skills/catalog/gpt-researcher-setup)
- [OpenAkita Skills - Multi-Agent AI Assistant Setup](/hermes/skills/catalog/openakita-openakita-setup)
- [Proseify - Anti-Prose-Slop Book Writing Setup](/hermes/skills/catalog/proseify-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `/zero-slop inspect` first to see what is flagged before committing to an edit.
- Keep the original draft as the reference; the skill's value is preserving meaning while removing stock language.
- Treat the reader review as a hypothesis, not human feedback, when making final calls.
- Score files locally with `npx zero-slop score draft.md` when you want the check without a model call or network send.
- Set `ZS_NO_UPDATE_CHECK=1` if you want the installed skill to make no network requests at all.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
