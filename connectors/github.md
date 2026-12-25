---
title: "GitHub - Release Quality and Delivery - CorpusIQ Docs"
description: "Connect GitHub to CorpusIQ and ask about repositories, milestone delivery, release forecasts and code-quality trends in ChatGPT, Claude or Perplexity."
last_updated: "2026-12-25"
---
# GitHub - Release Quality and Delivery

Connect GitHub to CorpusIQ and ask plain-English questions about repositories, milestone delivery, release forecasts and code-quality trends - inside ChatGPT, Claude or Perplexity.

## What it unlocks

- **Repository inventory** - the repositories your GitHub authorization can reach
- **Delivery assessment** - milestone hygiene, scope, delivery velocity, reviews and Actions for one repository over a date window
- **Release forecast** - a deterministic p50 and p85 range for a milestone, target-date hit probability, confidence, weakest input and assumptions
- **Quality trend** - the current and prior code-quality index with churn, optional coverage, review latency, defect density and CI flakiness receipts
- **Release-quality metric** - one stable metric with its unit, definition version and evidence: release_forecast_confidence, release_p85_sprints, current_quality_index, review_latency_days or scope_creep_percent
- **Release-quality dashboard** - a native dashboard image rendered from the same validated forecast and quality facts

## Example prompts

```
List the repositories I can access on GitHub.
```

```
Will milestone 4 in acme/storefront hit its target date? Give me the p50 and p85 range.
```

```
Assess the delivery data for acme/storefront since June 1.
```

```
How did the code-quality index change since the last release for acme/storefront?
```

```
What is the review latency for acme/storefront over the last 90 days?
```

```
Draw the release-quality dashboard for milestone 4.
```

## How to connect

1. Go to **corpusiq.io** → Dashboard → Connectors
2. Find **GitHub** and click **Connect**
3. Approve the GitHub authorization screen
4. You return to CorpusIQ and GitHub appears in your connector list

## What data CorpusIQ can see

| Data | Available |
|------|-----------|
| Repository metadata | ✅ |
| Milestones, issues and pull requests | ✅ |
| GitHub Actions workflow runs | ✅ |
| Release-quality metric and dashboard image | ✅ |
| Code file contents | ❌ |
| Writes: issues, comments, merges, settings | ❌ |

Every response carries evidence completeness metadata. When a repository does not carry enough milestone, issue, pull request or workflow history for the window you named, the answer names what is missing and returns no forecast, value or score.

## See also

- [Connect GitHub to ChatGPT](../connect-github-to-chatgpt.md) - the ChatGPT setup, the questions worth asking and the read-only model.
- [Connect GitHub to Claude](../connect-github-to-claude.md) - the Claude Desktop setup and the verified config block.
- [Connect GitHub to Perplexity](../connect-github-to-perplexity.md) - the Perplexity setup beside its public answer.
- [Browse all CorpusIQ connectors](/connectors) - the full list.

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
