---
title: "Agent React DevTools - React Runtime Debugging Setup"
description: "callstackincubator/agent-react-devtools: 2.7K combined installs. React DevTools CLI for agents to inspect component props, state and re-renders."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/callstackincubator-agent-react-devtools-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "react", "react native", "developer tools", "debugging"]
---

# Agent React DevTools - Setup Guide

**Source:** [callstackincubator/agent-react-devtools](https://www.skills.sh/callstackincubator/agent-react-devtools) via skills.sh - 2.7K combined installs across 1 indexed listing; first seen 2026-11-30 (Nov 30 evening sweep)

**GitHub:** [callstackincubator/agent-react-devtools](https://github.com/callstackincubator/agent-react-devtools) - 252 stars, MIT license, branch main, last pushed 2026-11-13, not archived. The single skill lives at packages/agent-react-devtools/skills/react-devtools/SKILL.md inside a monorepo that also ships the npm CLI, a persistent daemon and Vite and Metro plugins.

**Category:** Developer Tools - React and React Native runtime debugging for AI agents

**Quality Tier:** 🟡 Beta - the single sampled listing passes all three security scanners, but the README marks the project as early development and experimental.

agent-react-devtools gives an AI agent eyes into a running React or React Native app: inspect the component tree, read props and state, and profile rendering performance, all from the command line. It ships as a TypeScript monorepo with an npm CLI (agent-react-devtools), a persistent background daemon on port 8097, and Vite and Metro plugins that wire the app's DevTools bridge into the daemon. The README credits Vercel's agent-browser and Callstack's agent-device as inspiration and describes the project as early development, experimental.

The suite publishes a single indexed skill, react-devtools, which documents the CLI for agents: when to reach for it, the command vocabulary (tree, component, find, count, errors, wait, profile), and the setup steps for web and React Native apps. Output is deliberately token-efficient and built for LLM consumption, with host components like div and span filtered out by default.

## Installation

Install the CLI globally, or run it straight from the registry:

```bash
npm install -g agent-react-devtools
```

```bash
npx agent-react-devtools start
```

Add the skill to an AI coding assistant (works with Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, Goose, OpenCode and Windsurf):

```bash
npx skills add callstackincubator/agent-react-devtools
```

Claude Code users can install through the plugin marketplace instead:

```
/plugin marketplace add callstackincubator/agent-react-devtools
/plugin install agent-react-devtools@piotrski
```

For React Native projects, install as a dev dependency and run the init command, which patches the Metro config and the app entry graph:

```bash
npm install --save-dev agent-react-devtools
npx agent-react-devtools init
```

On the web, either add a one-line import to the entry point (import "agent-react-devtools/connect") or use the Vite plugin, which needs no app-code change and only runs in dev mode.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| react-devtools | 2,678 | Runtime debugging of a React or React Native app: inspect component props, state and hooks, find components by name, profile re-renders and diagnose slow components |

No indexed listings fall below the threshold; the single listing appears above.

## Why This Matters for Hermes Agents

A coding agent debugging React at runtime usually cannot see the running component tree: it reads source files and guesses where a prop flows or why a component re-renders. agent-react-devtools gives it a CLI into the live DevTools bridge, so it can walk the tree, read props, state and hooks, find a component by display name, and profile renders to name the slow components. The output is deliberately token-efficient, with host components filtered by default, which matters for a model working inside a context budget. A persistent daemon survives across CLI calls, so an agent can issue several commands against the same running app instead of re-attaching each time. The profile diff command compares two exports and turns "the app got slower" into a concrete before and after. For a Hermes agent builder, the project is also a clean reference for exposing a dev-tooling daemon through a small, composable CLI that an agent can actually call from a shell.

## Usage

| You say | What happens |
|---|---|
| "inspect the component tree" | agent-react-devtools get tree --depth 3 walks the hierarchy, showing props, state and hooks per component |
| "what props does this component have" | agent-react-devtools get component @c6 reads that component's props, state and hooks |
| "find the TodoItem component" | agent-react-devtools find TodoItem searches components by display name |
| "why does this re-render" | agent-react-devtools profile start, then profile stop and profile slow, lists the slowest components by average render time |
| "is the app connected" | agent-react-devtools status reports the daemon, connected apps, component count and uptime |
| "list components with errors" | agent-react-devtools errors lists only the components carrying errors or warnings |

## Verification

The raw SKILL.md path below returned 200 on branch main on 2026-11-30:

```bash
curl -sL -o /dev/null -w "%{http_code}\n" \
  https://raw.githubusercontent.com/callstackincubator/agent-react-devtools/main/packages/agent-react-devtools/skills/react-devtools/SKILL.md
```

After a clone, confirm the skill directory and its reference files landed in place:

```bash
git clone --depth 1 https://github.com/callstackincubator/agent-react-devtools.git /tmp/agent-react-devtools
ls /tmp/agent-react-devtools/packages/agent-react-devtools/skills/react-devtools/
ls /tmp/agent-react-devtools/packages/agent-react-devtools/skills/react-devtools/references/
```

The first ls should show SKILL.md plus a references/ directory, and the second should list commands.md, profiling-guide.md and setup.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| react-devtools | Pass | Pass | Pass |

The single sampled skill passes all three scanners (3 Pass, 0 Warn, 0 Fail).

## Limitations

- Snapshot data, verified 2026-11-30: 2,678 combined installs across 1 indexed listing; 252 GitHub stars; MIT license; last pushed 2026-11-13. Counts drift over time.
- The README marks the project as early development and experimental, and invites pull requests. Treat it as a beta tool and pin behaviour to the version you install.
- React Native wiring changed at React Native 0.87. Earlier versions connected the standalone DevTools automatically; 0.87 and later require both the Metro wrapper and a reachable import in the entry graph, not one or the other.
- The daemon listens on port 8097. On the web, the connect import times out after 2 seconds when no daemon is running, so the app never blocks, but you must start the daemon first for anything to connect.
- No live install test was performed; install counts and verdicts are the 2026-11-30 skills.sh snapshot.

## Related

- [Callstack Agent Skills - React Native Skill Suite Setup](/hermes/skills/catalog/callstackincubator-agent-skills-setup)
- [Agent Browser - Vercel Labs CLI for AI Agents Setup](/hermes/skills/catalog/agent-browser-setup)
- [React Native Update Skill - OTA Update Integration Setup](/hermes/skills/catalog/react-native-update-skill-setup)
- [Chrome DevTools MCP Skills - Browser Debugging & Automation Setup](/hermes/skills/catalog/chrome-devtools-mcp-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start the daemon before driving the app: agent-react-devtools start, then agent-react-devtools wait --connected --timeout 30 blocks until an app attaches, which is the reliable pattern in scripts.
- Use headed mode when pairing with agent-browser. Headless Chromium does not properly execute the devtools connect script, so profiling interactions need a visible browser.
- Profile diffs turn regression reports into evidence: export before and after, then profile diff before.json after.json to see exactly which components slowed down.
- Read the component ID first. Components are labelled @c1, @c2 and so on; get tree prints them, and every later command accepts either the label or the numeric ID.
- Use profile slow and profile rerenders before guessing. The slowest-by-average list and the most-re-rendered list name the actual culprits instead of the component you suspect.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
