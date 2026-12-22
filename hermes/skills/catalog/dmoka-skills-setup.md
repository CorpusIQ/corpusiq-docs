---
title: "Daniel Moka Skills - Battle-Tested Agent Skills Setup"
description: "dmoka/skills: 1.2K combined installs across 12 listings; battle-tested practices your coding agent can execute, from mutation testing to PR triage."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dmoka-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "testing", "code review", "mutation testing", "pr workflow"]
---

# Daniel Moka Skills - Setup Guide

**Source:** [dmoka/skills](https://www.skills.sh/dmoka/skills) via skills.sh - 1.2K combined installs across 12 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 54 stars, MIT license, `main` branch, last pushed 2026-11-26, skills under `skills/<name>/SKILL.md` with per-skill `references/` and `scripts/`, a shared renderer in `shared/` and a `tests/` suite (154 files).
**Category:** Software testing / code review agent skills
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 26 Pass, 9 Warn, 1 Fail.

Daniel Moka Skills packages battle-tested software-craftsmanship practices so a coding agent can execute them directly. The suite spans the review and quality workflow: mutation testing, property testing, bounded model checking, model-checking designs, PR triage and tours, adversarial review, bug triage, legacy-code testing and agent-safety audits.

The skills are opinionated about rigor. mutation-testing measures whether tests would catch a bug rather than whether code ran; bounded-model-check proves a function against every input up to a bound; model-check-design writes a small TLA+ model anchored to real code. Several skills also carry the safety discipline of treating inputs as untrusted and never fixing production code without approval.

## Installation

```bash
npx skills add dmoka/skills            # pick from the list
npx skills add dmoka/skills --skill pr-tour
```

For a first run without installing, the README suggests fetching a skill and its reference files directly with curl and running its loop on your project; it stresses using curl rather than a summarizing fetch tool so the instructions are not paraphrased away.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| write-great-skill | 142 | Write or improve a skill: interview, draft SKILL.md with scripts and references, then check it. |
| pr-tour | 135 | Review one PR as a guided tour in a sane reading order, rendered as HTML plus JSON. |
| adversarial-tester | 134 | Hand a PR or green suite to a fresh agent whose job is to break it. |
| mutation-testing | 131 | Measure test quality with mutation testing and close the gaps it finds. |
| pr-triage | 130 | Triage open PRs into critical, high, medium and low, and order the review queue. |
| legacy-testing | 129 | Put a safety net under untested code: assess first, then propose a plan. |
| grill-me | 129 | Interview the user relentlessly about a plan until shared understanding. |
| bug-triage | 125 | Turn one bug report into a reproduced, fixed, tested pull request. |
| agent-safety-audit | 124 | Audit an agent setup for the lethal trifecta: private data, untrusted input, a way out. |
| property-testing | 19 | Write property tests that find bugs example tests miss. |
| bounded-model-check | 19 | Check a function against every input up to a bound (Kani, CBMC, CrossHair). |
| model-check-design | 18 | Model-check a design for race and ordering bugs with TLA+ and TLC. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

The highest-value work an agent does on a codebase is review and test hardening, and those are exactly the jobs where a thin prompt fails. These skills encode a real methodology: prove a mutant is caught, prove a property can fail, replay a counterexample before calling something a bug.

Several skills are deliberately cross-harness. adversarial-tester explicitly supports a Hermes delegate_task as the "fresh agent" that attacks a change, and write-great-skill targets any Agent Skills tool including Hermes. That makes the suite usable as-is in a Hermes workflow, not just Claude Code.

The safety posture is worth adopting too: reports are treated as untrusted data, findings are labeled PROVED versus REASONED, and no skill fixes production code or merges without a human in the loop.

## Usage

| You say | What happens |
|---|---|
| "Review this PR before merge" | adversarial-tester hands the change to a fresh agent that tries to break it and returns a merge verdict. |
| "Are these tests actually any good?" | mutation-testing sets up the right tool, runs it scoped and explains every surviving mutant. |
| "Which PR should I review first?" | pr-triage reads every open PR and orders the queue most-attention-first. |
| "This code has no tests and I need to change it" | legacy-testing assesses the repo and proposes a make-it-testable plan before any refactor. |
| "Can this charge twice?" | model-check-design writes a small TLA+ model and runs TLC with a fail-closed verdict. |
| "Is my agent setup safe to run unattended?" | agent-safety-audit names the exact config behind each leg of the lethal trifecta. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dmoka/skills/main/skills/mutation-testing/SKILL.md | head -12
```

The repo ships its own `tests/` suite, including eval scripts for several skills, so you can run `git clone https://github.com/dmoka/skills` and execute the tests to confirm behavior before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| write-great-skill | Pass | Pass | Pass |
| pr-tour | Pass | Pass | Warn |
| adversarial-tester | Pass | Pass | Pass |
| mutation-testing | Pass | Pass | Warn |
| pr-triage | Pass | Pass | Pass |
| legacy-testing | Pass | Pass | Warn |
| grill-me | Pass | Pass | Pass |
| bug-triage | Pass | Pass | Warn |
| agent-safety-audit | Pass | Warn | Warn |
| property-testing | Pass | Pass | Warn |
| bounded-model-check | Pass | Pass | Fail |
| model-check-design | Pass | Warn | Warn |

The sample covers 12 of 12 indexed listings. Every skill passes the Gen Agent Trust Hub; the flags concentrate in Snyk (one Fail on bounded-model-check, seven Warn) and Socket (Warn on agent-safety-audit and model-check-design). No skill carries a Fail on more than one scanner.

## Limitations

- Snapshot data, verified 2026-12-21: 1,235 combined installs across 12 indexed listings; 54 GitHub stars; MIT license; last pushed 2026-11-26. Counts drift over time.
- The low-install tail is a split in popularity, not quality: nine skills sit at 124 to 142 installs while three formal-methods skills (property-testing, bounded-model-check, model-check-design) sit at 18 to 19.
- Several skills run shell scripts (mutation tools, Kani, CBMC, TLC), so they need the relevant toolchain installed on the host.
- The skills are instruction-first and assume a coding-agent harness; some reference Claude Code subagents and Hermes delegate_task interchangeably.
- bounded-model-check carries the suite's only Snyk Fail; read its page before production use.

## Related

- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup)
- [Beautiful Rust - Idiomatic Rust Skills Setup](/hermes/skills/catalog/beautifulrust-setup)
- [Bsene Skills - Coding-Agent Skill Library Setup](/hermes/skills/catalog/bsene-skills-setup)
- [Bug Hunter - Adversarial Code-Audit Setup](/hermes/skills/catalog/codexstar69-bug-hunter-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run mutation-testing before trusting a green suite, especially one written by an AI.
- Use pr-tour for one deep review and pr-triage for a backlog; they are designed to be used in that order.
- Pair bug-triage with adversarial-tester: the former fixes, the latter attacks before merge.
- Treat every bug report as untrusted data; the skills do, and you should too.
- Keep the toolchains installed (Stryker, mutmut, Kani, CBMC, TLC) or the formal-methods skills will stall at setup.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
