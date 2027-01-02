---
title: "PGYER Skill - App Beta Distribution Setup"
description: "pgyer/pgyer-skill: 0.2K combined installs across 1 listing; upload ipa/apk/hap builds to PGYER, fetch install links and wire CI/CD distribution."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pgyer-pgyer-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "beta distribution", "ci cd", "mobile"]
---

# PGYER Skill - Setup Guide

**Source:** [pgyer/pgyer-skill](https://www.skills.sh/pgyer/pgyer-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 1 star, NOASSERTION on GitHub (README states MIT), `main` branch, last pushed 2026-12-07, skill at the repository root (SKILL.md) with references, scripts, examples and docs, 22 files.
**Category:** Mobile app beta distribution (upload ipa/apk/hap, fetch install links and QR codes, wire CI/CD to PGYER)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 0 Pass, 1 Warn, 2 Fail.

pgyer-skill is the official PGYER agent skill for iOS, Android and HarmonyOS beta distribution. PGYER is a widely used Chinese beta-distribution service, and the skill lets an agent upload an ipa, apk or hap build, hand the install link and QR code to the user, query app information and historical versions, and generate CI/CD templates including one that builds every pull request and posts the install link on it.

It does not reinvent the transport: when the official PGYER MCP server is installed it calls that first, otherwise it falls back to the PGYER CLI (`npx -y @pgyer/cli`) or the official bundled shell script, all of which hit the same PGYER API. It installs into Claude Code, Cursor, Windsurf, Codex, OpenCode, Gemini and 50 or more agents.

## Installation

```bash
npx skills add PGYER/pgyer-skill
npx skills add PGYER/pgyer-skill -g
npx skills add PGYER/pgyer-skill -g -a claude-code
```

Manual install without npx: clone the repository and run `./install.sh`, which installs to ~/.claude/skills/pgyer for Claude Code only. Sign in once with `npx -y @pgyer/cli@latest auth login`, or set `PGYER_API_KEY` for CI. The optional MCP server (Node.js 20.19 or newer) is added with claude mcp add (scope user, server name pgyer) pointing at the launch command `npx -y @pgyer/cli mcp`, or the equivalent codex mcp add command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pgyer | 157 | Upload ipa/apk/hap builds for beta testing, fetch install links and QR codes, query app versions, and wire CI/CD including a build for every pull request. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Mobile beta distribution is manual drudgery: build locally, open a web console, upload the binary, copy the link, paste it somewhere the tester can reach. This skill collapses that into a spoken instruction, and it is written by the platform itself, so the install link, version and QR code come back in the platform's own format.

For builders, the CI/CD templates are the reusable part. The repository ships GitHub Actions, GitLab CI and fastlane examples, including a per-pull-request workflow that builds an artifact and comments the install link on the PR, so testers get a fresh build on every change without a release engineer in the loop.

The routing layer is also worth noting: the skill checks for MCP tools first, then the CLI, then the bundled script, so the same request works whether the host has the MCP server or only curl.

## Usage

| You say | What happens |
|---|---|
| "Build it, upload to PGYER and send me the install link" | Uploads the build and hands back the install link for that exact build. |
| "Upload build/release/app.apk with password install" | Uploads the APK with the requested install settings. |
| "Which apps do I have on PGYER" | Lists the account's apps via MCP, CLI or the HTTP API. |
| "Add a GitHub Action to publish my Android build" | Writes a CI template that builds and publishes to PGYER. |
| "Build every pull request and post the install link" | Writes a per-PR CI template that comments the install link on each PR. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/PGYER/pgyer-skill/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the routing rules.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pgyer | Fail | Warn | Fail |

The single sampled listing fails two of three scanners (Gen Agent Trust Hub and Snyk) and warns on Socket. That is the weakest sampled verdict in this sweep; review the skills.sh security page and the bundled upload script before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 157 combined installs across 1 indexed listing; 1 GitHub star; NOASSERTION; last pushed 2026-12-07. Counts drift over time.
- The skill fails two of three security scanners (Gen Agent Trust Hub and Snyk) and warns on Socket.
- The skills.sh source is lowercase pgyer/pgyer-skill while the README and install command use PGYER/pgyer-skill.
- GitHub reports NOASSERTION while the README states MIT; the bundled scripts/pgyer_upload.sh retains its upstream license terms.
- Distribution requires a PGYER account and API key; a separate CI-upload key is recommended for agents and CI.

## Related

- [App Store Review Skill - iOS and Android Compliance Setup](/hermes/skills/catalog/devsemih-appstore-review-skill-setup)
- [App Store Compliance - Rejection Prevention Playbook Setup](/hermes/skills/catalog/mjmirza-app-store-compliance-setup)
- [Mobile MCP Skill - iOS and Android Device Control Setup](/hermes/skills/catalog/mobile-next-mobile-mcp-setup)
- [Expo Skills - React Native App Development Suite](/hermes/skills/catalog/expo-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use a CI-upload type API key for agents and CI; it can only upload and read results and can be revoked independently.
- Never write the API key into a project config file; use the CLI login or the PGYER_API_KEY environment variable instead.
- For large uploads in Codex, raise the MCP server tool timeout so the upload does not time out.
- After an upload, the agent puts the install link first, then the version, QR code and install method.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
