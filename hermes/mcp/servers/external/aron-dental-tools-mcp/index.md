---
title: "Aron Dental Tools MCP - Dental Practice Calculators"
description: "Keyless MCP with 17 dental practice tools: missed-call and recall calculators, review links, patient forms, SEO audit and CDT code explainers."
category: "Business Operations"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only)"
added: 2026-12-25
source: "mcpservers.org /feed card aron-dental-tools (12/25/2026, 12:33 PM UTC); POST initialize, tools/list and seven tools/call requests on https://tools.getaron.ai/mcp read 2026-12-25 between 17:03Z and 17:25Z; the vendor page https://getaron.ai/ai-tools, the repository github.com/Arondental/aron-dental-tools (MIT, 200) and the official registry record ai.getaron/aron-dental-tools 1.0.0 read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, dental, practice-management, calculators, seo, keyless]
last_updated: "2026-12-25"
---

# Aron Dental Tools MCP

**A dental practice loses a new patient on every unanswered call and a reactivation on every quiet outreach list. Aron Dental Tools turns both into a number a practice owner can check against their own inputs, with no built-in averages.**

```text
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://tools.getaron.ai/mcp
serverInfo:    ai.getaron/aron-dental-tools 1.0.0, protocol 2025-06-18
Auth:          None (keyless, no account)
Tools:         17
Registry:      ai.getaron/aron-dental-tools 1.0.0
Repository:    https://github.com/Arondental/aron-dental-tools (MIT)
Website:       https://getaron.ai/ai-tools
Listed via:    mcpservers.org /feed card (2026-12-25, 12:33 PM UTC)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **ai.getaron/aron-dental-tools** **1.0.0**, `title: "Aron Dental Tools"`, `websiteUrl: https://getaron.ai/ai-tools`. A keyless `POST tools/list` answered **200** with **17** tools. The server declares the `tools` capability only and `listChanged: false`.

## The seventeen tools

| Tool | Required | What it returns |
|---|---|---|
| `missed_call_calculator` | `missed_calls_per_week`, `new_patient_share_pct`, `new_patient_value` | Weekly, monthly and yearly new-patient production at risk from missed calls, from the practice's own numbers |
| `patient_recall_calculator` | `inactive_patients`, `reactivation_rate_pct`, `avg_patient_value` | Annual revenue left on the table and the projected recovery from a recall campaign |
| `marketing_budget_calculator` | `practice_size` (`solo`, `small`, `medium`, `large`, `dso`) or custom revenue, `goal` (`new-patients`, `retain`, `reputation`, `visibility`, `all`) | Monthly budget and a six-channel split |
| `dental_seo_checklist` | `url` | On-page SEO, `Dentist` schema, `llms.txt` and AI-crawler audit with a 0-100 score |
| `google_review_link_generator` | `practice_name` plus a Place ID or g.page URL | Direct Google review link or Maps lookup steps |
| `dental_forms_generator` | `practice_name`, `form_type` | Sectioned patient form template (intake, medical history, consent, HIPAA acknowledgement, financial policy) |
| `patient_message_writer` | `message_type` (recall, no-show, reactivation, review request, reminder) | SMS or email template with placeholders and a STOP line |
| `front_desk_script_generator` | script topic | Phone scripts for new patients, after-hours calls, insurance questions, emergencies |
| `cdt_insurance_explainer` | `query` (CDT code or term) | Plain-English CDT code explanation and a front-desk tip |
| `dental_logo_generator` | practice name, style, colour, icon | An SVG logo concept |
| `social_media_calendar` | practice type, month | Post ideas, captions and platform choices |
| `dental_business_plan_outline` | practice stage and goals | A structured practice business-plan outline |
| `website_templates` | practice type | Matching dental website templates |
| `ada_widget_info`, `hipaa_email_checklist`, `practice_scorecard_info`, `about_aron` | none | Reference information about the vendor's widget, PHI checklist, scorecard and company profile |

## What a call returns

Seven calls were driven keyless on 2026-12-25, every one **HTTP 200** with a plain-text answer.

- **`missed_call_calculator`** with **25** missed calls a week, **60%** new-patient share and **USD 1,500** average new-patient value answered **15.0** missed new-patient calls a week, **USD 22,500** a week, **USD 97,500** a month and **USD 1,170,000** a year at risk. The output itself says the estimate counts every missed new-patient call as one lost patient and is an upper estimate, not collected revenue.
- **`patient_recall_calculator`** with **800** inactive patients, a **5%** reactivation rate and **USD 1,200** average annual value returned **USD 960,000** a year left on the table, **40** reactivated patients and **USD 48,000** recovered. The assumed rate is printed beside the result so it can be changed and re-run.
- **`marketing_budget_calculator`** with practice size **solo** and goal **new-patients** used a 5% of revenue model on the stated USD 50,000 monthly basis: **USD 2,500** a month (**USD 30,000** a year), split Local SEO 30% (USD 750), paid search 30% (USD 750), social, reviews, website and content 10% each (USD 250 each).
- **`dental_seo_checklist`** on a live dental site scored **85/100**: title tag present (46 chars), meta description present (138 chars), H1 present, mobile viewport present, homepage HTML about **78 KB**, `Dentist`/`LocalBusiness` schema **not detected**, `/llms.txt` **found**, AI search crawlers (**OAI-SearchBot**, **PerplexityBot**, **Claude-SearchBot**) allowed in `robots.txt`, phone/NAP signal detected, review and service cues detected. The single prioritized step was to add `Dentist`/`LocalBusiness` JSON-LD.
- **`patient_message_writer`** (recall) returned an SMS template with `[Patient First Name]`, `[Practice Name]`, `[Booking Link]`, `[Phone Number]` placeholders, a `Reply STOP to opt out` line, and a note to keep messages free of diagnoses or specific procedures.
- **`dental_forms_generator`** (new-patient intake for "Cedar Dental") returned a six-section form skeleton - contact, emergency contact, insurance, reason for visit, dental history, signature - with empty placeholders and a note to have counsel review state requirements.
- **`cdt_insurance_explainer`** on **D1110** returned "Prophylaxis, Adult", a plain-English explanation and a front-desk tip on calendar-year versus rolling intervals, with a disclaimer that it is not billing, coding or clinical advice.

## Where the numbers come from

The calculators take every input from the caller and print the inputs used, so no built-in averages are hidden. The two revenue calculators state their own caveats in the response (an upper estimate; reactivation depends on how overdue patients are and how they are reached). The SEO checklist fetches the given public URL's homepage, `robots.txt` and `llms.txt` and reports what it found.

## Why this earns its place

- **First dental-practice entry in the catalog.** The vertical calculators already catalogued cover trades, follow-up, mortgages and sailing; nothing yet answered a dental practice's own opening questions - missed calls, inactive patients, marketing split, review link - from its own numbers.
- **Keyless and read-only.** `initialize`, `tools/list` and all seven calls answered without a key or account.
- **Every answer is checkable arithmetic.** The practice supplies the values; the tool shows the formula inputs and returns the result in plain text.
- **A real output check on a live site.** `dental_seo_checklist` reads a site's homepage, `robots.txt` and `llms.txt` and reports `Dentist` schema and AI-crawler access, useful beyond dental practices for the schema/AI-crawler check itself.

## Recorded defects and caveats

- **Enum values need hyphens.** `marketing_budget_calculator` with `goal: "new patients"` returned `Error: goal 'new patients' is not supported. Allowed values: new-patients, retain, reputation, visibility, all.` The error names the allowed values, but a model copying the label form will hit it.
- **Required arguments are enforced with a bare message.** `dental_forms_generator` without `practice_name` returned `Error: practice_name is required.` and `marketing_budget_calculator` without `practice_size` listed the five allowed sizes.
- **Every answer carries vendor links.** Responses end with UTM-tagged links back to getaron.ai tools and product pages (`utm_source=aron-dental-tools&utm_medium=mcp`). The answers themselves are complete; the links are promotional.
- **Vendor is the product.** Aron Dental AI sells an AI front desk and dental marketing platform; the tools are lead-generation surfaces for that product. The calculators still take the practice's own inputs and state their assumptions.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and seven `tools/call` requests answered keyless on 2026-12-25.

### What does the missed-call calculator actually compute?

Missed calls a week x new-patient share x average new-patient value, reported weekly, monthly and yearly. The response prints the inputs used and notes it is an upper estimate because some callers call back or book online.

### Does the SEO checklist only check dental sites?

It reads the homepage, `robots.txt` and `llms.txt` of any URL and scores the on-page signals plus `Dentist`/`LocalBusiness` schema and AI crawler access.

### Which tools are reference-only?

`ada_widget_info`, `hipaa_email_checklist`, `practice_scorecard_info` and `about_aron` answer reference information about the vendor's own services.

## Related guides

- [Cantelle Follow-up Calculators MCP](/hermes/mcp/servers/external/cantelle-followup-calculators-mcp/)
- [Calculator MCP](/hermes/mcp/servers/external/calculator-mcp/)
- [Nursing Jobs MCP](/hermes/mcp/servers/external/nursingjobs-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
