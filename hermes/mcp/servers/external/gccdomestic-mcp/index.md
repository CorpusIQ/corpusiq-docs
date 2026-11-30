---
title: "GCC Domestic MCP - Gulf Maid Agencies and Salary Bands"
description: "Six keyless tools over 1,600 recruitment agencies in the Gulf, with licence numbers that point back to the government register."
category: "Business Operations"
stars: "n/a (closed product, no public repository; the directory card was stamped 2026-11-30T14:27Z and the endpoint reports gccdomestic 1.1.3)"
added: 2026-11-30
source: "mcp.so queue filing #8440 (2026-11-30T09:07Z) and the official registry record com.gccdomestic/gccdomestic; keyless initialize and all six tools driven on https://www.gccdomestic.com/mcp 2026-11-30; the salary report, calculator and Zenodo dataset links taken from the server's own responses"
relevance: "★★★"
tags: [recruiting, staffing, gulf, uae, saudi-arabia, salary-benchmarks, licence-verification, remote-mcp]
last_updated: "2026-11-30"
---

# GCC Domestic MCP

**Hiring a domestic worker in the Gulf runs through a licensed agency, and every country keeps its own register of who is allowed to supply one. GCC Domestic turns those registers into a searchable directory that an assistant can read: 1,600+ agencies across six countries, 1,300+ of them carrying a government-verified licence number, plus published salary bands and worker profiles. The server answered keylessly, so this entry describes what six tools actually return rather than what a listing claims.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://www.gccdomestic.com/mcp
Server:        gccdomestic 1.1.3, protocol 2025-06-18
Auth:          none (public, read-only)
Tools:         search_agencies, verify_agency_licence, search_workers,
               get_salary_benchmarks, search_knowledge, get_platform_guide
Languages:     English and Arabic (names, addresses and a knowledge search in ar)
Business:      directory free for families; agencies pay for qualified leads
```

## What the server answered without a key

A keyless `initialize` returned **200** on protocol **2025-06-18**, naming the server `gccdomestic`, version `1.1.3`. The instructions string states the shape of the asset: *"a bilingual directory of domestic-worker recruitment agencies in the Gulf - 1,600+ listed agencies (1,300+ of them government-verified) and 1,500+ worker profiles"*. No token, no sign-in, no session id.

A keyless `tools/list` returned all **six** tools with complete input schemas. Five are reads over the directory and one is a licence lookup. That is the whole surface: there is no tool that contacts an agency, and the guide confirms the flow ends with the family phoning or messaging the agency directly.

## The licence field is the product

`search_agencies` with `country: "uae"`, `city: "Dubai"` and `limit: 5` returned five agencies, each carrying a nested `licence` object. The first was **Home care center for domestic workers services LLC**, Villa 462 Al Wasl Road, Jumeirah 2, with facility number **941023**, `status: "active"`, `government_verified: true`, `verification_tier: "gov_linked"` and an `official_registry_link` on `mohre.gov.ae` naming the approved service centre. The second, **Quality Domestic Workers Services Center**, carried facility **934554** with the same tier and its own MOHRE link.

`verify_agency_licence` is the tool that makes the claim checkable. Passing the word **Tadbeer** (the UAE's domestic-worker centre programme) returned `found: true` with matches, **Habitat Tadbeer Center** at facility **955125** and **Alforsan Tadbeer Center L.L.C** at **974181**, each with its MOHRE record linked. Passing a licence number that does not exist, **999999**, returned `found: false` with a sentence that is unusually careful for a directory: *"Absence here does not prove an agency is unlicensed - check the official registry directly"*, followed by the three registries it points at, MOHRE for the UAE, Musaned for Saudi Arabia and LMRA for Bahrain.

Saudi Arabia works the same way. `country: "saudi arabia"` returned Riyadh offices with facility numbers in the `SAU120000030147` form and `official_registry_link` values on `musaned.com.sa`. The platform guide states the split plainly: every UAE agency links to its MOHRE record, the 800+ Saudi agencies that Musaned lists link to their registration, and the rest are listed without a verified badge.

## Salary bands, and where they come from

`get_salary_benchmarks` returns published monthly bands rather than a survey sample, and it says so.

| Country | Nationality | Currency | Monthly minimum | Monthly maximum |
|---|---|---|---|---|
| UAE | Filipino | AED | 1,600 | 2,200 |
| KSA | Indian | SAR | 1,200 | 1,700 |

The notes matter more than the two rows. The bands are *"live-in monthly salary bands as published on gccdomestic.com"*, minimums *"reflect source-country embassy floors (e.g. Philippine and Indonesian embassy minimums)"*, and the response points at the **2026 GCC domestic worker salary report**, a **salary calculator**, and a **Zenodo dataset with a DOI** (`10.5281/zenodo.22062457`). Bands are published for **UAE and KSA only**; Kuwait, Qatar, Bahrain and Oman return guide links instead, which is an honest gap rather than a silent one.

## Worker profiles, knowledge search, and the platform guide

`search_workers` filters by nationality and role. A Filipino housemaid search returned profiles with experience years and a link to the listing agency, with `name: null` on every record: the directory shows an anonymised profile, not a named person, which is the right default for a public surface.

`search_knowledge` runs a semantic search over the vendor's own guides in English or Arabic. An English query about visa costs returned MOHRE cancellation and renewal guides for 2026 with URLs and snippets; an Arabic query about a domestic worker's salary (`راتب عاملة منزلية`) returned three Arabic blog posts with scores and `lang: "ar"`. A bilingual directory that actually serves Arabic from an Arabic query is rarer than the label suggests.

`get_platform_guide` closes the loop with the commercial model: families browse, compare verification status and ratings, then contact the agency directly by phone or WhatsApp; the agency is the legal counterparty for visa, contract and arrival; the directory is free for families with no commission and agencies pay for qualified leads. It also returns the canonical entry points, including the agency directory, the worker directory, the pricing page and an `llms.txt`.

## Where the evidence is thinner than it looks

Three things a careful reader should know.

**`count` is the page length, not the total.** `search_agencies` returned `count: 5` with `limit: 5` and `count: 3` with `limit: 3`, so the field repeats the number of rows returned. It cannot be used to size a market or to say that only three Tadbeer centres exist.

**The verification date is old and uniform.** Every licence record read on 2026-11-30 carried `last_checked: "2026-10-09"`, the UAE records at 07:33 and the Saudi ones at 08:35, which is a batch refresh **52 days** before this read. The tier is genuine (`gov_linked`) and the number is a government facility number, but the freshness is a dated snapshot, not a live register read.

**Saudi phone numbers arrive masked.** The Riyadh record returned `phone: "+966****9987"`, so an agent cannot dial from the response. The UAE records returned full numbers, which makes the masking look line-of-business rather than universal.

Two smaller notes. The `country` field is documented as `uae | ksa | kuwait | qatar | bahrain | oman` but accepts `"saudi arabia"` and returns KSA rows, so the enum is advisory. And the six tools are all read-only; an assistant can research, it cannot shortlist or apply on someone's behalf, which is the correct ceiling for a directory that routes hiring through a licensed agency.

## Where this fits for an operator

The catalog carries recruiting and ATS surfaces, and holds several job-board scrapers. It did not carry the one hiring market that is both regulated and expensive per placement: domestic labour in the Gulf, where the agency's licence is the thing that protects the employer. This server is that directory with the licence numbers exposed and a comparison tool that returns the government record rather than a badge. For a relocation firm, an employer with staff in three GCC countries, or an HR operator pricing a package, the useful sequence is: verify the agency's licence, read the published band for the worker's nationality, then contact the agency that survives both checks.

### Can an agent tell me whether an agency is actually licensed?

Partly, and the tool says how far it goes. `verify_agency_licence` returns the facility number, the status, the verification tier and a link to the government record, so the answer is checkable at the source. An absence is not proof: the server states that plainly and names the registry to consult instead.

### Does the salary data come with a method?

It comes with sources. The bands are published bands, the minimums are described as embassy floors, and the response carries the report, a calculator and a Zenodo DOI so the figure can be traced. It is not a survey of offers.

### Is anything behind a paywall?

No. All six tools answered keylessly on 2026-11-30, and the guide states the model: free for families, paid leads for agencies. No account was created for this entry.
