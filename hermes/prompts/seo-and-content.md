---
title: "SEO and Content Prompts for Hermes Agent"
description: "SEO and content prompts for Hermes agents: Search Console data, keyword rankings, GA4 traffic, and revenue attribution."
canonical: "https://www.corpusiq.io/docs/hermes/prompts/seo-and-content/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes prompt", "prompt engineering", "ai prompt"]

---

# SEO and content prompts

Powered by **Google Search Console**, **Semrush**, and **YouTube**. Joined
with **GA4** for traffic and **Shopify/QuickBooks** for revenue attribution.

---

### "Which pages lost organic traffic this week?"

**What this does:** Search Console diff - pages where clicks or
impressions dropped most.
**Connectors used:** Search Console.
**Behind the scenes:** `search_console_connector` with
`action: "get_performance"` over two windows.
**Sample answer shape:** Pages list with old vs new clicks/impressions
and delta.

---

### "What's my organic revenue?"

**What this does:** Joins Search Console organic traffic to GA4 to
Shopify/QuickBooks revenue. Tells you how much money SEO is actually
making.
**Connectors used:** Search Console, GA4, Shopify or QuickBooks.
**Behind the scenes:** `search_console_connector` (`get_performance`)
joined to `ga4_connector`, then revenue from `shopify_dashboard` or
`quickbooks_connector`.
**Sample answer shape:** Organic sessions, organic conversions,
attributed revenue, and top organic landing pages by revenue.

---

### "Find me keyword opportunities I can win quickly."

**What this does:** Striking-distance keywords - ones ranking on page 2
with real impression volume - plus competitor keywords you're missing.
**Connectors used:** Search Console, Semrush (optional).
**Behind the scenes:** `search_console_connector` (`get_performance`)
for striking-distance rows, plus `semrush_connector` (`get_organic_keywords`)
for competitor gaps.
**Sample answer shape:** Ranked keyword list with current position,
impressions, and recommended content angle per keyword.

---

### "What are my top search queries?"

**What this does:** Search Console queries by clicks.
**Connectors used:** Search Console.
**Behind the scenes:** `search_console_connector` with
`action: "get_performance"` and `dimensions: ["query"]`.
**Sample answer shape:** Query list with clicks, impressions, CTR,
average position.

---

### "Did my Google rankings change this week?"

**What this does:** Position diff across top queries.
**Connectors used:** Search Console.
**Behind the scenes:** `search_console_connector` with
`action: "get_performance"` over two date windows.
**Sample answer shape:** Movers list - biggest gains and biggest losses
by position.

---

### "How does my domain compare to my competitors organically?"

**What this does:** Semrush domain comparison.
**Connectors used:** Semrush.
**Behind the scenes:** `semrush_connector` with `get_domain_overview` +
`get_competitors`.
**Sample answer shape:** Side-by-side domain metrics - traffic, keyword
count, authority score.

---

### "What keywords are competitors ranking for that I'm not?"

**What this does:** Competitor gap analysis.
**Connectors used:** Semrush.
**Behind the scenes:** `semrush_connector` with `get_competitors` +
`get_organic_keywords` per competitor.
**Sample answer shape:** Keyword gap list with competitor positions.

---

### "How's my YouTube channel performing?"

**What this does:** Channel-level YouTube analytics - views,
subscribers, watch time, top videos.
**Connectors used:** YouTube.
**Behind the scenes:** `get_my_youtube_analytics` +
`get_my_youtube_videos`.
**Sample answer shape:** Channel topline plus top-10 videos by views.

---

### "Where are my YouTube viewers coming from geographically?"

**What this does:** Viewer geography breakdown.
**Connectors used:** YouTube.
**Behind the scenes:** `get_my_youtube_geography`.
**Sample answer shape:** Country list with viewer share and watch time.

---

### "Inspect this URL - is it indexed properly?"

**What this does:** Runs Google's URL Inspection API on a specific URL.
**Connectors used:** Search Console.
**Behind the scenes:** `search_console_connector` with
`action: "inspect_url"`.
**Sample answer shape:** Index status, coverage state, mobile usability,
last-crawl info.

*From the [Hermes Prompt Collection](https://github.com/CorpusIQ/corpusiq-docs/tree/main/hermes/prompts) - production prompts for AI agents. Powered by [CorpusIQ](https://www.corpusiq.io).*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
