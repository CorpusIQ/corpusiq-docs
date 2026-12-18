---
title: "jev - Typed Decisions From the Shell Setup"
description: "okooo5km/jev: 0.6K combined installs across 1 listing; fast typed yes/no, choice and ordinal judgments with calibrated probabilities from the shell."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/okooo5km-jev-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "classification", "llm", "cli", "routing"]
---

# jev - Setup Guide

**Source:** [okooo5km/jev](https://www.skills.sh/okooo5km/jev) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 11 stars, Apache-2.0 license, `main` branch, last pushed 2026-09-19, a single skill at `jev/SKILL.md` with its CLI script, references, specs and agents config (37 files).
**Category:** LLM classification / decision CLI
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

jev is an unofficial, stdlib-only Python CLI and Agent Skill that turns text or JSON into typed decisions through TypeSafe's Jev model. It answers three shapes of question: a yes/no with a calibrated probability, a single choice among labels, or an ordinal score, each returned as a bare answer with no prose or explanation. The default backend is the TypeSafe API, with OpenRouter as an alternative.

It is built for bulk and pipeline use: one decision per line, eight-way concurrency that preserves input order, exit codes for shell flow, and semantic grep via `filter`. Built-in specs cover mail, feedback, signal, commit and route, and the CLI stores keys in `~/.config/jev/.env` with 0600 permissions. It is a community project, not affiliated with TypeSafe or OpenRouter.

## Installation

The README's skills.sh install command is:

```bash
npx skills add okooo5km/jev -g
```

Only that install command needs Node.js; the CLI itself is stdlib Python 3.9+. The skill bundles its own CLI and links it to `~/.local/bin` on first use. Update with `npx skills update jev -g` and remove with `npx skills remove jev -g`. A standalone CLI installer (no skill) is also available from the Releases page, writing the CLI plus specs and docs to the jev data directory. Configure a key with `jev auth set`; keys live only in `~/.config/jev/.env`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jev | 645 | Fast typed judgments over text or JSON: yes/no, single choice or ordinal score with calibrated probabilities, plus semantic grep and batch mode for classifying, triaging, routing and filtering. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent pipelines that need a cheap decision call a full chat model and then parse prose out of the reply. jev instead returns a bare typed answer, a yes/no probability, a label or a score, so downstream code can branch on it without prompt gymnastics. The Jev model is priced for this: input at $0.042 per million tokens with free output on the TypeSafe default.

For Hermes builders the fit is as a pre-filter and router. Run jev over emails, feedback, chat messages, tweets, logs or diffs to triage what a more expensive model should actually read, and use exit codes so a shell step can route on the result. Batch mode keeps one decision per line with ordered output, which is the shape agent loops want.

The trade-off is scope: jev deliberately refuses tasks that need an explanation, a written reply, or arithmetic. It is a decision engine, not a writer, so pair it with a full model downstream rather than expecting it to do both.

## Usage

| You say | What happens |
|---|---|
| `jev yes "Is this customer asking for a refund?" -s "..."` | Returns yes or no with a calibrated probability and a matching exit code. |
| `jev pick "Who should handle this?" code="..." research="..." --other -s "..."` | Returns the chosen label, or errors below `--min-confidence`. |
| `jev score "Rate this review" --range 1-5 -s "..."` | Returns a numeric score with its label. |
| `cat feedback.jsonl \| jev run feedback -l --field text --json` | Scores every line in bulk with full probability distributions for scripting. |
| `tail -f app.log \| jev filter "user-visible failure" --false "debug, normal"` | Streams logs and prints only the lines that match, in order. |
| `jev run mail -s "..."` | Runs the mail spec: category, urgency, needs_reply and is_promo in one call. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/okooo5km/jev/main/jev/SKILL.md | head -12
```

Then run `jev --version` after install and `jev auth check` to confirm the key validates. The repo also ships an offline unittest suite (`python3 -m unittest discover -s tests -v`) that needs no real key.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jev | Pass | Pass | Warn |

The single sampled skill carries Pass on the Gen Agent Trust Hub and Socket, and Warn on Snyk. The skill sends text to the TypeSafe API (or OpenRouter) and stores the key in `~/.config/jev/.env` with 0600 permissions; keys never pass through chat, command-line arguments or shell history.

## Limitations

- Snapshot data, verified 2026-12-17: 645 combined installs across 1 indexed listing; 11 GitHub stars; Apache-2.0 license; last pushed 2026-09-19. Counts drift over time.
- jev is unofficial and not affiliated with TypeSafe or OpenRouter; the OpenRouter endpoint is an alpha API that may change.
- Jev only decides; it does not explain, write, summarize or do arithmetic, so filtered content still needs a full model downstream.
- The primary README is written in Chinese, with an English README.en.md alongside; the skill surface is language-agnostic but some docs may need translation.
- Context is capped (64K tokens on TypeSafe, 32K documented on OpenRouter) and `score` is limited to 10 levels.

## Related

- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup)
- [LangSmith Skills - LLM Evaluation & Tracing Setup](/hermes/skills/catalog/langsmith-skills-setup)
- [9Router Skills - AI Gateway and Model Routing Setup](/hermes/skills/catalog/decolua-9router-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Write questions as observable conditions, and set both `--true` and `--false` (or `criteria`) so the model does not guess intent.
- For bulk work use line mode (`-l`) and raise `-j` (default 8, cap around 16) instead of looping single calls.
- Combine several questions about the same input into one spec; the marginal cost is near zero.
- Fix the default provider with `jev provider default typesafe` (or `openrouter`) so runs are reproducible.
- Never put the key in a prompt or command line; use `jev auth set` or `--stdin` from a password manager.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
