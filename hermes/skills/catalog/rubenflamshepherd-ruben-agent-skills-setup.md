---
title: "Ruben Agent Skills - Git and Session Workflow Setup"
description: "rubenflamshepherd/ruben-agent-skills: 1.4K combined installs across 11 listings; ship commits, recover sessions and clean up Git branches."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rubenflamshepherd-ruben-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "git workflow", "session recovery", "automation"]
---

# Ruben Agent Skills - Setup Guide

**Source:** [rubenflamshepherd/ruben-agent-skills](https://www.skills.sh/rubenflamshepherd/ruben-agent-skills) via skills.sh - 1.4K combined installs across 11 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-14, 11 skills at `<name>/SKILL.md` in the repo root (38 files).
**Category:** Git workflow / agent session management
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 29 Pass, 3 Warn, 1 Fail.

A personal set of agent skills from Ruben Flam Shepherd for shipping changes, recovering agent sessions, cleaning up Git branches, naming devices, and maintaining creative systems. The 11 listings split between Git automation (checkout-commit-push-pr, soft-delete-git, ship-it), project infrastructure (add-google-analytics), session management (session-discovery, save-session-resume), and creative tooling (image-style-creator, quiet-impossibility, simple-bot-avatars, cultureship, inline-word-diff).

The three Git skills are designed to chain: ship-it orchestrates checkout-commit-push-pr and then soft-delete-git into one autonomous commit, merge and cleanup workflow, and the skill directories must remain siblings so ship-it can resolve its dependencies.

## Installation

Install selected skills globally with the Skills CLI, targeting the agents you use and naming the skills you want:

```bash
npx skills add rubenflamshepherd/ruben-agent-skills \
  --global \
  --agent pi codex claude-code \
  --skill add-google-analytics \
  --yes
```

Every pull request and push to `main` runs `scripts/validate-skills.sh`, which checks each skill directory independently with a pinned skills version and confirms whole-repository discovery finds the same number of skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| checkout-commit-push-pr | 203 | Full git workflow: branch, commit, push, open a PR and monitor CI until it passes. |
| soft-delete-git | 196 | Safely soft-delete a merged branch with git branch -d after updating the default branch. |
| ship-it | 191 | Orchestrates checkout-commit-push-pr then soft-delete-git: commit, merge the green PR, clean up. |
| add-google-analytics | 187 | Provision, install, verify and non-destructively repair GA4 for Next.js, Vite, static and Flask projects. |
| quiet-impossibility | 151 | Create and evaluate images in the Quiet Impossibility house style of tactile editorial photography. |
| image-style-creator | 139 | Develop a reusable image house style through reference curation and hypothesis testing. |
| session-discovery | 125 | Find, inspect and resume earlier Claude Code, Codex and Pi sessions. |
| save-session-resume | 91 | Record a session summary and resume command in session-resumes.md and on the clipboard. |
| cultureship | 60 | Name computers and devices in the spirit of Iain M. Banks's Culture ships. |
| inline-word-diff | 4 | Render a prose change as an inline word-level diff with strikethrough and bold. |
| simple-bot-avatars | 3 | Create friendly geometric bot avatars readable at small icon sizes. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

The Git skills encode a whole shipping loop that agents otherwise reconstruct ad hoc: create a dated branch, commit with a descriptive message, push, open a PR honoring the repo template, watch CI, then clean up the merged branch safely. ship-it turns that into one autonomous workflow, and soft-delete-git is careful about the one case that loses work: a branch that is not actually merged, where it escalates instead of force-deleting.

Session management solves a real continuity problem. session-discovery finds earlier sessions across Claude Code, Codex and Pi histories and copies a resume command, while save-session-resume writes a concise summary and resume line into a shared index and refreshes an existing entry instead of duplicating it.

The creative skills are narrower but illustrate a reusable pattern: image-style-creator packages a visual house style as an installable skill through reference curation, hypothesis testing and range validation, while inline-word-diff makes the approved wording exactly the wording applied.

## Usage

| You say | What happens |
|---|---|
| "Ship this change" | Runs checkout-commit-push-pr, then merges the green PR and cleans up the branch. |
| "Commit and open a PR" | Creates a branch if needed, commits, pushes and opens a pull request, then monitors CI. |
| "Soft delete this branch" | Updates the default branch and runs git branch -d, escalating if the branch is unmerged. |
| "Resume the session where I was building the dashboard" | Loads session-discovery and copies a command into the original working directory. |
| "Add Google Analytics to this Next.js app" | Loads add-google-analytics and provisions and verifies GA4 non-destructively. |
| "Make a Notion cover in the Quiet Impossibility style" | Loads quiet-impossibility and generates a tactile editorial image in that aesthetic. |

## Verification

Confirm a skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rubenflamshepherd/ruben-agent-skills/main/checkout-commit-push-pr/SKILL.md | head -8
```

After installing, run the repo's validator to confirm whole-repository discovery matches the expected skill count, and install the same validation as a pre-commit hook with `./scripts/install-hooks.sh`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| checkout-commit-push-pr | Pass | Pass | Fail |
| soft-delete-git | Pass | Pass | Pass |
| ship-it | Pass | Pass | Pass |
| add-google-analytics | Pass | Pass | Warn |
| quiet-impossibility | Pass | Pass | Pass |
| image-style-creator | Pass | Warn | Warn |
| session-discovery | Pass | Pass | Pass |
| save-session-resume | Pass | Pass | Pass |
| cultureship | Pass | Pass | Pass |
| inline-word-diff | Pass | Pass | Pass |
| simple-bot-avatars | Pass | Pass | Pass |

The sample covers 11 of 11 indexed listings. Every skill passes the Gen Agent Trust Hub; on Socket, ten pass and one warns (image-style-creator), and on Snyk, one fails (checkout-commit-push-pr) and two warn (add-google-analytics, image-style-creator). The checkout-commit-push-pr Snyk Fail is worth a review before letting it push and open PRs unattended.

## Limitations

- Snapshot data, verified 2026-12-20: 1,350 combined installs across 11 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-14. Counts drift over time.
- The repository has no LICENSE file, so there is no stated grant to reuse or redistribute the skills; treat them as source to read and evaluate, not code to fork into a product.
- ship-it depends on checkout-commit-push-pr and soft-delete-git being siblings in the same directory tree.
- add-google-analytics uses a keyless Google Cloud service account and stores non-secret GA resource state with each project; it is production-adjacent, so review its scripts before running it on a live site.
- The creative skills (image-style-creator, quiet-impossibility) generate or evaluate images and carry their own quality gates, but their output is only as good as the model driving them.

## Related

- [difit - Local Diff Viewer and Review Skills](/hermes/skills/catalog/difit-diff-review-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Brad Frost Skills - Design Systems and Limits Setup](/hermes/skills/catalog/bradfrost-skills-setup)
- [Craig Hewitt Skills - Founder, Sales and Creator Setup](/hermes/skills/catalog/craighewitt-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let ship-it own the full loop instead of invoking its two sibling skills by hand; it sequences merge and cleanup correctly.
- For squash-merged PRs, soft-delete-git verifies via gh before deleting, so keep the GitHub CLI authenticated.
- Save a session with save-session-resume before switching tasks; it refreshes an existing entry instead of duplicating.
- Run `./scripts/install-hooks.sh` once to make every commit validate skills; CI remains the required backstop since hooks can be bypassed.
- Keep checkout-commit-push-pr, ship-it and soft-delete-git in the same directory tree so ship-it resolves its dependencies.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
