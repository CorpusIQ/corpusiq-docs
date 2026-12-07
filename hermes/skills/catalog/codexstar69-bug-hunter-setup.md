---
title: "Bug Hunter - Adversarial Code-Audit Setup"
description: "codexstar69/bug-hunter: 921 installs across 11 listings; adversarial code-audit skill with Hunter, Skeptic, Referee and auto-fix roles."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/codexstar69-bug-hunter-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "security", "code review", "bug hunting"]
---

# Bug Hunter - Setup Guide

**Source:** [codexstar69/bug-hunter](https://www.skills.sh/codexstar69/bug-hunter) via skills.sh - 921 combined installs across 11 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [codexstar69/bug-hunter](https://github.com/codexstar69/bug-hunter), 619 stars, MIT license, branch main, last pushed 2026-10-29, not archived. A root SKILL.md orchestration contract plus ten sub-skills under skills/ (recon, hunter, skeptic, referee, fixer, doc-lookup, commit-security-scan, security-review, threat-model-generation, vulnerability-validation), with prompts/, schemas/, scripts/ and docs/ alongside.

**Category:** Security and Code-Review Skills - adversarial bug hunting, security review, threat modeling, vulnerability validation and surgical auto-fix.

**Quality Tier:** 🟠 Orange - 11 of 11 listings sampled: 25 Pass, 6 Warn, 1 Fail and 1 None across the three scanners. The single Fail is Snyk on the bug-hunter listing; skeptic carries the Socket None.

Bug Hunter is an adversarial code-audit skill for AI coding agents. The default run scans a repository once and reports, without editing files; source edits, autonomous fixing and commits each require explicit permission. A scan routes code through deterministic risk triage, architecture recon, a Hunter that files evidence-backed claims, a Skeptic that tries to disprove each one, and a Referee that returns REAL_BUG, NOT_A_BUG or MANUAL_REVIEW verdicts.

The v3.2.0 source is measurable and adaptive: a benchmark gate scores precision, recall, F1, false positives per KLOC and calibration, and adaptive profiles pick fast, balanced or assurance execution. The pipeline reports into schema-validated JSON artifacts under .bug-hunter/ and ships a fixer that applies only authorized, evidence-backed patches. The skill installs into Claude Code, Cursor, Codex CLI, GitHub Copilot and other file-based agents through one installer command.

## Installation

```bash
# Install the current GitHub source (replace codex with your agent target)
npx --yes https://github.com/codexstar69/bug-hunter/archive/refs/heads/main.tar.gz install --agent codex
npx --yes https://github.com/codexstar69/bug-hunter/archive/refs/heads/main.tar.gz doctor --agent codex

# A published release also ships on npm as @codexstar/bug-hunter (it may lag GitHub main)
npm exec --yes --package=@codexstar/bug-hunter@latest bug-hunter install --agent codex
```

Install targets are claude-code, codex, cursor, copilot, kiro, windsurf, opencode, droid and agents. Always pass --agent when more than one coding agent is installed, and restart the agent if it was open during installation. The bundled security skills are part of the managed runtime and need no separate install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bug-hunter | 901 | Orchestrate an adversarial code audit with scan-only defaults and explicit permission before source edits. |
| hunter | 3 | Behavioral analysis for logic, security, concurrency and contract defects with traced runtime triggers. |
| security-review | 3 | Focused STRIDE-based security review over Bug Hunter-native artifacts. |
| fixer | 3 | Surgical, minimal fixes for verified bugs, checking API usage against docs. |
| vulnerability-validation | 2 | Confirm a suspected vulnerability is actually exploitable and reachable. |
| skeptic | 2 | Challenge each finding against the code and preserve unresolved cases. |
| referee | 2 | Independently verify findings and calibrate severity and confidence. |
| recon | 2 | Map tech stack, trust, state, error and concurrency boundaries. |
| threat-model-generation | 1 | Generate or refresh a STRIDE threat model for the repository. |
| doc-lookup | 1 | Documentation lookup via Context Hub with Context7 fallback. |
| commit-security-scan | 1 | Scan changed code for security issues with STRIDE context. |

No indexed listing falls below 1 install; all 11 appear in the table above.

## Why This Matters for Hermes Agents

Code-review agents usually over-report, and the cost lands on the human who has to triage a long list of plausible-sounding findings. Bug Hunter treats each finding as a claim that must survive an adversarial pass: the Hunter names a reachable trigger, the Skeptic tries to break it, and the Referee settles the verdict. That separation makes the output actionable, because a finding that could not be disproven is more useful than one that was never challenged. The scan-only default matters for safety: nothing edits, fixes or commits until an operator explicitly grants permission, so the skill can run unattended in a review pipeline without changing code. The measurable benchmark gives a team a number to track instead of a feeling, which is rare among code-review skills. For a Hermes agent that generates code, this is a drop-in adversarial reviewer: it audits the agent's own diffs, reviews pull requests, and validates whether a reported vulnerability is actually exploitable before any patch is proposed.

## Usage

| You say | What happens |
|---|---|
| "Use the bug-hunter skill to scan this repository. Do not edit files." | A scan-only, single-pass audit returns a report with every manual-review item called out. |
| "Use the bug-hunter skill to scan src/auth. Do not edit files." | The audit is scoped to src/auth and reports without touching source. |
| "/bug-hunter --pr" | The changed-code review runs against the current pull request. |
| "/bug-hunter --threat-model" | A STRIDE threat model is generated or reused for the repository. |
| "/bug-hunter --deps" | Lockfile-aware dependency CVE scanning runs for JavaScript and TypeScript. |
| "/bug-hunter --plan" | A fix strategy and plan are written; no source edits occur. |
| "/bug-hunter --fix --approve" | Reviewed fixes are proposed, with approval prompted before each edit. |

## Verification

```bash
# Confirm the skill landed in the agent directory
ls ~/.claude/skills/ | grep -E 'bug-hunter|hunter|referee'
# Run the installer's own doctor check
bug-hunter doctor --agent claude-code
# Review the root orchestration contract before installing
curl -s https://raw.githubusercontent.com/codexstar69/bug-hunter/main/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-06) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bug-hunter | Pass | Warn | Fail |
| hunter | Warn | Pass | Pass |
| security-review | Pass | Pass | Pass |
| fixer | Warn | Pass | Pass |
| vulnerability-validation | Pass | Pass | Pass |
| skeptic | Pass | None | Warn |
| referee | Pass | Pass | Warn |
| recon | Pass | Pass | Pass |
| threat-model-generation | Pass | Pass | Pass |
| doc-lookup | Pass | Pass | Warn |
| commit-security-scan | Pass | Pass | Pass |

Of the 33 sampled cells, 25 are Pass, 6 are Warn, 1 is Fail (Snyk on bug-hunter) and 1 is None (Socket on skeptic).

## Limitations

- Snapshot data, verified 2026-12-06: 921 combined installs across 11 indexed listings; 619 GitHub stars; MIT license; last pushed 2026-10-29. Counts drift over time.
- The default run is scan-only and single-pass; editing, autonomous fixing and commits each require a separate explicit flag.
- Dependency CVE scanning is implemented for JavaScript and TypeScript only (npm, pnpm, Yarn, Bun); Python, Go and Rust manifests return scanner-unsupported rather than a clean result.
- The single Snyk Fail sits on the top-level bug-hunter listing and the Socket None on skeptic; the README does not explain either, so re-check the skills.sh pages before production use.
- The benchmark figures (precision 1.00, recall 1.00, F1 1.00) validate the bundled deterministic fixture, not every repository or model.
- Autonomous flags (--autonomous, --auto-commit) grant broad permissions; review SECURITY.md before using them in a sensitive repository.

## Related

- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup)
- [cantinaxyz/clawdstrike - Agent Red-Team Security Testing](/hermes/skills/catalog/clawdstrike-setup)
- [Code Review Graph - Local Code Intelligence Setup](/hermes/skills/catalog/code-review-graph-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the scan-only prompt; the first run should not edit files.
- Add --loop only when complete queued coverage is required; it changes coverage, not edit authority.
- Use --plan or --preview when you want the remediation strategy without any source change.
- Route security work through the bundled skills (--pr-security, --security-review, --threat-model, --validate-security) rather than installing them separately.
- Do not combine report-only flags with mutation flags; the control plane treats contradictory intent as invalid.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
