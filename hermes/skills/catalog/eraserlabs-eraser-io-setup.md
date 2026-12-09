---
title: "Eraser Diagram Skills - Architecture Diagrams for Agents"
description: "eraserlabs/eraser-io: 6.1K combined installs across 5 indexed listings; five skills that generate architecture diagrams from code and infrastructure."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/eraserlabs-eraser-io-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "diagrams", "architecture", "visualization"]
---

# Eraser Diagram Skills - Setup Guide

**Source:** [eraserlabs/eraser-io](https://www.skills.sh/eraserlabs/eraser-io) via skills.sh - 6.1K combined installs across 5 indexed listings; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [eraserlabs/eraser-io](https://github.com/eraserlabs/eraser-io), 48 stars, MIT license, branch main, last pushed 2026-04-07, not archived. Five diagram skills live under skills/<name>/SKILL.md (eraser-diagrams, aws-diagrams, azure-diagrams, bicep-diagrams, terraform-diagrams); a Claude Code plugin bundles a diagram skill under claude-plugins/eraser/skills/diagram/, and packages/eraser-mcp holds a standalone MCP server.

**Category:** Architecture diagram generation from code, infrastructure, and natural-language descriptions.

**Quality Tier:** 🟢 Green. 15 Pass, 0 Warn, 0 Fail across 5 sampled skills.

eraserlabs/eraser-io packages Eraser's diagram generation as five agent skills, one per input source: generic code or descriptions (eraser-diagrams), Terraform, AWS, Azure, and Bicep. Each skill turns infrastructure definitions or a plain description into an Eraser diagram using Eraser's diagram-as-code syntax, so the output is editable rather than a one-off image.

The repo also ships a Claude Code plugin that combines a diagram skill with Eraser MCP tooling, and a standalone MCP server under packages/eraser-mcp for any MCP-compatible client. The five indexed skills are the skills.sh surface; the plugin and MCP server are complementary distribution channels for the same diagram capability.

## Installation

Install all five skills with the skills CLI:

```bash
npx skills add eraserlabs/eraser-io
```

The README also documents a Claude Code plugin path (skill plus MCP tools):

```
/plugin install eraser@github:eraserlabs/eraserio/claude-plugins/eraser
```

Standalone MCP integration is configured per the MCP Server README under packages/eraser-mcp. Diagram rendering needs an Eraser API token, which the MCP server handles over OAuth.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| eraser-diagrams | 2,822 | Generate architecture diagrams from code, infrastructure, or descriptions; use when asked to visualize or document system architecture. |
| aws-diagrams | 1,232 | Visualize AWS infrastructure from CLI output, CloudFormation, or descriptions. |
| terraform-diagrams | 798 | Generate architecture diagrams from Terraform code (.tf files). |
| azure-diagrams | 695 | Visualize Azure infrastructure from ARM templates, Azure CLI, or descriptions. |
| bicep-diagrams | 569 | Generate architecture diagrams from Azure Bicep files. |

All 5 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Architecture diagrams are a common "explain this system" request, and agents that draw them from memory produce inconsistent, non-editable output. These skills route the request through Eraser's diagram-as-code syntax instead: the agent emits a deterministic diagram source from the actual input (Terraform, CloudFormation, ARM, Bicep, or a prose description), and Eraser renders it as an editable, shareable diagram. For a Hermes agent, the value is a single, repeatable path from infrastructure-as-code to a visual artifact rather than ad-hoc ASCII or guessed boxes.

The suite is also a clean example of the "one skill per input source" pattern: each skill is small and trigger-specific, so an agent loads only the one that matches the user's files. The plugin and MCP server show the same capability shipped three ways, which is a useful reference for builders deciding between a skill, a plugin, and an MCP server.

## Usage

| You say | What happens |
|---|---|
| Diagram this Terraform setup | terraform-diagrams reads the .tf files and generates an Eraser architecture diagram. |
| Visualize my AWS infrastructure | aws-diagrams diagrams AWS resources from CLI output, CloudFormation, or your description. |
| Draw the architecture for this codebase | eraser-diagrams generates a diagram from code, infrastructure, or a plain description. |
| Turn this Bicep file into a diagram | bicep-diagrams generates an architecture diagram from the .bicep source. |
| Diagram my Azure resources | azure-diagrams visualizes Azure infrastructure from ARM templates, Azure CLI, or a description. |
| Export this as an editable diagram | The skill emits Eraser diagram-as-code that renders as an editable, shareable Eraser diagram. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/eraserlabs/eraser-io/main/skills/eraser-diagrams/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/eraserlabs/eraser-io/main/skills/aws-diagrams/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/eraserlabs/eraser-io
```

The eraser-diagrams SKILL.md, the aws-diagrams SKILL.md, and the skills.sh source page all resolve (all three paths return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| eraser-diagrams | Pass | Pass | Pass |
| aws-diagrams | Pass | Pass | Pass |
| terraform-diagrams | Pass | Pass | Pass |
| azure-diagrams | Pass | Pass | Pass |
| bicep-diagrams | Pass | Pass | Pass |

All 5 of 5 sampled listings are clean across Gen Agent Trust Hub, Socket, and Snyk.

## Limitations

- Snapshot data, verified December 8, 2026: 6,116 combined installs across 5 indexed listings; 48 GitHub stars; MIT license; last pushed 2026-04-07. Counts drift over time.
- The repo has not been pushed since April 2026, so treat the suite as feature-complete rather than actively developed.
- Diagram output depends on an Eraser account and API token; the skills produce diagram source, not a rendered image on their own.
- The README's Claude plugin command references eraserlabs/eraserio, while the repository and skills.sh page use eraserlabs/eraser-io; use the skills.sh page or the npx skills add path if the plugin install fails.
- Security verdicts cover only the 5 indexed skills; the claude-plugins/eraser and packages/eraser-mcp artifacts are not part of the sampled set.

## Related

- [Design Doc Mermaid Skill - Diagram & Documentation Setup](/hermes/skills/catalog/design-doc-mermaid-setup)
- [Diagram Design - Editorial HTML and SVG Diagrams](/hermes/skills/catalog/diagram-design-setup)
- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Match the skill to the input source: Terraform files, AWS output, Azure templates, Bicep, or a general description each have their own skill.
- Keep the Eraser API token out of the repo; the MCP server handles OAuth, so prefer the plugin or MCP path when you need authenticated diagram uploads.
- Use eraser-diagrams for prose requests and the source-specific skills when actual infrastructure files are present for a more accurate diagram.
- Generate the diagram-as-code first and review it before rendering, so you can correct the layout without regenerating.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
