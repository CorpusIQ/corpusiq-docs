---
title: "TapnTell OpenNIW - Immigration Petition Skills Setup"
description: "tapntell-ai/openniw: 0.4K combined installs across 4 listings; open-source AI-assisted NIW, EB-1A, O-1 and I-485 petition prep, not legal advice."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tapntell-ai-openniw-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "immigration", "niw", "petition"]
---

# TapnTell OpenNIW - Setup Guide

**Source:** [tapntell-ai/openniw](https://www.skills.sh/tapntell-ai/openniw) via skills.sh - 0.4K combined installs across 4 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 54 stars, MIT license, `main` branch, last pushed 2026-08-10, one skill per folder under `.agents/skills/` (each with a SKILL.md plus references and Python scripts), 286 files.
**Category:** Immigration petition document preparation (NIW, EB-1A, O-1, I-485), not legal advice
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 7 Pass, 5 Warn, 0 Fail.

tapntell-ai/openniw is OpenNIW, a free, open-source, local-first self-help toolkit for organizing immigration petition materials and producing editable, user-directed drafts: the EB-2 NIW and EB-1A self-petitions, the O-1A petition kit, and the employment-based I-485 that follows. Four Agent Skills ship, one per petition type, and run inside Claude Code, Codex, Cursor or any Agent-Skills tool with no account, no database, no API key and no server; the case lives in a local folder you own. OpenNIW is document-preparation software, not a law firm, and does not provide legal advice.

Each petition skill walks a six-stage workflow from evaluation to the filing package, plus an RFE/NOID response stage, and keeps the work honest with a claim-to-evidence registry, a citation pipeline that argues depth of use rather than prestige, and a frozen frame quoted verbatim across documents. The GitHub repository is HHHHHejia/openniw; skills.sh indexes it as tapntell-ai/openniw.

## Installation

Install all four skills with the cross-agent installer, or manually into Claude Code:

```bash
npx skills add HHHHHejia/openniw
```

```bash
git clone https://github.com/HHHHHejia/openniw
mkdir -p ~/.claude/skills && cp -r openniw/.agents/skills/niw-petition ~/.claude/skills/
```

For Codex and other Agent-Skills tools, copy the same folder into `~/.agents/skills/` instead. The pip companion (`pip install openniw`) serves a localhost-only browser UI over the case folder for form-heavy steps and installs itself the first time a step needs it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| eb1a-petition | 112 | Prepares a complete EB-1A (E11) self-petition package in a local case folder, from free evaluation against all ten criteria to the petition letter, support letters, I-140 guidance and RFE/NOID response. |
| niw-petition | 98 | Prepares a complete EB-2 NIW self-petition package, from free evaluation and the Proposed Endeavor Statement to the petition letter, support letters, official forms and RFE response. |
| o1-petition | 96 | Prepares a complete O-1A extraordinary-ability petition kit, from free evaluation against the eight criteria to the petitioner support letter, consultation opinion and editable hand-off package. |
| i485-adjustment | 85 | Assembles a complete employment-based Form I-485 adjustment-of-status package, from eligibility gating to the document checklist, part-by-part form guidance and post-filing timeline. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Immigration drafting is exactly where a fluent agent fails silently: it will produce plausible prose whether or not the evidence is there. Most of this project is the machinery that stops a plausible narrative from being filed as supported evidence. Every load-bearing claim carries a source, a page-and-paragraph locator, an independent verifier, a measure and a gap, and `openniw registry` lints the table for unsourced claims and filler cells.

For a Hermes agent, OpenNIW is a worked example of evidence discipline applied to a high-stakes domain: the citation pipeline verifies in the citing full text that a citation actually exists (indexes have a roughly five-percent false-positive rate), the frozen frame is quoted verbatim everywhere, and contract tests fail the build when the documented contract and the code drift. The same rules a careful agent should apply anywhere (never invent facts, verify before filing, keep the record of what you checked) are enforced here by tests.

## Usage

| You say | What happens |
|---|---|
| "Evaluate my NIW case" | Loads niw-petition and runs a free evaluation from a Google Scholar profile or CV. |
| "Prepare my O-1 petition" | Loads o1-petition and builds the petitioner support letter, consultation opinion and itinerary. |
| "Help me file my I-485" | Loads i485-adjustment for assembly and completeness only, stopping on any adverse fact. |
| "Harvest citations for my paper" | Runs the OpenAlex citation pipeline with independence screening and full-text verification. |
| "Fill my I-140 form" | Opens the localhost wizard or runs deterministic PDF fill over the official form. |
| "Answer this RFE" | Loads the RFE stage, works the deadline backward and rebuilds the case file if it was filed elsewhere. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/HHHHHejia/openniw/main/.agents/skills/niw-petition/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/HHHHHejia/openniw/main/.agents/skills/i485-adjustment/SKILL.md | head -8
```

After installing, confirm the skills are present in the agent's skills directory and read the SKILL.md frontmatter. Every skill ends with the same caveat: document preparation only, not legal advice.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| eb1a-petition | Pass | Warn | Pass |
| niw-petition | Pass | Pass | Warn |
| o1-petition | Pass | Pass | Warn |
| i485-adjustment | Warn | Pass | Warn |

All four skills were sampled, with 7 Pass, 5 Warn and 0 Fail across the three scanners. The Warn cells sit in eb1a-petition (Socket), niw-petition, o1-petition and i485-adjustment (Snyk), and i485-adjustment (Gen Agent Trust Hub). There are no Fail cells, but re-check the security pages before production use, and note the domain: this is legal-adjacent document preparation, not legal advice.

## Limitations

- Snapshot data, verified 2026-12-31: 391 combined installs across 4 indexed listings; 54 GitHub stars; MIT; last pushed 2026-08-10. Counts drift over time.
- OpenNIW is document-preparation software, not a law firm or a filing service; nothing here is legal advice, and outcomes depend on individual facts and adjudicator discretion.
- The i485-adjustment skill is assembly and completeness only; it deliberately stops on adverse facts (criminal history, overstay, misrepresentation) instead of helping phrase around them.
- The skills.sh index slug is tapntell-ai/openniw while the GitHub repository is HHHHHejia/openniw; the README install command uses the latter.
- The EB-1A, O-1 and I-485 skills are marked beta, built from primary sources and an approved-case dataset rather than from firsthand filings.

## Related

- [Claude for Legal Skills - Anthropic Legal Workflow Suite](/hermes/skills/catalog/claude-for-legal-skills-setup)
- [Lawve AI Legal Skills - Curated Agent Skills for Legal Work](/hermes/skills/catalog/lawve-ai-awesome-legal-skills-setup)
- [Contract Review Skill - Legal Analysis Setup](/hermes/skills/catalog/evolsb-claude-legal-skill-setup)
- [Skala Legal Skills - Startup Legal Skill Suite Setup](/hermes/skills/catalog/skala-io-skala-legal-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review every document and form yourself before filing, and consider a licensed immigration attorney.
- Run the free evaluation first to see whether a petition is worth preparing at all.
- Let `openniw registry` catch unsourced claims before any draft is filed; a table that filler can satisfy is worse than no table.
- Keep the case folder as the single source of truth; STATE.md resumes the session exactly where it left off.
- Treat the localhost companion as an accelerator, not a requirement; the skills fall back to bundled stdlib scripts offline.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
