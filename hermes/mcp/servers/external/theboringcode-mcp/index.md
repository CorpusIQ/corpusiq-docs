---
title: "The Boring Code MCP - Code Rules and Diff Review for Agents"
description: "Five keyless tools serve the code rules to agents and review a git diff line by line before it ships."
category: "Developer Tools"
stars: "listing via chatmcp/mcpso issue #10143, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10143 and the Official MCP Registry entry dev.theboringcode/theboringcode 1.0.0 isLatest; https://theboringcode.dev/mcp answered initialize 200 keylessly on 2026-12-18; https://theboringcode.dev/llms.txt read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, coding-standards, code-review, developer-tools, keyless]
last_updated: "2026-12-18"
---

# The Boring Code MCP

**A short rulebook for plain, predictable code, served to coding agents as tools, plus a review of every git diff against those rules with the line and the rule named.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://theboringcode.dev/mcp
Auth:          None (anonymous deterministic review); optional OAuth account endpoint /mcp/account
Tools:         5
Registry:      dev.theboringcode/theboringcode 1.0.0 (Official MCP Registry)
Category:      Developer Tools
```

## The handshake, measured

A keyless `initialize` at `https://theboringcode.dev/mcp` answered **HTTP 200** on protocol **2025-06-18** as `theboringcode.dev` (title `The Boring Code Dev`) version **1.0.0**. `tools/list` answered **HTTP 200** with **5** tools.

## Five tools

| Tool | What it answers |
|---|---|
| `get_the_torah` | The rules as Markdown: all principles, or one principle by name |
| `list_principles` | The principles in reading order |
| `query_the_torah` | A read-only SPARQL query over the rules graph |
| `review_code_changes` | Reviews a git diff against the rules and lists what to fix |
| `talk_to_theboringcode` | Answers questions about how a rule applies to your change |

## The rules and what they returned

`list_principles` returned six principles in order: **Educate yourself**, **Naming**, **Minimal LOC**, **Structure**, **Docs**, **Standards**.

`get_the_torah` for `naming` returned the Naming section: a `List<SomeDataType>` is named `someDataTypeList`, a String is named `someDescriptiveNamingString`, booleans are `isSomeBoolean`, methods say what they get or set, and test files say so in their name.

`review_code_changes` with a small Python diff returned **"Clean: no Torah findings in naming, docs or structure. Go on."** and tagged the answer **free-fallback mode: deterministic review only**.

`query_the_torah` answered a SPARQL SELECT with `{"head":{"vars":["p"]},"results":{"bindings":[]}}` (empty bindings for that query shape). `talk_to_theboringcode` answered that the vendor's agent is not available and to use `get_the_torah` and `review_code_changes` (free-fallback mode: deterministic review only).

## Pricing and limits

- **Anonymous use is free.** A deterministic review needs no account.
- **Signed-in mode.** An optional OAuth endpoint at `/mcp/account` runs an Opus review on the user's own Anthropic key.
- **Distribution.** A Claude Code plugin is offered (`claude plugin install theboringcode --marketplace ilangranot/theboringcode-dev`); the repo is AGPL-3.0.
- **Registry and docs.** `dev.theboringcode/theboringcode` 1.0.0 `isLatest`, published 2026-12-18T05:23:18Z; `https://theboringcode.dev/llms.txt`, `the_torah.md`, `graph.md` and a SPARQL endpoint are published.
- **Prompt.** The server declares an `educate_yourself` prompt that sets up a per-user skill recording what a user teaches the agent.

## Where this earns its place

Most coding MCPs fetch docs or run tools. This one is a position: a small, checkable rulebook that a coding agent must call before writing code and against which each diff is reviewed. The anonymous review is deterministic and names the line and the rule, which makes it cheap to run on every step.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18.
- Driven keyless: `list_principles`, `get_the_torah`, `review_code_changes`, `query_the_torah`, `talk_to_theboringcode`.
- Repository: `github.com/ilangranot/theboringcode-dev` (AGPL-3.0, pushed 2026-12-18).

## Frequently asked

### Do I need an account to use The Boring Code?

No for anonymous use. A keyless `initialize`, `tools/list` and `review_code_changes` answered HTTP 200; signing in via OAuth at `/mcp/account` unlocks the Opus review on your own key.

### What does the review return?

Findings that name the line and the rule the change breaks. A clean diff returned "Clean: no Torah findings in naming, docs or structure."

### What if I ask the server's own agent a question?

In the free-fallback mode it answered that the agent is not available and to use `get_the_torah` and `review_code_changes` instead.

### Is the rulebook open?

Yes. The rules graph, Markdown copy and SPARQL endpoint are public, and the repository is AGPL-3.0.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Night)](/hermes/mcp/sweeps/sweep-december18-2026-night)
- [RN Agent Devtools MCP - React Native Debugging for Agents](/hermes/mcp/servers/external/rn-agent-devtools-mcp/)
- [Jank Killer MCP - Cross-Browser Scroll Jank Profiler](/hermes/mcp/servers/external/jank-killer-mcp/)
