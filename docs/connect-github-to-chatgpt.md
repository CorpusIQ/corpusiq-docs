---
title: "Connect GitHub to ChatGPT via MCP - Release Forecasts"
description: "Connect GitHub to ChatGPT through CorpusIQ MCP. Ask about repositories, milestone delivery, release forecasts and code-quality trends, read-only."
category: ChatGPT Integrations
tags: ["connect GitHub to ChatGPT", "GitHub ChatGPT integration", "GitHub release forecast in ChatGPT", "MCP GitHub connector", "delivery forecasting in ChatGPT", "CorpusIQ MCP"]
last_updated: "2026-12-25"
canonical: "https://www.corpusiq.io/docs/connect-github-to-chatgpt"
robots: "index,follow"
---

# How to Connect GitHub to ChatGPT with CorpusIQ MCP

A GitHub repository keeps the evidence of its own delivery: the milestone and its due date, the issues attached to it, the pull requests, the reviews and the Actions runs. The question behind that evidence - will this milestone ship by its target date, did the code-quality index improve since the last release, which repository is slipping - usually gets answered after someone exports a chart into a slide. **Connecting GitHub to ChatGPT through CorpusIQ MCP** lets the assistant read the repository evidence directly, so the forecast arrives with the milestone, the issue counts and the review receipts behind it instead of a rebuilt estimate.

Direct MCP retrieval is read-only and does not retain raw customer files or full connector response payloads; operational query logs are retained for up to 30 days.

## What Questions Can You Ask?

- "List the repositories I can access on GitHub."
- "Will milestone 4 in acme/storefront hit its target date?"
- "What is the p50 and p85 release range for this milestone?"
- "How did the code-quality index change since the last release?"
- "What is the review latency for acme/storefront over the last 90 days?"
- "Show me the release-quality dashboard for this milestone."

## FAQ: Common Questions

<details>
<summary><strong>What does the connector expose?</strong></summary>

Six read actions: the repositories your GitHub authorization can reach, a delivery assessment of one repository over a date window (milestone hygiene, scope, delivery velocity, reviews and Actions), a deterministic milestone forecast with a p50 and p85 range, target-date hit probability, confidence and the weakest input, a quality trend with the current and prior code-quality index, a single release-quality metric from the defined set (release_forecast_confidence, release_p85_sprints, current_quality_index, review_latency_days, scope_creep_percent), and a native dashboard image rendered from the same validated forecast and quality facts.
</details>

<details>
<summary><strong>Is this read-only?</strong></summary>

Yes. The six actions read repository metadata, milestones, issues, pull requests and GitHub Actions runs. Nothing in the connector opens an issue, comments on a pull request, merges code or changes a repository setting.
</details>

<details>
<summary><strong>How does the connection authenticate?</strong></summary>

Through GitHub's user authorization flow for a GitHub App: in CorpusIQ, open Dashboard then Connectors, find GitHub, click Connect and approve the permission screen. The connection is tied to the GitHub account you approved.
</details>

<details>
<summary><strong>What happens when the evidence is thin?</strong></summary>

Every response carries evidence completeness metadata. When the repository does not carry enough milestone, issue, pull request or workflow history for the window you named, the answer names what is missing and returns no forecast, value or score. A partial window is reported as partial rather than filled with an estimate.
</details>

<details>
<summary><strong>What do I need to name in a question?</strong></summary>

The repository as owner and name (for example acme/storefront), the date window you want, and a milestone number for the forecast, metric and dashboard actions. The repository list action returns every repository the connection can see.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Milestones, issues, pull requests and Actions runs are read when you ask, so a release marked today is already part of the window.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational query logs may persist for up to 30 days. See our [security documentation](../security/) for the detail.
</details>

## How It Works

1. You connect GitHub in CorpusIQ and approve the authorization screen.
2. You add the CorpusIQ MCP server to ChatGPT. See the [Quick Start guide](quick-start.md).
3. ChatGPT discovers the GitHub tools and calls them when a question needs repository delivery or quality evidence.
4. Answers name the repository, the date window and the milestone they used, so a forecast can be checked against GitHub itself.

## Setup Guide

1. **Sign up** at [corpusiq.io](https://www.corpusiq.io). The 30-day trial needs no credit card.
2. **Connect GitHub.** In the CorpusIQ dashboard, open Connectors, find GitHub, click Connect, and approve the authorization screen.
3. **Connect ChatGPT.** Add the CorpusIQ MCP server per the [Quick Start guide](quick-start.md).
4. **Verify.** Ask "list the repositories I can access on GitHub" and compare the list against GitHub.
5. **Explore.** Then ask the question that used to take a slide: will milestone 4 hit its target date, and what is the p85 range.

## Related Pages

- [Connect GitHub to Claude](connect-github-to-claude.md) - the same repository evidence inside a Claude conversation
- [Connect GitHub to Perplexity](connect-github-to-perplexity.md) - repository delivery evidence beside Perplexity's public answer
- [Connect PostHog to ChatGPT](connect-posthog-to-chatgpt.md) - product analytics events, funnels and person records
- [Connect Monday.com to ChatGPT](connect-monday-com-to-chatgpt.md) - work management boards, groups and items
- [Browse all CorpusIQ connectors](connectors.md) - the full list
- [How to Connect Business Data to ChatGPT](how-to-connect-business-data-to-chatgpt.md) - the general setup
- [Benefits of MCP for Business](benefits-of-mcp-for-business.md) - the operating argument

**Next steps:** [Start a free 30-day trial and connect GitHub](https://www.corpusiq.io/connectors/chatgpt?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-github-to-chatgpt)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*
