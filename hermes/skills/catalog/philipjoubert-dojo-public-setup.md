---
title: "Dojo Skills - Expert Advisor Persona Panel Setup"
description: "philipjoubert/dojo-public: 1.5K combined installs across 44 listings; a panel of expert advisor personas that answer in each founder's voice."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/philipjoubert-dojo-public-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "advisor", "personas", "strategy", "founder mode"]
---

# Dojo - Setup Guide

**Source:** [philipjoubert/dojo-public](https://www.skills.sh/philipjoubert/dojo-public) via skills.sh - 1.5K combined installs across 44 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 42 stars, MIT license (per README and LICENSE file), `main` branch, last pushed 2026-04-27, 43 persona skills at `dojo/personas/<name>/SKILL.md` with per-persona topic files, plus a Next.js dojo-builder.
**Category:** Advisory / expert personas (founder mode)
**Quality Tier:** 🟡 Yellow. 20 of 44 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

Dojo is a panel of expert advisors loaded into an agent. Each persona is a structured digest of one real founder, operator, investor, writer or strategist: their core beliefs, reasoning moves, rules, frameworks and real voice samples. You pick the experts you want, install them, and ask in plain language; a router routes the question to the right expert or experts.

The roster spans 43 experts across five domains: Operators (Steve Jobs, Jeff Bezos, Andy Grove, Jensen Huang and others), Investors (Paul Graham, Peter Thiel, Naval Ravikant, Ben Horowitz, Marc Andreessen), Marketing (David Ogilvy, Al Ries, April Dunford, Rob Fitzpatrick and others), Thinking (Charlie Munger, Annie Duke, Richard Feynman, Nassim Taleb and others) and Craft (William Zinsser). Questions are classified by mode, so pointed questions stay light while strategic questions load the heavy frameworks.

## Installation

The repo README documents installs with the skills CLI. List what is available:

```bash
npx --yes skills add philipjoubert/dojo-public --list
```

Install one expert globally:

```bash
npx --yes skills add philipjoubert/dojo-public \
  --skill dojo-david-deutsch \
  --global \
  --copy
```

Install a domain pack (decide / build / sell / say / fund):

```bash
npx --yes skills add philipjoubert/dojo-public \
  --skill dojo-decide \
  --global \
  --copy
```

Install every Dojo pack:

```bash
npx --yes skills add philipjoubert/dojo-public \
  --skill '*' \
  --global \
  --copy
```

Add `--agent claude-code`, `--agent codex` or another supported agent to target a specific install location. You can also browse and generate a command at superdojo.xyz.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dojo-steve-jobs | 48 | Steve Jobs advisor persona (product, design, hiring, positioning). |
| dojo-jeff-bezos | 45 | Jeff Bezos advisor persona (strategy, org design, product, decision-making). |
| dojo-april-dunford | 44 | April Dunford advisor persona (positioning, sales, strategy). |
| dojo-elon-musk | 43 | Elon Musk advisor persona (engineering, decision-making, hiring). |
| dojo-david-ogilvy | 43 | David Ogilvy advisor persona (copywriting, positioning, PR and comms, design). |
| dojo-peter-thiel | 40 | Peter Thiel advisor persona (strategy, decision-making, sales, mental models). |
| dojo-eliyahu-goldratt | 40 | Eliyahu Goldratt advisor persona (engineering, decision-making, strategy). |
| dojo-annie-duke | 40 | Annie Duke advisor persona (decision-making, mental models, strategy). |
| dojo-toby-lutke | 39 | Tobi Lutke advisor persona (culture, org design, product, mental models). |
| dojo-lulu-cheng | 39 | Lulu Cheng advisor persona (PR and comms, positioning, career). |
| dojo-elena-verna | 39 | Elena Verna advisor persona (growth, product, pricing, sales). |
| dojo-al-ries | 39 | Al Ries advisor persona (positioning, strategy, mental models). |
| dojo-rob-fitzpatrick | 38 | Rob Fitzpatrick advisor persona (product, sales, positioning, strategy). |
| dojo-brian-chesky | 38 | Brian Chesky advisor persona (hiring, culture, org design, design). |
| dojo-andy-grove | 38 | Andy Grove advisor persona (org design, hiring, decision-making, strategy). |
| dojo-william-zinsser | 37 | William Zinsser advisor persona (writing, mental models, PR and comms). |
| dojo-paul-graham | 37 | Paul Graham advisor persona (strategy, fundraising, growth, product). |
| dojo-harry-dry | 37 | Harry Dry advisor persona (copywriting, positioning, design). |
| dojo-eugene-schwartz | 37 | Eugene Schwartz advisor persona (copywriting, positioning). |
| dojo-charlie-munger | 37 | Charlie Munger advisor persona (mental models, decision-making, wealth). |

The remaining 24 indexed listings range from 1 to 36 installs.

## Why This Matters for Hermes Agents

Most agent "advice" skills are prompt libraries that tell an agent what to say. Dojo is different: each persona is built from a real corpus, so the expert does not quote the source back at you, it thinks in the source's frameworks, speaks in their voice, and pushes back on a bad question. Questions are classified by mode and only the relevant framework files load, which keeps context small.

For a builder, this is a panel you can summon without a consultant on retainer: ask Bezos about a PR-FAQ, Lulu about a hit piece, Shane about a job decision, or April about positioning. Multiple experts answer in separate sections and can disagree, and the contradictions are the point rather than a bug.

The corpus-acquisition pipeline is also public: scripts for fetching YouTube, articles, podcast transcripts and book transcripts live in the repo, so you can build your own persona with the same ten-phase process documented in DOJO-PERSONA-PROCESS.md.

## Usage

| You say | What happens |
|---|---|
| "ask dojo: how should I respond to this hit piece?" | The router picks Lulu Cheng and answers in her voice. |
| "What would Bezos say about this?" | Bezos answers explicitly on strategy, org design or product. |
| "Ask Shane and Marc about this" | Two experts answer in separate sections, each in their own voice. |
| "Critique this positioning" | April Dunford reviews positioning and differentiation. |
| "Should I take this job?" | Shane Parrish walks the decision with mental models. |
| "Help me write a direct-response page" | David Ogilvy or Harry Dry advises on copy and layout. |

## Verification

Confirm persona skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/philipjoubert/dojo-public/main/dojo/personas/steve-jobs/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/philipjoubert/dojo-public/main/dojo/personas/jeff-bezos/SKILL.md | head -12
```

After installing, ask a routed question ("ask dojo: ...") and confirm the response names the expert the router selected rather than blending voices.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dojo-steve-jobs | Pass | Pass | Pass |
| dojo-jeff-bezos | Pass | Pass | Pass |
| dojo-april-dunford | Pass | Pass | Pass |
| dojo-elon-musk | Pass | Pass | Pass |
| dojo-david-ogilvy | Pass | Pass | Pass |
| dojo-peter-thiel | Pass | Pass | Pass |
| dojo-eliyahu-goldratt | Pass | Pass | Pass |
| dojo-annie-duke | Pass | Pass | Pass |
| dojo-toby-lutke | Pass | Pass | Pass |
| dojo-lulu-cheng | Pass | Pass | Pass |
| dojo-elena-verna | Pass | Pass | Pass |
| dojo-al-ries | Pass | Pass | Pass |
| dojo-rob-fitzpatrick | Pass | Pass | Pass |
| dojo-brian-chesky | Pass | Pass | Pass |
| dojo-andy-grove | Pass | Pass | Pass |
| dojo-william-zinsser | Pass | Pass | Pass |
| dojo-paul-graham | Pass | Pass | Pass |
| dojo-harry-dry | Pass | Pass | Pass |
| dojo-eugene-schwartz | Pass | Pass | Pass |
| dojo-charlie-munger | Pass | Pass | Pass |

The sample covers 20 of 44 indexed listings: 60 Pass, 0 Warn and 0 Fail verdicts. Every sampled persona carries a clean Pass on all three scanners; the remaining 24 listings are unscored.

## Limitations

- Snapshot data, verified 2026-12-20: 1,544 combined installs across 44 indexed listings; 42 GitHub stars; MIT license (README and LICENSE file; the GitHub API reports NOASSERTION); last pushed 2026-04-27. Counts drift over time.
- The GitHub API reports NOASSERTION for the license while the README and the LICENSE file state MIT; treat the code as MIT but note the metadata gap.
- The persona voice samples, quotes and examples are excerpts from copyrighted works used for transformative skill construction with attribution; reusing them outside the skill's purpose may require checking the source.
- Security verdicts cover only 20 of the 44 indexed listings; the rest are unscored.
- The single-listing dojo-thinking persona (1 install) and the long tail below 37 installs are not shown in the table above.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use "ask dojo: ..." for topical questions and let the router pick; use "Ask <name> about ..." to target one expert explicitly.
- Ask multiple experts together ("Ask Shane and Marc about ...") when you want disagreeing perspectives instead of a blended answer.
- Install per-expert with `--skill <name>` to keep the panel small and the context window predictable.
- Treat the voice samples as quoted source material; they are real prose from the expert's own writing, not paraphrased filler.
- To build your own persona, copy `scripts/.env.example` to `scripts/.env`, add keys, and follow DOJO-PERSONA-PROCESS.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
