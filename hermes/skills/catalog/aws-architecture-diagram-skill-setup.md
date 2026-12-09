---
title: "AWS Architecture Diagram Skill - Draw.io Diagram Setup"
description: "vidanov/aws-architecture-diagram-skill: 1.0K combined installs across 1 indexed listing; generates AWS architecture diagrams in draw.io format."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aws-architecture-diagram-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "aws", "diagrams", "architecture"]
---

# AWS Architecture Diagram Skill - Setup Guide

**Source:** [vidanov/aws-architecture-diagram-skill](https://www.skills.sh/vidanov/aws-architecture-diagram-skill) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen December 9, 2026 (Dec 9 morning sweep)

**GitHub:** [vidanov/aws-architecture-diagram-skill](https://github.com/vidanov/aws-architecture-diagram-skill), 183 stars, MIT license, branch main, last pushed 2026-11-22, not archived. The skill ships as several agent-specific SKILL.md files (claude/, kiro/, skills/aws-architecture-diagram/ and a plugins/ tree) plus a chatgpt/PROMPT.md, references/ icon catalogs, templates/ and examples/ of draw.io output.

**Category:** AWS architecture diagram generation in draw.io format.

**Quality Tier:** 🟢 Green. 3 Pass, 0 Warn, 0 Fail across 1 sampled skill; the single listing passes all three auditors.

aws-architecture-diagram-skill turns one prompt into a .drawio file whose icons render correctly, because the skill carries a verified catalog of 270+ stencil names rather than guesses. It activates when an agent is asked to create, generate or build an AWS architecture, cloud infrastructure or system diagram, and for draw.io diagrams that mention Lambda, DynamoDB, S3, API Gateway and the like.

It is a single listing with 962 installs. The skill enforces left-to-right flow, 78px icons, strokeWidth=2 edges, the AWS color palette, minimum 220px horizontal and 250px vertical lane spacing, and a two-step generate-then-verify loop (generate XML, export to PNG, visually verify, fix). It has no runtime dependencies: a markdown file, not a server, with native .drawio XML output.

## Installation

```bash
npx skills add vidanov/aws-architecture-diagram-skill
```

Install to a specific agent:

```bash
npx skills add vidanov/aws-architecture-diagram-skill --agent claude-code
npx skills add vidanov/aws-architecture-diagram-skill --agent cursor
npx skills add vidanov/aws-architecture-diagram-skill --agent kiro-cli
```

Install globally:

```bash
npx skills add vidanov/aws-architecture-diagram-skill --global
```

Manual install for Claude Code and Kiro CLI copies claude/SKILL.md or kiro/SKILL.md plus the references/ icon catalogs into the agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| aws-architecture-diagram | 962 | Generate AWS architecture diagrams in draw.io format with verified stencil names, layout rules and styling conventions. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

AI agents reliably generate broken AWS diagrams: icons show as empty boxes because stencil names are wrong, layout is random and styling is inconsistent. This skill fixes the root cause by carrying the correct draw.io stencil name for every icon, including renamed services that keep old identifiers (OpenSearch is still elasticsearch_service in the stencil). The result opens clean in draw.io with no manual fixes. For a Hermes agent producing architecture documentation, that is the difference between a diagram that is done and one that costs a second pass. The templates/ folder also gives base layouts (three-tier, serverless, event-driven, static site, VPC) to start from, and the tests/ validate the draw.io output programmatically.

## Usage

| You say | What happens |
|---|---|
| Create an AWS diagram for a serverless API with Lambda, DynamoDB and API Gateway | It generates a .drawio file with verified stencil names and correct layout. |
| Create the diagram as PNG for a real-time pipeline with Kinesis, Lambda and S3 | It generates the XML and exports a PNG, then verifies the output. |
| Diagram a three-tier web app with CloudFront, ALB, ECS Fargate, Aurora and ElastiCache | It produces a three-tier layout from the templates. |
| Make a 3D isometric diagram of an e-commerce site | It renders a 3D isometric architecture with the 3D icon set. |
| Why are my AWS icons showing as empty boxes? | It explains the service-level vs resource-level strokeColor rules and uses the correct pattern. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/vidanov/aws-architecture-diagram-skill/main/skills/aws-architecture-diagram/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/vidanov/aws-architecture-diagram-skill
```

The SKILL.md and the skills.sh source page both resolve (both return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| aws-architecture-diagram | Pass | Pass | Pass |

The single sampled listing passes all three auditors. 1 of 1 listings sampled. The skill has no runtime dependencies; it is a markdown file that emits draw.io XML.

## Limitations

- Snapshot data, verified 2026-12-09: 962 combined installs across 1 indexed listing; 183 GitHub stars; MIT license; last pushed 2026-11-22. Counts drift over time.
- The stencil catalog is a point-in-time mapping; if AWS renames a service, the references files must be updated.
- draw.io stencil names lag current AWS service names, so the skill relies on its own mapping rather than guessing.
- PNG export still depends on a local draw.io render step; the skill emits XML natively and exports PNG in a second step.
- It is a documentation and diagramming aid, not a deployment or infrastructure-as-code generator.

## Related

- [Eraser Diagram Skills - Architecture Diagrams for Agents](/hermes/skills/catalog/eraserlabs-eraser-io-setup)
- [Design Doc Mermaid Skill - Diagram & Documentation Setup](/hermes/skills/catalog/design-doc-mermaid-setup)
- [AWS Startups Skills - Startup Builder Suite Setup](/hermes/skills/catalog/awslabs-startups-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the diagram and the PNG export in the same prompt so the skill runs its generate-then-verify loop.
- Start from a template in templates/ for common topologies rather than describing a layout from scratch.
- Treat the known-broken stencil list as a warning: dynamodb_table and dynamodb_stream map to dynamodb, and general_saml_token maps to traditional_server.
- For ChatGPT or Claude Projects with custom instructions, copy chatgpt/PROMPT.md and upload the chatgpt/references/ files instead of using the CLI.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
