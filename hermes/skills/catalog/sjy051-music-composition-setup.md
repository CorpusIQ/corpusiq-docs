---
title: "Music Composition - Agent Skill for Songwriting Setup"
description: "sjy051/music-composition: 0.6K combined installs across 1 listing; turns vague requests into chords, melody, form and arrangement decisions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sjy051-music-composition-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "music", "songwriting", "composition"]
---

# Music Composition - Setup Guide

**Source:** [sjy051/music-composition](https://www.skills.sh/sjy051/music-composition) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 123 stars, NOASSERTION license (GitHub metadata; the repo ships a LICENSE.md declaring a split license, docs under CC BY 4.0 and code under MIT), `main` branch, last pushed 2026-04-28, a root SKILL.md with `references/` and `assets/` trees, 137 files.
**Category:** Music composition / songwriting knowledge and workflow
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Music Composition (sjy051/music-composition) is a modular knowledge and workflow skill for an AI music-composition assistant. It turns vague creative requests such as "make the chorus hit harder" or "give me a darker K-pop bridge" into concrete decisions: chords, melody shapes, grooves, forms, arrangement moves, diagnostic feedback and research workflows.

The skill follows the open Agent Skills standard, a SKILL.md plus YAML frontmatter, so it runs on any harness that reads that format, including Claude and OpenAI tool-skills. A `references/` tree spans 24+ genres, harmony, melody, orchestration, instrument idiom, songwriting and research, with a navigation map that tells the agent which one to three files to load for a given request.

## Installation

Install via the skills CLI (requires Node.js):

```bash
npx skills add SJY051/music-composition
```

This installs to the current project's agent directory, such as `.claude/skills/`. Add `-g` for a global install, or `--all -y` to skip prompts. For a manual install, clone the repository and point your agent at it:

```bash
git clone https://github.com/SJY051/music-composition.git
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| music-composition | 567 | Turn vague creative requests into chords, melody, form, groove, arrangement and research decisions. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Composition is framed as decision-making, not rule-following: music theory is a map of possible effects rather than a list of commandments, and the skill pushes the agent to give playable, concrete output such as chord charts, scale-degree melodies and voicing suggestions. That stance is what makes it useful to an agent, which otherwise tends to answer creative prompts with vague adjectives.

The loading discipline is worth copying. The skill starts at SKILL.md, routes through a navigation reference, and loads only the most relevant one to three files, which keeps context small even though the full reference tree is large. The same pattern applies to any domain where a deep knowledge base would otherwise overflow the window.

The repository also ships benchmark evidence rather than claims: in a blind evaluation the skill version won 6 of 8 composition prompts, and a native lazy-loading run showed the model citing values that exist only deep inside a genre reference, proof the content is actually read.

## Usage

| You say | What happens |
|---|---|
| "Give me a sad but not cliche progression" | Loads functional and modal harmony plus the progressions catalog and returns a concrete chart. |
| "The chorus does not hit" | Loads diagnostic checklists, hooks-and-memorability and energy-and-dynamics references. |
| "Make this more playable on guitar" | Loads the guitar instrument-idiom reference and adjusts voicing and arrangement. |
| "Brainstorm three directions" | Loads the musical-brainstorming workflow and its prompt cards. |
| "Find current J-pop references" | Loads web trend research and reference-track digging and treats it as a research task. |
| "Use my playlist as a reference" | Loads listening-context and trend matrices to mine the playlist for craft variables. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sjy051/music-composition/main/SKILL.md | head -12
```

The skill's SKILL.md sits at the repository root, with references under `references/` and the regression checker at `scripts/music_theory_sanity_check.py`. Run `python scripts/music_theory_sanity_check.py` after a manual clone to confirm the internal links and known theory checks pass.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| music-composition | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 1 Warn and 0 Fail; the one flag is a Snyk Warn. The skill is a knowledge and reference layer with one small Python checker rather than shipped dependencies, so the risk is low, but re-check the page before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 567 combined installs across 1 indexed listing; 123 GitHub stars; NOASSERTION; last pushed 2026-04-28. Counts drift over time.
- GitHub metadata reports NOASSERTION, but the repository ships a LICENSE.md declaring a split license: documents under CC BY 4.0, code in `scripts/` under MIT.
- The skill is not a DAW, audio engine, MIDI generator, transcription engine, or legal service.
- Current genre trends, charts and platform norms are snapshot-flagged and require active web research to stay current.
- Culturally specific traditions are starter references, not a substitute for practitioner collaboration.

## Related

- [Brag - Launch Video Skill for Agents](/hermes/skills/catalog/brag-launch-video-setup)
- [I Have ADHD Skill - Action-First Output Setup](/hermes/skills/catalog/i-have-adhd-setup)
- [MiniMax Music 3 - Music Caption Rewriter Skill Setup](/hermes/skills/catalog/minimax-music3-setup)
- [Nia Skill - Code and Docs Indexing Setup](/hermes/skills/catalog/nozomio-nia-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start at SKILL.md, then use `references/00-navigation.md` to pick the smallest useful file set, usually one to three files.
- Translate an artist or song reference into craft variables such as tempo, groove, density and instrumentation instead of imitating protected expression.
- Treat current trends and chart data as research tasks and verify against live sources, not the static genre files.
- Run `scripts/music_theory_sanity_check.py` before changing the repository, as the maintenance guide requires.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
