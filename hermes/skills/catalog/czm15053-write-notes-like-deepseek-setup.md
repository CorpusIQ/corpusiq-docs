---
title: "Write Notes Like DeepSeek - Agent Decision Notes Setup"
description: "czm15053/write-notes-like-deepseek: 0.5K combined installs across 1 listing; record agent decisions, tradeoffs and verification in-repo."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/czm15053-write-notes-like-deepseek-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "decision notes", "agent memory", "adr"]
---

# Write Notes Like DeepSeek - Setup Guide

**Source:** [czm15053/write-notes-like-deepseek](https://www.skills.sh/czm15053/write-notes-like-deepseek) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 941 stars, no LICENSE file, `main` branch, last pushed 2026-10-18, one skill at `skills/write-notes-like-deepseek/SKILL.md` (51 files).
**Category:** Agent notes / decision logging
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

This skill ports the note-taking method the DeepSeek Harness team uses into any repository. When an agent makes a non-trivial change, it writes a structured note under `.agents/notes/` that records the decision, the alternatives considered and the tradeoffs, so later sessions can see why a boundary exists instead of re-proposing a rejected path.

The discipline is enforced by scripts rather than prose: a tree verifier, a format verifier and an archive seal all exit non-zero on violations. Notes move through `proposed/`, `implemented/`, `rejected/` and `archived/`, and the directory structure is the index, so there is no global file to conflict across branches.

## Installation

The README's install command is:

```bash
npx skills add czm15053/write-notes-like-deepseek
```

The verifiers run through Node.js and `npx tsx` from the host project root, against the current directory's `.agents/notes/`. Add the AGENTS.md rules block from the README so the agent writes notes before non-trivial changes, then wire the checks into `package.json`:

```json
{
  "scripts": {
    "verify-notes": "npx tsx .agents/skills/write-notes-like-deepseek/scripts/verify-agent-note-tree.ts && npx tsx .agents/skills/write-notes-like-deepseek/scripts/verify-agent-note-format.ts && npx tsx .agents/skills/write-notes-like-deepseek/scripts/verify-archived-agent-notes.ts"
  }
}
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| write-notes-like-deepseek | 494 | Recording non-trivial decisions, tradeoffs and rejected options in-repo with script-enforced gates. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The core claim is that prose conventions do not hold an agent, but enforced gates do, so every note has mechanical teeth: a tree verifier, a format verifier, an archive seal and an anchor check. Notes live in-repo under `.agents/notes/`, so every session reads them, and the why of a decision survives the session that made it. The directory is the state machine (proposed, implemented, rejected, archived) rather than a global index, which avoids the merge conflicts a single INDEX.md would attract. It is zero-dependency and runs through npx, so it drops into any repo without a runtime. For a Hermes agent, the payoff is fewer re-proposed dead ends and fewer broken boundaries, because the reasons for them are written down.

## Usage

| You say | What happens |
|---|---|
| "Refactor auth from Session to JWT, and note it first" | The agent writes a proposed note with background, alternatives and acceptance criteria before coding. |
| "Record why we avoided adding this dependency" | The note captures the strongest case for the rejected option and why it lost. |
| "Commit the code and the notes together" | The note moves from proposed to implemented with the code change. |
| "This decision supersedes the old one" | The agent archives the old note with a SHA-256 seal and adds an Archived link. |
| "Run the note checks before I commit" | The verifiers read `.agents/notes/` and exit non-zero on any violation. |
| "Show me the most-referenced decisions" | The decision board renders the load-bearing notes and rejected-option list. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/czm15053/write-notes-like-deepseek/main/skills/write-notes-like-deepseek/SKILL.md | head -20
```

After install, run the tree verifier from the host project root to confirm the checks work:

```bash
npx tsx .agents/skills/write-notes-like-deepseek/scripts/verify-agent-note-tree.ts
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| write-notes-like-deepseek | Pass | Pass | Pass |

The single sampled listing passes all three scanners (Pass, Pass, Pass). The skill's scripts are TypeScript run through npx tsx and write only under `.agents/notes/`, but the repo carries no LICENSE file, so confirm licensing before reuse.

## Limitations

- Snapshot data, verified 2026-12-18: 494 combined installs across 1 indexed listing; 941 GitHub stars; no LICENSE file; last pushed 2026-10-18. Counts drift over time.
- The README shows an MIT badge linking to a LICENSE file, but no LICENSE file is present in the current tree; treat the skill as unlicensed until confirmed.
- The verifiers must run from the host project root, not the skill directory; they read `.agents/notes/` in the current directory.
- The checks are script-enforced but you must add the AGENTS.md rules and npm scripts yourself; installing the skill does not enable CI.
- The decision board is a convenience, not part of the verification gates.

## Related

- [DeepSeek Stack - Agent Skills Collection Setup](/hermes/skills/catalog/aicodeking-deepseek-stack-setup)
- [Elite Long-Term Memory - WAL Protocol Agent Memory](/hermes/skills/catalog/elite-longterm-memory-setup)
- [AiHaoJi Skills - AI Video Notes and Transcription Setup](/hermes/skills/catalog/aihaoji-agent-aihaoji-skills-setup)
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add the AGENTS.md rules block after install so the agent writes notes before non-trivial changes.
- Run the three npx tsx checks before committing; a non-zero exit means fix, not ignore.
- Write the strongest case for each rejected option before you dismiss it; that is what stops future re-proposals.
- Point the checks at the host repo root, not the skill directory; they read `.agents/notes/` from the current directory.
- Use the decision board to spot the most-referenced notes, which are the load-bearing decisions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
