---
title: "Connect GitHub to Claude via MCP - Release Forecasts"
description: "Connect GitHub to Claude through CorpusIQ MCP. Ask about repositories, milestone delivery, release forecasts and code-quality trends, read-only."
category: Claude Integrations
tags: ["connect GitHub to Claude", "GitHub Claude integration", "GitHub release forecast in Claude", "MCP GitHub connector", "delivery forecasting in Claude", "CorpusIQ MCP"]
last_updated: "2026-12-25"
canonical: "https://www.corpusiq.io/docs/connect-github-to-claude"
robots: "index,follow"
---

# How to Connect GitHub to Claude with CorpusIQ MCP

A repository records its own delivery history: the milestone and its due date, the issues attached to it, the pull requests and their reviews, the Actions runs that passed or failed. The questions about that history - will this milestone hit its target date, how did the code-quality index move since the last release, what is the review latency - get asked in a meeting or a planning call rather than where the data lives. Connecting GitHub to Claude through CorpusIQ MCP puts the repository evidence in the conversation, so the answer arrives with the milestone, the issue counts and the review receipts behind it.

### Why Connect GitHub to Claude?

- **Release forecasting in one question.** A deterministic p50 and p85 range for a milestone, the probability of hitting its target date, the confidence and the weakest input.
- **Delivery assessment.** Milestone hygiene, scope, delivery velocity, reviews and Actions for one repository over the date window you name.
- **Quality trend.** The current and prior code-quality index with churn, optional coverage, review latency, defect density and CI flakiness receipts.
- **Stable metrics.** One release-quality metric with its unit, definition version and evidence: release_forecast_confidence, release_p85_sprints, current_quality_index, review_latency_days or scope_creep_percent.
- **Dashboard image.** A native release-quality dashboard rendered from the same validated forecast and quality facts.
- **Read path only.** Claude can read the repository evidence listed here. It never opens an issue, comments on a pull request or changes a setting.

### How It Works

1. **Connect GitHub to CorpusIQ** through its authorization flow.
2. **Connect CorpusIQ to Claude** as an MCP server, using the config block from your CorpusIQ account settings.
3. **Ask about a repository** as you would ask a colleague who has the milestone open.
4. **Claude answers** from the retrieved evidence and names the repository, the date window and the milestone it used.

CorpusIQ uses read-only access for direct MCP live retrieval. It does not retain raw customer files or full connector response payloads; operational logs retain query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.

### Setup Steps

**In CorpusIQ**

1. Log in and open **Connectors**.
2. Find **GitHub**, click **Connect**, and approve the authorization screen.
3. Copy the MCP config block shown under **Settings, Integrations, Claude Desktop**.

**In Claude Desktop**

4. Open **Settings, Developer, Edit Config**. This opens `claude_desktop_config.json`.
5. Add the CorpusIQ entry:

```json
{
  "mcpServers": {
    "corpusiq": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://mcp2.corpusiq.io/mcp"
      ]
    }
  }
}
```

6. Save the file and fully quit Claude Desktop. Not just the window: quit the application.
7. Reopen Claude, complete the device login when prompted, and the tools indicator appears next to the message box.

If the tools indicator does not appear, work through [Claude can't see CorpusIQ](troubleshooting/claude-cant-see-corpusiq.md) before changing anything else.

### What Claude Can Read

- The repositories the connected GitHub account can reach
- Milestones, issues and pull requests for a repository over the date window you name
- GitHub Actions workflow runs for that repository and window
- Review latency, a code-quality index and its trend, and a milestone release forecast with its evidence completeness
- One release-quality metric with its unit, definition version and evidence, and a rendered release-quality dashboard image

The connection issues read calls only. Your repositories, milestones, issues, pull requests and workflow runs are not modified.

### Example Claude Questions

**Repositories**

- "List the repositories I can access on GitHub."
- "Show my most recently updated repository."

**Release forecast**

- "Will milestone 4 in acme/storefront hit its target date? Give me the p50 and p85 range."
- "What is the confidence on that forecast, and which input is weakest?"

**Delivery and quality**

- "Assess the delivery data for acme/storefront since June 1."
- "How did the code-quality index change since the last release?"
- "What is the review latency for acme/storefront over the last 90 days?"

**Metrics and dashboard**

- "What is the release_forecast_confidence for milestone 4?"
- "Draw the release-quality dashboard for milestone 4."

**Cross-source**

- "Compare the milestone slip against the deals in HubSpot." (requires the HubSpot connector)
- "Which open issues came from customers we have in Close?" (requires the Close connector)

### Security

- **Read access only.** The connection issues read calls for the repository evidence listed above. Claude cannot open issues, comment on pull requests or change any repository setting.
- **Credential handled once.** GitHub authorization happens through the consent flow, and the connection is tied to the account you approved.
- **Revocable at any time.** Disconnect GitHub in CorpusIQ to end the connection.
- **Account-scoped.** Access follows the GitHub account you authorized.
- **Scoped direct-MCP retention.** Direct MCP retrieval fetches live. Raw customer files and full connector payloads are not retained. Operational logs keep query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.
- **TLS in transit** between GitHub, CorpusIQ, and Claude.

### Comparison: GitHub Screens vs GitHub Through Claude

| Aspect | GitHub screens | CorpusIQ MCP with Claude |
|---|---|---|
| Input | Open a milestone, issue or pull request | A question about a repository, a window and a milestone |
| Output | Charts and lists you then read | An answer with the evidence behind it |
| Across objects | Switch between tabs | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, the reads documented here only |

The screens show what the repository recorded. Claude answers the question that crosses views.

### FAQ: Common Questions

<details>
<summary><strong>Can Claude open issues or change a repository in GitHub?</strong></summary>

No. The connection reads the repository evidence listed above. Opening issues, commenting, merging and changing settings stay in GitHub, done by a person.
</details>

<details>
<summary><strong>What does the connector expose?</strong></summary>

Six read actions: the repositories your GitHub authorization can reach, a delivery assessment of one repository over a date window, a deterministic milestone release forecast, a quality trend, a single release-quality metric with its unit and definition version, and a native release-quality dashboard rendered from the same forecast and quality facts.
</details>

<details>
<summary><strong>What happens when the evidence is thin?</strong></summary>

Every response carries evidence completeness metadata. When the repository does not carry enough milestone, issue, pull request or workflow history for the window you named, the answer names what is missing and returns no forecast, value or score.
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

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See our [security documentation](../security/) for the detail.
</details>

### Related Pages

- [Connect GitHub to ChatGPT](connect-github-to-chatgpt.md) - the same repository evidence asked from a ChatGPT thread
- [Connect GitHub to Perplexity](connect-github-to-perplexity.md) - repository delivery evidence beside Perplexity's public answer
- [Connect PostHog to Claude](connect-posthog-to-claude.md) - product analytics events, funnels and person records
- [Connect HubSpot to Claude](connect-hubspot-to-claude.md) - CRM contacts, deals and companies
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Start a free 30-day trial and connect GitHub](https://www.corpusiq.io/connectors/claude?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-github-to-claude)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
