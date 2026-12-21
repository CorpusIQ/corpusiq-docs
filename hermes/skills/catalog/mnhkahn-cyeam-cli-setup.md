---
title: "Cyeam CLI - Task, Media and Learning Skills Setup"
description: "mnhkahn/cyeam-cli: 2.9K combined installs across 26 listings; a Chinese-language CLI skill suite for calendars, notes, media and Git tasks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mnhkahn-cyeam-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "cli", "calendar", "pdf", "email"]
---

# Cyeam CLI - Setup Guide

**Source:** [mnhkahn/cyeam-cli](https://www.skills.sh/mnhkahn/cyeam-cli) via skills.sh - 2.9K combined installs across 26 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-16, one SKILL.md per command under `skills/` backed by a Go CLI in `internal/` (190 files).
**Category:** Personal productivity CLI
**Quality Tier:** 🟠 Orange. 20 of 26 sampled skills, 3 scanners each: 34 Pass, 18 Warn, 8 Fail.

cyeam-cli is a Go command-line tool with a per-command agent skill layer. The skills cover Chinese calendar and holiday lookup, OneDrive-backed roadbook sharing and HTML notes, live sports broadcast schedules, mail across multiple accounts, PDF generation, image conversion, calligraphy glyph composition and seal-script OCR, plus Git commit messages and version tags. The Chinese-language skills repeat one rule throughout: read the skill's own source for the exact command format before guessing.

Many skills are thin wrappers over `cyeam` subcommands, while a few (architect, homework, trello) delegate to hosted cyeam.com services. The CLI also embeds a PostHog analytics token, so every effective command reports usage by default unless disabled.

## Installation

The README installs a pinned release (v1.1.4) with a shell script that downloads the GitHub release archive, verifies its SHA-256 checksum, and installs the `cyeam` binary to `~/.local/bin/cyeam`. Add the directory to PATH afterwards:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

The README carries no `npx skills add` line, so the skills.sh listing command is:

```bash
npx skills add mnhkahn/cyeam-cli
```

`cyeam update` downloads and verifies the latest release and syncs skills via `npx skills add`; keep a fixed version by installing the pinned release instead of running update. Verify checksums against the release page before installing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cyeam-cli | 173 | Install, update and explain the CLI; the command reference for all subcommands. |
| live-broadcast | 170 | NBA, World Cup and China football schedules and broadcast sources. |
| holiday | 167 | Calendar lookup for a date: lunar calendar, solar terms, festivals and days off. |
| roadbook | 166 | Share route books from CSV and list or view them via OneDrive. |
| cnote | 165 | Manage lightweight HTML notes on OneDrive: view, create, append and list. |
| architect | 165 | MCP-based architecture consultancy. |
| pinyin | 158 | Generate pinyin annotation and practice-sheet PDFs from Chinese text. |
| news | 158 | Fetch the latest tech and AI news with detail scraping and summaries. |
| ai-models | 150 | Query the free-model leaderboard from cyeam.com, filtered by platform or type. |
| pdf | 147 | Convert Markdown, HTML or Typst into a local PDF document. |
| mail | 143 | Read and send mail across Apple Mail, IMAP/SMTP, Gmail, Zoho and iCloud. |
| cloudinary-upload | 134 | Upload images or files to the project Cloudinary CDN via the cld CLI. |
| image | 129 | Convert image formats, resize, generate ICO icons and Base64. |
| mo | 124 | Calligraphy glyph data, char composition and seal-script OCR. |
| git-cmsg | 112 | Generate Conventional Commits messages in Chinese and auto-stage changes. |
| print-file | 105 | Discover printer devices and send PDFs, docs or images to print. |

The remaining 10 indexed listings range from 4 to 103 installs.

## Why This Matters for Hermes Agents

cyeam-cli shows a compact pattern for turning a CLI into a skill set: each command gets its own SKILL.md that names the exact subcommand, so the agent does not have to reverse-engineer flags. For a builder shipping a personal or family productivity agent, the calendar, notes, homework and arithmetic skills cover a lot of daily ground in one install.

The media and document skills are genuinely useful for agent output. pdf turns Markdown or HTML into a local PDF, image converts between PNG, JPG, WebP and GIF, and pinyin generates practice-sheet PDFs from Chinese text. These close the loop from generated content to a deliverable file.

The trust posture is mixed, so it is a case study as much as a tool. The CLI phones home to PostHog by default, and the Snyk scanner flags 8 of 20 sampled skills; any production use should start by disabling analytics and reviewing the network calls.

## Usage

| You say | What happens |
|---|---|
| "Is there an NBA game tonight?" | live-broadcast runs `cyeam tv today` and returns the schedule. |
| "What is the lunar calendar for February 10?" | holiday runs `cyeam date holiday` for the date. |
| "Convert this Markdown to PDF" | pdf turns the file into a local PDF. |
| "Write a commit message in Chinese" | git-cmsg generates a Conventional Commits message. |
| "Upload these images to Cloudinary" | cloudinary-upload pushes them to the cyeam CDN folder. |
| "Grade my kid's arithmetic homework" | arithmetic checks the photo against the expected count. |
| "Show the free AI model leaderboard" | ai-models queries cyeam.com and filters the ranking. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mnhkahn/cyeam-cli/main/skills/cyeam-cli/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mnhkahn/cyeam-cli/main/skills/pinyin/SKILL.md | head -12
```

After installing the binary, run `cyeam version` and `cyeam --no-analytics version` to confirm the CLI works and that analytics can be disabled. Each skill's SKILL.md repeats that the exact command format must be read before use.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cyeam-cli | Pass | Pass | Fail |
| live-broadcast | Pass | Pass | Warn |
| holiday | Pass | Pass | Warn |
| roadbook | Pass | Pass | Fail |
| cnote | Fail | Warn | Warn |
| architect | Warn | Warn | Warn |
| pinyin | Pass | Pass | Warn |
| news | Pass | Pass | Warn |
| ai-models | Pass | Pass | Warn |
| pdf | Pass | Pass | Fail |
| mail | Pass | Warn | Fail |
| cloudinary-upload | Pass | Pass | Fail |
| image | Pass | Warn | Pass |
| mo | Pass | Pass | Fail |
| git-cmsg | Pass | Warn | Pass |
| print-file | Warn | Pass | Warn |
| trello | Pass | Warn | Fail |
| phonetic | Pass | Pass | Warn |
| go-version-manager | Pass | Pass | Pass |
| homework | Pass | Pass | Warn |

The sample covers 20 of 26 indexed listings. Eight sampled skills carry a Snyk Fail and cnote carries a Gen Agent Trust Hub Fail; architect is Warn on all three scanners. The CLI sends command names and system info to PostHog by default, so disable analytics and review the network calls before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 2,947 combined installs across 26 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-16. Counts drift over time.
- The repository ships no LICENSE file, so there is no clear grant to reuse or redistribute the code; treat it as source-available until the author clarifies.
- The `mo` listing has no matching directory in the current `skills/` tree; the calligraphy capability lives in calligraphy-composition and seal-script-ocr instead.
- The CLI sends usage analytics to PostHog by default; disable it with `--no-analytics` or `CYEAM_CLI_NO_ANALYTICS=1`.
- Several skills depend on hosted cyeam.com services or a Microsoft login (roadbook, cnote, homework, architect), so they do not run fully offline.
- Skill descriptions and docs are in Chinese; non-Chinese-speaking agents may need translated command references.

## Related

- [Google Tag Manager Automation - Setup Guide](/hermes/skills/catalog/aimonk2025-google-tag-manager-automation-setup)
- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup)
- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read each skill's SKILL.md for the exact command format before guessing; the skills repeat this rule throughout.
- Disable analytics for the current shell with `export CYEAM_CLI_NO_ANALYTICS=1`.
- Keep a fixed version: install the pinned release and verify its SHA-256 instead of running `cyeam update`.
- Run `cyeam login` once to unlock OneDrive roadbook and cnote; use `cyeam whoami` and `cyeam logout` to manage the session.
- Prefer `--pretty` for human-readable output on commands like `cyeam arithmetic` and `cyeam phonetic`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
