---
title: "SVG Diagram - House-Style Diagram Skill Setup"
description: "bybit-exchange/svg-diagram: 0.6K combined installs across 1 listing; hand-placed SVG architecture diagrams with a linted house style."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bybit-exchange-svg-diagram-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "svg", "diagrams", "architecture"]
---

# SVG Diagram - Setup Guide

**Source:** [bybit-exchange/svg-diagram](https://www.skills.sh/bybit-exchange/svg-diagram) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 701 stars, MIT license, `main` branch, last pushed 2026-09-03, SKILL.md at the repo root with a zero-dependency linter under `tools/svg-lint/`.
**Category:** SVG diagramming skill
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

`bybit-exchange/svg-diagram` encodes a house style for hand-written SVG diagrams: the layout arithmetic, a five-triple colour system, a mandatory font stack, and text escaping rules. It covers architecture, flowchart, sequence, data-flow and lifecycle diagrams as placed (not auto-laid-out) SVG.

The repo also ships `svg-lint`, a zero-dependency Node linter that reads the finished SVG and reports what the house style forbids. The README advertises it as 12 checks, and the linter itself has no package dependencies.

## Installation

Install with the skills CLI:

```bash
npx skills add bybit-exchange/svg-diagram -g
```

Drop `-g` to install into the current project instead. The README also offers a paste-to-agent prompt: "Install the svg-diagram skill from https://github.com/bybit-exchange/svg-diagram for me by running: npx skills add bybit-exchange/svg-diagram -g".

`SKILL.md` sits at the repo root, so the install copies the skill text plus `svg-lint`. To take only the skill text (and give up the linter):

```bash
mkdir -p ~/.claude/skills/svg-diagram
curl -fsSL https://raw.githubusercontent.com/bybit-exchange/svg-diagram/main/SKILL.md \
  -o ~/.claude/skills/svg-diagram/SKILL.md
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| svg-diagram | 641 | Hand-placed architecture, flowchart, sequence, data-flow and lifecycle diagrams in one linted house style, with a zero-dependency linter that checks the finished file. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents are bad at diagrams by default: they emit auto-laid-out or broken SVG with wrong colours, clipped text and unescaped characters. This skill pins the exact arithmetic (box height from font size, baseline offset, arrow clearance) so an agent places every element deliberately, and it ships a linter that proves the result complies.

The linter reads the finished SVG rather than an intermediate format, reports the value it found against the value it should hold, and exits clean only on zero errors and zero warnings. Output is plain SVG with no runtime or JavaScript, so it renders in a README, a docs site, a PDF and a terminal preview.

For builders, the repo is a worked example of turning a visual style into enforceable rules: ten gallery diagrams all drawn under the skill and all lint clean.

## Usage

| You say | What happens |
|---|---|
| "Draw an architecture diagram of this service" | The agent produces a house-style SVG with correct layout, colours and fonts. |
| "Lint this diagram" | svg-lint reports findings with a repair line per issue, e.g. the value found and the value it should hold. |
| "Make a sequence diagram of the lint gate" | The agent draws a sequence diagram, including a self-call that curves back to its lifeline. |
| "Add a flowchart for the authoring loop" | The agent draws a workflow diagram with a failure branch returning to an earlier step. |
| "Check my SVG for escaping and clipping" | The 12 checks cover XML escaping, viewBox clipping, font stack, box height and more. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/bybit-exchange/svg-diagram/main/SKILL.md | head -12
```

The linter is plain Node with no install step; run it against a diagram from wherever the skill landed:

```bash
node ~/.claude/skills/svg-diagram/tools/svg-lint/bin/svg-lint.mjs diagram.svg --json
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| svg-diagram | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. The single skill clears all three scanners (Pass across the board).

## Limitations

- Snapshot data, verified 2026-12-16: 641 combined installs across 1 indexed listing; 701 GitHub stars; MIT license; last pushed 2026-09-03. Counts drift over time.
- Single skill only; the repo holds one SKILL.md and its linter, nothing more.
- svg-lint is a maintainer tool run by hand; nothing invokes it automatically, so run it before handing a diagram over.
- Installing only the SKILL.md text works but gives up the linter, which is the part that proves compliance.
- A warning is a failure in the linter's exit semantics: zero errors and zero warnings is the only pass.

## Related

- [drawio-ai-kit - Draw.io Diagrams for Agents Setup](/hermes/skills/catalog/sparklabx-drawio-ai-kit-setup)
- [Eraser Diagram Skills - Architecture Diagrams for Agents](/hermes/skills/catalog/eraserlabs-eraser-io-setup)
- [Archify - Interactive Architecture Diagram Skill Setup](/hermes/skills/catalog/archify-setup)
- [AWS Architecture Diagram Skill - Draw.io Diagram Setup](/hermes/skills/catalog/aws-architecture-diagram-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `-g` so the skill lands in every detected agent's skill directory at once.
- Run `svg-lint --json` in CI or before commit so diagrams ship lint-clean.
- Keep the mandatory font stack (including Noto Sans CJK SC) so CJK labels do not render as tofu on Linux.
- Escape `&`, `<`, `>`, `"` and `'` before concatenating database or API content into the file.
- The skill's description is the trigger: if the agent does not load it on its own, the description needs work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
