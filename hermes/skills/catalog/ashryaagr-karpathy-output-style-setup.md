---
title: "Karpathy Output Style - Clear Explain Skills Setup"
description: "ashryaagr/karpathy-output-style: 0.4K combined installs across 4 listings; skills for clear writing, diagrams, interactive HTML and explainer videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ashryaagr-karpathy-output-style-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "diagrams", "explainer video", "asd-ste100"]
---

# Karpathy Output Style - Setup Guide

**Source:** [ashryaagr/karpathy-output-style](https://www.skills.sh/ashryaagr/karpathy-output-style) via skills.sh - 0.4K combined installs across 4 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 58 stars, NOASSERTION license (a LICENSE file states MIT), `main` branch, last pushed 2026-10-02, four skills under `skills/<name>/SKILL.md` with references and a narration helper, 48 files.
**Category:** Output clarity and explanation (clear writing, diagrams, interactive HTML, explainer videos)
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

ashryaagr/karpathy-output-style packages Andrej Karpathy's "clear writing, diagrams, interactive HTML, bespoke explainer videos" suggestion as four short, reusable skills. Each skill follows a small workflow: understand the question, create the artifact, inspect it, and return it.

The skills need no hosted application; they are reusable prompts plus a small narration helper. The writing skill defaults to about 80 percent of the way to ASD-STE100 simplified technical English, the diagram skill produces editable Excalidraw files, and the video skill renders a narrated explainer with ElevenLabs audio.

## Installation

Install the skills.sh listing with the skills CLI:

```bash
npx skills add ashryaagr/karpathy-output-style
```

The README carries no `npx skills add` command; it documents cloning the repository and installing as a Codex or Claude Code plugin:

```bash
git clone https://github.com/ashryaagr/karpathy-output-style.git
codex plugin marketplace add ashryaagr/karpathy-output-style
codex plugin add karpathy-output-style@karpathy-output-style
```

For Claude Code, run `claude plugin marketplace add ashryaagr/karpathy-output-style` then `claude plugin install karpathy-output-style@karpathy-output-style`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| clear-writing | 107 | Write or revise explanations in concise English inspired by Karpathy's ASD-STE100 suggestion. |
| explainer-videos | 106 | Create a narrated explainer video with 3Blue1Brown-inspired visual reasoning and ElevenLabs audio. |
| explain-diagram | 104 | Explain a system, concept or workflow as an editable Excalidraw diagram. |
| explain-webpage | 103 | Explain a topic through a focused interactive HTML page with examples and controls. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Model output is often correct but hard to read. This suite gives a Hermes agent four escalating formats, prose, diagram, interactive page and video, so it can pick the right one for the audience instead of dumping a wall of text.

The writing skill is a style choice (short sentences, consistent terms, direct verbs) rather than a measured compliance score, which matters for builders who want clearer output without pretending it is certified.

Everything is local-first: the diagram skill can emit a native .excalidraw file for local-only output, and the sample runner generates diffusion-model examples without loading an API key into a prompt.

## Usage

| You say | What happens |
|---|---|
| "Explain diffusion models in clear English" | Loads clear-writing and rewrites the explanation in short, consistent sentences. |
| "Draw the training and generation workflows" | Loads explain-diagram and produces an editable Excalidraw diagram. |
| "Let me change the noise level and see the change" | Loads explain-webpage and builds an interactive HTML page with controls. |
| "Make a visual explainer of iterative denoising" | Loads explainer-videos and renders a narrated video with ElevenLabs audio. |
| "Write this in ASD-STE100 style" | Loads clear-writing and applies the STE-inspired default, about 80 percent of the standard. |
| "Generate all four formats for this topic" | Runs the sample runner with --all and the selected host. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ashryaagr/karpathy-output-style/main/skills/clear-writing/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ashryaagr/karpathy-output-style/main/skills/explainer-videos/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| clear-writing | Pass | Pass | Pass |
| explainer-videos | Pass | Pass | Pass |
| explain-diagram | Pass | Pass | Pass |
| explain-webpage | Pass | Pass | Pass |

The sample covers all 4 indexed listings with 12 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2027-01-02: 420 combined installs across 4 indexed listings; 58 GitHub stars; NOASSERTION (a LICENSE file states MIT); last pushed 2026-10-02. Counts drift over time.
- GitHub reports NOASSERTION while the repo ships a LICENSE file and the README states MIT; treat it as MIT for the project's code and prompts.
- Narrated video needs an ElevenLabs API key and credits, and the diagram skill connects to Excalidraw's remote MCP server.
- The writing skill is a style choice, not a measured ASD-STE100 conformity score.
- The tweet image referenced by the writing reference remains third-party material excluded from the project license.

## Related

- [ASD-STE100 Skill - Simplified Technical English](/hermes/skills/catalog/asd-ste100-skill-setup)
- [Woosal1337 Blog - ASD-STE100 Writing Skills Setup](/hermes/skills/catalog/woosal1337-blog-setup)
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)
- [Humanizer - Anti-AI-Slop Text Humanizer Setup Guide](/hermes/skills/catalog/humanizer-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the format, not the skill name: prose, diagram, page or video each maps to one skill.
- Use the file workflow when local-only output is required; remote diagram content goes to Excalidraw.
- Add --dry-run to the narration helper to check inputs without spending credits.
- Keep your .env outside the plugin cache so updates do not remove it.
- Strict ASD-STE100 drafts still need the official rules and dictionary; this package does not certify compliance.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
