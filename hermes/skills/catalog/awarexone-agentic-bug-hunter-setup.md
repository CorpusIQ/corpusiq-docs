---
title: "Agentic Bug Hunter - AI Bug Bounty Toolkit Setup"
description: "awarexone/agentic-bug-hunter: 1.6K combined installs across 25 listings; an AI bug bounty toolkit spanning recon, hunting, validation and reporting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/awarexone-agentic-bug-hunter-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "bug bounty", "offensive security", "pentesting"]
---

# Agentic Bug Hunter - Setup Guide

**Source:** [awarexone/agentic-bug-hunter](https://www.skills.sh/awarexone/agentic-bug-hunter) via skills.sh - 1.6K combined installs across 25 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 6,417 stars, MIT license, `main` branch, last pushed 2026-11-29, skills under `skills/<name>/SKILL.md` plus `commands/`, `agents/` and `tools/`, 454 files.
**Category:** Offensive security and bug bounty (recon, web and API hunting, smart-contract audit, LLM red teaming, report writing)
**Quality Tier:** 🟠 Orange. 20 of 25 sampled skills, 3 scanners each: 35 Pass, 22 Warn, 3 Fail.

awarexone/agentic-bug-hunter is an AI-powered bug bounty toolkit that runs recon, hunts vulnerabilities, validates findings against a strict gate and writes submission-ready reports for HackerOne, Bugcrowd, Intigriti and Immunefi. It works as a Claude Code plugin or as a standalone CLI (`bughunter`) with no subscription required, and it remembers patterns across sessions. The suite ships 25 indexed skills, 33 slash commands, nine specialist agents and a scanner pipeline of roughly 35 tools.

The hunting is provider-flexible: BugHunter auto-detects a free AI provider first (Ollama runs fully offline), with Groq, DeepSeek, Claude, OpenAI and others available. Full recon also uses external CLIs (subfinder, httpx, nuclei, katana, ffuf, nmap), installed separately.

## Installation

The skills.sh listing command is:

```bash
npx skills add awarexone/agentic-bug-hunter
```

The README carries none; it installs through a CLI or an installer script instead. Standalone, with no subscription:

```bash
pip install agentic-bug-hunter
bughunter setup
bughunter hunt target.com
```

As a Claude Code plugin:

```bash
git clone https://github.com/Awarexone/Agentic-Bug-Hunter.git
cd Agentic-Bug-Hunter
chmod +x install_tools.sh && ./install_tools.sh
chmod +x install.sh && ./install.sh
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bug-bounty | 821 | Complete workflow: recon, vulnerability hunting across IDOR, SSRF, XSS, SQLi and more, LLM security testing, chaining and report writing. |
| mobile-pentest | 42 | Runtime-first Android and iOS pentesting: proxy traffic first, then decompile and Frida only when traffic is pinned. |
| web2-vuln-classes | 41 | Reference for 26 web2 bug classes with root causes, detection patterns, bypass tables and paid examples. |
| triage-validation | 41 | The 7-Question Gate and validation gates that kill weak findings before you report them. |
| report-writing | 38 | Impact-first report templates for HackerOne, Bugcrowd, Intigriti and Immunefi with CVSS 3.1 scoring. |
| client-reverse | 38 | Reverse client-side request signing and anti-bot tokens so Burp Repeater can replay protected requests. |
| web2-recon | 35 | Subdomain enumeration, live host discovery and URL crawling to map the attack surface. |
| graphql-audit | 35 | GraphQL hunting: introspection abuse, batching DoS, IDOR via aliasing, auth bypass and depth bombs. |
| bb-methodology | 35 | Session orchestrator: the 5-phase hunting workflow plus critical-thinking framing, routing to the right skill. |
| argus | 35 | Six automated scanners for CORS, CRLF, NoSQLi, JWT, out-of-band and LLM red-team bug classes. |
| cicd-security | 34 | CI/CD pipeline hunting: workflow injection, secret exfiltration, self-hosted runner poisoning and supply chain. |
| agentic-app-audit | 33 | Black-box audit of a deployed AI agent: tool-call hijacking, memory poisoning and confused-deputy flaws. |
| web3-audit | 33 | Smart-contract audit across 10 bug classes with a Foundry proof-of-concept template. |
| security-arsenal | 33 | Payloads, bypass tables, wordlists and gf patterns, plus the always-rejected bug list. |
| llm-redteam | 33 | LLM red-teaming: prompt injection, jailbreaks, system-prompt leaks and OWASP LLM Top 10 mapping. |
| credential-attack | 32 | Password spray methodology with legal guardrails and a hard stop before spraying. |

The remaining 9 indexed listings range from 20 to 30 installs.

## Why This Matters for Hermes Agents

Bug bounty work rewards finding real, reportable bugs, and the hardest part is often triage: knowing which findings are weak and which will pay. This toolkit encodes that judgment as a workflow, from recon through a strict validation gate to a submission-ready report, so an agent repeats a disciplined process instead of improvising per target.

The provider flexibility matters for builders: the standalone CLI runs with a free or local model (Ollama works fully offline), so the toolkit is usable without a paid AI subscription. The memory layer compounds value across sessions, letting patterns found on one target inform the next.

The security framing is explicit: the toolkit ships rules and a TERMS file that require testing inside an approved bug bounty program scope, so a Hermes agent using it should treat scope checks as a hard gate, not a suggestion.

## Usage

| You say | What happens |
|---|---|
| "Map the attack surface for target.com" | Runs /recon: subdomain enum, live host probing, URL crawl and a nuclei sweep. |
| "Hunt for bugs on this program" | Runs /hunt: IDOR, auth bypass, SSRF, XSS, SQLi and logic flaws. |
| "Is this finding worth reporting?" | Runs /validate, the 7-Question Gate that kills weak findings. |
| "Write up this validated finding" | Runs /report and produces a submission for HackerOne or Bugcrowd. |
| "Audit this deployed AI agent" | Loads agentic-app-audit and checks tool-call hijacking and memory poisoning. |
| "Audit this smart contract" | Runs /web3-audit across 10 bug classes with a Foundry proof-of-concept template. |
| "Red-team this LLM endpoint" | Loads llm-redteam and tests prompt injection, jailbreaks and exfiltration. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/awarexone/agentic-bug-hunter/main/skills/bug-bounty/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/awarexone/agentic-bug-hunter/main/skills/argus/SKILL.md | head -8
```

After installing, run `bughunter status` to confirm a provider is active, then read the skill's SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bug-bounty | Pass | Warn | Warn |
| mobile-pentest | Warn | Warn | Pass |
| web2-vuln-classes | Fail | Warn | Pass |
| triage-validation | Pass | Pass | Pass |
| report-writing | Pass | Pass | Pass |
| client-reverse | Pass | Warn | Warn |
| web2-recon | Pass | Warn | Warn |
| graphql-audit | Fail | Warn | Warn |
| bb-methodology | Pass | Warn | Pass |
| argus | Pass | Warn | Pass |
| cicd-security | Pass | Warn | Pass |
| agentic-app-audit | Pass | Warn | Pass |
| web3-audit | Pass | Warn | Pass |
| security-arsenal | Pass | Warn | Pass |
| llm-redteam | Pass | Warn | Pass |
| credential-attack | Pass | Warn | Pass |
| mcp-server-audit | Pass | Pass | Pass |
| meme-coin-audit | Pass | Warn | Pass |
| cloud-pentest | Warn | Warn | Pass |
| bug-chaining | Pass | Fail | Pass |

The sample covers 20 of 25 indexed listings, with 35 Pass, 22 Warn and 3 Fail across the three scanners. The three Fail cells land in web2-vuln-classes (Gen Agent Trust Hub), graphql-audit (Gen Agent Trust Hub) and bug-chaining (Socket). The remaining 5 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 1,581 combined installs across 25 indexed listings; 6,417 GitHub stars; MIT; last pushed 2026-11-29. Counts drift over time.
- Only 20 of the 25 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Full recon depends on external tools (subfinder, httpx, nuclei, katana, ffuf, nmap), installed separately via install_tools.sh.
- Authorized testing only: the toolkit and its TERMS.md require testing inside an approved bug bounty program scope.

## Related

- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup)
- [MRT0X Bug Bounty Skills - Offensive Security Library](/hermes/skills/catalog/mrt0x-bug-bounty-agent-skills-setup)
- [Strix Security Skills - Autonomous Pentesting Suite Setup](/hermes/skills/catalog/strix-security-skills-setup)
- [Awesome Security Skills - SecLists Testing Toolkit Setup](/hermes/skills/catalog/awesome-skills-security-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the full program scope before touching a target; the seven session rules and the scope guard enforce it.
- Run the 7-Question Gate (/validate) before writing any report; it kills weak findings.
- Pick a free provider first (Ollama runs fully offline); bughunter setup switches providers anytime.
- Let hunt memory persist across sessions so patterns found on one target inform the next.
- Install only the tools a target needs; missing tools are skipped rather than erroring.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
