---
title: "China Legal Skills - Chinese Legal Workflow Suite Setup"
description: "pa1nrui1/legal-skills: 0.1K combined installs across 5 listings; Chinese legal workflow skills for AI agents, from consultation to litigation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pa1nrui1-legal-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "legal", "china law", "contract", "litigation"]
---

# China Legal Skills - Setup Guide

**Source:** [pa1nrui1/legal-skills](https://www.skills.sh/pa1nrui1/legal-skills) via skills.sh - 0.1K combined installs across 5 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 131 stars, MIT license, `main` branch, last pushed 2026-07-03, skills under `skills/legal/<name>/SKILL.md` (58 skill folders per the repository's own badge, plus an entry SKILL.md at the root), 545 files.
**Category:** Chinese legal workflows (consultation, civil litigation, criminal defense, labor disputes, bankruptcy, contracts, compliance, document delivery)
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 3 Pass, 2 Warn, 1 Fail.

legal-skills is a suite of Chinese legal workflow skills for AI agents, maintained by pa1nrui1, a practicing lawyer. It organizes legal consultation, civil litigation, criminal defense, labor disputes, bankruptcy, contracts, compliance, legal research and document delivery into reviewable, traceable, locally adaptable workflows, and it ships about 58 skills under skills/legal/.

skills.sh indexes 5 listings. china-legal-skills is the public entry skill: it routes the agent to the master legal-work controller skill 法律工作总控, which handles semantic routing, matter isolation, material readback, statute and case verification, source boundaries and the shared quality gate before dispatching to a specific sub-skill.

## Installation

```bash
npx skills add https://github.com/pa1nrui1/legal-skills -l
npx skills add https://github.com/pa1nrui1/legal-skills --skill china-legal-skills
```

china-legal-skills is the entry skill. It tells the agent to read skills/legal/法律工作总控/SKILL.md first, making the master controller the router and shared quality gate. As a plain skills directory, clone the repo and copy the folder into your agent's skills directory, for example `git clone https://github.com/pa1nrui1/legal-skills.git` then `rsync -a legal-skills/skills/legal/ ~/.codex/skills/legal/`. As a Codex plugin, run `codex plugin marketplace add pa1nrui1/legal-skills --sparse .codex-plugin --sparse skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| china-legal-skills | 134 | Entry skill that routes the agent to the master legal-work controller and shared quality gate before dispatching to a Chinese legal sub-skill. |
| 法律Wiki知识库查询 | 1 | Query the legal Wiki knowledge base by offense, domain or keyword and return knowledge cards or full text. |
| 法律文章quai味道 | 1 | Detect and strip AI-flavored phrasing from legal writing for polishing and de-AI editing. |
| 微信文章转换为markdown | 1 | Convert legal text or WeChat legal articles into clean Markdown, removing promotional noise. |
| law-to-markdown | 1 | Convert statutes and regulation files (txt, docx, pdf) into Markdown. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Legal work is the classic case where a model that "answers the question" is not enough: real matters mix facts, evidence, procedure, deadlines, authorization, retrieval, formatting and the delivery audience. This suite decomposes that into reviewable units, so the agent is pushed to read material, re-check key facts, disclose source and verification status, and flag missing material before drafting.

The master controller plus quality gate is the notable design: formal Word and Feishu deliverables must pass a pre-delivery review and export check, which is the difference between a plausible draft and a file a lawyer can actually sign off on.

For a Hermes agent the suite is a routing and discipline layer over Chinese legal workflows. It is explicitly not legal advice; every output is a working draft for a qualified professional to review, and the README says so up front.

## Usage

| You say | What happens |
|---|---|
| "Route this legal task" | The china-legal-skills entry reads the master controller and dispatches to the right sub-skill. |
| "Review this contract" | The contract review skill checks risk, produces a problem list and a Word redline. |
| "Convert these statutes to Markdown" | Loads law-to-markdown and converts txt, docx or pdf statute files. |
| "Query the Wiki for this offense" | Loads 法律Wiki知识库查询 and returns a knowledge card or full text. |
| "Remove the AI phrasing from this article" | Loads 法律文章quai味道 and strips AI-flavored expressions. |
| "Convert this WeChat article to Markdown" | Loads 微信文章转换为markdown and cleans promotional noise. |

## Verification

Confirm the entry skill and one sub-skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pa1nrui1/legal-skills/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/pa1nrui1/legal-skills/main/skills/legal/law-to-markdown/SKILL.md | head -8
```

After installing, check the skills are present in the agent's skills directory and read the entry skill's frontmatter for the routing instruction.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| china-legal-skills | Pass | Warn | Pass |
| 法律Wiki知识库查询 | not parsed | not parsed | not parsed |
| 法律文章quai味道 | not parsed | not parsed | not parsed |
| 微信文章转换为markdown | not parsed | not parsed | not parsed |
| law-to-markdown | Warn | Pass | Fail |

The sample covers all 5 indexed listings. Three of the five (法律Wiki知识库查询, 法律文章quai味道 and 微信文章转换为markdown) returned not parsed across all three scanners, so their verdicts are unknown. The two parsed skills carry 3 Pass, 2 Warn and 1 Fail: china-legal-skills has a Socket Warn, and law-to-markdown has a Gen Agent Trust Hub Warn and a Snyk Fail.

## Limitations

- Snapshot data, verified 2026-12-31: 138 combined installs across 5 indexed listings; 131 GitHub stars; MIT; last pushed 2026-07-03. Counts drift over time.
- Three of the five sampled listings returned not parsed security verdicts, so their security posture is unverified.
- Only 5 listings are indexed on skills.sh, so the index covers the entry point and helpers rather than the full 58-skill suite.
- Content and skill names are primarily Chinese, so the agent needs Chinese-language capability.
- The repository is not legal advice: outputs are working drafts for a lawyer or legal professional to review.

## Related

- [Lawve AI Legal Skills - Curated Agent Skills for Legal Work](/hermes/skills/catalog/lawve-ai-awesome-legal-skills-setup)
- [JP Law - Japanese Legal Research Skill Setup](/hermes/skills/catalog/highbridgedragon-jp-law-skill-setup)
- [Claude for Legal Skills - Anthropic Legal Workflow Suite](/hermes/skills/catalog/claude-for-legal-skills-setup)
- [Skala Legal Skills - Startup Legal Skill Suite Setup](/hermes/skills/catalog/skala-io-skala-legal-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the china-legal-skills entry skill and let the master controller route to the right sub-skill.
- Configure identity, workspace, client ledger and credential placeholders before real business use.
- Keep real client material, case files and credentials out of the public repository.
- Expect Chinese-language outputs and skill names, and review the three not parsed skills manually first.
- Treat every output as a draft for professional review, not a legal opinion.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
