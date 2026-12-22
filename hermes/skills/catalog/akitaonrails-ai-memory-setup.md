---
title: "ai-memory - Cross-Agent Long-Term Memory Setup"
description: "akitaonrails/ai-memory: 0.7K combined installs across 7 listings; long-term memory for coding agents shared across agents and machines."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/akitaonrails-ai-memory-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "memory", "agents"]
---

# ai-memory - Setup Guide

**Source:** [akitaonrails/ai-memory](https://www.skills.sh/akitaonrails/ai-memory) via skills.sh - 0.7K combined installs across 7 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 17,235 stars, MIT license, `main` branch, last pushed 2026-12-22, skills at `plugins/claude-code/skills/<name>/SKILL.md` and `plugins/codex/skills/<name>/SKILL.md` with routing sources under `crates/ai-memory-core/src/routing_skills/` (1,549 files).
**Category:** Agent memory / session continuity
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 17 Pass, 4 Warn, 0 Fail.

ai-memory is long-term memory for AI coding agents. Quit Claude Code mid-task, start OpenAI Codex in the same directory, and continue without re-explaining the architecture, the failed approaches, or the open questions. It ships as one self-contained Rust binary and keeps memory in a git-backed markdown wiki.

Memory follows you across agents (more than twenty harnesses feed one shared memory), across projects (a small profile of how you work reaches every new repository), and across machines (a server you run holds the memory). It also works for a team, with multi-user auth, per-person attribution, and an audit log built in rather than sold as a paid tier.

The default path uses zero LLM calls: capture, search, and handoffs all work with no API key. Lifecycle hooks record what happened, sanitize it at a typed privacy boundary, and the server consolidates it into readable pages. Handoffs are a typed protocol with an owner, claimed exactly once.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add akitaonrails/ai-memory
```

The README's own install path is a two-command script on Linux and macOS:

```bash
curl -fsSL https://github.com/akitaonrails/ai-memory/releases/latest/download/install.sh | sh
ai-memory setup
```

`install.sh` checks the release against its published SHA-256 checksum and links `~/.local/bin/ai-memory`. `ai-memory setup` creates the data directory with a bearer token, starts a per-user service, and wires MCP, hooks, and Agent Skills for every agent it finds, or the ones you name with `--agent`. It shows the plan and asks first; `--plan` prints without changing anything and `--yes` skips the question.

Claude Code and Codex users can instead wire their agent as a marketplace plugin (the binary is still installed as above):

```bash
claude plugin marketplace add akitaonrails/ai-memory && claude plugin install ai-memory@ai-memory
codex plugin marketplace add akitaonrails/ai-memory && codex plugin add ai-memory@ai-memory
```

Windows, AUR, Homebrew, and RPM installs are documented in the README.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ai-memory-retrieval | 108 | Read-only retrieval from ai-memory: project history, decisions, rules, gotchas, and status. |
| ai-memory-durable-pages | 107 | Save durable or time-bounded project knowledge as wiki pages. |
| ai-memory-handoff | 104 | Session continuity across agents: find pending handoffs, resume work, re-ground after compaction. |
| ai-memory-routing-install | 100 | Install, refresh, repair, inspect, or remove ai-memory's agent-facing routing. |
| ai-memory-learning-maintenance | 100 | Knowledge-base maintenance: consolidate observations, review lessons, prune stale memory. |
| ai-memory-messaging | 87 | Cross-project agent-to-agent messaging: send, check, or retract inbox messages. |
| status | 66 | Check whether ai-memory is capturing this session and can reach the server. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Every coding agent has some memory feature, but they share the same limits: the notes live on one machine, belong to one agent, and drop out of view when you switch tools or hand work to a teammate. ai-memory removes those limits with a shared, git-backed source of truth and typed handoffs.

The git-backed markdown design is the part a builder should note. The source of truth is ordinary `.md` files you can grep, open in Obsidian, or edit by hand, with a derived index that can always be rebuilt from the files. There is no vector store to maintain and no content locked in a binary blob.

The zero-LLM default matters for cost and privacy. Capture, search, and handoffs work without an API key, and the aging machinery (per-tier decay, extractive compaction, dedup, contradiction flagging) runs without calling a model. Optional LLM consolidation and vector search stay opt-in and off by default.

For a Hermes-style agent, the concrete takeaway is the handoff protocol: a typed, claim-once record of where you left off, what failed, and what is still open, which is exactly the durable state an agent needs to resume work rather than re-derive it.

## Usage

| You say | What happens |
|---|---|
| "What do you remember about this project?" | Runs ai-memory-retrieval and returns project history, decisions, and rules from the wiki. |
| "Wrap up and leave a handoff for the next agent" | Saves next-session context as a claim-once handoff another agent can pick up. |
| "Resume the work from before the context was compacted" | Finds the pending handoff and re-grounds on the post-compaction anchor. |
| "Check whether memory is working in this session" | Runs status and reports whether capture is active and the server is reachable. |
| "Send a request to the other project's inbox" | Runs ai-memory-messaging and delivers a cross-project message. |
| "Consolidate this session's lessons into the wiki" | Runs ai-memory-learning-maintenance and proposes durable learnings. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/akitaonrails/ai-memory/main/plugins/claude-code/skills/ai-memory-retrieval/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/akitaonrails/ai-memory/main/plugins/claude-code/skills/status/SKILL.md | head -12
```

After `ai-memory setup`, restart your agents and ask one of them "What do you remember about this project?" to confirm it answers through ai-memory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ai-memory-retrieval | Pass | Pass | Warn |
| ai-memory-durable-pages | Pass | Pass | Warn |
| ai-memory-handoff | Pass | Pass | Warn |
| ai-memory-routing-install | Pass | Pass | Pass |
| ai-memory-learning-maintenance | Pass | Pass | Pass |
| ai-memory-messaging | Pass | Pass | Warn |
| status | Pass | Pass | Pass |

The sample covers all 7 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; four carry a Snyk Warn, none a Fail. The binary is the larger surface than the skills: install.sh verifies a SHA-256 checksum before installing, and the server holds a bearer token in an owner-only file, so treat the install and data directory as trust boundaries.

## Limitations

- Snapshot data, verified 2026-12-22: 672 combined installs across 7 indexed listings; 17,235 GitHub stars; MIT license; last pushed 2026-12-22. Counts drift over time.
- The skills layer is the agent-facing routing; the memory engine itself is a Rust binary and service, so most of the capability sits outside the SKILL.md files.
- The `status` listing has a directory only under the claude-code and codex plugin trees, not under the crates routing sources.
- On a shared server the cross-project profile is opt-in and private per person, and managed workstreams are opt-in.
- Native Windows is experimental; Windows users are pointed to WSL2 or the documented service setups.

## Related

- [Elite Long-Term Memory - WAL Protocol Agent Memory](/hermes/skills/catalog/elite-longterm-memory-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Episodic Memory - Semantic Search for Coding Agents](/hermes/skills/catalog/episodic-memory-setup)
- [lwlee2608 Agent Skills - Coding Workflow Suite Setup](/hermes/skills/catalog/lwlee2608-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `ai-memory setup --plan` first to see exactly which agents it will wire before you apply anything.
- Start agents with `ai-memory run` when you want the shared workstream plus a private local projection of the prior agent's history.
- Keep the memory wiki in git and treat it as the source of truth; the index is derived and can always be rebuilt.
- Leave the zero-LLM path on until you actually need compaction or vector search; those features stay opt-in and off by default.
- Use handoffs instead of prose notes when passing work between agents; the typed, claim-once protocol is what makes resumes reliable.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
