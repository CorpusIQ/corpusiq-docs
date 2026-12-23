---
title: "watermarks-remover - AI Watermark Stripping Setup"
description: "guillaumemeyer/watermarks-remover: 2.5K combined installs across 2 listings; a privacy-first skill that strips AI watermarks from content you own."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/guillaumemeyer-watermarks-remover-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "watermarks", "c2pa", "content provenance"]
---

# watermarks-remover - Setup Guide

**Source:** [guillaumemeyer/watermarks-remover](https://www.skills.sh/guillaumemeyer/watermarks-remover) via skills.sh - 2.5K combined installs across 2 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 31,074 stars, MIT license, `main` branch, last pushed 2026-12-21, one skill per directory under `skills/` with a stdlib Python service under `service/` and a Claude Code plugin, 306 files.
**Category:** content provenance / watermark removal (AI marks, C2PA, invisible Unicode, text rewriting)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

guillaumemeyer/watermarks-remover is a privacy-first tool that strips multi-vendor AI provenance marks from content you own. The skill is a thin client that drives a stdlib Python HTTP service over HTTP, so the agent host needs no Python of its own. It removes invisible Unicode (Layer A), rewrites statistical text watermarks (Layer B, best-effort), and strips C2PA/EXIF/XMP/container metadata from images, documents and media.

The two indexed listings map to the two shipped skills: remove-ai-marks (full and service-backed) and clean-user-facing-text (text-only and self-contained). The repository is also a Claude Code plugin and single-plugin marketplace, and it ships a deterministic PostToolUse hook that checks or cleans files the agent writes, so provenance stripping does not depend on the model remembering to run a skill.

## Installation

The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add guillaumemeyer/watermarks-remover
```

The README's own installer covers every supported host (Python 3.10+ stdlib, no dependencies): `python3 install_skill.py --skill remove-ai-marks --target claude-code` (targets include `claude-project`, `codex`, `codex-project`, `cowork` and `cursor`). For Claude Code the fastest route is the bundled plugin: `/plugin marketplace add guillaumemeyer/watermarks-remover` then `/plugin install watermarks-remover@watermarks-remover`. Start the service with `make serve` (or `python3 service/scripts/server.py --host 127.0.0.1 --port 8765`), then set `WATERMARKS_SERVICE_URL` if it is not on the default port.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remove-ai-marks | 1,529 | Strip multi-vendor AI provenance marks: invisible Unicode, statistical text watermarks, and C2PA/EXIF/XMP metadata across images, documents and media. |
| clean-user-facing-text | 976 | Clean and finalize authorized prose: audit invisible Unicode and rewrite while preserving facts, meaning and voice; text-only and self-contained. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

This is the rare provenance tool that is honest about what it can and cannot do. It separates verifiable removal (Unicode counts, metadata actions) from best-effort Layer B rewrites, so a Hermes agent can report which parts of a clean are guaranteed and which are probabilistic instead of claiming a vendor detector will fail.

The architecture matters for agent hosts: the skill is a thin HTTP client, so a Hermes agent running where Python is not installed can still drive the full cleaning service. The deterministic hook is the stronger guarantee, because it runs on every matching file write regardless of whether the model chooses to invoke a skill.

For text, the README is unusually direct about the tradeoff: stripping a statistical watermark means rewording a substantial fraction of the text, and rewording degrades copy. A Hermes agent that reads this skill will not oversell a rewrite pass as a magic eraser.

## Usage

| You say | What happens |
|---|---|
| "Strip the AI watermarks from this file" | Loads remove-ai-marks and drives the service to inspect and clean by format. |
| "Clean up this article for readers" | Loads clean-user-facing-text and rewrites prose while preserving facts and voice. |
| "Check if this image has C2PA metadata" | Inspects the file and reports provenance marks without changing it. |
| "Remove invisible Unicode from this text" | Runs the Layer A scrub over the text deterministically. |
| "Make sure nothing marked ships to git" | The PostToolUse hook or pre-commit gate reports or strips marks on written files. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/guillaumemeyer/watermarks-remover/main/skills/remove-ai-marks/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/guillaumemeyer/watermarks-remover/main/skills/clean-user-facing-text/SKILL.md | head -12
```

After installing, confirm the service answers with `curl -s http://127.0.0.1:8765/health`, then run `python3 install_skill.py --list` to see the two shipped skills.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remove-ai-marks | Pass | Pass | Warn |
| clean-user-facing-text | Pass | Pass | Warn |

The sample covers both indexed listings. Both carry a Snyk Warn and nothing fails. The skill itself ships no code (it is a thin HTTP client), but the underlying service is a substantial Python codebase, so re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 2,505 combined installs across 2 indexed listings; 31,074 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- Layer B text-watermark removal is a best-effort rewrite, not a guarantee: no tool can certify a vendor detector will fail, and rewording degrades copy.
- The deterministic guarantee (the hook) covers files the agent writes; text that only ever exists in the chat transcript still depends on the model following the skill.
- Text cleaning through the service requires a Layer B rewrite backend to be configured, or `/clean` rejects the request with HTTP 400.
- The service never calls vendor APIs; the Mistral detection check must be run separately if you want a vendor verdict.

## Related

- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)
- [Flutter BLoC Clean Architecture - App Architecture Setup](/hermes/skills/catalog/abdelhakrazi-flutter-bloc-clean-architecture-skill-setup)
- [AG-UI Skills - Agent-User Interaction Protocol Setup](/hermes/skills/catalog/ag-ui-protocol-ag-ui-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install clean-user-facing-text first: it is self-contained and needs no service, so it is the fastest path to trying the workflow.
- Start the service with `make serve` before using remove-ai-marks, and set WATERMARKS_SERVICE_URL if it is not on the default port.
- Run the hook in `check` mode first so findings go to the model instead of silently changing files.
- For text, prefer a non-origin model for the Layer B rewrite to avoid re-stamping the output.
- Use the pre-commit hook (watermarks-remover-check) to gate marked files before they reach git.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
