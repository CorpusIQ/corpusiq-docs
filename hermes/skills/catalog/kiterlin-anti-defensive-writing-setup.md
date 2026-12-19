---
title: "Anti-Defensive Writing - Skill Setup Guide"
description: "kiterlin/anti-defensive-writing: 0.5K combined installs across 1 listing; removes defensive writing and strengthens prose."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kiterlin-anti-defensive-writing-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "academic writing", "prose"]
---

# Anti-Defensive Writing - Setup Guide

**Source:** [kiterlin/anti-defensive-writing](https://www.skills.sh/kiterlin/anti-defensive-writing) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 2,673 stars, MIT license, `main` branch, last pushed 2026-10-17, a root SKILL.md with a mirror at `skill/anti-defensive-writing/SKILL.md` plus installers and examples (22 files).
**Category:** Writing / academic and technical prose
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Anti-Defensive Writing is a single-skill specification that removes defensive writing from drafts and revisions: unnecessary caveats, disclaimers, hedges, apology-like framing and over-explanation, while preserving necessary scope, accuracy and methodological limits. It is aimed at academic and technical prose but applies to any text meant to be clearer, stronger and more direct.

The skill codifies a five-stage rewrite pipeline (diagnose, prune disclaimers, project positive scope, calibrate uncertainty, realign structure) and ships English and Chinese rule sets plus worked examples in examples/.

## Installation

The README carries no `npx skills` line; it installs a single SKILL.md via shell or PowerShell installers. The skills.sh listing command is:

```bash
npx skills add kiterlin/anti-defensive-writing
```

The README's shell installer pipes install.sh into sh and accepts a --dest flag for the target skills directory (for example $HOME/.agents/skills for Codex, $HOME/.codex/skills for legacy Codex, or $HOME/.claude/skills for Claude Code), with --force and --ref flags for updates and version pinning. The manual path downloads the raw SKILL.md directly:

```bash
mkdir -p ~/.agents/skills/anti-defensive-writing
curl -fsSL https://raw.githubusercontent.com/Kiterlin/anti-defensive-writing/main/SKILL.md -o ~/.agents/skills/anti-defensive-writing/SKILL.md
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| anti-defensive-writing | 524 | Remove defensive writing from drafts and revisions while preserving scope, accuracy and methodological limits. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Defensive writing is the default posture of language models asked to be safe, so agent-written prose tends to ship hedges, preemptive apologies and stacked modal qualifiers. This skill gives the agent a concrete, reversible procedure for stripping that posture without overcorrecting into hype.

The important part is the guardrail symmetry: it removes timidity but forbids fabricating evidence, overreaching causality, or dropping limits that matter for ethics, safety and replication. That makes it safe to apply to papers, grant proposals and reports where credibility is the whole point.

For Hermes agents that draft email, documentation or technical write-ups, the skill's positive-scope technique (state what the work does rather than what it does not claim) is a small habit that measurably strengthens the output.

## Usage

| You say | What happens |
|---|---|
| "Revise my abstract to remove hedges" | Removes caveats and preemptive apologies while preserving the evidence. |
| "Strengthen this grant proposal" | Projects positive scope and calibrates uncertainty to observed evidence. |
| "Review my contributions section" | Removes self-undermining modesty without dropping true limits. |
| "Rewrite this rebuttal" | Answers the reviewer with observed evidence, no imaginary weaknesses. |
| "Make this methods section more direct" | Converts negative denials into positive scope definitions. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Kiterlin/anti-defensive-writing/main/SKILL.md | head -12
```

The root SKILL.md and the mirror at skill/anti-defensive-writing/SKILL.md are kept identical; point third-party installers at the directory-format mirror.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| anti-defensive-writing | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. anti-defensive-writing carries a Pass on the Gen Agent Trust Hub and Socket and a Warn on Snyk; no Fail. The installer streams a single SKILL.md and does not clone the repository or execute third-party code beyond the documented shell script.

## Limitations

- Snapshot data, verified 2026-12-18: 524 combined installs across 1 indexed listing; 2,673 GitHub stars; MIT license; last pushed 2026-10-17. Counts drift over time.
- The installer streams only SKILL.md; it does not clone the repo or install the README, scripts, examples or test suite.
- The skill is tuned for academic and technical prose; results on marketing copy or creative writing vary.
- It preserves necessary limits (ethics, legal, safety), so it will not strip everything; that is by design, not a defect.
- anti-defensive-writing carries a Snyk Warn; review the installer before running it.

## Related

- [Proseify - Anti-Prose-Slop Book Writing Setup](/hermes/skills/catalog/proseify-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)
- [Skill Stack - Context Engineering Skills Setup](/hermes/skills/catalog/skill-stack-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use --force to update an existing install and --ref to pin to a specific commit, tag or branch.
- For project-level installs, pass a relative --dest such as ".agents/skills" from the project root.
- Point third-party installers at skill/anti-defensive-writing (the directory-format mirror), not the repository root.
- Keep the guardrails in mind: the skill refuses to fabricate evidence or overreach causality.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
