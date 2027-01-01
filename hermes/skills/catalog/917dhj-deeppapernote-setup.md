---
title: "DeepPaperNote - Research Paper to Obsidian Note Skills Setup"
description: "917dhj/deeppapernote: 2.7K combined installs across 3 listings; turns a dense paper into a linked Obsidian note for Claude Code and other agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/917dhj-deeppapernote-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "research", "obsidian", "papers"]
---

# DeepPaperNote - Setup Guide

**Source:** [917dhj/deeppapernote](https://www.skills.sh/917dhj/deeppapernote) via skills.sh - 2.7K combined installs across 3 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 1,621 stars, MIT license, `main` branch, last pushed 2027-01-01, one skill per folder under `skills/<name>/SKILL.md` (deeppapernote, paper-glossary, research-memory and organize-wiki), 254 files.
**Category:** Academic paper reading and Obsidian knowledge management
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 3 Warn, 0 Fail.

DeepPaperNote turns one dense paper into an Obsidian note worth keeping, and it runs in Claude Code, Codex, Antigravity and any other agent that supports skills. Hand it a title, DOI, arXiv ID, Zotero item or local PDF, and it reads the paper in full, extracts figures and tables, writes an illustrated deep-reading note and links it to the papers already in the vault. Each of ten paper types gets its own reading structure, and a final quality review runs before every save.

Three skills are indexed on skills.sh: the core deeppapernote skill, paper-glossary for reusable term notes, and research-memory for the research directions that tailor each note's takeaways. The README also documents organize-wiki, a fourth in-tree skill that sorts domain folders but is not carried by the skills.sh index.

## Installation

Install by plugin or by the skills CLI. For Claude Code, add the marketplace then install the plugin:

```bash
claude plugin marketplace add 917Dhj/DeepPaperNote
claude plugin install deeppapernote@deeppapernote
```

For Antigravity:

```bash
agy plugin install https://github.com/917Dhj/DeepPaperNote
```

For Codex and other agents, use the skills CLI:

```bash
npx skills add 917Dhj/DeepPaperNote
```

The plugin installs add all four skills at once; the skills CLI lets you choose skills and target agents. Then install the PDF dependency (Python 3.10 or newer required):

```bash
python3 -m pip install PyMuPDF
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deeppapernote | 1,853 | Deep-read one paper and write an illustrated note into the Obsidian vault, linked to prior notes. |
| paper-glossary | 660 | Build reusable glossary term notes from a paper and link them back into the text. |
| research-memory | 164 | Maintain the note of research directions that DeepPaperNote reads to tailor each paper's takeaways. |

No indexed listings fall below the table cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

The hard part of reading papers is rarely the reading; it is turning what was understood into a note that stays useful later. DeepPaperNote makes that conversion repeatable: it finds the source, matches figures to text, copies numbers from the paper, traces the method, and saves the result into an Obsidian vault with structured frontmatter. For a Hermes agent that serves researchers, this means a paper request becomes a durable, queryable page rather than a chat summary that evaporates. The grounding rules matter for trust: every conclusion traces back to the paper, missing data is stated rather than guessed, and if the full text cannot be read the skill refuses to fabricate a note. The companion skills close the loop by keeping the glossary consistent and the takeaways aligned to the user's own research directions, so the vault compounds with each paper.

## Usage

| You say | What happens |
|---|---|
| "Generate a deep-reading note for this paper" | Loads deeppapernote, reads the paper in full and saves a linked note. |
| "Turn this PDF into an Obsidian note" | Resolves the PDF, extracts figures and writes the note into the vault. |
| "Build my research memory" | Loads research-memory to record the user's research directions. |
| "Build glossary notes for this paper" | Loads paper-glossary to create reusable term notes and link them in. |
| "Organize my paper library" | Loads organize-wiki to sort domain folders and fix domain tags. |
| "Check DeepPaperNote's environment" | Diagnoses Python, PyMuPDF and optional Zotero and OCR setup. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/917dhj/deeppapernote/main/skills/deeppapernote/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/917dhj/deeppapernote/main/skills/paper-glossary/SKILL.md | head -8
```

After installing, ask the agent to check the environment and confirm the skills directory shows the installed skills.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deeppapernote | Pass | Pass | Warn |
| paper-glossary | Pass | Pass | Warn |
| research-memory | Pass | Pass | Warn |

The sample covers all 3 indexed listings, with 6 Pass, 3 Warn and 0 Fail across the three scanners. The three Warn cells are all Snyk on deeppapernote, paper-glossary and research-memory, so review the flagged dependencies before using them on sensitive papers.

## Limitations

- Snapshot data, verified 2027-01-01: 2,677 combined installs across 3 indexed listings; 1,621 GitHub stars; MIT; last pushed 2027-01-01. Counts drift over time.
- The repository carries a fourth skill, organize-wiki, that the skills.sh index does not list.
- The full pipeline needs Python 3.10 or newer plus PyMuPDF; OCR for scanned PDFs needs Tesseract and pytesseract.
- Intermediate files under `~/.deeppapernote/runs/` are not cleaned up automatically and can accumulate.
- The pushed date of 2027-01-01 reflects a UTC timestamp on the snapshot day and should be read as current-day activity.

## Related

- [memoria-vault - Multi-Agent Research OS for Obsidian](/hermes/skills/catalog/memoria-vault-setup)
- [Second Brain - Obsidian Vault Maintained by Agents Setup](/hermes/skills/catalog/second-brain-setup)
- [Claude Obsidian - Self-Organizing Second Brain Setup](/hermes/skills/catalog/claude-obsidian-setup)
- [Karpathy LLM Wiki - Knowledge Base Skill Setup](/hermes/skills/catalog/karpathy-llm-wiki-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install just deeppapernote first; the other skills are optional companions that pay off once the vault has a few notes.
- Set the Semantic Scholar API key when titles are hard to resolve, and let Zotero supply the PDF automatically.
- Confirm notes are saved to the vault (not the workspace) on first use, since the choice is remembered.
- Regenerating a note preserves its My Notes section, so personal annotations survive updates.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
