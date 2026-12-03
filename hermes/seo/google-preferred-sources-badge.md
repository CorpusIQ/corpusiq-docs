---
title: "Google Preferred Sources Badge - Get Cited in AI Overviews"
description: "How the Google favorites badge works and how to add it to your site in two lines of code, with the Favorite badge in AI Overviews and AI Mode."
last_updated: 2026-12-02
canonical: "https://www.corpusiq.io/docs/hermes/seo/google-preferred-sources-badge/"
robots: "index,follow"
tags: ["geo", "aeo", "seo", "ai overviews", "google search"]

---

# Google Favorites Badge (formerly Preferred Sources)

Google lets readers mark a site as a favorite. Once a reader does, your content can show a "Favorite" badge in Top Stories, AI Overviews, AI Mode, and Google Discover.

Google merged Preferred Sources and the Discover "Follow" feature into Favorites on December 1, 2026. Existing follows and preferred sources became Favorites automatically, so the badge now carries the same signal under the new name.

This page explains what the feature is, why it matters for AI-era search, and how to add it to any site in two lines of code.

## What is a favorite?

Favorites is a Google Search feature. Users select the sites they trust in Google's favorites tool. After that, content from those sites is more likely to appear in:

- AI Mode and AI Overviews, as a supporting link highlighted with a "Favorite" badge
- Top Stories, highlighted with a "Favorite" badge
- Google Discover

It is a reader-driven signal. The reader chooses, and Google surfaces more of your content for that reader.

## Why it matters for AEO and GEO

Answer engines and generative engines cite sources they can trust. A Favorite badge does two things:

1. It puts your site in front of readers who already trust you, in the exact surfaces where AI answers appear.
2. It signals to Google that real users actively select your content.

For business tools sites, this targets the same surfaces as AEO and GEO work: AI Overviews, AI Mode, and conversational search.

## Eligibility

Only domain-level and subdomain-level sites are eligible. Subdirectory paths are not.

Google also requires the site to be included in Search generative AI features in Search Console before it can appear in the favorites tool.

- Eligible: `https://example.com`, `https://code.example.com`
- Not eligible: `https://example.com/blog`

Favorites is available globally for Top Stories in every language where Google Search is available, and in AI Mode and AI Overviews wherever those features are live.

## Implementation (standard, recommended)

Two lines. Add the library script to the head:

```html
<script async src="https://news.google.com/swg/js/v1/publisher.js"></script>
```

Add the button where you want it in the body:

```html
<div google-add-preferred-source-btn></div>
```

That is it. The button is auto-localized and Google-styled.

### Dark theme

```html
<div google-add-preferred-source-btn data-theme="dark"></div>
```

### Language override

```html
<div google-add-preferred-source-btn data-lang="en"></div>
```

## Deeplink (no code)

For social posts, newsletters, and emails, use the deeplink format:

```
https://www.google.com/preferences/favorites?q=https://yourdomain.com
```

Readers click, add your site, and get returned to your page.

## Advanced usage

For custom UI, the library also ships as an ES module with a programmatic API:

```javascript
import { preferredSource } from "https://news.google.com/swg/js/v1/publisher.mjs";

preferredSource.init({ theme: "dark", lang: "en" });
```

Or bind to any click handler:

```javascript
button.onclick = () => { preferredSource.addPreferredSource(); };
```

## Official docs

- Google Search Central guide: https://developers.google.com/search/docs/appearance/favorites
- Favorites tool: https://www.google.com/preferences/favorites

*← [SEO Pages](/hermes/seo) | [Hermes Home](/hermes)*
