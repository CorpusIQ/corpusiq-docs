---
title: "AWS Startups Skills - Startup Builder Suite Setup"
description: "awslabs/startups - 1.6K combined installs: official AWS plugins and skills for building, migrating, and advising startups on AWS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/awslabs-startups-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "aws", "startups", "migration"]
---

# AWS Startups Skills - Setup Guide

**Source:** [awslabs/startups](https://www.skills.sh/awslabs/startups) via skills.sh - 1.6K combined installs across 15 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [awslabs/startups](https://github.com/awslabs/startups), 32 stars, Apache-2.0 license, branch main, last pushed 2026-12-08, not archived. Skills live under advisor/plugins/aws-startup-advisor/skills/, migrate/plugins/migration-to-aws/skills/, and solution-architecture/plugins/aws-startups-solution-architecture/skills/, with Claude Code, Codex, and .agents plugin marketplace manifests.

**Category:** Cloud Platform (AWS) - startup build, migration, and architecture guidance.

**Quality Tier:** 🟡 Yellow. 8 Pass, 1 Warn, 0 Fail across 3 sampled skills; start-building-for-startups carries a Snyk Warn.

awslabs/startups is the AWS Labs repository that hosts the aws-startup-advisor plugin plus migration and solution-architecture plugins for startup builders on AWS. It bundles copy-paste prompts for AI coding agents, a startup knowledge base, stage-aware architecture advice, interactive scaffolding, and a full migration toolkit for moving GCP, Azure, and Heroku workloads to AWS and rewriting LLM SDK calls to Amazon Bedrock.

The README marks the repository deprecated: the aws-startup-advisor and migration-to-aws plugins have moved to aws/agent-toolkit-for-aws, which is where new installs should come from. The aws-startups-solution-architecture plugin has not moved and remains in this repository.

## Installation

New installs should come from the successor, aws/agent-toolkit-for-aws, which bundles all twelve aws-startup-advisor skills plus the seven migration-to-aws skills. Claude Code:

```
/plugin marketplace add aws/agent-toolkit-for-aws
/plugin install aws-startup-advisor@agent-toolkit-for-aws
```

Codex:

```
codex plugin marketplace add aws/agent-toolkit-for-aws
codex plugin install aws-startup-advisor@agent-toolkit-for-aws
```

If you already installed from this repository, remove the old marketplace so you do not run two copies of the same skills:

```
/plugin uninstall aws-startup-advisor@startups-for-aws
/plugin uninstall migration-to-aws@startups-for-aws
/plugin marketplace remove startups-for-aws
```

aws-startups-solution-architecture has not moved; to keep using it, keep this marketplace added and install only that plugin:

```
/plugin install aws-startups-solution-architecture@startups-for-aws
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| prompt-library-for-startups | 205 | copy-paste AWS prompts for AI coding agents (MVP scaffolding, RAG chatbot, security baseline, cost anomaly detection) plus installable agents |
| start-building-for-startups | 204 | interactive discovery and implementation: gathers requirements, scans the codebase, writes an AWS scaffold into the project |
| knowledge-base-for-startups | 204 | AWS Startups reference content: Activate FAQ, credits guide, programs, sample architectures, hundreds of learn articles |
| architect-for-startups | 191 | stage-aware architecture advice (pre-revenue through Series B+) tuned to team size, runway, and credits |
| agent-advisor | 152 | runtime selection and planning for AI agents on AWS: AgentCore vs ECS vs EKS vs Lambda, migration plan, deployable POC |
| gcp-to-aws | 147 | GCP-to-AWS migration: scan Terraform, billing, and code; map services; estimate cost; generate Terraform and scripts |
| heroku-to-aws | 144 | Heroku-to-AWS migration: dyno sizing, addon mapping, cost estimation, Terraform generation |
| llm-to-bedrock | 140 | rewrite OpenAI, Gemini, or Anthropic SDK calls to the Amazon Bedrock Converse API; evaluate quality; deliver a merge-ready branch |
| tf-best-practices | 135 | read-only Terraform policy gate plus authoring posture rules for generated infrastructure as code |

The remaining 6 indexed listings range from 1 to 54 installs.

## Why This Matters for Hermes Agents

Cloud migration and startup architecture are tasks where an agent can confidently produce a plan that is subtly wrong: a GCP service does not always map to the AWS service it looks like, an LLM SDK rewrite changes behavior in ways that only a golden-dataset evaluation catches, and the right agent runtime depends on workload shape, not preference. This suite encodes those rules as deterministic skills: gcp-to-aws and heroku-to-aws run discovery, mapping, cost estimation, and Terraform generation as explicit phases; llm-to-bedrock rewrites SDK calls and evaluates output quality against Bedrock; agent-advisor scores runtimes (AgentCore, ECS, EKS, Lambda, MicroVMs) and decomposes multi-workload systems into units. The read-only tf-best-practices gate reports whether generated Terraform passes rather than editing it, which is the right separation between an author and a verifier. The deprecation notice is itself the most important fact for a builder to copy: AWS routes new development to aws/agent-toolkit-for-aws, so anything installed from this repository is frozen and should be migrated.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new startup app on AWS" | start-building-for-startups runs discovery and writes the architecture into the codebase |
| "Which AWS services should I use at pre-revenue?" | architect-for-startups gives stage-aware advice tuned to runway and credits |
| "Move my GCP infrastructure to AWS" | gcp-to-aws scans Terraform, billing, and code, then generates a migration plan |
| "Rewrite my OpenAI calls to Amazon Bedrock" | llm-to-bedrock rewrites the SDK calls and evaluates output against a golden dataset |
| "Where should I run my AI agent on AWS?" | agent-advisor scores the runtimes and builds a deployable POC |
| "What credits can I get from AWS Activate?" | knowledge-base-for-startups answers from the bundled reference tree |

## Verification

```bash
# Confirm two representative skills resolve on the main branch before installing
curl -sL https://raw.githubusercontent.com/awslabs/startups/main/advisor/plugins/aws-startup-advisor/skills/architect-for-startups/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/awslabs/startups/main/advisor/plugins/aws-startup-advisor/skills/gcp-to-aws/SKILL.md | head -20
```

Both URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| prompt-library-for-startups | Pass | Pass | Pass |
| start-building-for-startups | Pass | Pass | Warn |
| knowledge-base-for-startups | Pass | Pass | Pass |

start-building-for-startups carries a Snyk Warn; the other 2 sampled skills pass all three scanners. Only 3 of 15 indexed listings carry a sampled verdict.

## Limitations

- Snapshot data, verified December 7, 2026: 1,636 combined installs across 15 indexed listings; 32 GitHub stars; Apache-2.0 license; last pushed 2026-12-08. Counts drift over time.
- The repository is deprecated: aws-startup-advisor and migration-to-aws moved to aws/agent-toolkit-for-aws and receive no further updates here, so install from the successor to get fixes.
- Only 3 of 15 indexed listings carry a skills.sh security verdict; the other 12 are unscanned.
- The install index and the tree overlap but are not one-to-one: llm-to-bedrock and tf-best-practices appear under both advisor/plugins/aws-startup-advisor/skills/ and migrate/plugins/migration-to-aws/skills/, the aws-architect listing corresponds to a reference file rather than a skill directory, and migration-to-aws is a plugin name rather than a standalone skill.
- The pushed date (2026-12-08) is one day after the December 7, 2026 snapshot date, likely a timezone artifact.
- llm-to-bedrock requires the gcp-to-aws skill installed alongside it; its Assess phase delegates entirely to gcp-to-aws.

## Related

[AWS Agent Skills - Per-Service Cloud Engineering Setup](/hermes/skills/catalog/aws-agent-skills-setup) | [AWS Agent Plugins - Official AWS Plugin Suite Setup](/hermes/skills/catalog/aws-agent-plugins-setup) | [Production Grade Skills - Agent Engineering Setup](/hermes/skills/catalog/production-grade-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install from aws/agent-toolkit-for-aws, not this repository, so you receive the successor's IAM condition keys, CloudWatch metrics, and continued updates.
- Remove the old startups-for-aws marketplace if you previously installed from this repository to avoid running two copies of the same skills.
- Run llm-to-bedrock only alongside gcp-to-aws; its Assess phase delegates to it and has no standalone fallback.
- Let tf-best-practices report rather than edit: it is read-only by design and never touches .tf files or phase status.
- Keep aws-startups-solution-architecture installed from this repository only if you use multi-tenant isolation or the LLM-reviewer pattern; everything else moved.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
