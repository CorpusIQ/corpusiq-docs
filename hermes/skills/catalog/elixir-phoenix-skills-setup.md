---
title: "Elixir Phoenix Skills - BEAM Engineering Skill Suite Setup"
description: "igmarin/elixir-phoenix-skills: 1,306 installs across 51 listings; 47 skills for idiomatic Elixir, OTP, Ecto, Phoenix LiveView and operations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/elixir-phoenix-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "elixir", "phoenix", "liveview", "ecto"]
---

# Elixir Phoenix Skills - Setup Guide

**Source:** [igmarin/elixir-phoenix-skills](https://www.skills.sh/igmarin/elixir-phoenix-skills) via skills.sh - 1.3K combined installs across 51 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [igmarin/elixir-phoenix-skills](https://github.com/igmarin/elixir-phoenix-skills), 6 stars, MIT license, branch main, last pushed 2026-11-18, not archived. 34 SKILL.md files in a 78-file tree. Under skills/<name>/, one domain card per concern, with a shared planning pack and a catalog validator.

**Category:** Elixir and Phoenix Engineering Skills - OTP, Ecto, LiveView, channels, background jobs and quality gates.

**Quality Tier:** 🟡 Yellow - 19 of the 20 sampled skills are all-Pass; only code-review carries a single Snyk Warn cell and nothing fails.

A project-scoped skill set for Elixir work: 47 skills covering the language baseline, Ecto, LiveView, channels, background jobs, JSON APIs, testing, telemetry and code quality. The organising idea is one baseline plus narrow domain cards - `elixir-essentials` is the only language skill, and every other task picks the single card that matches the change, so an Ecto migration does not drag a generic Elixir manual into context with it.

The repo treats skills as a maintained artefact rather than a prompt dump. It ships a migration table mapping older skill names to their replacements, a validator (`python3 scripts/validate-catalog.py`) with unit tests, and a documented quality boundary for the consolidation that produced the current set. Routine work proceeds with focused evidence, and checkpoints are reserved for high-risk changes.

## Installation

```bash
# Clone and copy the skill folders into your agent
git clone https://github.com/igmarin/elixir-phoenix-skills
cp -r elixir-phoenix-skills/skills/* ~/.claude/skills/

# Validate the catalog after editing or updating
cd elixir-phoenix-skills && python3 scripts/validate-catalog.py
```

Install the `elixir-phoenix` profile and no other language profile in the same project: the README calls this out explicitly, because a second language baseline competes with `elixir-essentials` for the same trigger space.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ecto-essentials | 41 | Schema, changeset, migration and query conventions for Ecto work, and the entry the old Ecto convention pair now maps to. |
| elixir-essentials | 39 | The single language baseline: syntax, idioms and OTP conventions for any Elixir change. |
| phoenix-liveview-essentials | 35 | LiveView state, events, components and lifecycle conventions, replacing the older LiveView and convention pair. |
| phoenix-channels-essentials | 35 | Channel and socket conventions for realtime Phoenix features. |
| ecto-changeset-patterns | 35 | Changeset composition patterns with validation and error shaping. |
| phoenix-json-api | 34 | JSON and JSON:API controller, view and serialization conventions for Phoenix APIs. |
| oban-essentials | 33 | Oban job definitions, retries, queues and uniqueness for background work. |
| ecto-migration | 33 | Migration authoring and safety rules, including reversible changes and index strategy. |
| otp-essentials | 32 | GenServer, supervision tree and process design conventions for BEAM services. |
| code-quality | 32 | Credo configuration and quality gates consolidated from the older credo-config and quality entries. |

The remaining 41 indexed listings range from 3 to 31 installs.

## Why This Matters for Hermes Agents

Elixir is where an agent s generic web instincts do the most damage: it writes a GenServer for what should be a pure function, ignores changesets, or invents LiveView state that fights the socket lifecycle. A scoped domain card constrains exactly that. The one-baseline-plus-card structure also keeps context small, which matters on long Phoenix sessions where the agent would otherwise reload the same convention text on every turn. The repo s migration table is the piece worth copying into your own skill sets: renaming a skill silently breaks every reference, and a published old-to-new map is how you avoid a slow drift of dead trigger names.

## Usage

| You say | What happens |
|---|---|
| "Add a changeset for this schema" | ecto-essentials applies schema and changeset conventions instead of ad-hoc validation. |
| "Build a LiveView for the order list" | phoenix-liveview-essentials sets state, events and component structure. |
| "Write a migration that adds an index safely" | ecto-migration applies the migration and index strategy rules. |
| "Add an Oban worker for invoice sync" | oban-essentials defines the job, its queue, retries and uniqueness. |
| "Review this Phoenix controller" | code-quality and code-review apply the consolidated quality gates. |
| "Harden the login flow" | phoenix-liveview-auth plus phoenix-auth-customization cover the auth surfaces, with authorization kept separate. |

## Verification

```bash
# Confirm the baseline skill landed
ls ~/.claude/skills/elixir-essentials/SKILL.md
# Read the baseline contract
curl -s https://raw.githubusercontent.com/igmarin/elixir-phoenix-skills/main/skills/elixir-essentials/SKILL.md | head -n 12
# Validate the local catalog after edits
python3 scripts/validate-catalog.py
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ecto-essentials | Pass | Pass | Pass |
| elixir-essentials | Pass | Pass | Pass |
| phoenix-liveview-essentials | Pass | Pass | Pass |
| phoenix-channels-essentials | Pass | Pass | Pass |
| ecto-changeset-patterns | Pass | Pass | Pass |
| phoenix-json-api | Pass | Pass | Pass |
| oban-essentials | Pass | Pass | Pass |
| ecto-migration | Pass | Pass | Pass |
| otp-essentials | Pass | Pass | Pass |
| code-quality | Pass | Pass | Pass |
| testing-essentials | Pass | Pass | Pass |
| telemetry-essentials | Pass | Pass | Pass |
| req-http-client | Pass | Pass | Pass |
| mix-tasks-generators | Pass | Pass | Pass |
| liveview-streams | Pass | Pass | Pass |
| ecto-nested-associations | Pass | Pass | Pass |
| code-review | Pass | Pass | Warn |
| phoenix-pubsub-patterns | Pass | Pass | Pass |
| typespec-dialyzer | Pass | Pass | Pass |
| security-essentials | Pass | Pass | Pass |

Of the 60 sampled cells, 59 are Pass, 1 are Warn, and 0 are Fail; no sampled skill carries a Fail cell.

## Limitations

- Snapshot data, verified 2026-12-05: 1,306 combined installs across 51 indexed listings; 6 GitHub stars; MIT; last pushed 2026-11-18. Counts drift over time.
- Six GitHub stars and no releases: treat this as one author s working set rather than a maintained product, and pin the commit you install.
- The 51 indexed listings exceed the 47-skill claim, mostly through renamed or aliased entries that the migration table explains.
- The README assumes a shared planning pack with a `work-router`; installing the profile alone leaves the routing layer thin.
- Last push was 2026-11-18, so conventions track Elixir and Phoenix releases up to that date only.
- Four tail listings (code-review-playbook, phoenix-authentication, review-model-performance, creating-eval-scenarios) carry the same names the migration table retires, so expect overlap until you run the migration.

## Related

- [Claude Elixir Phoenix - Elixir/Phoenix Plugin Setup](/hermes/skills/catalog/claude-elixir-phoenix-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the elixir-phoenix profile in an Elixir project; a second language baseline competes for the same triggers.
- Keep the migration table beside your install so renamed skills do not leave dead references in prompts.
- Load the narrowest card that matches the change; the baseline alone is enough for routine edits.
- Run the validator after any edit to the skill set, including local additions of your own house rules.
- For auth work, pair the auth cards with a separate authorization rule of your own; the repo keeps those concerns apart on purpose.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
