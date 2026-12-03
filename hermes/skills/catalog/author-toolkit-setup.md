---
title: "Author Toolkit - Fiction and Nonfiction Writing Setup"
description: "rhavekost/author-toolkit: 4.2K combined installs across 6 indexed listings, a Claude Code plugin with fiction and narrative nonfiction writing skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/author-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "fiction writing", "prose editing", "story structure"]
---

# Author Toolkit - Setup Guide

**Source:** [rhavekost/author-toolkit](https://www.skills.sh/rhavekost/author-toolkit) via skills.sh - 4.2K combined installs across 6 indexed listings; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [rhavekost/author-toolkit](https://github.com/rhavekost/author-toolkit), 27 stars, MIT per the LICENSE file (GitHub metadata reports NOASSERTION), branch main, last pushed 2026-10-28, not archived. The six skills ship as SKILL.md files under skills/.

**Category:** Creative writing - a Claude Code plugin with skills for fiction and narrative nonfiction authors

**Quality Tier:** 🟢 Green. 6 of 6 skills sampled: 18 Pass, 0 Warn, 0 Fail verdicts across the three scanners.

Author Toolkit by rhavekost is a Claude Code plugin of six skills for fiction and narrative nonfiction authors. The skills cover collaborative fiction drafting and editing, macro story structure, sentence-level prose diagnostics, character archetypes, narrative nonfiction book craft, and an AI-writing cleanup pass.

Fiction Workshop pairs five editorial personas (developmental editor, line editor, character consultant, continuity tracker, and brainstorm partner) with genre guides for spy thrillers and hard sci-fi. Story Structure maps K.M. Weiland's percentage-anchored landmark beats against James Scott Bell's signposts. Prose Mechanics runs sentence-level audits one at a time and in order. The avoid-ai-writing skill is vendored from conorbronsdon/avoid-ai-writing under MIT.

## Installation

Install the plugin in Claude Code:

```bash
/plugin install github:rhavekost/author-toolkit
```

For team projects, add it to `.claude/settings.json`:

```json
{
  "enabledPlugins": [
    "github:rhavekost/author-toolkit"
  ]
}
```

These are the README's own commands. The plugin needs Claude Code (or another agent that supports Claude Code plugins).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fiction-workshop | 2,246 | Collaborative fiction writing and editing with five editorial personas, plus genre guides for spy thrillers and hard sci-fi |
| narrative-nonfiction | 651 | Self-help books, memoirs, and prescriptive guides: transformation arc, metaphor consistency, exercise design, and reveal engineering |
| story-structure | 363 | Plan and diagnose a novel's macro plot structure with percentage-anchored beats and signposts |
| avoid-ai-writing | 333 | Audit and rewrite prose to remove AI writing patterns, in detect-only or rewrite mode |
| prose-mechanics | 318 | Sentence-level diagnostic audits (active/passive, parallel structure, sentence variance, readability) on finished drafts |
| character-archetypes | 316 | Identify, audit, and track character archetypes across narrative-role and personality taxonomies |

All 6 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This suite shows how to split a long-form writing workflow into skills an agent can chain across sessions. The skills share a persistent state convention: each treats the project blueprint or Story Bible as state to read at session start and update when foundations change, then writes a session note, which keeps a weeks-long book project coherent when the agent has no memory between sessions. Fiction Workshop layers five editorial personas over the same manuscript, so one agent can switch between developmental, line, and continuity passes without losing the story. Story Structure separates where a turning point falls (Weiland's percentage-anchored beats) from what psychological work it does (Bell's signposts), a division that maps cleanly onto separate planning and diagnostic passes. Prose Mechanics runs audits one at a time and in order, producing a flagged-issues report the author reviews rather than auto-applying edits. The avoid-ai-writing skill adds a detect-only mode, so an agent can flag machine-sounding prose without rewriting it.

## Usage

| You say | What happens |
|---|---|
| "As developmental editor, analyze Chapter 3" | Fiction Workshop evaluates plot, pacing, structure, and stakes |
| "What archetype is this character?" | Character Archetypes diagnoses the archetype pairing against the two taxonomies |
| "Map the structure for this story" | Story Structure places beats and signposts for a story not yet drafted |
| "Help me design the transformation arc for my self-help book" | Narrative Nonfiction designs the reader journey |
| "Run active/passive audit on chapter 3" | Prose Mechanics flags unjustified passive constructions |
| "Audit this chapter for AI-isms" | Avoid AI Writing flags AI patterns without rewriting (detect mode) |

## Verification

After install, confirm the plugin registered and the six skills load (the README lists /author-toolkit:fiction-workshop, /author-toolkit:character-archetypes, /author-toolkit:story-structure, /author-toolkit:narrative-nonfiction, /author-toolkit:prose-mechanics, and /author-toolkit:avoid-ai-writing). Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/rhavekost/author-toolkit/main/skills/fiction-workshop/SKILL.md
```

This raw path returns 200 (probed Dec 3, 2026).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fiction-workshop | Pass | Pass | Pass |
| narrative-nonfiction | Pass | Pass | Pass |
| story-structure | Pass | Pass | Pass |
| avoid-ai-writing | Pass | Pass | Pass |
| prose-mechanics | Pass | Pass | Pass |
| character-archetypes | Pass | Pass | Pass |

Across the 6 sampled skills there are 18 Pass and 0 Warn cells; every skill passes all three scanners.

## Limitations

- Snapshot data, verified 2026-12-03: 4,227 combined installs across 6 indexed listings; 27 GitHub stars; license NOASSERTION in GitHub metadata (the LICENSE file is MIT); last pushed 2026-10-28. Counts drift over time.
- GitHub metadata reports NOASSERTION for the license while the repo's LICENSE file is MIT; confirm terms before redistributing.
- The avoid-ai-writing skill is vendored from conorbronsdon/avoid-ai-writing and carries its own MIT license, with attribution tracked in ATTRIBUTION.md.
- The skills target Claude Code and Claude Code plugins; other agents need plugin compatibility to run them.
- Prose Mechanics runs audits one at a time and in order, so it is not a one-shot full-manuscript pass.

## Related

- [Avoid AI Writing - AI-Pattern Audit & Rewrite Setup](/hermes/skills/catalog/avoid-ai-writing-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)
- [Academic Writing Skills - Paper Workflow](/hermes/skills/catalog/academic-writing-skills-setup)
- [Journalism Agent Skills - Media Workflows Setup](/hermes/skills/catalog/claude-skills-journalism-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run avoid-ai-writing after a line-edit pass in fiction-workshop or narrative-nonfiction to catch residual AI patterns before final polish.
- Let Fiction Workshop's Want/Need/Wound/Lie framework individualize an archetype; Archetypes is a scaffold, not a finished character.
- Use the Story Structure map for an undrafted story and the audit for an existing manuscript; the two answer different questions.
- Keep the Story Bible or blueprint updated when foundations change so later sessions pick up the changes.
- Run Prose Mechanics audits one at a time and in order; each pass returns a flagged-issues report for author review.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
