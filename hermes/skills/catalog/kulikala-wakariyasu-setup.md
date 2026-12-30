---
title: "wakariyasu - Rules and Skills for Clear Agent Writing"
description: "kulikala/wakariyasu: 1.0K combined installs across 15 listings; rules and skills that make agent reports and documents clear to a fresh reader."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kulikala-wakariyasu-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "clarity", "agent communication"]
---

# wakariyasu - Setup Guide

**Source:** [kulikala/wakariyasu](https://www.skills.sh/kulikala/wakariyasu) via skills.sh - 1.0K combined installs across 15 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-28, skills under `skills/<name>/SKILL.md` alongside a Claude plugin, packages and rule references, 282 files.
**Category:** Agent communication and document clarity (reports, questions, documents, page and UI clarity)
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 34 Pass, 9 Warn, 2 Fail.

kulikala/wakariyasu is a set of rules and skills that makes an AI agent write for someone who has not followed its work. It works with Claude Code, the Claude apps, Codex, Cursor, GitHub Copilot and other agents, and covers both the agent's reports and questions to you and the documents it writes such as READMEs, specs and commit messages.

Rules apply to every reply and document without being asked; skills handle particular jobs such as reporting session status, restating an unclear reply, and turning a change into a readable page. Japanese and English language packs are included, and the agent picks the matching language pack for each thing it writes.

## Installation

Install the skills with the skills CLI, the GitHub CLI, or OpenSkills, then paste the rules into the agent's instruction file. All three install the same skills, so use whichever command you have:

```bash
npx skills add kulikala/wakariyasu --skill '*' -g
```

```bash
gh skill install kulikala/wakariyasu --all --scope user
```

```bash
npx openskills install kulikala/wakariyasu -y
npx openskills sync -y
```

As a Claude Code plugin, run `/plugin marketplace add kulikala/wakariyasu` then `/plugin install wakariyasu@wakariyasu`; the rules load at the start of every session. The skill commands install only the skills: for the rules to shape every reply, paste the whole of `AGENTS.snippet.md` into the instruction file the agent always reads (AGENTS.md for Codex, custom instructions elsewhere).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remove-meta-narrative | 110 | Strip the writer's own process and instructions from a document and rewrite it as what readers take from the subject. |
| explain-clearly | 110 | Restate an unclear reply or term in words someone who has not followed the session understands. |
| session-status | 109 | Report the current goal, latest instruction, task states and open decisions, as a page for the user or text for another agent. |
| review-for-readers | 109 | Reread a document as a reader without the history would, and fix where that reader gets stuck. |
| writing-rules | 85 | Hold the plugin's writing rules, references and language packs that shape every reply and document. |
| clarify-skill | 85 | Review a SKILL.md as instructions for agents and plan or apply a fix. |
| show-changes | 84 | Turn the before and after of a change into one HTML page a person can review in a browser. |
| check-terms | 84 | Find translationese and coined words against per-language phrase lists and replace them. |
| summarize-session | 83 | Write what the current session covered into a document people or agents who were not there can use. |
| extract-insights | 53 | Pull one-sentence insights from a transcript or report that others can use to make decisions. |
| compose-page | 53 | Build a page for people from a subject on a small template, including pages where readers choose or answer. |
| clarify-page | 26 | Make a page clear at a glance through structure, figures, headings and framing, without changing what it says. |
| clarify-uiux | 5 | Build or improve an app's UI/UX so users can use it without getting lost. |
| clarify-ui-text | 5 | Make an app's labels, buttons and messages easy to understand using terms users already know. |
| clarify-material | 5 | Rework a deck, page or PDF so its story and each page are clear at a glance, over repeated passes. |

No indexed listings fall below the table cutoff; all 15 appear above.

## Why This Matters for Hermes Agents

Long-running agent work fills reports with names the agent made up along the way and assumptions it settled on without telling anyone, leaving the reader asking "so what does that mean?" wakariyasu closes that gap by making the agent state what it did in words the reader already knows, and by asking decision questions with numbered options the user can answer in one short reply.

For builders shipping agent-driven features, this is the difference between a report that only the author can read and one a colleague or downstream agent can act on. The rules are cheap to adopt and apply without being invoked, while the skills stay scoped: a page, a diff, an app's UI text, or a session summary each gets its own tool instead of one big prompt.

## Usage

| You say | What happens |
|---|---|
| "Where do things stand?" | Loads session-status and reports the goal, tasks and their state, then asks what it needs you to decide. |
| "So what does that mean?" | Loads explain-clearly and restates the last reply in plainer, shorter words. |
| "Remove the meta-narrative" | Loads remove-meta-narrative and rewrites writer-facing sentences into what readers want to know. |
| "Review it as a reader" | Loads review-for-readers, has a fresh agent read only the document, and fixes where that reader got stuck. |
| "Show me the diff" | Loads show-changes and turns the diff into one HTML page for review. |
| "Make it a page" | Loads compose-page and turns the subject into one HTML page that can ask readers to choose or answer. |
| "Check the phrasing" | Loads check-terms and finds translationese and coined words against per-language lists. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kulikala/wakariyasu/main/skills/explain-clearly/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/kulikala/wakariyasu/main/skills/session-status/SKILL.md | head -8
```

After installing, start a new session and ask "Where do things stand?". A report with headings such as "Current goal" and "Tasks" means it worked.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remove-meta-narrative | Pass | Pass | Fail |
| explain-clearly | Pass | Pass | Pass |
| session-status | Pass | Pass | Warn |
| review-for-readers | Pass | Pass | Pass |
| writing-rules | Pass | Pass | Pass |
| clarify-skill | Pass | Pass | Warn |
| show-changes | Pass | Pass | Warn |
| check-terms | Pass | Pass | Warn |
| summarize-session | Pass | Pass | Warn |
| extract-insights | Pass | Pass | Warn |
| compose-page | Pass | Pass | Warn |
| clarify-page | Pass | Pass | Fail |
| clarify-uiux | Pass | Pass | Pass |
| clarify-ui-text | Pass | Pass | Warn |
| clarify-material | Pass | Pass | Warn |

The sample covers all 15 indexed listings, with 34 Pass, 9 Warn and 2 Fail across the three scanners. The two Fail cells land in remove-meta-narrative and clarify-page (Snyk); the nine Warn cells are all Snyk findings.

## Limitations

- Snapshot data, verified 2026-12-29: 1,006 combined installs across 15 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-28. Counts drift over time.
- All 15 listings carry a sampled verdict above (sampled 15 of 15), so no listings remain unreviewed here.
- show-changes and session-status pages need Python 3.9 or later to build; show-changes also needs Node.js 22 or later and npm and jsDelivr access on first build.
- The rules only shape replies and documents when pasted into the agent's instruction file; installing the skills alone does not apply them to every reply.

## Related

- [Humanize Writing Skill - AI Pattern Removal Setup](/hermes/skills/catalog/shir-danishyar-humanize-setup)
- [Planetabhi Skills - Design Craft and Writing Setup](/hermes/skills/catalog/planetabhi-skills-setup)
- [ELI5 - Explain Anything to Any Audience Setup](/hermes/skills/catalog/dreambigou-eli5-setup)
- [Documentation Governance - Docs Skill for Agents Setup](/hermes/skills/catalog/mercatorproj-documentation-governance-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install every skill with `--skill '*'` because the skills share the rules in writing-rules.
- Paste `AGENTS.snippet.md` into the instruction file, or the rules will not shape every reply.
- Re-paste the snippet after an update, replacing everything between the wakariyasu comment markers.
- Ask "Where do things stand?" in a new session to confirm the install worked.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
