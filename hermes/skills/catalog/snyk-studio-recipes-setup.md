---
title: "Snyk Studio Recipes - Security Fix Skills Setup"
description: "snyk/studio-recipes: 1.5K combined installs across 9 listings; Snyk security recipes that scan, fix, and govern AI-generated code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/snyk-studio-recipes-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "snyk", "security", "remediation", "appsec", "sca"]
---

# Snyk Studio Recipes - Setup Guide

**Source:** [snyk/studio-recipes](https://www.skills.sh/snyk/studio-recipes) via skills.sh - 1.5K combined installs across 9 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [snyk/studio-recipes](https://github.com/snyk/studio-recipes), 74 stars, Apache-2.0, branch main, last pushed 2026-11-20, not archived. Skills live under command_directives/synchronous_remediation/skills/<name>/SKILL.md, alongside guardrail directives, a self-extracting installer, and MCP configs.

**Category:** Security recipes that embed Snyk scanning, remediation, and governance directly into AI coding assistants.

**Quality Tier:** 🟡 Beta. Eight of nine listings sampled; snyk-fix carries the only Warn (Gen Agent Trust Hub), the other seven sampled skills are Pass across all three scanners, and the repository is Apache-2.0.

Snyk Studio Recipes is a catalog of security building blocks that drop Snyk into the coding assistants developers already use, so AI-generated code is secure at inception rather than patched after the fact. The recipes ship as one self-extracting installer that configures the detected assistants, plus guardrail directives that fire automatically (secrets at commit, package enforcement) and command directives that run on demand. The skills are the on-demand surface: snyk-fix runs the scan-fix-validate-PR loop, secure-at-inception scans newly generated code, and iac-security, container-security, sbom-analyzer, drift-detector, and ai-inventory cover the infrastructure and supply-chain surface.

For a builder, the practical value is a starting point already wired to the assistants in use: Cursor, Claude Code, Copilot, Gemini, Windsurf, and Kiro. Every recipe is a plain file, so it can be copied, forked, and composed into an org-wide policy. The trade-offs are modest: coverage varies slightly by tool, some guardrails are marked experimental, and the repository is closed to public contributions, so fixes flow through Snyk rather than upstream pull requests.

## Installation

Download and run the pre-built installer for macOS or Linux:

```bash
curl -fsSL 'https://raw.githubusercontent.com/snyk/studio-recipes/main/installer/dist/snyk-studio-install.sh' -o snyk-studio-install.sh
bash ./snyk-studio-install.sh
```

Then authenticate the Snyk CLI so the installed recipes can scan:

```bash
snyk auth
```

The installer bootstraps uv, Node.js, npm, and the Snyk CLI, auto-detects your assistants, and merges the recipes. Use --dry-run to preview or --uninstall to remove cleanly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| snyk-fix | 448 | Running the complete security remediation workflow: scan with Snyk, fix, validate, and optionally open a PR. |
| secure-dependency-health-check | 176 | Choosing secure, healthy open-source packages by checking vulnerability status, maintenance, popularity, and community. |
| iac-security | 165 | Scanning Terraform, Kubernetes, CloudFormation, and ARM for misconfigurations before deployment. |
| container-security | 163 | Scanning Docker images for OS package and application vulnerabilities and Dockerfile best practices. |
| secure-at-inception | 154 | Scanning newly generated or modified code and filtering to new issues before they land in a commit. |

The remaining 4 listings (sbom-analyzer, drift-detector, ai-inventory, and snyk-findings-export) hold between 18 and 149 installs and are not tabled here.

## Why This Matters for Hermes Agents

Traditional security scanning runs at PR, CI, or deploy time, which is after the risky code has already shaped the design and the developer's mental model. These recipes flip that by running Snyk inside the assistant's loop at the moment code is generated, so vulnerabilities are caught before they reach a commit. For a builder, the attraction is that the installer wires the guardrails and the fix commands into the assistants the team already uses, with no custom integration to write. The skill boundary is also the right one: secure-at-inception and the guardrails prevent new risk, while snyk-fix and the analysis skills remediate existing debt. Because every recipe is a plain file, a security owner can standardize a profile across an org and layer the pieces together instead of adopting an all-or-nothing tool.

## Usage

| You say | What happens |
|---|---|
| Fix security vulnerabilities in this repo | snyk-fix scans, fixes, validates, and optionally opens a PR, in single-issue or batch mode. |
| Is this package safe to add | secure-dependency-health-check evaluates the package's vulnerability and maintenance posture. |
| Scan my Terraform before deploy | iac-security scans the IaC for misconfigurations and compliance issues. |
| Scan this Docker image | container-security analyzes the image and Dockerfile and flags base image risk. |
| Scan the code I just generated | secure-at-inception detects changes, runs the right scans, and reports only new issues. |
| Analyze this SBOM for third-party risk | sbom-analyzer validates or generates an SBOM and checks it for vulnerabilities. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/snyk/studio-recipes/main/command_directives/synchronous_remediation/skills/snyk-fix/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-11). After install, open your assistant and ask it to write code that touches a database or a new dependency; you should see Snyk run automatically.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| snyk-fix | Warn | Pass | Pass |
| secure-dependency-health-check | Pass | Pass | Pass |
| iac-security | Pass | Pass | Pass |
| container-security | Pass | Pass | Pass |
| secure-at-inception | Pass | Pass | Pass |
| sbom-analyzer | Pass | Pass | Pass |
| drift-detector | Pass | Pass | Pass |
| ai-inventory | Pass | Pass | Pass |

Eight of nine listings were sampled; snyk-findings-export carries no verdict. The only non-Pass cell is a single Gen Agent Trust Hub Warn on snyk-fix.

## Limitations

- Snapshot data, verified December 11, 2026: 1,540 combined installs across 9 indexed listings; 74 GitHub stars; Apache-2.0; last pushed 2026-11-20. Counts drift over time.
- The recipes require a Snyk account and an authenticated CLI (snyk auth or SNYK_TOKEN); without it, scans cannot run.
- Coverage varies by assistant (for example, Copilot CLI has no custom slash commands and gets skills and MCP only); check the installer README for the exact matrix.
- Some guardrails are marked experimental (for example, secure_at_commit); treat them as opt-in until validated against your own workflow.
- The repository is closed to public contributions, so changes and fixes flow through Snyk rather than upstream pull requests.

## Related

- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup/)
- [Arcjet - Edge Security Skills Setup](/hermes/skills/catalog/arcjet-skills-setup/)
- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the default installer profile; it wires the Secure at Inception guardrails plus the on-demand fix commands across all detected assistants.
- Run snyk auth right after install so the recipes can actually scan; every recipe is inert until the CLI is authenticated.
- Preview with --dry-run before running the installer on a shared machine, and keep --uninstall in mind to remove cleanly.
- Review the guardrail directives before standardizing them org-wide; package enforcement and secrets-at-commit fire automatically.
- For teams, standardize a single profile and deploy it through your provisioning channel rather than letting each developer layer ad hoc recipes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
