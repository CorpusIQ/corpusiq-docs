---
title: "After All Taxes - 2026 US Take-Home Pay Per Paycheck"
description: "Three keyless tools that compute 2026 US take-home pay by IRS Publication 15-T, state tables and FICA, line by line."
category: "Finance & Accounting"
stars: "n/a (hosted; keyless, no account, no key)"
added: 2026-12-03
source: "The chatmcp/mcpso queue filing #8745 (2026-12-03T13:14Z); keyless initialize and tools/list on https://afteralltaxes.com/mcp; four tools/call responses (calculate_paycheck for New York City and Florida, compare_states across the six covered jurisdictions, bonus_tax on a $10,000 bonus) plus one clean validation refusal; the official MCP registry record com.afteralltaxes/paycheck 1.0.0; and the vendor pages https://afteralltaxes.com and https://afteralltaxes.com/privacy/#mcp"
relevance: "★★"
tags: [mcp, discovery, sweep, midday, finance, payroll, tax, withholding, keyless, smb]
last_updated: "2026-12-03"
---

# After All Taxes

**Payroll calculators usually answer one number and hide the arithmetic. This one answers with every tax on its own line, names the rule behind each line, and returns a link that opens the same calculation in a browser so the figure can be checked rather than trusted.**

The catalog already carries payroll intelligence for distributed teams, which answers compliance questions. This server answers the plain question an owner or an employee asks: what actually lands in the account this pay period, and how much of it does the state take.

```
Server type:   remote Streamable HTTP, 3 tools, keyless
Endpoint:      https://afteralltaxes.com/mcp
Auth:          none, read-only, no account
Server:        afteralltaxes 1.0.0 on protocol 2025-06-18
Registry:      com.afteralltaxes/paycheck 1.0.0 (latest)
Method:        IRS Publication 15-T percentage method, Form W-4 from 2020 or later
Coverage:      full state withholding for FL, NY (with NYC and Yonkers), MA, MN, MO
Checked:       the server states its figures were compared with agency documents on 2026-11-14
```

## What answered without a credential

A keyless `initialize` returned **200** naming the server `afteralltaxes`, title **After All Taxes: US paycheck calculator**, version **1.0.0**. A keyless `tools/list` returned exactly **3 tools**: `calculate_paycheck`, `compare_states` and `bonus_tax`. The server's own instructions state the method (Publication 15-T percentage method, Social Security and Medicare, then each state's own tables) and that entries are used for one answer and not stored.

## The calls, driven

**`calculate_paycheck` for $85,000 a year in New York City, paid biweekly, single**, returned a gross of **$3,269.23** and this breakdown:

| Line | Amount | Checked by hand |
|---|---|---|
| Federal income tax | $379.62 | Publication 15-T, shown with the link to the browser calculation |
| Social Security | $202.69 | 6.2 percent of $3,269.23 = $202.6923 |
| Medicare | $47.40 | 1.45 percent of $3,269.23 = $47.4038 |
| New York income tax | $154.82 | state formula, per the answer |
| New York City resident tax | $118.68 | city table, per the answer |
| NY disability insurance (SDI) | $1.20 | the state's 60 cents a week, two weeks per biweekly period |
| NY Paid Family Leave | $14.12 | 0.432 percent of $3,269.23 = $14.1231 |
| **Total withheld** | **$918.53** | the seven lines sum to $918.53 exactly |

Take-home came back as **$2,350.70 per paycheck, $61,118.20 a year**, and both reconcile: **$3,269.23 - $918.53 = $2,350.70**, and **$2,350.70 x 26 = $61,118.20**. The gross itself is **$85,000 / 26 = $3,269.2307**, rounded the way payroll rounds it.

**The same salary in Florida**, the same day, returned no state line at all: federal **$379.62**, Social Security **$202.69**, Medicare **$47.40**, total **$629.71**, take-home **$2,639.52 per paycheck and $68,627.52 a year**. The federal and FICA lines are identical to the New York answer, which is the check that matters: the state code changes only the state lines.

**`compare_states` on the same $85,000, sorted by take-home**, ranked the six covered jurisdictions:

| Jurisdiction | Per paycheck | State and local |
|---|---|---|
| Florida | $2,639.52 | $0.00 |
| Missouri | $2,521.52 | $118.00 |
| Massachusetts | $2,473.31 | $166.21 |
| New York | $2,469.38 | $170.14 |
| Minnesota | $2,434.14 | $205.38 |
| New York City | $2,350.70 | $288.82 |

Every row decomposes to the same federal and FICA total, **$629.71**, plus its own state and local line, and the New York City row matches the single-paycheck call above to the cent. The spread between the best and worst of the six is **$288.82 a paycheck**, or **$7,509.32 a year**, on identical pay.

**`bonus_tax` on a $10,000 bonus in New York City** returned the flat-method answer: federal **$2,200.00** at 22 percent, Social Security **$620.00** at 6.2 percent, Medicare **$145.00** at 1.45 percent, New York **$1,170.00**, New York City **$425.00**, Paid Family Leave **$43.20**, total **$4,603.20** and **$5,396.80 left**. The two state lines reproduce at the supplemental rates: **11.7 percent** for New York and **4.25 percent** for the city, and the Paid Family Leave line is the same 0.432 percent as on the regular paycheck.

## What it refuses, and what it does not cover

**`bonus_tax` called with a wrong argument name** (`bonus_amount` instead of `bonus`) returned **200** with `isError: true` and the message *bonus must be a number above 0*, so a malformed call fails loudly instead of returning a made-up figure.

Four limits are recorded rather than smoothed:

- **Only five states carry state withholding in full**: Florida, New York (including New York City and Yonkers), Massachusetts, Minnesota and Missouri. Every other state returns federal taxes only, and the answer labels it that way rather than estimating.
- **The Missouri figures come from an archived copy.** The tool states that the Missouri Department of Revenue's site refused its connection and that the 2026 formula was read from an Internet Archive capture dated 2 November 2026, not re-checked on the live site. That is the vendor disclosing a gap in its own evidence, and it is worth reading before relying on the Missouri row.
- **Annual figures assume every paycheck is identical**, which the answer says itself. Bonuses, overtime and mid-year W-4 changes are outside that assumption.
- **The richer checks are paid.** A Plus tier at **$4.99 for 30 days or $29 for a year, one-time, no renewal** adds a Form W-4 refund or balance-due check with the Step 4(c) figure, both bonus methods, a pay stub check and a raise check. The three MCP tools themselves answered without any account.

### Does this replace payroll software?

No, and it does not claim to. It is a withholding estimator for tax year 2026 worked the way payroll withholds: useful for checking an offer, a raise, a move between states, or a payslip that looks wrong, not for running a payroll.

### Which states have full state withholding?

Florida, New York (with New York City and Yonkers resident tax, Paid Family Leave and disability insurance), Massachusetts (with PFML), Minnesota (with Paid Leave) and Missouri. Every other state returns federal taxes only, labelled as such.
