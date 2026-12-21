---
title: "Voiceprint - Your Spoken Words to Finished Article"
description: "charlie947/voiceprint: 0.2K combined installs across 1 listing; turn your own spoken words into a finished, verifiably human article."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/charlie947-voiceprint-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "voice", "content", "ai detection"]
---

# Voiceprint - Setup Guide

**Source:** [charlie947/voiceprint](https://www.skills.sh/charlie947/voiceprint) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 81 stars, MIT license, `main` branch, last pushed 2026-12-01, one skill at `skill/SKILL.md` with prompt and trace helpers (16 files).
**Category:** Voice-to-article writing and content authorship
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Voiceprint turns your own spoken words into a finished article: the AI does the research, structure and checking, and you supply the sentences by talking. The premise is that text reads as human in proportion to how much of your literal wording survives into it, and the repo documents a measured threshold: one sentence in eight can be written for you before a detector flips.

The workflow is deliberately narrow. You talk for 11 to 13 minutes per 1,500 words, get a raw transcript without tidying it, and the skill plans structure then cuts your transcript down rather than rewriting it. A bundled checker compares the draft against the transcript and fails below 85% of your own words. The README is explicit about what it is not: not a humaniser and not a detection bypass.

## Installation

The README installs by cloning and running the setup script; there is no `npx skills` line, so the skills.sh listing command is `npx skills add charlie947/voiceprint`:

```bash
git clone https://github.com/charlie947/voiceprint.git
cd voiceprint
bash setup.sh
```

setup.sh creates the folders, checks what is installed, offers to install the Claude Code skill, and runs the tools against a bundled example. For Claude Code only, copy the skill by hand:

```bash
mkdir -p ~/.claude/skills/voiceprint
cp skill/SKILL.md ~/.claude/skills/voiceprint/
```

In a browser, open prompts/PROMPT.md and follow it; it is written to paste into a chat box in three short messages, with no install and no Python.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| voiceprint | 159 | Turn your own spoken words into a finished article: record, transcribe raw, then the skill plans structure and cuts your transcript down while keeping your literal wording. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Detector evasion is a losing game, and this project's bet is that authenticity is the only durable answer. Instead of rewriting model text to look human, Voiceprint inverts the pipeline: the human provides the sentences by talking, and the model only fills the roughly one-sentence-in-eight that covers joins and transitions. The result is writing that genuinely is the author's, because the author said it.

The 85% check is the part a builder should copy. Rather than trust the agent's claim that it preserved your voice, the repo ships a trace tool that diffs the draft against the transcript and fails below the threshold. It is a cheap, deterministic verification step that turns a subjective promise into a measured pass or fail, and the README's own example shows the same recording scoring 100% human when cut down and 100% AI when rewritten.

The project is also honest about its limits in a way few content tools are: it predicts a verdict, it does not guarantee one, and it names who the detectors misfire on most. For a builder shipping a writing agent, that kind of documented boundary is more useful than a bold accuracy claim.

## Usage

| You say | What happens |
|---|---|
| "Turn this recording into an article" | The skill plans structure and cuts your transcript down into a finished draft. |
| "Check how much of it is really my words" | bin/trace.py compares the draft against the transcript and fails below 85%. |
| "Talk for 11 to 13 minutes" | That yields about 1,500 words; record or dictate, then transcribe raw without tidying. |
| "Retype the flagged sentences" | You rewrite any sentence the checker flags, in your own words. |
| "Try it in 30 seconds" | bin/trace.py runs the bundled example, which scores 100% human. |

## Verification

Confirm the skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/charlie947/voiceprint/main/skill/SKILL.md | head -12
```

The repo also ships a real transcript and the article cut from it at docs/example/article.md and voices/example/transcript.txt; running `python3 bin/trace.py docs/example/article.md voices/example/transcript.txt` reproduces the 100% human result.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| voiceprint | Pass | Pass | Warn |

The single sampled skill passes the Gen Agent Trust Hub and Socket, and warns on Snyk. The repo is prompt files and a small set of Python helpers with no network calls in the skill path, so the risk is low; still, review setup.sh and the bin scripts before running them against your own recordings.

## Limitations

- Snapshot data, verified 2026-12-21: 159 combined installs across 1 indexed listing; 81 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- If you will not record yourself, the skill does nothing for you; it cannot work from model-written text.
- It predicts a detector verdict rather than guaranteeing one, and detectors misfire hardest on non-native English speakers, autistic writers and formulaic genres.
- It is explicitly not a humaniser and not a detection bypass; style rewriting and register-matching were tested and made results worse.

## Related

- [Actionbook - Research Behind Logins and Paywalls](/hermes/skills/catalog/actionbook-skills-setup)
- [Supply Chain Skills - Operations Research Setup](/hermes/skills/catalog/awesome-supply-chain-skills-setup)
- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)
- [Microsoft ResearchStudio - AI Research Copilot Setup](/hermes/skills/catalog/microsoft-researchstudio-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Do not tidy the transcript; the raw wording is the entire point of the method.
- Keep the recording, raw transcript and draft history; provenance beats any detector score.
- Retype flagged sentences yourself instead of running a style rewriter; humaniser prompts made results worse in testing.
- Record 11 to 13 minutes per 1,500 words you want, and dictate into Google Docs voice typing for a free option.
- Run bin/trace.py after every edit so the 85% threshold is checked, not assumed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
