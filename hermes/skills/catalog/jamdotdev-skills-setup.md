---
title: "Jam Skills - Record, Prove and Test Coding Changes"
description: "jamdotdev/skills: 3,375 installs across 13 listings; proof, review and testing skills that tie agent work to a jam.dev recording."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jamdotdev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "jam", "testing", "code review"]
---

# Jam Skills - Setup Guide

**Source:** [jamdotdev/skills](https://www.skills.sh/jamdotdev/skills) via skills.sh - 3.4K combined installs across 13 indexed listings; first seen 2026-12-06 (morning sweep).

**GitHub:** [jamdotdev/skills](https://github.com/jamdotdev/skills), 14 stars, MIT license, branch master, last pushed 2026-12-03, not archived. 13 SKILL.md files under skills/, plus .claude-plugin, .codex-plugin and .cursor-plugin manifests so the suite installs as a plugin on Claude Code, Codex and Cursor.

**Category:** Coding-Agent Proof and Review Skills - screen recording, proof tables, end-to-end tests, ticket filing and demo capture.

**Quality Tier:** 🟠 Orange - the trust scanner passes every sampled skill, but Snyk flags six Fail cells across the Jam workflow skills, so treat the recording and file-filing steps with review.

This suite answers a narrow but real problem: an agent can claim a change is done, but the person reviewing it cannot see what happened. Every skill routes through Jam, jam.dev's shareable screen recording that carries the console, network and user actions alongside the video. `jam-proof` records a visible change and publishes a Jam link; `jam-proof-table` returns one table that ties each claim in a batch of work to the Jam that shows it; `jam-fix` reads a Jam's diagnostics and returns a root-cause diagnosis (and a fix only when asked); `jam-to-e2e` turns a Jam into an end-to-end test in the project's own runner.

The rest fill in the workflow around proof. `jam-to-ticket` files a Jam as a Linear, GitHub or Jira issue after checking it was not already filed; `jam-to-tasks` turns a narrated recording into a numbered change list; `video-to-jam` splits a long video into one Jam per issue; `jam-annotate` turns a screenshot into an annotated Jam; `record-demo` and `record-terminal-proof` capture a narrated browser demo and a terminal asciinema GIF. `add-voiceover` adds a spoken track to a demo with ElevenLabs, Kokoro or your own TTS. `jam` is the router that sends a bare link to the right skill, and `jam-setup` installs the CLI, signs in and connects the Jam MCP in one run.

## Installation

```bash
# Install every skill through the skills.sh CLI
npx skills add jamdotdev/skills

# Install one skill, for example the bug-fix skill
npx skills add jamdotdev/skills --skill jam-fix
```

The suite also ships Claude Code, Codex and Cursor plugin manifests, so it installs through those plugin marketplaces if you prefer. Run the jam-setup skill once after install to sign in and connect the Jam MCP.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| add-voiceover | 274 | Add a spoken voiceover and subtitle file to a screen recording or walkthrough. |
| jam-fix | 267 | Diagnose a bug from a Jam's console, network and actions, and fix it when asked. |
| jam-to-e2e | 263 | Turn a Jam into an end-to-end or regression test in the project's own runner. |
| jam-annotate | 263 | Turn a screenshot into an annotated Jam with boxes, arrows, notes and redactions. |
| jam | 260 | Route a bare Jam link or slash command to the right Jam skill. |
| jam-proof | 260 | Record visible work and publish it as a shareable Jam link. |
| video-to-jam | 259 | Split an existing video into one Jam per issue. |
| jam-to-ticket | 259 | File a Jam as a Linear, GitHub or Jira issue after a duplicate check. |
| jam-proof-table | 258 | Return one table tying each claim in a batch to the Jam that shows it. |
| jam-to-tasks | 257 | Turn a narrated recording into a numbered list of requested changes. |
| record-demo | 255 | Record a narrated, human-paced demo video of a web feature. |
| record-terminal-proof | 251 | Record a terminal run with asciinema and render it to an inline GIF. |
| jam-setup | 249 | Install the Jam CLI, sign in, connect the MCP and run doctor in one pass. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

The hardest part of trusting an agent is not the code it writes but the gap between "done" and "demonstrably done". This suite closes that gap for any agent that works in a browser or a terminal: the change comes with a recording that carries the console and network, and the proof table maps each claim to the recording that shows it. `jam-to-e2e` is the durable half, because a recording of a flow becomes a test that guards it and a recording of a bug becomes a failing test the fix has to turn green. For a builder running an agent through PRs, the practical value is review that does not depend on the agent's own summary. The suite assumes jam.dev and a Jam CLI sign-in, so it is an adoption cost, not a zero-config install.

## Usage

| You say | What happens |
|---|---|
| "Record this and give me proof" | jam-proof records the visible work and publishes a Jam link. |
| "Give me the jams for this batch" | jam-proof-table returns one table tying each claim to its Jam. |
| "Fix what went wrong in this jam" | jam-fix reads the recording's diagnostics, diagnoses and fixes on request. |
| "Write a test for this recording" | jam-to-e2e turns the Jam into a test in the project's runner. |
| "File this as a bug in Linear" | jam-to-ticket checks for a duplicate then opens a tracked issue. |
| "Do what I said in this jam" | jam-to-tasks turns the narrated recording into a numbered change list. |

## Verification

```bash
# Confirm a skill landed
ls ~/.claude/skills/ | grep jam
# Read the jam-proof contract on the master branch
curl -s https://raw.githubusercontent.com/jamdotdev/skills/master/skills/jam-proof/SKILL.md | head -n 12
# Confirm the plugin manifest
curl -s https://raw.githubusercontent.com/jamdotdev/skills/master/.claude-plugin/plugin.json
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| add-voiceover | Pass | Pass | Warn |
| jam-fix | Pass | Pass | Warn |
| jam-to-e2e | Pass | Pass | Fail |
| jam-annotate | Pass | Pass | Fail |
| jam | Pass | Pass | Warn |
| jam-proof | Pass | Pass | Fail |
| video-to-jam | Pass | Warn | Pass |
| jam-to-ticket | Pass | Pass | Fail |
| jam-proof-table | Pass | Pass | Fail |
| jam-to-tasks | Pass | Pass | Fail |
| record-demo | Pass | Warn | Warn |
| record-terminal-proof | Pass | Pass | Pass |
| jam-setup | Pass | Pass | Warn |

Of the 39 sampled cells, 26 are Pass, 7 are Warn, and 6 are Fail (all Snyk, across the Jam record and file-filing skills).

## Limitations

- Snapshot data, verified 2026-12-06: 3,375 combined installs across 13 indexed listings; 14 GitHub stars; MIT; last pushed 2026-12-03. Counts drift over time.
- The suite depends on jam.dev and the Jam CLI; jam-setup is a required first run and needs a sign-in.
- Six skills carry Snyk Fail cells; review the recording and file-filing steps before production use.
- The default branch is master, not main, so pin raw URLs to master.
- Some skills need extra tooling: add-voiceover needs a TTS source, record-demo needs agent-browser, record-terminal-proof needs asciinema.

## Related

- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run jam-setup first; most other skills fail cleanly if the CLI or MCP is missing.
- Use jam-proof-table at the end of a batch, not per change; one table for the whole run is easier to review.
- Prefer jam-to-e2e for flows you want to keep guarded; a recording that becomes a test pays for itself.
- The Router skill is worth remembering: a bare Jam link routes to the right action without you naming one.
- Treat the six Snyk Fail skills as review-needed, not blocked; the failure is in the file and network steps, not the recording.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
