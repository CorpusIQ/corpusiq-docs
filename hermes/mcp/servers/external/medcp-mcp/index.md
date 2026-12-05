---
title: "MedCP - PubMed, Clinical Trials and Drug Labels Behind One"
description: "Eight tools over 33.8 million MEDLINE citations, 8.1 million full texts, 600,000 trials and FDA and EMA drug data, behind a free key."
category: "Data & Analytics"
stars: "n/a (hosted, free key by email, 10,000 requests a day)"
added: 2026-12-05
source: "https://api.medcp.app/mcp probed on 2026-12-05 at 11:45 MST with a keyless initialize, which answered 401 missing_api_key, and https://api.medcp.app/health read the same hour; https://medcp.app/llms.txt for the tool list, the REST routes, the limits, the data counts and the key path; official registry app.medcp/medcp 1.0.0; mcpservers.org listing medcp-mcp"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday, biomedical, pubmed, medline, clinical-trials, drug-labels, guidelines, fda, ema, research, vertical-knowledge]
last_updated: "2026-12-05"
---

# MedCP

**Every biomedical question an operator brings to an assistant ends at the same place: the literature, not a model's recollection of it. This server puts 33.8 million MEDLINE citations, 8.1 million full texts, 600,000 clinical trial records, FDA and EMA drug data and 19,000 clinical guidelines behind eight tools, with PMIDs and licences attached, so an answer can be checked at the article rather than trusted.**

The catalog carries legal corpora, patent data, sanctions lists and dozens of business registers. It did not carry a biomedical literature surface at all, which left healthcare operators, medical-device sellers, insurance underwriters and research-adjacent teams without the one corpus their questions end in. MedCP is the first entry in that class. Its publisher is IDENTIQ, a French company, and it states plainly that it is not run or endorsed by the NLM, PubMed, ClinicalTrials.gov, the FDA or the EMA.

```
Server type:   Remote, Streamable HTTP, stateless JSON responses
Endpoint:      https://api.medcp.app/mcp
Auth:          Authorization: Bearer <key>, keys start with medcp_
Key:           free, one per email address, obtained from a one-use link
Registry:      app.medcp/medcp 1.0.0
Health:        /health answers without a key
Limits:        10,000 requests and 60 a minute per key, 100 reranks a day
Publisher:     IDENTIQ, France
```

## The handshake, measured

A keyless `initialize` answered **HTTP 401** with a compact JSON body: `{"error":{"code":"missing_api_key","message":"send the API key as Authorization: Bearer <key>","status":401}}` beside a `www-authenticate: Bearer realm="medcp"` header. The refusal is not bare: the same body carries a `meta` block with the attribution sentence this service is required to carry, `baseline_year: 2026`, `current: true`, `data_as_of: 2026-12-05T17:41:44.032169Z`, `last_update_file: pubmed26n1756.xml.gz` and the source, *MEDLINE (NCBI PubMed baseline and daily update files), self-hosted copy*. A client that is refused still learns how fresh the data is.

`/health` answers **200** without a credential and repeats the same `meta` block beside `{"database":"ok","models":{"rerank":true,"status":"ready","vector":true},"status":"ok"}`. Both the rerank and the vector index were ready at the read.

The server-card path `/.well-known/mcp/server-card.json` returned an HTML interstitial rather than JSON, recorded rather than smoothed over. The registry record `app.medcp/medcp` **1.0.0** carries the identity a client needs instead.

## The eight tools the publisher declares

The tool list below is the publisher's declaration, read from `https://medcp.app/llms.txt` on 2026-12-05. It was not measured: `tools/list` sits behind the key, and creating an account is outside what a sweep does.

| Tool | What it does |
|---|---|
| `search_pubmed` | finds articles with abstracts, by meaning and keywords together (hybrid, the default), keywords only (bm25) or meaning only (vector); takes PubMed syntax and filters on MeSH headings, publication types, dates, languages, journals with impact factor, trial registry numbers, open access and full text; sorts by relevance, date or citations; reranks the first 100 free-text results within the daily quota |
| `get_articles` | reads up to 20 full records by PMID, or one article's full text a page at a time, whole or by section, with its licence |
| `get_figure` | returns figures of a full text as images, such as forest plots and survival curves |
| `lookup_mesh` | finds MeSH descriptors and publication types with identifiers, tree numbers and synonyms, to build precise filters |
| `lookup_drug` | finds a medicine in FDA and EMA data by name or code: substances, US applications, labels, products, shortages and recalls; EU medicines, shortages and safety communications |
| `read_drug_label` | reads a US label or an EU product information, section by section |
| `search_guidelines` | searches clinical guidelines, health technology assessments and opinions on medicines and devices by passage, with the page and the PDF link; mostly French |
| `get_guideline` | reads one guideline publication, its documents and their text, a page at a time |

The same surface is published as a REST API at `https://api.medcp.app/v1`, with search, article, batch, full-text, figure, drug, label and guideline routes, which matters for any job that is a script rather than a conversation.

## What the data is

Read from the publisher's own documentation: every MEDLINE citation with title, abstract, authors, journal, dates, MeSH headings and publication types, plus citation counts and retraction flags for most, and retracted articles left out of searches unless asked for; **4.7 million** full texts from NLM's PMC Article Datasets and **3.3 million** more extracted by machine from open-access copies, each with its licence; more than **600,000** clinical trial registry records linked to the articles that report them; more than **262,000** US drug labels and the product information of more than **2,300** EU-authorised medicines; and more than **19,000** guideline documents that are not in PubMed.

Every result gives its data date, and citation is by PMID with the PubMed address. The service requires one attribution sentence to travel with results, and it states that it gives no medical advice.

## The key path and the limits

A free key comes from `medcp.app/developers#signup`: enter an email address, open the link it receives (valid 30 minutes, usable once), and the key is shown once. One key per email address.

Per key, the published limits are **10,000 requests a day and 60 a minute**, **100 reranked searches a day** and **1,000 pages of full text or figures a day**, with counters resetting at 00:00 UTC. `initialize`, `tools/list` and `ping` do not count. Over a limit the answer is **429** with `Retry-After`. The service is free of charge, and key holders get at least 30 days' notice by email before any paid plan.

The permitted use is agents, applications and research built on MedCP. Bulk downloads or mirrors of the data, reselling access, and queries containing personal data about identifiable people are not allowed.

## Where it fits and where it does not

**It fits a question that needs a citation.** A device seller checking whether a claim appears in the literature, an underwriter reading trial evidence, a clinic operations team pulling a guideline passage, or a founder doing diligence on a health-adjacent market can get articles with PMIDs, full texts with licences and drug labels with sections, rather than a summary that cannot be checked.

**It does not fit a client that needs no key.** Every tool call is refused without one, and the refusal is the first thing a keyless probe sees. That is a clean design for cost control and an extra step for an agent that was meant to be zero-configuration.

**It fits Claude and Codex before ChatGPT.** The publisher lists claude.ai, the Claude desktop app, Claude Code, Codex CLI, the Claude API MCP connector and the OpenAI API remote MCP tool as supported, and states that ChatGPT connectors are not yet supported because they need OAuth.

## Limits recorded

- **The tool list is declared, not measured.** `tools/list` requires a key, and no account was created for this pass. What was measured is the 401 body, its `meta` block, `www-authenticate`, and `/health` with the database at `ok` and both retrieval models ready.
- **The server card did not answer JSON.** The `/.well-known/mcp/server-card.json` path returned an HTML interstitial, so discovery metadata is the registry record and the documentation, not the well-known path.
- **Guidelines are mostly French.** The publisher says so, and asks in French or English. An English-only workflow should expect partial coverage there.
- **Retracted articles are excluded by default**, and can be asked for. A client that needs them must opt in rather than assume completeness.
- **Bulk use is out of scope.** The terms forbid bulk downloads and mirrors, so this is a per-question surface, not a data-pipeline source.
- **The medical boundary is the publisher's own.** MedCP gives no medical advice and asks that sources be checked before they are relied on.

## Connect it

```
claude mcp add --transport http medcp https://api.medcp.app/mcp \
  --header "Authorization: Bearer <key>"
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "medcp": {
      "type": "http",
      "url": "https://api.medcp.app/mcp",
      "headers": {
        "Authorization": "Bearer <key>"
      }
    }
  }
}
```

Without the header, the endpoint answers 401 and names the missing key, so a misconfigured client fails loudly on the first call.

**See also:** [Numbers.sg MCP](/hermes/mcp/servers/external/numbers-sg-mcp/), [CountySignals MCP](/hermes/mcp/servers/external/countysignals-mcp/), [WikiVectors MCP](/hermes/mcp/servers/external/wikivectors-mcp/)
