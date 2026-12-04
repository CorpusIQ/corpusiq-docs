---
title: "Code Review Graph - Local Code Intelligence Setup"
description: "tirth8205/code-review-graph: 8.8K combined installs across 8 indexed listings, a local-first code intelligence graph for MCP and CLI review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/code-review-graph-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "knowledge graph", "mcp"]
---

# Code Review Graph - Setup Guide

**Source:** [tirth8205/code-review-graph](https://www.skills.sh/tirth8205/code-review-graph) via skills.sh - 8.8K combined installs across 8 indexed listings; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph), 33,035 stars, MIT license, branch staging, last pushed 2026-11-16, not archived. Seven skills ship under skills/ (build-graph, debug-issue, explore-codebase, refactor-safely, review-changes, review-delta, review-pr); the bundled code-review-graph skill lives at code_review_graph/assets/code-review-graph/SKILL.md.

**Category:** Code review - local-first code intelligence graph over MCP and CLI for blast-radius review and context reduction

**Quality Tier:** 🟡 Yellow. 8 of 8 skills sampled: 23 Pass, 1 Warn, 0 Fail verdicts across the three scanners. review-pr carries a single Snyk Warn; no Fail cells.

code-review-graph builds a structural map of a codebase with Tree-sitter and keeps it updated incrementally, then serves compact review context over MCP so an assistant reads only the files a change touches instead of re-reading the whole project. One SQLite file in .code-review-graph/ holds the graph; no cloud service is required, and cloud embeddings are opt-in.

Eight skills are indexed: seven in-tree skills (build-graph, review-delta, explore-codebase, review-pr, refactor-safely, review-changes, debug-issue) plus the bundled code-review-graph skill. The installer detects Claude Code, Codex, Cursor, Windsurf, Zed, Continue, OpenCode, Gemini CLI, Hermes Agent, and other platforms, and the same analysis can run in CI as a risk-scored GitHub Action. The README reports about 63x median token reduction versus a whole-corpus baseline across six repositories.

## Installation

Install the CLI, set up the tools on the machine, then build the graph:

```bash
uv tool install code-review-graph      # or: pipx install / pip install code-review-graph
code-review-graph install              # set up the AI coding tools found on this machine
code-review-graph build                # parse the codebase
```

Configure a single platform, or preview every change before it is written:

```bash
code-review-graph install --platform hermes
code-review-graph install --platform cursor
code-review-graph install --dry-run
```

Optional dependency groups add embeddings and community detection:

```bash
pip install "code-review-graph[embeddings]"
pip install "code-review-graph[communities]"
```

Undo everything with `code-review-graph uninstall` (preview with `--dry-run`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| build-graph | 1,400 | Build or update the code review knowledge graph |
| review-delta | 1,275 | Review only changes since the last commit with blast-radius detection |
| explore-codebase | 1,275 | Navigate and understand codebase structure using the knowledge graph |
| review-pr | 1,263 | Review a PR or branch diff with structural context and blast-radius analysis |
| refactor-safely | 1,213 | Plan and execute safe refactoring using dependency analysis |
| review-changes | 1,170 | Perform a structured code review using change detection and impact |
| debug-issue | 1,156 | Systematically debug issues using graph-powered code navigation |

The remaining 1 indexed listing is code-review-graph (7 installs), the bundled skill that reads the local knowledge graph for repository exploration and review.

## Why This Matters for Hermes Agents

code-review-graph addresses the core cost of agent code review: reading too much. It returns a blast-radius slice shaped to the question, which the README benchmarks at about 63x fewer tokens than a whole-corpus baseline, so a Hermes agent can review a change without re-reading the project. The graph stores functions, classes, imports, calls, and tests as nodes and edges, which supports multi-hop questions like callers-of-callers, tests-for, and affected flows that grep cannot answer. Incremental updates re-parse only files whose hash changed, so the graph stays fresh without a full rebuild per session. Impact analysis is deliberately conservative, favoring extra flagged files over a missed broken dependency, a posture that suits review safety. Hermes Agent is a first-class install target, and the read-only CLI fallback means a missing graph never triggers an implicit build. Every edge carries a confidence tier (EXTRACTED, INFERRED, AMBIGUOUS, UNRESOLVED), so an agent can see where the graph is guessing.

## Usage

| You say | What happens |
|---|---|
| "Review my changes" | review-changes runs a structured review with change detection and impact |
| "Review this PR" | review-pr returns a structured review with blast-radius analysis for the branch diff |
| "What did my last change touch?" | The agent runs detect-changes to map the diff to affected functions, flows, and tests with risk scores |
| "Debug this failing feature" | debug-issue navigates the graph to trace the issue to its cause |
| "Refactor this module safely" | refactor-safely uses dependency analysis to plan a safe refactor |
| "How is this codebase structured?" | explore-codebase walks the knowledge graph to explain structure |

## Verification

Confirm the graph and setup:

```bash
code-review-graph status
code-review-graph doctor
```

Review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/tirth8205/code-review-graph/staging/skills/review-pr/SKILL.md
```

See what the last change touches without writing anything:

```bash
code-review-graph detect-changes
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| build-graph | Pass | Pass | Pass |
| review-delta | Pass | Pass | Pass |
| explore-codebase | Pass | Pass | Pass |
| review-pr | Pass | Pass | Warn |
| refactor-safely | Pass | Pass | Pass |
| review-changes | Pass | Pass | Pass |
| debug-issue | Pass | Pass | Pass |
| code-review-graph | Pass | Pass | Pass |

Across the 8 sampled skills there are 23 Pass and 1 Warn cells and no Fail. review-pr carries a single Snyk Warn; every skill passes the Gen Agent Trust Hub and Socket.

## Limitations

- Snapshot data, verified 2026-12-03: 8,759 combined installs across 8 indexed listings; 33,035 GitHub stars; MIT license; last pushed 2026-11-16. Counts drift over time.
- The default branch is staging, not main; pull requests target staging and releases are promoted through staging, testing, and main. Keep staging in raw URLs.
- Impact recall is circular by design: the benchmark ground truth comes from the same graph edges the predictor walks, so it is an upper bound rather than a measured recall.
- Small single-file changes can cost more graph context than a plain file read; the graph is built for multi-file analysis.
- Flow detection is strongest for Python and PHP/Laravel; JavaScript and Go entry-point detection needs work.

## Related

- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup)
- [difit - Local Diff Viewer and Review Skills](/hermes/skills/catalog/difit-diff-review-setup)
- [Review Loop Skill - Continuous Code Review Discipline](/hermes/skills/catalog/review-loop-skill-setup)
- [codebase-design - Deep Module Design Vocabulary](/hermes/skills/catalog/codebase-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `code-review-graph install --dry-run` first to see every file the installer will change before it writes anything.
- Build once, then let hooks and watch mode keep the graph fresh; re-parsing happens only for changed files.
- Run `detect-changes` before a review to see which functions, flows, and tests the change touches and how many tokens the graph saved.
- Re-run `code-review-graph install` after upgrading so MCP entries and hooks run the new copy, then restart the editor.
- Set CRG_READ_ONLY=1 when a read-only CLI should never build or write to the graph.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
