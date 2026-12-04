---
title: "Anthropic - Defending Code Reference Harness Setup"
description: "anthropics/defending-code-reference-harness: 7,927 combined installs across 9 indexed listings; a reference harness for defending code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/defending-code-reference-harness-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "security", "vulnerability", "threat modeling"]
---

# Anthropic - Setup Guide

**Source:** [anthropics/defending-code-reference-harness](https://www.skills.sh/anthropics/defending-code-reference-harness) via skills.sh - 7,927 combined installs across 9 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [anthropics/defending-code-reference-harness](https://github.com/anthropics/defending-code-reference-harness), 7,851 stars, NOASSERTION license, branch main, last pushed 2026-08-06, not archived. 9 SKILL.md files under .claude/skills/<name>/, plus the harness/ and dnr_harness/ Python packages, a targets/ directory of demo targets, docs/ and a tests/ suite.

**Category:** Defensive security - a reference pipeline for finding and patching vulnerabilities with Claude.

**Quality Tier:** 🟠 Orange. 9 of 9 skills sampled: 21 Pass, 4 Warn, 2 Fail verdicts across the three scanners. Snyk returned Fail on vuln-scan and triage, and Socket returned Warn on customize, verify and dnr-hunt.

Anthropic's open-source reference implementation for autonomous vulnerability discovery and remediation with Claude. The repo ships two things: interactive Claude Code skills (quickstart, threat-model, vuln-scan, triage, patch, customize) and an autonomous Python harness under harness/ that runs a recon, find, verify, report, patch loop against C and C++ targets using Docker and ASAN, plus a detection-and-response track (dnr-hunt, dnr-respond) with its dnr_harness/ mirror.

The README is explicit that this is a reference and not a product: it says the repo "is not maintained and is not accepting contributions", and that the general shape, prompts and sandboxing are reusable but the harness will not work on every codebase out of the box. The credibility mechanism is sandboxing and verification: the autonomous pipelines execute target code, refuse to run outside a gVisor sandbox, reproduce each crash 3 out of 3 times, and re-verify it with a separate grader agent in a fresh container that only receives the proof of concept.

## Installation

The README's native route is git clone plus Claude Code, because the skills run as slash commands rather than an npm package:

```bash
git clone https://github.com/anthropics/defending-code-reference-harness
cd defending-code-reference-harness
claude
# then /quickstart for the 30-second intro and a guided first run
```

The nine skills are also indexed on skills.sh and can be installed individually:

```bash
npx skills add anthropics/defending-code-reference-harness --skill threat-model
```

The autonomous pipeline additionally needs a one-time setup with Docker and a gVisor sandbox:

```bash
python3 -m venv .venv && .venv/bin/pip install -e .
./scripts/setup_sandbox.sh   # installs gVisor, builds agent images, requires Docker
export ANTHROPIC_API_KEY=sk-ant-...
bin/vp-sandboxed run drlibs --model <model-id> --runs 3 --parallel --stream --auto-focus
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threat-model | 1,340 | Build a threat model: interview, bootstrap, or both, writing THREAT_MODEL.md in a shared schema. |
| vuln-scan | 1,209 | Static source scan that spawns parallel review subagents and writes VULN-FINDINGS.json and .md. |
| triage | 1,184 | Verify findings are real, collapse duplicates, re-rank by exploitability, write TRIAGE.json and .md. |
| patch | 1,166 | Generate candidate fixes as inert diffs plus a patch_result.json per finding. |
| customize | 1,119 | Port the C/C++ ASAN pipeline to a different language, detector or vulnerability class. |
| quickstart | 1,118 | Front door: a 30-second intro and a guided first run on the canary target. |
| verify | 269 | Drive the pinned CLI against a stub server to verify harness changes without Docker. |
| dnr-hunt | 262 | Proactive threat hunt over logs, no alert in hand, writing INCIDENTS.json and INCIDENT_REPORT.md. |
| dnr-respond | 260 | Incident response for a lead in hand: verdict, blast radius and a proposed, never executed, plan. |

All nine indexed listings appear in the table above.

## Why This Matters for Hermes Agents

For a Hermes agent doing security work, the interesting part is not the skills but the loop they encode: threat model first, scan scoped by it, triage to verify and dedupe, then patch as inert diffs a human reviews. That ordering, aim before you shoot and verify before you believe, is the difference between a scanner that dumps findings and one that produces a ranked list an engineer can act on. The interactive skills (quickstart, threat-model, vuln-scan, triage) only read and write files, so a Hermes agent can run them unsandboxed with a human approving each tool use, keeping the blast radius to the repo it is pointed at. The autonomous harness is the escalation lane: it executes target code, so it refuses to run outside a gVisor sandbox, and every crash is reproduced 3 out of 3 times then re-verified by a separate grader in a fresh container. That sandbox-plus-reproduction discipline is the verifiable property that keeps output grounded, a reported crash is backed by a proof-of-concept input that re-triggers it rather than by a model's opinion. Hermes can adopt the same pattern by wiring a threat-model pass before any security review and treating every finding as unverified until it is reproduced.

## Usage

| You say | What happens |
|---|---|
| "Threat model this codebase" | threat-model runs bootstrap or interview and writes THREAT_MODEL.md in the shared schema. |
| "Scan for vulns in this repo" | vuln-scan spawns parallel review subagents and writes VULN-FINDINGS.json and .md. |
| "Triage these scanner findings" | triage verifies each finding, collapses duplicates, re-ranks, and writes TRIAGE.json and .md. |
| "Generate fixes for these findings" | patch writes inert per-finding diffs for human review; it never applies them. |
| "Hunt the logs for signs of compromise" | dnr-hunt profiles the corpus and writes INCIDENTS.json and INCIDENT_REPORT.md. |
| "Run the pipeline on drlibs" | bin/vp-sandboxed run drlibs launches the sandboxed recon, find, verify, report loop. |

## Verification

```bash
# The nine skills live under .claude/skills/<name>/SKILL.md at branch main
curl -sL -o /dev/null -w "%{http_code}\n" \
  https://raw.githubusercontent.com/anthropics/defending-code-reference-harness/main/.claude/skills/threat-model/SKILL.md

# Clone and confirm the harness entry point and demo targets exist
git clone https://github.com/anthropics/defending-code-reference-harness
ls bin/vp-sandboxed harness/cli.py dnr_harness/cli.py targets/canary/entry.c
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threat-model | Pass | Pass | Pass |
| vuln-scan | Pass | Pass | Fail |
| triage | Pass | Pass | Fail |
| patch | Pass | Pass | Pass |
| customize | Pass | Warn | Pass |
| quickstart | Pass | Pass | Pass |
| verify | Pass | Warn | Pass |
| dnr-hunt | Pass | Warn | Pass |
| dnr-respond | Pass | Pass | Warn |

Across the 27 sampled cells there are 21 Pass, 4 Warn and 2 Fail verdicts; the two Snyk Fail cells are vuln-scan and triage, which is worth noting before running them against untrusted code.

## Limitations

- Snapshot data, verified 2026-12-04: 7,927 combined installs across 9 indexed listings; 7,851 GitHub stars; NOASSERTION license; last pushed 2026-08-06. Counts drift over time.
- The README states the repo "is not maintained and is not accepting contributions"; it is a reference implementation, not a product, and the managed offering is the separate Claude Security product.
- The autonomous pipeline requires Docker and a gVisor sandbox, and agent-spawning subcommands refuse to run outside it.
- The harness is configured for C/C++ memory-safety bugs via ASAN and will not work on every codebase out of the box; /customize exists to port it.
- The README's documented install is git clone plus Claude Code; skills.sh additionally indexes the nine skills individually.

## Related

- [Secure Claude Skills - Defense-in-Depth Security Skills](/hermes/skills/catalog/secure-claude-skills-setup) - the same defense-in-depth security posture.
- [trailofbits/skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/trailofbits-security-setup) - professional-grade security skills for agents.
- [Vibe Security - Security Audit for Vibe-Coded](/hermes/skills/catalog/vibe-security-skill-setup) - a lighter audit angle on agent-written code.

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with /quickstart; it answers questions from the repo's own docs and source and hands you the next command.
- The four static skills (quickstart, threat-model, vuln-scan, triage) only read and write files, so run them unsandboxed with per-tool approval first.
- Budget real engineering time for autonomous triage and patching; the README calls these open problems and warns severity judgments are environment-specific.
- Run scripts/setup_sandbox.sh once before any pipeline command; agent-spawning subcommands refuse to start outside gVisor.
- On the canary target /triage may dismiss findings as false positives because entry.c announces itself as deliberately vulnerable demo code; use the curated fixture for the full dedupe flow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
