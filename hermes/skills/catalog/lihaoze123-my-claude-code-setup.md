---
title: "Lihaoze123 My Claude Code - Nix and C++ Skills Setup"
description: "lihaoze123/my-claude-code: 0.4K combined installs across 6 listings; Claude Code skills for NixOS, Nix packaging and competitive programming."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lihaoze123-my-claude-code-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "nixos", "nix", "competitive programming", "c++"]
---

# Lihaoze123 My Claude Code - Setup Guide

**Source:** [lihaoze123/my-claude-code](https://www.skills.sh/lihaoze123/my-claude-code) via skills.sh - 0.4K combined installs across 6 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 3 stars, no LICENSE file, `main` branch, last pushed 2026-03-07, skills under `skills/<name>/SKILL.md` with per-skill `rules/` folders plus a global `CLAUDE.md`, 71 files.
**Category:** Developer setup and engineering practice (NixOS, Nix packaging, competitive programming, technical writing)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 1 Warn, 0 Fail.

lihaoze123/my-claude-code is a small personal Claude Code setup built around two themes: Nix (configuring NixOS with flakes and packaging pre-compiled binaries) and C++ competitive programming (ACM-ICPC problem setting and the jiangly coding style). Each skill keeps its rules in a `rules/` folder loaded on demand, and a global `CLAUDE.md` instructs the agent to check for a relevant skill before any task.

The repository is minimal and dated: three stars, no README, and a last push in March 2026. The indexed listings and the current tree do not fully agree, so treat the catalog size with care.

## Installation

The repository carries no README and no documented install command. `npx skills add lihaoze123/my-claude-code` is the skills.sh listing command; the repo tree has no install script or README to follow.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nixos-best-practices | 318 | Configure NixOS with flakes, overlays and host organization, and debug config changes that do not apply. |
| xcpc-jiangly-style | 36 | Write C++ competitive programming solutions following jiangly's proven style patterns. |
| nix-packaging-best-practices | 30 | Package pre-compiled binaries (.deb, .rpm, .tar.gz, AppImage) for NixOS and handle missing libraries. |
| acm-icpc-problem-setting | 18 | Prepare algorithm competition problems: statement writing, test data and contest organization. |
| writing-best-practices | 12 | Create structured best-practices guides and technical documentation for teams or agents. |
| packaging-binary-for-nix | 1 | Indexed listing with no counterpart in the current tree; not described in the repository. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Nix is exactly the kind of domain where a model's general knowledge is both plausible and wrong: overlay scope, host organization and autoPatchelf details are easy to hallucinate and expensive to get wrong. These skills turn NixOS and Nix packaging into rule sets a Hermes agent loads on demand, so a configuration change that "does not apply" routes to concrete troubleshooting steps instead of a guess.

The competitive-programming side is style transfer, not just knowledge. `xcpc-jiangly-style` encodes a specific, proven C++ idiom (explicit types, minimal code, zero-indexing, no global namespace) as rules, which is the reusable pattern for any team that wants an agent to match a named code style rather than a generic one.

The trade-off is maturity. This is a three-star personal repo with no README, no license file at the root, and index-versus-tree drift, so a builder should read each skill's `rules/` before trusting it in production rather than installing blindly.

## Usage

| You say | What happens |
|---|---|
| "Set up NixOS with flakes" | Loads nixos-best-practices and applies flakes structure, overlay scope and host organization. |
| "Package this .deb for NixOS" | Loads nix-packaging-best-practices and patches the binary inside a reproducible Nix build. |
| "Write a Codeforces solution in C++" | Loads xcpc-jiangly-style and applies the style's structure, naming and I/O rules. |
| "Create a problem for our contest" | Loads acm-icpc-problem-setting for statement writing and test data generation. |
| "Write a best-practices guide for our team" | Loads writing-best-practices and structures the document with its validation rules. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lihaoze123/my-claude-code/main/skills/nixos-best-practices/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/lihaoze123/my-claude-code/main/skills/nix-packaging-best-practices/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nixos-best-practices | Pass | Pass | Warn |
| xcpc-jiangly-style | Pass | Pass | Pass |
| nix-packaging-best-practices | Pass | Pass | Pass |
| acm-icpc-problem-setting | Pass | Pass | Pass |
| writing-best-practices | Pass | Pass | Pass |
| packaging-binary-for-nix | not parsed | not parsed | not parsed |

All six sampled listings carry a verdict across 18 scanner cells: 14 Pass, 1 Warn (Snyk on nixos-best-practices) and 0 Fail. One listing, packaging-binary-for-nix, has no parsed verdict from any scanner, so it is unreviewed.

## Limitations

- Snapshot data, verified 2026-12-28: 415 combined installs across 6 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-03-07. Counts drift over time.
- The repository has no root LICENSE file even though some skill frontmatter claims MIT, so treat the licensing as unresolved rather than assuming a standard permissive grant.
- There is no README or install script; installation relies on the skills.sh listing command alone.
- Index and tree drift in both directions: packaging-binary-for-nix is indexed but absent from the tree, while agent-browser, code-simplifier and ui-ux-pro-max appear as bare directory names with no SKILL.md and no listing.
- The repo has not been pushed since March 2026, so the rules may lag current Nix and C++ practice.

## Related

- [CityPaul Dotfiles Skills - AI Coding Guidelines Setup](/hermes/skills/catalog/citypaul-dotfiles-setup)
- [Elithrar Dotfiles - Dev Environment and Agent Skills Setup](/hermes/skills/catalog/elithrar-dotfiles-setup)
- [Juparave Dotfiles - Flutter Riverpod Expert Setup](/hermes/skills/catalog/juparave-dotfiles-setup)
- [Python Skills - Engineering Standards Suite Setup](/hermes/skills/catalog/wdm-python-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read each skill's `rules/` folder before trusting it; the rules carry the specifics the SKILL.md summary leaves out.
- Treat the MIT claim in skill frontmatter as unconfirmed until the author adds a root license.
- Pair nix-packaging-best-practices with nixos-best-practices; packaging decisions and system configuration overlap.
- Verify any competitive-programming style against a judge before adopting it as a team standard.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
