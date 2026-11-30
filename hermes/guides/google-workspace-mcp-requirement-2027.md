---
title: Google Workspace MCP Rules for AI Agents (Feb 2027)
description: "From February 1, 2027 Google requires AI agents to reach Workspace data through its MCP servers or CLI. The three dates, and what to check now."
last_updated: 2026-11-30
canonical: "https://www.corpusiq.io/docs/hermes/guides/google-workspace-mcp-requirement-2027/"
robots: "index,follow"
tags: ["google workspace", "mcp", "ai agents", "google workspace cli"]
---

# Google Workspace MCP Rules for AI Agents (Feb 2027)

On November 24, 2026, Google made its Workspace MCP servers and the Workspace CLI generally available, and published a new Workspace AI Tools Addendum with a hard compliance date. From February 1, 2027, any AI agent, harness, or model-driven tool that reaches Gmail, Calendar, Drive, Docs, Sheets, Chat, or Tasks data must do it through Google's own MCP servers or the Workspace CLI. Calling the Workspace REST APIs directly from an agent stops being permitted, and Google says enforcement is technical rather than advisory.

This page states the dates as Google published them, explains who is affected, and lists the checks that matter before the deadline.

## The three dates

| Date | What happens |
| --- | --- |
| November 24, 2026 | MCP servers and the Workspace CLI reach general availability. The Workspace AI Tools Addendum is published. The Standard and Scaled usage tiers launch, along with the API quotas dashboard in the Google Cloud console. |
| February 1, 2027 | The Addendum takes effect. AI agents and similar access tools must use Google Workspace MCP servers or the Workspace CLI to reach Workspace data. |
| April 1, 2027 | Billing and quota enforcement starts. Scaled Tier billing takes effect, and projects above their limits revert to Standard Tier limits unless they opt in to the Scaled Tier. |

Google's own roadmap table for these milestones is on the [usage tiers and quotas](https://developers.google.com/workspace/guides/quota-usage-tiers) page. The contractual requirement is in the [Workspace AI Tools Addendum](https://workspace.google.com/terms/ai-tools), and the announcement is the [Workspace Updates post](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html) of November 24, 2026.

## What the Addendum actually requires

The operative sentence in the Addendum is short. An access tool "must use a Google MCP where the GWS Access Tool is or is driven by an AI Agent, an AI Harness or an AI model or service employing an AI model," and the same section forbids obfuscating the tool to avoid that classification.

The Addendum defines its own terms, and the definitions are broad on purpose. An "AI Harness" is any software layer that deploys an agent, invokes tools or APIs, or orchestrates tasks. A "Third-Party Access Tool" is any access tool operated by a third party or run through a third-party harness. Read together, a business that points an assistant at its own Gmail or Drive through a third-party connector falls inside the rule.

The Addendum also adds data rules that are separate from the MCP requirement, and a few of them matter to anyone storing retrieved content:

- Google-derived technical information may not be stored for more than 30 days.
- Retrieved user data may not be used for model training, fine-tuning, evaluation set building, or distillation.
- Data must be deleted when the tool is disconnected or its access is revoked.
- Systematic scraping or probing of the access points is prohibited.

## Why the CLI is not a way around the requirement

The Workspace CLI is named as an acceptable path, which invites the obvious reading that it is a lighter alternative to MCP. It is not a separate route. Google documents the CLI as a client that calls the Workspace MCP servers, so either path lands on the same MCP surface, the same quotas, and the same request accounting.

That matters for cost more than for compliance. Under the Standard Tier, GA MCP servers are capped at 5,000 requests per day, per project, per product, with no billing account required. Some MCP tools count as several requests because they make several API calls underneath. A tool that reads mail for many users at once will reach that ceiling quickly, and the Scaled Tier that lifts it bills Gmail, Calendar, and Drive MCP usage from the first request rather than after a free daily allowance.

## What to check now, before February

1. List every tool that touches Workspace data. Include the ones nobody calls a connector: an assistant with a Gmail plugin, a workflow that reads a shared Drive folder, an agent that books meetings.
2. For each one, ask which access path it uses today. If the answer is the Gmail API, the Calendar API, or the Drive API called directly by an agent, that is the case the Addendum names.
3. Confirm who owns the OAuth client. A third-party connector usually means the client is registered outside your project, which changes both the tier decision and the data rules that apply.
4. Measure requests per product per day before choosing a tier. The quotas dashboard exists for this, and the tier choice is one way: cheap and capped, or billed from the first request.
5. Check retention against the 30-day limit for Google-derived technical information. A cache that keeps embeddings or derived indexes indefinitely is a compliance finding, not a performance setting.

## Where CorpusIQ stands

CorpusIQ's Google connector reads Gmail, Calendar, Drive, Sheets, and Docs through the Google REST APIs today. That is the path the Addendum closes for agent-driven access on February 1, 2027, so the migration to Google's MCP servers is tracked as a product item with the same deadline, not as an infrastructure detail. Until that cutover is verified, treat CorpusIQ's Google answers as running inside the current allowance rather than as compliant with the February rule.

The honest version for anyone evaluating tools right now: ask every vendor the same question, and ask for the date they expect to be on Google's MCP servers. A vendor that has not looked at the Addendum has a February problem it does not know about yet.

## Sources

- [Workspace AI Tools Addendum](https://workspace.google.com/terms/ai-tools), last modified November 24, 2026
- [Usage tiers and quotas for Google Workspace APIs and MCP servers](https://developers.google.com/workspace/guides/quota-usage-tiers), rollout roadmap
- [Simplifying agent access: MCP servers, CLI, standardized usage tiers](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html), November 24, 2026

*Last updated 2026-11-30. Dates and requirements are quoted from Google's published documents, which control if they change.*
