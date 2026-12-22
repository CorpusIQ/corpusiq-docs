---
title: "Management Consulting Plugin - Engagement Skills Setup"
description: "anotb/management-consulting-plugin: 1.0K combined installs across 16 listings; consulting skills for strategy, operations and transformation projects."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/anotb-management-consulting-plugin-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "consulting", "strategy", "management consulting"]
---

# Management Consulting Plugin - Setup Guide

**Source:** [anotb/management-consulting-plugin](https://www.skills.sh/anotb/management-consulting-plugin) via skills.sh - 1.0K combined installs across 16 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 78 stars, MIT license, `main` branch, last pushed 2026-12-18, 16 skill directories under `skills/<name>/SKILL.md` plus a single-skill dispatcher bundle and plugin manifests (55 files).
**Category:** Management consulting / business strategy
**Quality Tier:** 🟡 Yellow. 16 of 16 sampled skills, 3 scanners each: 41 Pass, 7 Warn, 0 Fail.

The Management Consulting Plugin packages the consulting engagement lifecycle into 16 skills, from problem structuring and proposal development through delivery, implementation and closeout. It is published for Anthropic's plugin directory, OpenAI's Plugin Directory and the Agent Skills open standard, and the same source works with Claude, Claude Code, Cowork, ChatGPT, Codex, Gemini CLI and other compatible agents.

Each skill is instruction and reference files only, with no MCP servers, hooks or agents and nothing sent anywhere. A `writing-style` skill enforces direct, evidence-backed consulting prose, and a `client-deliverables` skill covers reports, decision memos and executive presentations (with an optional waterfall helper that runs only when explicitly requested). The README is explicit that everything should be reviewed by someone who knows the client context before it goes near a client.

## Installation

Skills CLI (works across Claude Code, Codex, Cursor, Gemini CLI and other supported agents):

```bash
npx skills add anotb/management-consulting-plugin
```

Claude Code plugin:

```bash
claude plugin marketplace add anotb/management-consulting-plugin
claude plugin install management-consulting@anotb-management-consulting-plugin
```

Claude Desktop: download the `management-consulting.skill` bundle from the latest release and upload it in Customize > Skills. To get individual slash commands per skill, clone into the skills directory instead:

```bash
git clone https://github.com/anotb/management-consulting-plugin.git ~/.claude/skills/management-consulting
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| client-deliverables | 73 | Consulting reports, decision memos and executive presentations, including storylines, exhibits and slide design. |
| proposal-development | 72 | RFP responses, proposals, statements of work, value propositions and pitch decks. |
| financial-modeling | 71 | Auditable financial models and business cases: cash flow, NPV, IRR, TCO and sensitivity analysis. |
| strategic-analysis | 69 | Structure an ambiguous decision, test competing explanations and recommend a course using evidence. |
| process-excellence | 68 | Diagnose and improve processes with flow analysis, Lean, Six Sigma and statistical methods. |
| engagement-pricing | 68 | Price engagements and evaluate delivery economics: fee models, rate cards, margins and payment schedules. |
| org-design | 65 | Organizational structures, operating models, role architectures and transitions. |
| due-diligence | 65 | Commercial, operational, financial and technology diligence for acquisition, investment and partnership decisions. |
| writing-style | 64 | Write and edit consulting analysis with direct language, proportional detail and explicit evidence. |
| project-governance | 63 | Engagement governance: decision rights, steering committees, RACI, risk registers and stage gates. |
| engagement-setup | 63 | Launch an engagement with a kickoff, discovery plan and stakeholder assessment. |
| workshop-facilitation | 60 | Design and facilitate strategy workshops, offsites and discovery sessions. |
| implementation-planning | 58 | Turn a recommendation into a sequenced roadmap with workstreams, dependencies and rollout gates. |
| change-management | 57 | Diagnose adoption barriers and design change, stakeholder engagement and training. |
| project-closeout | 56 | Close or transition an engagement through acceptance, handover and lessons learned. |
| thought-leadership | 53 | Evidence-backed points of view, white papers, case studies and industry briefs. |

No indexed listings fall below the threshold; all 16 appear above.

## Why This Matters for Hermes Agents

Consulting engagements repeat the same mechanics across clients: scoping, analysis, strategy, delivery and commercials. Encoding those mechanics as skills lets an agent spend its effort on client context and judgment instead of re-deriving the structure each time, which is exactly the argument for agent skills in any repeatable professional domain.

Two design choices stand out. The cross-skill routing is explicit: `strategic-analysis` defers execution to `implementation-planning`, and `proposal-development` defers reports to `client-deliverables`, so each skill stays narrow and names its neighbors. And the `writing-style` skill treats content integrity as a hard rule: distinguish observed results from forecasts, connect recommendations to evidence, and impose no fixed word, framework or slide counts.

For builders, the packaging is a useful reference: one source tree ships to Anthropic's directory, OpenAI's directory, a Skills CLI install, and a single-skill dispatcher bundle for Claude Desktop, all from the same files.

## Usage

| You say | What happens |
|---|---|
| "Structure this business problem" | `strategic-analysis` frames the decision and tests competing explanations. |
| "Turn this recommendation into an implementation plan" | `implementation-planning` sequences workstreams, owners, milestones and risks. |
| "Build an executive-ready storyline from these findings" | `client-deliverables` produces the report or deck narrative with exhibits. |
| "Price this engagement" | `engagement-pricing` builds fee models, rate cards and the commercial section. |
| "Run due diligence on this target" | `due-diligence` assesses commercial, financial and integration claims. |
| "Draft a proposal for this RFP" | `proposal-development` writes the proposal, SOW and pitch deck. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/anotb/management-consulting-plugin/main/skills/strategic-analysis/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/anotb/management-consulting-plugin/main/skills/financial-modeling/SKILL.md | head -12
```

After installing the plugin, invoke a skill directly in Claude Code with `/management-consulting:strategic-analysis` to confirm it loads, and restart the session if skills do not appear.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| client-deliverables | Pass | Pass | Pass |
| proposal-development | Pass | Pass | Warn |
| financial-modeling | Pass | Pass | Warn |
| strategic-analysis | Pass | Pass | Warn |
| process-excellence | Pass | Pass | Pass |
| engagement-pricing | Pass | Pass | Warn |
| org-design | Pass | Pass | Pass |
| due-diligence | Pass | Pass | Warn |
| writing-style | Pass | Pass | Pass |
| project-governance | Pass | Pass | Pass |
| engagement-setup | Pass | Pass | Warn |
| workshop-facilitation | Pass | Pass | Pass |
| implementation-planning | Pass | Pass | Pass |
| change-management | Pass | Pass | Pass |
| project-closeout | Pass | Pass | Pass |
| thought-leadership | Pass | Pass | Warn |

The sample covers all 16 indexed listings, with 41 Pass, 7 Warn and 0 Fail. There are no Fails; the seven Warns sit on Snyk across the analytics-heavy skills. The plugin is instruction and reference files only, sends no data anywhere, and collects nothing; the optional PowerPoint waterfall helper is the one thing that runs locally.

## Limitations

- Snapshot data, verified 2026-12-21: 1,025 combined installs across 16 indexed listings; 78 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The plugin produces structured consulting outputs that should always be reviewed by someone who knows the client context before they reach a client.
- The optional editable PowerPoint bridge chart helper needs a caller-supplied PptxGenJS installation and Node; other presentation tools can produce the same exhibits.
- File creation uses the host's tools; in Claude, enable "Code execution and file creation" in Settings > Capabilities.
- Skills impose no fixed word, paragraph, framework or slide counts; output length follows the prompt, audience and task.

## Related

- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [StyleSeed Skills - Design Method Engine Setup](/hermes/skills/catalog/bitjaru-styleseed-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Name the skill or task directly if it does not auto-activate, or run it as `/management-consulting:strategic-analysis` in Claude Code.
- Include the evidence you have and state the audience and constraints up front; the skills fill gaps explicitly.
- Start with the decision or artifact you need rather than the framework; the skills pick the methods that fit the evidence.
- Use the git-clone install when you want individual slash commands per skill instead of the single dispatcher bundle.
- Preserve client templates and agreed scope; the skills are designed to respect both.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
