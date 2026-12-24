---
title: "PersonalSkills - Curated Agent Skills Collection Setup"
description: "niebloomj/personalskills: 8.2K combined installs across 81 listings; a portable catalog of pinned third-party and locally authored agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/niebloomj-personalskills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "engineering workflow", "aws", "security", "code review"]
---

# PersonalSkills - Setup Guide

**Source:** [niebloomj/personalskills](https://www.skills.sh/niebloomj/personalskills) via skills.sh - 8.2K combined installs across 81 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-21, one skill per folder under `skills/<name>/SKILL.md` plus a `catalog.json` pinning each skill to a reviewed commit and a `licenses/` folder for upstream notices, 554 files.
**Category:** Personal agent skills catalog (engineering workflow, AWS, security, writing and review skills).
**Quality Tier:** 🟠 Orange. 20 of 81 sampled skills, 3 scanners each: 38 Pass, 13 Warn, 9 Fail.

niebloomj/personalskills is a personal, portable collection of third-party and locally authored agent skills, each pinned to a reviewed commit in `catalog.json`. The repository is the source of truth, not a list of upstream installers: installation uses only local files and never executes upstream scripts or installs their dependencies.

The 81 indexed listings split into a few families. An AWS family spans CDK, containers, serverless, messaging, observability, billing and the Python SDK. A writing and review family covers plans, specs, tickets, code review, retros, handoffs and a Humanizer for AI-sounding prose. A security family includes skill-scanner, threat modeling, GitHub Actions review and the Trail of Bits sharp-edges catalog. Individual skills keep their own upstream licenses under `licenses/`.

## Installation

The README carries no `npx skills add` line. The skills.sh listing command is `npx skills add niebloomj/personalskills`, but the repository installs through its own sync script:

```bash
gh repo clone niebloomj/PersonalSkills ~/Documents/PersonalSkills
cd ~/Documents/PersonalSkills
python3 scripts/sync_skills.py
python3 scripts/sync_skills.py --apply
python3 scripts/sync_skills.py --audit
```

The first command previews changes without modifying anything. `--apply` backs up existing copies before replacing them, and `--audit` exits nonzero for unmanaged, divergent or retired skills. Installation requires Python 3.11+, symlink support and a persistent checkout. As a Claude Code plugin marketplace, run `claude plugin marketplace add niebloomj/PersonalSkills` then `claude plugin install niebloomj-skills@niebloomj-skills`, which installs every skill under one plugin name.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| to-tickets | 113 | Break a plan or spec into tracer-bullet tickets with blocking edges, published to the configured tracker. |
| agentic-actions-auditor | 113 | Audit GitHub Actions workflows for prompt-injection and security flaws in AI agent CI/CD integrations. |
| standards-spec-review | 112 | Review changes since a fixed point against repo coding standards and the originating spec, in parallel. |
| security-best-practices | 112 | Language- and framework-specific security best-practice reviews for Python, JavaScript/TypeScript and Go. |
| cold-email | 112 | Write B2B cold outbound with deliverability, follow-up sequences and anti-slop rules. |
| webapp-testing | 112 | Interact with and test local web apps with Playwright: screenshots, browser logs and element discovery. |
| requesting-code-review | 112 | Verify work meets requirements before merge by requesting a code review. |
| gh-address-comments | 112 | Address review and issue comments on the open GitHub PR using the gh CLI. |
| finding-duplicate-functions | 112 | Audit a codebase for semantic duplication where differently named functions do the same thing. |
| emil-design-eng | 112 | Emil Kowalski design-engineering philosophy for UI polish, animation decisions and interaction details. |
| codebase-design | 112 | Shared vocabulary for designing deep modules and finding deepening opportunities. |
| aws-deployment | 112 | Configure CI/CD with AWS CodePipeline, CodeBuild, CodeDeploy, CodeConnections and CodeArtifact. |
| triage | 111 | Move issues and external PRs through a triage state machine into agent-ready handoffs. |
| skill-scanner | 111 | Scan an agent skill for prompt injection, malicious scripts, permissions and supply-chain risk. |
| sentry-code-review | 111 | Code review following Sentry engineering practices across security, performance and testing. |
| security-threat-model | 111 | Repository-grounded threat modeling that enumerates trust boundaries, abuse paths and mitigations. |
| retro | 111 | Run a retrospective on a coding session. |
| handoff | 111 | Compact the current conversation into a handoff document for another agent. |
| gpt-image-2 | 111 | Generate and edit images with GPT Image 2 via the Codex CLI using a ChatGPT plan. |
| fastapi | 111 | Official FastAPI guidance for path operations, dependencies, Pydantic models and streaming. |
| domain-modeling | 111 | Build a project domain model: terminology, a GLOSSARY.md and ADRs. |
| chief-of-staff | 111 | Pursue a long-running goal in one session by coordinating subagents. |
| aws-cdk | 111 | Author, deploy and troubleshoot AWS infrastructure with CDK in TypeScript or Python. |
| writing-skills | 111 | Create, edit and verify agent skills before deployment. |
| writing-plans | 111 | Write a plan for a multi-step task from a spec before touching code. |
| writing-for-agents | 111 | Write documents for agents: skills, AGENTS.md and CLAUDE.md. |
| wait-what | 111 | Catch a message that did not land and re-pitch it. |
| verification-before-completion | 111 | Require verification commands and confirmed output before any success claim. |
| using-superpowers | 111 | Establish how to find and invoke skills at the start of a conversation. |
| using-git-worktrees | 111 | Ensure an isolated workspace exists for feature work via git worktrees. |
| typesafe-ai | 111 | Build with TypeSafe System One (Jev) models that answer typed questions with calibrated probabilities. |
| to-spec | 111 | Turn the current conversation into a spec published to the project issue tracker. |
| test-driven-development | 111 | Write tests before implementation for features and bugfixes. |
| systematic-debugging | 111 | Trace root causes systematically before proposing fixes. |
| supabase-postgres-best-practices | 111 | Supabase Postgres best practices for schema, queries, indexing, locking and RLS. |
| subagent-driven-development | 111 | Execute implementation plans with independent subagent tasks. |
| sharp-edges | 111 | Identify error-prone APIs and footgun configurations that enable security mistakes. |
| setup-pre-commit | 111 | Set up Husky pre-commit hooks with lint-staged, type checking and tests. |
| setup-matt-pocock-skills | 111 | Configure the repo issue tracker, triage labels and domain docs for the engineering skills. |
| seo-audit | 111 | Audit technical SEO, indexing, canonicals, redirects and traffic drops. |
| sentry-cli | 111 | Drive Sentry from the command line: issues, events, projects, API calls and auth. |
| second-opinion | 111 | Get independent code reviews from Codex or Antigravity. |
| review-animations | 111 | Review animation and motion code against a high craft bar. |
| playwright-cli | 111 | Automate browser interactions and test web pages with Playwright. |
| improve-codebase-architecture | 111 | Scan a codebase for deepening opportunities and present them as an HTML report. |
| implement-spec | 111 | Implement the result of to-spec and to-tickets in code. |
| i-have-adhd | 111 | Shape output for an ADHD reader: next action first, numbered steps, state restated. |
| humanizer | 111 | Rewrite AI-sounding prose so it reads human without changing the meaning. |
| grilling | 111 | Stress-test a plan, decision or idea with relentless questioning. |
| grill-with-docs | 111 | Sharpen a plan or design with an interview that also writes ADRs and a glossary. |
| github-actions-templates | 111 | Create production-ready GitHub Actions workflows for CI/CD. |
| gha-security-review | 111 | Review GitHub Actions workflows for exploitation and injection vulnerabilities. |
| finishing-a-development-branch | 111 | Decide how to integrate completed work and finish a development branch. |
| find-skills | 111 | Discover and install agent skills for a given task. |
| executing-plans | 111 | Execute an implementation plan inline as the implementer. |
| e2e-testing-patterns | 111 | Master end-to-end testing with Playwright and Cypress. |
| dispatching-parallel-agents | 111 | Run two or more independent tasks in parallel without shared state. |
| code-simplifier | 111 | Simplify code for clarity and maintainability without changing behavior. |
| choreograph | 111 | Coordinate several animating elements so a group reads as one motion. |
| changelog-automation | 111 | Generate changelogs from commits and PRs following Keep a Changelog. |
| break-ui | 111 | Feed worst-case data into a UI to surface layout and resilience bugs. |
| brainstorming | 111 | Required creative pre-work before building anything new. |
| aws-serverless | 111 | Route serverless requests across Lambda, API Gateway, EventBridge and Step Functions. |
| aws-sdk-python-usage | 111 | boto3 and botocore patterns for writing Python against AWS services. |
| aws-observability | 111 | Build and debug AWS observability with CloudWatch and the Omni context graph. |
| aws-messaging-and-streaming | 111 | Use SQS, SNS, EventBridge, MQ, Kinesis and Data Firehose correctly. |
| aws-containers | 111 | Build and deploy containers on EKS, ECS, Fargate and ECR. |
| aws-billing-and-cost-management | 111 | Analyze AWS costs, find savings, budgets, Savings Plans and rightsizing. |
| agents-md | 111 | Create and maintain concise AGENTS.md and CLAUDE.md project instruction files. |

The remaining 12 indexed listings range from 3 to 110 installs.

## Why This Matters for Hermes Agents

This collection is a curated answer to a real problem: an agent's skill directory usually grows by ad hoc installs, each with its own upstream and none pinned to a known-good revision. This repository pins every skill to a reviewed commit, so the skills an agent loads are reproducible and auditable, and a weekly workflow moves those pins forward through tests rather than by hand.

For a Hermes agent, the value is coverage plus discipline. The suite spans the whole loop: plan, spec, tickets, implement, debug, test, review, retro and handoff, with AWS, security and writing skills alongside. One checkout replaces a dozen loose installs, and the sync script audits for drift, retired skills and unexpected global copies.

The security family matters most for agents that touch other people's code: skill-scanner, agentic-actions-auditor and gha-security-review all read files someone else wrote and strip upstream pre-approval so a command still asks before it runs. That is exactly the posture an agent should take before executing anything it did not author.

## Usage

| You say | What happens |
|---|---|
| "Write a plan for this feature before any code" | Loads writing-plans, then writing-for-agents to keep the plan agent-readable. |
| "Review my branch against the spec and coding standards" | Loads standards-spec-review and runs the two reviews in parallel subagents. |
| "Audit this GitHub Actions workflow for injection" | Loads agentic-actions-auditor or gha-security-review to trace attacker-controlled inputs. |
| "This reads like AI slop, fix it" | Loads humanizer to strip the AI tells without changing the meaning. |
| "Break this UI with worst-case data" | Loads break-ui to feed long names, unbreakable emails and extreme numbers. |
| "Set up CI/CD on AWS CodePipeline" | Loads aws-deployment for the pipeline, buildspec and deploy strategy. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/niebloomj/personalskills/main/skills/aws-cdk/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/niebloomj/personalskills/main/skills/gpt-image-2/SKILL.md | head -12
```

After installing, run `python3 scripts/sync_skills.py --audit` from the checkout. It exits nonzero for unmanaged, divergent, retired or unexpectedly nested skills, so a clean exit means the install is consistent.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| to-tickets | Pass | Pass | Warn |
| agentic-actions-auditor | Pass | Warn | Warn |
| standards-spec-review | Pass | Pass | Warn |
| security-best-practices | Pass | Pass | Warn |
| cold-email | Pass | Pass | Warn |
| webapp-testing | Pass | Warn | Warn |
| requesting-code-review | Pass | Pass | Fail |
| gh-address-comments | Pass | Pass | Fail |
| finding-duplicate-functions | Pass | Warn | Pass |
| emil-design-eng | Pass | Pass | Warn |
| codebase-design | Pass | Pass | Pass |
| aws-deployment | Pass | Pass | Warn |
| triage | Pass | Pass | Fail |
| skill-scanner | Fail | Pass | Fail |
| sentry-code-review | Pass | Pass | Warn |
| security-threat-model | Pass | Pass | Fail |
| retro | Pass | Pass | Warn |
| handoff | Pass | Pass | Fail |
| gpt-image-2 | Pass | Pass | Pass |
| fastapi | Fail | Pass | Fail |

The sample covers 20 of 81 indexed listings: 38 Pass, 13 Warn and 9 Fail across the three scanners. The Fail cells land on requesting-code-review, gh-address-comments, triage, skill-scanner, security-threat-model, handoff and fastapi. The remaining 61 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-24: 8,152 combined installs across 81 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-21. Counts drift over time.
- This is a curated mirror, not upstream installers: content is pinned to reviewed commits, and the weekly update workflow moves pins forward automatically.
- Skills carry different upstream licenses kept under `licenses/`; the repository itself declares no single license.
- Installation needs Python 3.11+, symlink support and a persistent checkout. Individual skills may require their own tools or subscriptions; gpt-image-2 needs the Codex CLI and a suitable ChatGPT plan.
- The repository has 0 GitHub stars and only 20 of 81 listings were sampled for the security verdicts above.

## Related

- [Matt Pocock Skills - Engineering Workflows Setup](/hermes/skills/catalog/timschoch-mattpocock-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `python3 scripts/sync_skills.py` without `--apply` first; it previews changes before touching installed skills or profile data.
- Do not also install the Claude Code plugin on a machine that runs the sync, or each skill appears twice.
- Load skill-scanner or agentic-actions-auditor before running any skill you did not author; both read files written by others.
- Keep the checkout on an approved catalog revision; branch switches change the live skills, and moving the checkout breaks the links.
- Run the audit after every pull so retired or divergent skills surface as errors, not silent drift.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
