---
title: "AWS Agent Skills - Per-Service Cloud Engineering Setup"
description: "itsmostafa/aws-agent-skills: 2,954 combined installs across 18 indexed listings of per-service AWS engineering skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aws-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "aws", "cloud engineering", "iaas"]
---

# AWS Agent Skills - Per-Service Cloud Engineering Setup

**Source:** [itsmostafa/aws-agent-skills](https://www.skills.sh/itsmostafa/aws-agent-skills) via skills.sh - 2,954 combined installs across 18 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [itsmostafa/aws-agent-skills](https://github.com/itsmostafa/aws-agent-skills), 1,176 stars, MIT license, branch main, last pushed 2026-11-30, not archived. Eighteen SKILL.md files live one per service under skills/<service>/SKILL.md, each with a supplementary deep-dive file such as skills/sqs/messaging-patterns.md or skills/iam/policies.md.

**Category:** AWS / cloud engineering - per-service AWS skills across 18 core services for coding agents.

**Quality Tier:** 🟡 Yellow. 10 of 18 skills sampled: 29 Pass, 1 Warn, 0 Fail verdicts across the three scanners. Snyk returned a single Warn on the sqs skill; Gen Agent Trust Hub and Socket were Pass on all sampled skills.

AWS Agent Skills packs a curated, LLM-optimized knowledge base for 18 core AWS services into individual skills. Each service gets its own SKILL.md with CLI reference, best practices and troubleshooting, plus a supplementary file for deeper topics such as IAM policies, SQS messaging patterns and Lambda debugging. The skills span storage (s3), compute (lambda, ec2), containers (ecs, eks), messaging (sqs, sns, eventbridge), identity (iam, cognito, secrets-manager), and more.

The credibility mechanism is local-first reasoning. The README positions the pack against the AWS MCP: instead of streaming live docs and schemas, these skills ship a pre-compressed knowledge base with real-world patterns and edge cases, which keeps the context window small and avoids MCP infrastructure and expanded credential exposure. A weekly workflow (weekly-aws-doc-check.yml) plus scripts/check-aws-updates.py checks AWS documentation for changes so the skills stay current.

## Installation

```bash
npx skills add itsmostafa/aws-agent-skills
```

The README also ships native plugin routes. For Claude Code:

```bash
/plugin marketplace add itsmostafa/aws-agent-skills
/plugin install aws-agent-skills
```

For Codex CLI:

```bash
codex plugin marketplace add itsmostafa/aws-agent-skills
codex plugin add aws-agent-skills@aws-agent-skills
codex plugin list -m aws-agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| s3 | 279 | Bucket management, object operations, access control, lifecycle policies, cross-region replication |
| cloudwatch | 251 | Logs, metrics, alarms, dashboards, Insights queries, troubleshooting |
| cognito | 193 | User pools, identity pools, OAuth flows, social identity providers |
| lambda | 183 | Serverless functions, triggers, debugging, cold starts, layers |
| bedrock | 180 | Foundation models, embeddings, RAG patterns, model access |
| sqs | 165 | Queues, dead-letter queues, visibility timeouts, FIFO ordering |
| secrets-manager | 161 | Secret storage, rotation, versions, RDS integration |
| ecs | 158 | Container orchestration, task definitions, services, clusters |
| eks | 152 | Kubernetes clusters, node groups, IRSA, workloads |
| dynamodb | 152 | NoSQL schema design, queries, indexes, single-table design |
| iam | 151 | Users, roles, policies, permissions, best practices |
| api-gateway | 146 | REST and HTTP APIs, integrations, authorization |
| ec2 | 143 | Instances, AMIs, networking, instance management |
| rds | 136 | Relational databases, backups, replication, administration |
| cloudformation | 136 | IaC templates, stacks, drift detection |

The table lists the top 15 of 18 indexed skills; step-functions, eventbridge and sns ship in the same pack.

## Why This Matters for Hermes Agents

A Hermes agent asked to write CloudFormation, fix a Lambda timeout, or set up SQS dead-letter queues normally has to either stream AWS docs or guess at service-specific syntax. With this pack installed, Hermes can load the exact per-service SKILL.md and its deep-dive reference, so answers stay grounded in the same curated patterns the pack ships rather than in a broad search. The pack fits the cloud engineering router lane: any task that names an AWS service routes to the matching skill, and the supplementary files (iam/policies.md, sqs/messaging-patterns.md) give the agent a second pass without re-reading the whole knowledge base. Because the content is local and pre-compressed, Hermes keeps its context window small and avoids MCP credential exposure, which is the property that keeps cloud answers both cheap and grounded.

## Usage

| You say | What happens |
|---|---|
| "Create an IAM policy for Lambda to access DynamoDB" | Hermes loads skills/iam/SKILL.md and best-practices.md and drafts the policy |
| "Debug my Lambda timeout issues" | Hermes loads skills/lambda/SKILL.md and debugging.md and walks the timeout causes |
| "Write a CloudFormation template for a serverless API" | Hermes loads skills/cloudformation/SKILL.md and template-patterns.md |
| "Set up an SQS dead-letter queue for this function" | Hermes loads skills/sqs/SKILL.md and messaging-patterns.md |
| "Create an ECS Fargate service with a load balancer" | Hermes loads skills/ecs/SKILL.md and task-definitions.md |
| "Set up EventBridge rules for scheduled tasks" | Hermes loads skills/eventbridge/SKILL.md and event-patterns.md |

## Verification

```bash
ls ~/.claude/skills | grep -i sqs
curl -s https://raw.githubusercontent.com/itsmostafa/aws-agent-skills/main/skills/sqs/SKILL.md | head -20
codex plugin list -m aws-agent-skills
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| s3 | Pass | Pass | Pass |
| cloudwatch | Pass | Pass | Pass |
| cognito | Pass | Pass | Pass |
| lambda | Pass | Pass | Pass |
| bedrock | Pass | Pass | Pass |
| sqs | Pass | Pass | Warn |
| secrets-manager | Pass | Pass | Pass |
| ecs | Pass | Pass | Pass |
| eks | Pass | Pass | Pass |
| dynamodb | Pass | Pass | Pass |

29 Pass, 1 Warn and 0 Fail cells across 30 sampled cells; the single Snyk Warn on sqs makes this a low-risk pack for production use.

## Limitations

- Snapshot data, verified 2026-12-04: 2,954 combined installs across 18 indexed listings; 1,176 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The pack is targeted at Claude Code and Codex; the README lists no Hermes-specific install route, so Hermes uses the skills.sh route or a manual clone.
- Skills are knowledge only: they do not make live AWS API calls, so runtime state must still be read through the AWS console or an AWS MCP.
- A weekly docs check workflow keeps content current, but the tracked docs files (docs/aws-updates-*.md) only cover two dated snapshots.

## Related

- [AWS Agent Plugins - Official AWS Plugin Suite Setup](/hermes/skills/catalog/aws-agent-plugins-setup) - the awslabs/agent-plugins suite of official AWS plugins; this pack is a community (itsmostafa) knowledge base, not an official AWS plugin suite
- [AWS Agent Toolkit - Official AWS Skills for Hermes Agents](/hermes/skills/catalog/aws-agent-toolkit-setup) - the aws/agent-toolkit-for-aws official skills; this pack covers the same services but ships curated local patterns instead of official tool-backed skills
- [AWS Well-Architected Skills - Review and Steering Setup](/hermes/skills/catalog/aws-well-architected-skills-setup) - a review lens for AWS workloads that pairs well with these per-service skills
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole pack with `npx skills add itsmostafa/aws-agent-skills` rather than pulling one skill; the per-service skills are designed to load together.
- Cheapest verification: curl the raw SKILL.md for any service at the main branch and confirm the frontmatter is present.
- Expect the sqs skill to carry the only Snyk Warn; the other nine sampled skills are all Pass across the three scanners.
- The skills are local and pre-compressed, so keep the AWS MCP off unless you need live API calls; that keeps the context window small and avoids extra credential exposure.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
