---
title: "OpenPremise Assure - A Verdict With No Model in the Loop"
description: "Three read-only tools that answer holds, not established or disproven for code against plain-English requirements, with every open premise named."
category: "Developer Tools"
stars: "n/a (hosted, authless, metered per call)"
added: 2026-12-05
source: "https://mcp.so/servers/openpremise-assure read 2026-12-05 at 21:15 MST; https://mcp.openpremise.com/mcp probed live the same hour with an authless initialize, tools/list, list_profiles and three check_pqc calls; https://mcp.openpremise.com/.well-known/mcp/server-card.json answered 404 with a JSON body carrying build.commit 205aeca3e346f2f9f4b12ea17fd2135fc3433393 and checkers_sha256 66446d914f49821cd65b0d8f74c036091defbd461965c6c5e880a09f92e0d676; https://raw.githubusercontent.com/OpenPremise/openpremise/main/README.md read the same hour at 12,730 bytes"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, formal-verification, lean4, rust, security, post-quantum-cryptography, pqc, code-review, devsecops, remote-mcp, read-only]
last_updated: "2026-12-05"
---

# OpenPremise Assure

**Every security tool in this catalog that reads code ends the same way: a model's opinion, in prose, with a confidence. OpenPremise Assure answers with one of three words - holds, not established, disproven - from a deterministic Rust kernel with machine-checked Lean models beside it, and it reports what its answer rests on rather than how it feels about it.**

The class was genuinely absent here. [Auditro](/hermes/mcp/servers/external/auditro-mcp) scores in-country value and Emiratisation against regulations, [Security Recipes](/hermes/mcp/servers/external/security-recipes-mcp) serves CVE intelligence and remediation playbooks, and [SquirrelScan](/hermes/mcp/servers/external/squirrelscan-mcp) audits a live website for SEO, performance, security and accessibility - a compliance scorer, an intelligence feed and an outside scan. None of them proves a property of source code, and none of them can answer *this configuration does not permit a classical key exchange* with a theorem behind the claim.

That honesty is also the thing an operator has to learn to read. Three `check_pqc` calls were made this pass, and **all three returned `NOT ESTABLISHED`** - including a Go file that sets TLS 1.3 and `X25519MLKEM768` explicitly. That is not the tool failing; it is the tool refusing to call a snippet a proof. The answer names the premises that would have to be bound before any verdict could be more than a guess.

```
Server type:   Remote, Streamable HTTP, protocol 2025-06-18
Endpoint:      https://mcp.openpremise.com/mcp
Auth:          none (the three measured calls ran without a credential)
Server:        openpremise-assure 0.2.0, tools listChanged false
Tools:         3, every one annotated readOnlyHint and idempotentHint
Engine:        commit 205aeca3e346f2f9f4b12ea17fd2135fc3433393
Input limits:  6 MiB body, 4 MiB per file, 2,048 files, JSON depth 32
Publisher:     Symbolia; Apache-2.0 core at github.com/OpenPremise/openpremise
```

## The three tools, and the seven things they can check

`list_profiles` takes no arguments and returns the supported surface. `check_code` takes a `profile`, a `files` map of relative path to contents, an optional `requirements_md` in plain English and a `floor` of `general`, `enterprise` or `proved-only`. `check_pqc` takes `files`, an optional `profile` defaulting to `pqc-all-boundaries`, an optional `requirement` sentence and the same floor.

| Profile | Required inputs it declares |
|---|---|
| `http-observed-baseline` | `raw/HTTP-FACTS.json`, `raw/COLLECTION-SIDECAR.json` |
| `mysql-declared-model` | `raw/submission.json` |
| `postgresql-declared-model` | `raw/catalog_snapshot.json`, `raw/declaration.json` |
| `postgresql-observed-baseline` | `raw/catalog_snapshot.json` |
| `python-auth-declared-model` | `raw/REPOSITORY.json`, `raw/declaration.json` |
| `typescript-express-declared-model` | `raw/REPOSITORY.json`, `raw/declaration.json` |
| `typescript-nextjs-declared-model` | `raw/REPOSITORY.json`, `raw/declaration.json` |

The paths matter more than they look. A profile is not a linter run over whatever you paste; it is a claim about a *submission* with a fixed shape, and the required-file list is published by `list_profiles` so a client can assemble it before asking. That is what makes the answers replayable and what makes the honest answer to a fragment `not_observed`.

The same call returned **11** as `pqc_pack_count` and an array of **12** profile names - `pqc-all-boundaries` plus eleven packs (`pqc/go`, `pqc/tls`, `pqc/pg`, `pqc/mysql`, `pqc/k8s`, `pqc/java`, `pqc/awskms`, `pqc/pycrypto`, `pqc/pyjwt`, `pqc/nodetls`, `pqc/aws-edge`). The count is the packs; the aggregate is the boundary claim a caller can make over all of them, so both numbers are right.

## What a verdict actually looks like

The three calls were small on purpose: a Go server setting TLS 1.3 with `X25519MLKEM768` first, a Go server pinned to TLS 1.2 with no post-quantum group, and an nginx listener offering TLS 1.2 and 1.3.

| Input | Profile | `display_status` | `charged_usd` |
|---|---|---|---|
| Go, TLS 1.3, MLKEM768 curve first | `pqc/go` | **NOT ESTABLISHED** | 7.1e-06 |
| Go, TLS 1.2 only | `pqc/go` | **NOT ESTABLISHED** | 6.2e-06 |
| nginx, TLSv1.2 + TLSv1.3 | `pqc/tls` | **NOT ESTABLISHED** | 4e-06 |

Every response carried the same structure: `boundaries` with one entry per submitted path (each with `source_sha256`, `runtime_sha256`, the claim id such as `PQC-GO-TLS-1:0` and an `answer_word` of `not_observed`), a `profile_inventory` listing all PQC profiles with `submitted_units: 0`, an empty `diagnostics` array, and `open_premises` - five sentences for the aggregate claim, naming exactly what is missing:

- the fact must describe the *complete* submitted source unit, with the source inventory, collector archive, invocation and fact document bound to it;
- the effective implementation must be shown to load the submitted declarations, bound to the Go version and the entry points actually served;
- the same policy must hold for the observed endpoint - provider-supported algorithms, trust and authentication, session behaviour and negotiated parameters.

A reviewer who reads only `NOT ESTABLISHED` learns nothing. A reviewer who reads the premises learns the difference between *the key exchange is post-quantum* and *one file says the key exchange is post-quantum*, which is the question a procurement or a pen-test report actually turns on.

## The one number that changes how you read the listing

**Calls are metered.** Each response returned a `charged_usd` between **4e-06** and **7.1e-06** - four to seven millionths of a dollar per check - against the hosted service. The listing calls the server authless, which is true of access: no key was needed for `initialize`, `tools/list` or any of the three `check_pqc` calls. The README describes the commercial shape beside it: **$5 of free starter credit**, about **50M deterministic tokens**, and a keyless local MCP appliance (`assure-mcp.pyz` with a published SHA-256) or a GitHub Action for pull-request checks. So the free tier is a credit, not an absence of accounting, and an operator building a loop over a large repository should expect the meter to be the design.

## What the publisher claims and what was verified

Verified on the endpoint: the protocol version, the server identity and version, the three tools and their schemas, every annotation (`readOnlyHint`, `idempotentHint`, `destructiveHint: false`, `openWorldHint: false`), the engine commit, the limits, the profile list with required inputs, the twelve PQC names, and three real evaluations with per-call charges. Verified on the repository: an Apache-2.0 README answering **200**, describing a Rust `assure-kernel` with zero external crate dependencies, Lean 4.35.0 models beside it, **922** premises and **798** footing records at that commit, **10** built-in profiles and **15** `.oppack` packs of which **11** are Lean-backed PQC packs.

From the listing and the README, not re-measured here: the *377 machine-checked Lean proof modules*, the *zero LLM in the verdict loop* statement, Zero Data Retention, the 100,000-route-facts-in-0.94s benchmark, and the 16 MiB / 64 MiB fail-closed input ceiling. They are the publisher's figures and are labelled as such.

## Limits recorded

- **A snippet is not a submission.** Every measured call returned `NOT ESTABLISHED`; the tool will not upgrade an incomplete input into a verdict, so the first useful call on any repository is `list_profiles`, then the collection that fills a profile's required paths.
- **Coverage is the profile list.** Seven application profiles and eleven PQC packs; a stack outside them (Ruby, PHP, Go application auth, .NET) is not checked by this release, and the honest answer would be `NOT ESTABLISHED`, not a pass.
- **`server-card.json` is absent.** The host answered **404** with a JSON body that still leaks its build identity - `commit 205aeca…` and a `checkers_sha256` - so the card gap is a packaging slip rather than a different deployment. The commit in that body matches the engine commit returned by `list_profiles`.
- **The proof is over the submission, not the running system.** The premises say so: binding the declared configuration to the observed endpoint is listed as open work, and a `holds` under the general floor can carry a qualified word (such as `holds_on_assumed_interpreter`) rather than a plain one.
- **No `resources` or `prompts` capability** was advertised; this is a tools-only surface, and the workflow is meant to be driven by a coding agent (the README names a GitHub Action and a local `.pyz` for that).

## Connect it

```
claude mcp add openpremise-assure --transport http https://mcp.openpremise.com/mcp
```

```json
{
  "mcpServers": {
    "openpremise-assure": {
      "type": "http",
      "url": "https://mcp.openpremise.com/mcp"
    }
  }
}
```

Start with `list_profiles`, then send `check_code` or `check_pqc` with the files at the paths the profile names. If the answer is `NOT ESTABLISHED`, read `open_premises` before reading the status: it is the difference between a missing fact and a failing one.

**See also:** [Security Recipes MCP](/hermes/mcp/servers/external/security-recipes-mcp/), [Auditro MCP](/hermes/mcp/servers/external/auditro-mcp/), [SquirrelScan MCP](/hermes/mcp/servers/external/squirrelscan-mcp/)
