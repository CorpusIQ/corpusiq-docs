---
title: "MyLastWill MCP - Free US Wills and 51-State Estate Rules"
description: "Keyless MCP that drafts US wills and codicils, returns 51-state signing, intestacy and probate rules, and computes IRA charitable tax alpha."
category: "Legal / Estate Planning"
stars: "n/a (free 501(c)(3) nonprofit, MIT repository on GitHub)"
added: 2027-01-01
source: "chatmcp/mcpso issue #11165 filing read 2027-01-01T11:18Z; POST https://mylastwill.org/mcp initialize 200, tools/list 15 tools, 173 tools/call driven between 17:2xZ and 17:5xZ on 2027-01-01; server card read at mylastwill.org/.well-known/mcp/server-card.json; registry.modelcontextprotocol.io search mylastwill"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, wills, estate-planning, probate, intestacy, inherited-ira, estate-tax, nonprofit, keyless, remote]
last_updated: "2027-01-01"
---

# MyLastWill MCP

**A will is validity by paperwork: the signing rule of the state, the witnesses who inherit nothing, the accounts that pass outside the document. MyLastWill answers the statutory side for all 50 states and DC, drafts a will, a codicil or an account beneficiary form from a plain-language interview, looks up a charity's legal name and EIN from IRS filings, and computes the pre-tax IRA versus will charitable tax difference. Operated by a 501(c)(3) nonprofit, free, keyless, no account.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mylastwill.org/mcp
Auth:          none (keyless, no account, no cookie)
Tools:         15, every one readOnlyHint true
serverInfo:    mylastwill 1.2.0, title "MyLastWill", protocol 2025-06-18
Operator:      Systemic Altruism Foundation, Tucson, Arizona, 501(c)(3) EIN 87-2067921
Registry:      org.mylastwill/mylastwill 1.1.0 isLatest (lags the 1.2.0 endpoint)
Repository:    github.com/FlicLabs/mylastwill-mcp (MIT)
Docs:          mylastwill.org/agents/ and /llms.txt
```

## The handshake, measured

`POST https://mylastwill.org/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as `mylastwill` **1.2.0** on protocol **2025-06-18**, no session id, with tools, resources and prompts capabilities. The initialize `instructions` tell the client to interview the person in plain language, use only what they say, show the documents and every warning, explain the state's signing rules, and never pressure anyone to give to charity.

`tools/list` returned **15** tools, all annotated `readOnlyHint: true`: `create_will`, `add_charity_to_existing_will`, `charity_beneficiary_designations`, `get_bequest_language`, `get_state_will_requirements`, `lookup_charity`, `estimate_estate_tax`, `list_causes`, `search`, `fetch`, `get_state_intestacy_rules`, `audit_shadow_estate`, `check_inherited_ira_rules`, `get_state_probate_rules` and `compare_ira_charitable_tax_alpha`. Most answers carry text beside `structuredContent`.

The server card at `/.well-known/mcp/server-card.json` (1,147 bytes) also names `org.mylastwill/mylastwill` **1.2.0** and lists five supported protocol versions. The official registry carries **two** record families for the product, `org.mylastwill/mylastwill` and `io.github.FlicLabs/mylastwill`, both at **1.1.0** on `isLatest: true`, published 2026-12-18. The registry lags the endpoint by one version.

## What the state lookups return

All **51** jurisdictions (50 states and DC) answered HTTP 200 for `get_state_will_requirements`, `get_state_intestacy_rules` and `get_state_probate_rules` in a stepped sweep on 2027-01-01. The three tables are separate tools, each keyed on a state name or two-letter code; an unknown code is refused with `isError: true` and `Unknown state "ZZ". Use a U.S. state name or two-letter code.`

`get_state_will_requirements` returns structured fields with the statute cited per field: minimum age, witness count and rule, whether a notary can replace witnesses, the interested-witness rule, holographic validity, self-proving affidavit availability and electronic-will status.

| State | Minimum age | Witness rule, statute | Holographic will | Interested witness |
|---|---|---|---|---|
| Arizona | 18, A.R.S. § 14-2501 | 2 witnesses, no need to sign in the testator's presence, § 14-2502(A) | Valid, § 14-2503 | Disqualified unless the will is self-proved, § 14-2505(B) |
| California | 18, Prob. Code § 6100 | 2 witnesses present at the same time, § 6110(c) | Valid on signature and material provisions in the testator's hand | Gift presumed procured by undue influence unless two other witnesses sign, § 6112 |
| Louisiana | 16, C.C. art. 1476 | Notarial testament before a notary and 2 witnesses, art. 1576 as amended by Acts 2025 No. 30 (eff. 2025-08-01), or the olographic testament, art. 1575 | Valid, entirely written and dated in the testator's hand | Legacy to a witness or notary is invalid, art. 1582 |
| North Carolina | 18, N.C.G.S. 31-1 | 2 competent witnesses, need not sign in each other's presence, N.C.G.S. 31-3.3 | Valid, N.C.G.S. 31-3.4 | Interested witness and spouse take nothing unless two other disinterested witnesses signed, N.C.G.S. 31-10(a) |

North Carolina also answered `electronic_wills: allowed false` with `No electronic-will or remote-witnessing statute found`, and a self-proving affidavit at N.C.G.S. 31-11.6. Arizona answered that a beneficiary or a relative of a beneficiary may not witness an unself-proved will signed after Sept. 30, 2019.

`get_state_intestacy_rules` returns the statutory distribution by family situation with the section cited: Arizona is a community-property state and its spouse takes everything under several configurations (A.R.S. § 14-2102), while California splits community and separate property with different fractions by number of children (Prob. Code §§ 6401, 6402). Both answers open with the note that state default laws generally leave an unmarried partner and unadopted stepchildren nothing, and that accounts with a named beneficiary pass outside intestacy.

`get_state_probate_rules` returns the small-estate affidavit threshold, real-property eligibility, waiting period and the Transfer-on-Death deed position. Arizona: **$200,000** net personal property (30-day wait) and **$300,000** net real property (6-month wait), A.R.S. § 14-3971 as amended by HB 2116 effective Sept. 26, 2025, with a Beneficiary Deed under § 33-405. Texas: **$75,000** non-exempt assets for an intestate-only Small Estate Affidavit (Tex. Est. Code Ch. 205), 30-day wait, a Transfer on Death Deed and a Lady Bird Deed (Ch. 114).

## Drafting: what `create_will` returned for a test person

`create_will` was driven with a synthetic unmarried Arizona person, one named beneficiary at **100%** of the family share, no children, an executor, a **10%** charitable share and an estate estimate of **$600,000**. It returned a **7,704-character** document: a plain-English summary that the beneficiary receives **90%** and the causes **10%** (about **$60,000**), then the full Last Will and Testament with the family article, the gifts article, the residue, the executor and the state-specific signing guidance at the end, closing with a link that finishes the plan in the browser.

Every generated document opens with the same disclaimer: *"Prepared with MyLastWill.org self-help software from the information provided. MyLastWill.org is not a law firm, does not give legal advice, and is not a substitute for the advice of an attorney. A will is valid only if signed as the person's state requires."*

`charity_beneficiary_designations` for a Traditional IRA at **25%** on a $500,000 account returned the beneficiary-form instructions: **75%** to the people the person chooses and **25%** (about **$125,000**) to **Systemic Altruism Foundation**, Tucson, Arizona, EIN **87-2067921**, Cancer Research & Care Fund, with the note to split an IRA shared by people and a charity or have the charity's share paid by September 30 of the year after death.

## Charity lookup and the tax tools

- **`list_causes`** returned **12** cause areas (global health, cancer research, genetic and rare diseases, education, animal welfare, America's Future, climate, and more), each with a one-line description and a plan-builder link.
- **`lookup_charity`** on `American Cancer Society` returned **10** IRS-filing records with legal name, city and EIN, including the national home office (**13-1788491**, Atlanta) and several affiliated entities, and warned that similar names exist and the EIN is the one to confirm.
- **`estimate_estate_tax`** on a **$15,000,000** estate with a **$1,000,000** charitable gift returned federal tax **$0** on a taxable estate of **$14,000,000** against a **2027 exemption of $15,480,000**, saved by the gift **$0**, and `Arizona has no state estate tax`.
- **`check_inherited_ira_rules`** for an adult child beneficiary of a Traditional IRA whose owner died on or after the required beginning date returned: **no** personal rollover (a non-spouse rollover makes 100% of the account taxable at once), the **10-year** rule plus annual RMDs in years 1 to 9, and IRS Publication 590-B as the source.
- **`compare_ira_charitable_tax_alpha`** on a $500,000 Traditional IRA and $1,000,000 of other assets with a 10% legacy of **$150,000** returned heirs netting **$1,165,000** from a will gift (income tax lost $185,000) against **$1,220,500** by naming the charity for 30% of the IRA (**+$55,500** saved), the charity receiving $150,000 at $0 tax, and an after-tax cost to the family of **$94,500**.
- **`get_bequest_language`** returned sample will or trust wording for a 10% residuary charitable gift naming Systemic Altruism Foundation (Tucson, Arizona, EIN 87-2067921), with a fallback clause if the charity no longer exists.
- **`audit_shadow_estate`** with five trigger items flagged **four**: a joint bank account overrides a will (HIGH), POD/TOD accounts can starve estate liquidity (MEDIUM), pre-tax IRAs carry ordinary income tax for heirs that a charity does not pay (OPPORTUNITY), and state intestacy leaves an unmarried partner $0 (HIGH).
- **`search`** and **`fetch`** read the site's own guides: `search` for "holographic will" returned 11 ids, and `fetch` on `guide/are-online-wills-legal` returned the full guide text with a source table.

## The shelf reading

[FinalPeace MCP](/hermes/mcp/servers/external/finalpeace-mcp/) is the estate-planning entry already in this catalog: statute-cited US document execution requirements for all 50 states, a 27-step after-a-loss checklist, a planning-gap assessment and an OAuth member tier. MyLastWill is the working document beside it: it drafts the will, the codicil and the account beneficiary form, adds the intestacy and probate-threshold tables, the IRS charity lookup and the inherited-IRA and estate-tax arithmetic, and answers for DC as well. No earlier guide in the tree returns drafted will text from a structured interview.

**Disclosure the guide has to carry.** The operator is also the default charity recipient. When a person picks a cause with no named organization, the default `giving_method` is `research_guided`, which names Systemic Altruism Foundation (EIN 87-2067921) for its cause funds; a specific charity, or a named fund, can be set instead. The bequest wording returned names that foundation by default. The tool carries the disclaimer above and the filing states the service is free, $0 forever.

## What it does not do

- **Not legal advice.** Every document carries the disclaimer. The server's own instructions say to suggest an attorney review for large or complex estates.
- **US only.** The state tables cover the 50 states and DC; US territories are not in the sweep.
- **No filing, no signing, no probate.** It returns text and instructions; the person prints and signs under the state rules it returns.
- **Rate limit.** About 48 rapid state calls passed and the next ones answered **HTTP 429**; paced calls (roughly one a second) went through and the 51-state sweep completed.
- **Registry lag.** The official registry latest is **1.1.0** while the server and its server card say **1.2.0**.
- **Storage claim is the vendor's.** The filing says zero accounts and zero storage, and the plan builder tells the person their answers stay on their own device; that was not re-measured here.

## FAQ

### Is MyLastWill MCP free and keyless?

Yes. `initialize`, `tools/list` and all 173 `tools/call` answered with no credential and no account on protocol 2025-06-18. A burst of about 48 state lookups in quick succession drew **HTTP 429**; the same calls spaced about a second apart answered **200**. The operator is a 501(c)(3) nonprofit and the filing states $0 forever.

### Does MyLastWill MCP give legal advice?

No. Every drafted document opens with a disclaimer that MyLastWill.org is not a law firm and a will is valid only if signed as the state requires. The initialize instructions tell the client to suggest an attorney review for large or complex estates.

### Which states are covered for will signing rules?

All **51** jurisdictions: the 50 states and DC each answered `get_state_will_requirements`, `get_state_intestacy_rules` and `get_state_probate_rules` with HTTP 200 on 2027-01-01. An unknown state code is refused with `isError: true` and a message naming the accepted forms.

### Can it write the actual will text?

Yes. `create_will` on a synthetic Arizona person returned a 7,704-character will with a plain-English distribution summary, the articles and the state signing guidance. `add_charity_to_existing_will` drafts a codicil and `charity_beneficiary_designations` prepares account beneficiary-form instructions.

### Who receives a charitable gift when the person does not name a charity?

The default `research_guided` method names Systemic Altruism Foundation (EIN 87-2067921), the nonprofit that operates the server, for its cause funds. A person can name a specific charity for the lookup to confirm the legal name and EIN, or set a named fund. The server's instructions forbid pressuring anyone to give.

### How does it handle the IRA versus will decision?

`compare_ira_charitable_tax_alpha` compares leaving a gift in a will against naming a charity on a pre-tax Traditional IRA and returns the heirs' after-tax result for each: on a $500,000 IRA and $1,000,000 of other assets, a $150,000 legacy left heirs **$1,165,000** through the will and **$1,220,500** through 30% of the IRA, a **+$55,500** difference.

## Related guides

- [FinalPeace MCP - US Estate Document Requirements for Agents](/hermes/mcp/servers/external/finalpeace-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
