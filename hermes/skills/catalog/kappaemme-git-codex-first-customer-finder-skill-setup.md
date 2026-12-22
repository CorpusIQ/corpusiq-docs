---
title: "First Customer Finder - Codex Prospecting Skill Setup"
description: "kappaemme-git/codex-first-customer-finder-skill: 0.1K combined installs across 1 listing; a Codex skill that finds evidence-backed first customers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kappaemme-git-codex-first-customer-finder-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "prospecting", "sales"]
---

# First Customer Finder - Setup Guide

**Source:** [kappaemme-git/codex-first-customer-finder-skill](https://www.skills.sh/kappaemme-git/codex-first-customer-finder-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 1,478 stars, MIT license, `main` branch, last pushed 2026-12-15, skill at `first-customer-finder/SKILL.md` with agents, references, and scripts (26 files).
**Category:** Sales prospecting / go-to-market
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

First Customer Finder is a Codex skill for founders looking for their first customers. Share a product URL, repository, or short description, and Codex looks for people who have publicly described a problem your product could solve. Each match includes the source, its publication date when available, what to verify, and a draft you can edit.

The hard rule is stated up front: you decide whether to reach out, and the skill never sends messages, submits forms, follows, comments, or changes a CRM. A found route is not permission to advertise.

Search runs across accessible public signals: X posts, GitHub issues, forums, product reviews, company pages, and search engines. Candidates are qualified with a weighted score across pain strength, product fit, timing, public reachability, and evidence quality, and every primary prospect needs an inspected original source. Modes range from quick (up to 5 prospects) to deep (up to 20 plus repeated-pattern analysis) and include design-partners, b2b, community, switching, local, and interviews.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add kappaemme-git/codex-first-customer-finder-skill
```

The README's own install paths both target Codex. From a checkout:

```bash
git clone https://github.com/Kappaemme-git/codex-first-customer-finder-skill.git
cd codex-first-customer-finder-skill
node scripts/install.js
```

Or the latest npm release:

```bash
npx --yes codex-first-customer-finder-skill@latest
```

Both install into `$CODEX_HOME/skills/first-customer-finder` or `~/.codex/skills/first-customer-finder`. A custom directory takes `--skills-dir /path/to/skills`. Restart Codex after an update. Requirements are Node.js for the installer, Python 3.9+ for the local helpers, and a Codex environment with web search or browser access for live research. No third-party Python dependencies, data-broker subscription, or skill-specific API key is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| first-customer-finder | 149 | Find potential first customers, beta users, and design partners from public demand signals. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Finding first customers is a research problem before it is a sales problem, and it is exactly the kind of task a grounded agent can do well: search public signals, attribute evidence correctly, and assemble a shortlist a founder can actually act on. This skill packages that into a repeatable workflow with a file-shaped output.

The evidence discipline is the part worth copying. Every primary prospect needs an inspected original source, unknown signal dates cap the timing score, and no suitable verified route caps reachability. Numerical scores are research priorities, not conversion probabilities, and they cannot override missing, contradictory, or misattributed evidence.

The privacy boundary is the second idea worth adopting. The skill restricts itself to public, intentionally shared professional information, does no private email discovery or data-broker enrichment, and never acts on a prospect's behalf. That keeps an agent useful without turning it into a spam cannon.

For a Hermes-style agent, the output contract is also notable: a ranked report, a spreadsheet-safe CSV, an optional interactive HTML report, and a local history with stable IDs, so feedback and review dates persist across runs without ever leaving the workspace.

## Usage

| You say | What happens |
|---|---|
| "Use $first-customer-finder to find 5 potential customers for [PRODUCT URL]" | Searches public signals and returns a ranked shortlist with sources and drafts. |
| "Find five teams switching from X, with a verified route and a score of at least 75" | Checks switching intent and migration constraints, then applies both filters before the top five. |
| "Find local studios in Milan and prepare interview questions" | Verifies locations separately from demand and tailors questions to each workflow. |
| "Give me an interactive report" | Emits searchable cards with filters, evidence, and offline draft copying. |
| "Compare this shortlist with last week's" | Shows additions, absences, and changes to score, stage, source, and route. |
| "I contacted P1. Remember that and exclude it from the next search" | Records the outcome locally and excludes the prospect from future runs. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Kappaemme-git/codex-first-customer-finder-skill/main/first-customer-finder/SKILL.md | head -12
```

After installing, run the offline demo to confirm the helpers work without an API key or Codex session:

```bash
git clone https://github.com/Kappaemme-git/codex-first-customer-finder-skill.git
cd codex-first-customer-finder-skill
python3 examples/run_demo.py
```

The demo prints two local HTML report links using fictional data.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| first-customer-finder | Pass | Pass | Warn |

The sample covers the only indexed listing. The skill passes the Gen Agent Trust Hub and Socket and carries a Snyk Warn. The scripts validate structure and consistency locally and cannot prove a public statement true, so review the skill's own sources before acting on any prospect.

## Limitations

- Snapshot data, verified 2026-12-22: 149 combined installs across 1 indexed listing; 1,478 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- This is a single-skill repository; the one indexed listing is the entire catalog.
- The npm release can lag behind the changes on `main`; the checkout installer is the way to get the latest features.
- Live research requires a Codex environment with web search or browser access; the offline demo uses fictional data only.
- Search does not bypass login walls or qualify candidates from snippets alone; blocked sources are reported as coverage gaps.
- Scores are research priorities, not conversion probabilities, and a passing score does not grant permission to contact anyone.

## Related

- [Outbound Engine - 36 Skill B2B Outbound System Setup](/hermes/skills/catalog/outbound-engine-skills-setup)
- [UX Pilot User Interview Skill - Setup Guide](/hermes/skills/catalog/uxpilot-user-interview-setup)
- [Advise Project Approach - Evidence-First Planning Setup](/hermes/skills/catalog/aaravkashyap12-advise-project-approach-setup)
- [Alibaba Skill-Up - Skill Evaluation and Evolution](/hermes/skills/catalog/alibaba-skill-up-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for a time window (for example "the last 30 days") to apply `--within-days` and exclude older and undated signals.
- Keep the research folder out of version control and delete a product folder when you no longer want its stored data; history stays local to the workspace.
- Record real outcomes (contacted, replied, not interested, customer) from your report only; they are never inferred from a draft.
- Use the fictional demo first to learn the report format without spending Codex or API time.
- Recheck original sources before acting; the comparison scripts cannot detect edits to text at the same link.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
