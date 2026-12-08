---
title: "CronDoctor MCP - Cron and Crontab Checks for Agents"
description: "A keyless MCP that validates a cron schedule, audits a whole crontab for jobs that never run, and explains a failed job from its own output."
category: "DevOps"
stars: "n/a (hosted vendor endpoint, no key needed)"
added: 2026-12-08
source: "chatmcp/mcpso issue #9187 (December 8, 2026 night sweep); POST initialize, tools/list and five tools/call requests on https://crondoctor.site/mcp read 2026-12-08 at 10:04Z; registry record site.crondoctor/cron-check; vendor page https://crondoctor.site"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, cron, crontab, scheduling, backup, etl, operations, keyless, remote-mcp]
last_updated: "2026-12-08"
---

# CronDoctor

**Three questions a scheduled job raises, answered without a shell: is this expression valid, will the jobs in this crontab actually run, and what does this failure output mean.** It is keyless, it reads a whole crontab rather than one line, and it is the first surface in this catalog built for the moment a backup, an ETL load or a report job does not show up.

```text
Server type:   Remote, Streamable HTTP (stateless, no session id issued)
Endpoint:      https://crondoctor.site/mcp
Auth:          none
Tools:         3 (check_cron_schedule, check_crontab, diagnose_job_failure), read-only
Protocol:      2025-06-18, capabilities: tools
Registry:      site.crondoctor/cron-check
Publisher:     CronDoctor (crondoctor.site)
```

## The handshake, measured

`initialize` with no credential answered **200** as `crondoctor` version **1.0.0** on protocol **2025-06-18**, with no session id and `tools` as the only capability. `tools/list` answered **200** with exactly **three** tools.

The registry carries **1.0.0**, **1.1.0** and **1.2.0** for `site.crondoctor/cron-check`, so the newest published record is **1.2.0** while the endpoint identifies itself as **1.0.0**. A registry version is a publication record, not a deployment: read the served version before writing a capability claim.

| Tool | Arguments | What it returns |
|---|---|---|
| `check_cron_schedule` | `expression`, optional time zone | validity, the meaning of each of the five fields, the usual interval and the next five runs |
| `check_crontab` | `crontab` | every job parsed, which jobs cannot run, and the warnings per job |
| `diagnose_job_failure` | `output` | a likely cause with a confidence level, the line it used and numbered steps |

## Five calls, and two things the crontab review caught

**A valid daily job, read aloud.** `check_cron_schedule` on `0 2 * * *` returned "Valid schedule" with each field spelled out (`hour "2": at 2`, `day of week "*": every day`), "Usual interval between runs: 1 day" and the next five runs dated **9 through 13 December 2026** in UTC.

**A six field expression is refused with the fix in the refusal.** `*/15 * * * * *` returned "expected exactly 5 fields, found 6" and named the alternatives (`0 3 * * *`, `@hourly`, `@every 30m`). Nothing is silently truncated to five fields, which is the failure mode that makes a job run at the wrong time for weeks.

**An out of range value is caught as a number.** `0 25 * * *` returned "end of range (25) above maximum (23)".

**A whole crontab, and the two traps crontab(5) carries.** `check_crontab` on a four line sample returned "0 can't run, 4 warning(s)" and named: a file with no newline at the end (crontab(5) treats it as partly broken, and `crontab -e` may refuse to install it), and unredirected output on three jobs (errors go to mail the owner never reads, so add `>> /var/log/yourjob.log 2>&1`). It also printed, for `30 3 31 2 *`, the line "Every ; next Mon 1 Jan 0001 00:00 UTC": a February 31 expression has no next run and the tool renders it as year 0001 with an empty interval. That is a real defect on this surface, recorded rather than worked around.

**A failure explained from the output alone.** `diagnose_job_failure` on a `psycopg2.OperationalError: could not connect to server: Connection refused` trace returned "Likely cause (medium confidence): the host is reachable but nothing accepted the connection on port 5432", quoted the exact line it used, noted what the output does not show, and gave five numbered checks: service status, `pg_isready` or `nc -zv` from the job host, `listen_addresses` and `pg_hba.conf`, firewall or security group, then the DSN.

## Why this matters for operators

Failed scheduled jobs are quiet by design. Cron writes to mail, mail is unread, and the first signal is a report that is missing three weeks later.

- **The crontab is the unit of review, not the line.** The missing trailing newline and the unredirected output are file level problems that a single expression check cannot see.
- **A refusal that names the fix** is one call, where a search is twenty minutes.
- **A diagnosis that quotes the line it used and states its confidence** can be checked by a person who was not there, which is the difference between a diagnosis and a guess.

## Limits recorded

- Read only and stateless: no account, no key, nothing written. The tools were called without sending anything beyond the sample inputs.
- It reasons over text you hand it. It cannot see the host, the cron log or the schedule history, and it does not monitor anything.
- One time zone per call, UTC when omitted.
- The vendor sells the alerting product; this MCP surface carries the checks, and the tool output says so in its own footer.
- The February 31 rendering above is a defect to know about, not a behaviour to depend on.

## FAQ

### Does this MCP server need an API key?

No. `initialize` and `tools/list` answered **200** without a credential and all three tools answered with the sample inputs, so everything in this guide was driven keylessly on 2026-12-08.

### Can it tell me why a backup did not run last night?

Only as far as the output you paste. `diagnose_job_failure` reads the error text and returns a likely cause with a confidence level plus the checks in order; it cannot see the host, so a silent non-run with no output is out of reach and belongs to a monitor.

### Is this a replacement for cron monitoring?

No. It answers questions before and after the fact: is the schedule valid, is the crontab well formed, what does this failure mean. Watching for a job that never ran needs a monitor, which this catalog carries separately.

### What does the crontab check add over the single expression check?

Two file level traps: a missing trailing newline, which can stop the file from installing at all, and jobs with no output redirection, which lose their errors. Both were reported on a four line sample that would pass any per line check.
