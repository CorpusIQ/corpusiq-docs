---
title: "WgpSec AboutSecurity - Offensive Security Skills Setup"
description: "wgpsec/AboutSecurity - 5.5K combined installs across 96 listings; a Chinese pentest knowledge base of 200+ agent-executable security skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wgpsec-aboutsecurity-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "pentest", "offensive security", "red team"]
---

# WgpSec AboutSecurity - Setup Guide

**Source:** [wgpsec/aboutsecurity](https://www.skills.sh/wgpsec/aboutsecurity) via skills.sh - 5.5K combined installs across 96 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [wgpsec/AboutSecurity](https://github.com/wgpsec/AboutSecurity), 1,987 stars, no LICENSE file, branch master, last pushed 2026-10-24, not archived. Skills are nested under `skills/<category>/<name>/SKILL.md`, with a sync script that maps the nested tree into flat `.claude/skills/<name>/` symlinks, alongside `Dic/`, `Payload/` and `Vuln/` data directories.

**Category:** Offensive Security Skills - a penetration testing knowledge base with AI-agent-executable security methodologies covering reconnaissance, exploitation, post-exploitation, cloud, AI security, CTF, code audit, lateral movement, evasion and mobile.

**Quality Tier:** 🟠 Orange. 1 Fail, 3 Warn, 5 Pass across 3 sampled skills; prompt-jailbreak carries a Gen Agent Trust Hub Fail.

AboutSecurity is a penetration testing knowledge base from wgpsec that encodes security methodology as agent-executable `SKILL.md` files. The `skills/` tree spans the full attack chain, organized into categories such as ai-security, cloud, code-audit, ctf, dfir, evasion, exploit, general, hardware, lateral, malware, mobile, postexploit, recon, threat-intel and tool. Beyond skills, the repository ships three data layers: `Dic/` (dictionaries for brute force, subdomains, ports and web directories), `Payload/` (attack payloads organized by class such as sqli, xss, ssrf and reverse-shell), and `Vuln/` (600+ structured vulnerability entries organized by product and middleware).

The README positions AboutSecurity as the knowledge layer of the WgpSec Agentic Ecosystem, feeding context1337 (an MCP server that exposes the repo as a searchable API), tchkiller (an autonomous pentest agent) and a CTF benchmark platform. Skill descriptions are written in Chinese; this guide describes scope in English from the skill names, the README category map and the tree layout.

## Installation

Clone the repository and sync skills into your working project:

```bash
git clone https://github.com/wgpsec/AboutSecurity.git
cd AboutSecurity
./scripts/sync-claude-skills.sh --target /path/to/your-project
```

The sync script creates `.claude/skills/<skill-name>/` symlinks in the target project; omit `--target` to sync into the AboutSecurity repo itself. Re-run it after adding or removing skills.

Dictionaries and payloads do not need syncing; reference their paths directly from the agent conversation, for example `Dic/auth/` for brute force or `Payload/xss/` for fuzzing.

For natural-language search over the whole repository, the README recommends deploying context1337 as a standalone MCP service:

```bash
git clone https://github.com/wgpsec/context1337.git
cd context1337
make run
claude mcp add aboutsecurity --transport http http://localhost:1337/mcp
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| prompt-jailbreak | 111 | AI/LLM prompt jailbreak techniques for chatbots and agents, including role-play, encoding and context-window attacks. |
| nuclei-scan | 79 | Nuclei vulnerability scanning: CVE checks, batch PoC detection and template lookup. |
| ctf-reverse | 70 | CTF reverse engineering with Ghidra/IDA static analysis and GDB/Frida dynamic debugging. |
| ctf-web-recon | 69 | CTF web challenge reconnaissance. |
| ad-domain-attack | 67 | Active Directory domain attacks, escalation and credential attacks. |
| passive-recon | 66 | Passive information gathering and search-engine reconnaissance. |
| report-generate | 65 | Pentest report generation. |
| efficiency-rules | 65 | General efficiency rules for the agent workflow. |
| ctf-pwn | 64 | CTF binary exploitation and pwn challenges. |
| ctf-crypto | 64 | CTF cryptography, from classic ciphers to RSA and ECC attacks. |
| android-app-pentesting | 64 | Android app pentesting: static analysis and Frida dynamic instrumentation. |
| post-exploit-windows | 63 | Windows post-exploitation, privilege escalation and credential theft. |
| evasion-research | 63 | Evasion research workflow for detection bypass. |
| red-team-assessment | 62 | Red team assessment methodology. |
| post-exploit-linux | 62 | Linux post-exploitation and privilege escalation. |
| internal-recon | 62 | Internal network reconnaissance and mapping. |
| ctf-flag-hunting | 62 | CTF flag hunting and flag search paths. |
| katana-crawl | 61 | Katana web crawler usage for URL discovery. |
| evasion-technique-integrate | 61 | Evasion technique integration into tooling. |
| ctf-solve | 61 | CTF challenge solving workflow. |
| ctf-forensics | 61 | CTF forensics: disk, memory, network and steganography. |
| recon-full | 60 | Full reconnaissance and web discovery methods. |
| ctf-web-methodology | 60 | CTF web methodology: injection, deserialization and server-side attacks. |
| ctf-source-audit | 60 | CTF source code audit and dangerous-function review. |
| ctf-misc | 60 | CTF misc challenges: jails, encodings, games and SDR. |
| bloodhound-enum | 60 | BloodHound Active Directory enumeration. |

The remaining 70 indexed listings range from 52 to 59 installs.

## Why This Matters for Hermes Agents

Offensive security is a domain where a general-purpose agent fails without a structured methodology: an Active Directory engagement needs the right enumeration and escalation sequence, a cloud target needs a different playbook per provider, and a CTF binary needs the correct disassembler and debugger workflow before any analysis starts. This repository turns that knowledge into hundreds of discrete, citable skills, each a `SKILL.md` with a scenario trigger and a numbered workflow, so an agent can route a target to the correct category and follow steps instead of improvising. The data layers matter as much as the skills: shipping dictionaries, payloads and vulnerability entries alongside the methodology means an agent can pull a ready list instead of fabricating one. The dual-layer design (skills for what to do after access, `Vuln/` for how to get in) gives agents a clear separation between procedure and vulnerability data. Because the material is dual-use offensive tooling, the README's scope as a knowledge base for security research and authorized testing is a guardrail any consuming agent should keep in view.

## Usage

| You say | What happens |
|---|---|
| "Scan this host for known CVEs" | nuclei-scan runs template-based CVE verification and batch PoC detection. |
| "Reverse this unknown binary" | ctf-reverse applies Ghidra/IDA static analysis and GDB/Frida dynamic debugging. |
| "Enumerate the Active Directory domain" | bloodhound-enum and ad-domain-attack cover AD enumeration, escalation and credential attacks. |
| "Get a foothold after initial access on Windows" | post-exploit-windows walks privilege escalation and credential theft. |
| "Gather information on this target quietly" | passive-recon runs passive information gathering and search-engine recon. |
| "I am stuck on a web challenge" | ctf-web-methodology and ctf-web-recon cover injection, deserialization and server-side attacks. |

## Verification

Confirm the source listing and representative skill bodies resolve on the master branch before installing:

```bash
curl -sL https://skills.sh/wgpsec/aboutsecurity | head -20
curl -sL https://raw.githubusercontent.com/wgpsec/AboutSecurity/master/skills/ai-security/prompt-jailbreak/SKILL.md | head -30
curl -sL https://raw.githubusercontent.com/wgpsec/AboutSecurity/master/skills/tool/nuclei-scan/SKILL.md | head -30
curl -sL https://raw.githubusercontent.com/wgpsec/AboutSecurity/master/skills/ctf/ctf-reverse/SKILL.md | head -30
```

All four URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| prompt-jailbreak | Fail | Warn | Pass |
| nuclei-scan | Pass | Warn | Pass |
| ctf-reverse | Pass | Warn | Pass |

prompt-jailbreak carries a Gen Agent Trust Hub Fail, and all three sampled skills carry a Socket Warn. Only 3 of 96 listings carry a sampled verdict; the rest are unscanned.

## Limitations

- Snapshot data, verified December 7, 2026: 5,529 combined installs across 96 indexed listings; 1,987 GitHub stars; no LICENSE file; last pushed 2026-10-24. Counts drift over time.
- No LICENSE file is present in the repository and the README states no license; treat the material as unlicensed and confirm before redistribution.
- The repository's 96 indexed listings cover only a fraction of the 200+ skill directories in the tree; most skills are not independently indexed.
- Skill documentation is written in Chinese; English-only agents and readers should expect translation friction.
- Only 3 of 96 listings carry a skills.sh security verdict; the other 93 are unscanned.
- The install index and the nested skill tree use different layouts (flat index names versus `skills/<category>/<name>/`), bridged by the sync script.

## Related

- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup)
- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup)
- [REA Skill - Reverse Engineer Anything Suite Setup](/hermes/skills/catalog/rea-skill-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Clone once, then re-run `sync-claude-skills.sh` after adding or removing skills rather than re-cloning.
- Reference `Dic/` and `Payload/` paths directly in the conversation; they do not need syncing.
- Use context1337 when you want natural-language search across the whole repo instead of file-path lookup.
- Keep the skills-versus-Vuln split in mind: skills are post-access procedure, `Vuln/` entries are how to get in.
- Confirm the authorized-use scope before running offensive skills against any target you do not own or have written permission to test.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
