---
title: "Odyssey4Me Agent Skills - Workspace and Git Suite Setup"
description: "odyssey4me/agent-skills: 4,253 combined installs across 13 indexed listings; skills for Google Workspace, Jira, GitLab, GitHub, Gerrit, and Confluence."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/odyssey4me-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "google workspace", "gitlab", "jira", "confluence"]
---

# Odyssey4Me Agent Skills - Setup Guide

**Source:** [odyssey4me/agent-skills](https://www.skills.sh/odyssey4me/agent-skills) via skills.sh - 4,253 combined installs across 13 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [odyssey4me/agent-skills](https://github.com/odyssey4me/agent-skills), 13 stars, Apache-2.0 license, branch main, last pushed 2026-12-04, not archived. 6 SKILL.md files under skills/<name>/ (google, gitlab, github, confluence, gerrit, jira) in a 92-file tree.

**Category:** Workspace and Git Suite Skills - Google Workspace, Jira, Confluence, and Git hosting integrations.

**Quality Tier:** 🟠 Orange - 6 sampled skills carry Snyk Fail cells plus 10 Warn cells.

odyssey4me/agent-skills is a portable, agent-agnostic skill suite that gives AI coding assistants integrations with Jira, Confluence, Google Workspace, GitHub, GitLab, and Gerrit. It ships six dedicated SKILL.md files under skills/<name>/ - google, gitlab, github, confluence, gerrit, and jira - each with references and, for five of the six, a Python CLI script under skills/<name>/scripts/, plus three skill templates and a pytest suite. The README installs the set through the vercel-labs skills CLI: `npx skills add odyssey4me/agent-skills`.

The google skill is the broadest of the six: it wraps Gmail, Calendar, Drive, Docs, Sheets, and Slides behind the gogcli CLI, and skills.sh indexes those six Workspace surfaces as separate listings (google-calendar, google-drive, gmail, google-docs, google-slides, google-sheets). That split is why skills.sh reports 13 indexed listings against 6 SKILL.md files. The 13th listing, code-review, corresponds to Gerrit's code-review workflows. Repo development uses Codex, and the checkout's skills are discoverable through .agents/skills for local development.

## Installation

```bash
# Install all skills
npx skills add odyssey4me/agent-skills

# Or install specific skills
npx skills add odyssey4me/agent-skills --skill google --skill jira

# Target a specific agent
npx skills add odyssey4me/agent-skills --skill jira -a codex

# Install globally
npx skills add odyssey4me/agent-skills --skill jira -g

# Update previously installed skills
npx skills update
```

The jira skill's setup step is `pip install --user requests keyring pyyaml pyadf`; confluence stores credentials in the system keyring.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| google-calendar | 1,220 | Google Calendar through the google skill's gogcli CLI, which covers Gmail, Calendar, Drive, Docs, Sheets, and Slides; indexed separately on skills.sh. |
| google | 845 | Google Workspace CLI for Gmail, Calendar, Drive, Docs, Sheets, and Slides using gogcli; search email, schedule meetings, manage files, edit documents, update spreadsheets, or create presentations. |
| gitlab | 305 | Create and manage GitLab issues, merge requests, pipelines, and repositories using the glab CLI; open MRs, review merge requests, check CI/CD pipelines, or list issues. |
| google-drive | 299 | Google Drive through the google skill's gogcli CLI; indexed separately on skills.sh. |
| gmail | 292 | Gmail through the google skill's gogcli CLI; indexed separately on skills.sh. |
| google-docs | 262 | Google Docs through the google skill's gogcli CLI; indexed separately on skills.sh. |
| github | 215 | Create and manage GitHub issues, pull requests, workflows, and repositories using the gh CLI; open PRs, merge, check repo actions, list issues, or create branches. |
| confluence | 198 | Search and manage Confluence pages and spaces using CQL; read, create, and update pages with Markdown support. |
| google-slides | 195 | Google Slides through the google skill's gogcli CLI; indexed separately on skills.sh. |
| jira | 139 | Search and manage Jira issues using JQL queries; create or update tickets and manage workflows, sprints, bugs, and the backlog. |
| gerrit | 135 | Submit, amend, and review Gerrit changes using the git-review CLI; manage patchsets and code reviews in Gerrit. |
| google-sheets | 113 | Google Sheets through the google skill's gogcli CLI; indexed separately on skills.sh. |
| code-review | 35 | Code review workflows covered by the Gerrit skill's git-review CLI; indexed separately on skills.sh. |

The table covers all 13 indexed listings; six of them ship a dedicated SKILL.md under skills/<name>/, and the other seven are skills.sh sub-listings with no separate SKILL.md in the repository.

## Why This Matters for Hermes Agents

For a Hermes agent this suite is a ready-made integration layer across the tools a typical development workflow touches. `npx skills add odyssey4me/agent-skills` pulls the whole set in, and each skill is a SKILL.md with YAML frontmatter plus a Python CLI script, so the agent can read the contract before acting. The google skill is the workhorse: it bundles Gmail, Calendar, Drive, Docs, Sheets, and Slides behind gogcli, so one skill covers six Workspace surfaces instead of six separate installs. gitlab and github give the agent mirror-image git-hosting coverage through glab and gh, which matters when a repo lives on one host but the agent is primed for the other. confluence and jira complete the Atlassian pair, letting the agent read and write pages or tickets without leaving the workspace. gerrit adds the git-review flow for patchset-based code review, a surface most agents handle poorly by default. The set is agent-agnostic and follows progressive disclosure, so activation stays cheap until a skill is actually needed.

## Usage

| You say | What happens |
|---|---|
| "Search my email for the latest invoice" | The google skill drives Gmail through gogcli and returns matching messages. |
| "Schedule a meeting for Thursday at 10" | The google skill creates the Calendar event through gogcli. |
| "Open a merge request on this repo" | The gitlab skill uses glab to create the MR and link it to the branch. |
| "Create a pull request from this branch" | The github skill uses gh to open the PR. |
| "Find all open bugs in this sprint" | The jira skill runs a JQL query and lists matching tickets. |
| "Update the design doc on Confluence" | The confluence skill reads or writes the page with Markdown support. |
| "Submit this patchset for review" | The gerrit skill uses git-review to push and manage the change. |

## Verification

```bash
# Confirm a skill landed (Claude Code path; see the user guide for other agents)
ls ~/.claude/skills/google/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/odyssey4me/agent-skills/main/skills/google/SKILL.md | head -n 5

# Confirm the README install command
curl -s https://raw.githubusercontent.com/odyssey4me/agent-skills/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| google-calendar | Pass | Pass | Fail |
| google | Warn | Warn | Warn |
| gitlab | Pass | Pass | Warn |
| google-drive | Pass | Pass | Fail |
| gmail | Pass | Pass | Fail |
| google-docs | Pass | Pass | Fail |
| github | Pass | Pass | Warn |
| confluence | Pass | Pass | Warn |
| google-slides | Pass | Pass | Fail |
| jira | Pass | Pass | Warn |
| gerrit | Pass | Pass | Warn |
| google-sheets | Pass | Pass | Fail |
| code-review | Pass | Warn | Warn |

Of the 39 sampled cells, 23 are Pass, 10 are Warn, and 6 are Fail; the six Fail cells are all Snyk verdicts on google-calendar, google-drive, gmail, google-docs, google-slides, and google-sheets.

## Limitations

- Snapshot data, verified 2026-12-05: 4,253 combined installs across 13 indexed listings; 13 GitHub stars; Apache-2.0 license; last pushed 2026-12-04. Counts drift over time.
- Only six of the 13 indexed listings ship a dedicated SKILL.md; the seven Workspace sub-listings and code-review have no standalone SKILL.md in the repo.
- Six sampled skills carry a Snyk Fail cell (google-calendar, google-drive, gmail, google-docs, google-slides, google-sheets), so vet those before production use.
- The jira skill needs `pip install --user requests keyring pyyaml pyadf` on top of the CLI install; confluence reads credentials from the keyring.
- Each integration needs its own authentication (Google OAuth, Git host tokens, Atlassian credentials), which is out of scope for the skill install itself.

## Related

- [Hermes Google Workspace Skills - CorpusIQ Docs](/hermes/skills/catalog/google-workspace) - native Google Workspace skills that overlap this suite's google skill surface.
- [RKnall Claude Skills - SVG Logo & GitLab Stack Setup](/hermes/skills/catalog/rknall-claude-skills-setup) - a GitLab-oriented skill suite for comparison.
- [Pi Skills - Search, Media and Google Tools](/hermes/skills/catalog/pi-skills-setup) - another Google tool surface worth comparing.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the whole set with `npx skills add odyssey4me/agent-skills`, then add only the integrations you need with `--skill`.
- The google skill is six Workspace tools in one; prefer it over the individual google-* listings to keep context lean.
- Use `npx skills update` to refresh already-installed skills after a release.
- Point the skills CLI at a specific agent with `-a codex` (or `-a claude`) when auto-detection picks the wrong one.
- For jira, install the Python deps (`pip install --user requests keyring pyyaml pyadf`) before first use.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
