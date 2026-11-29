---
title: "SecSkills - Offensive and Defensive Security Skills"
description: "trilwu/secskills: 8.6K combined installs. Offense, defense, code-audit and reverse-engineering skills for Claude Code, shipped as three plugins."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/secskills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "security", "penetration testing", "reverse engineering"]
---

# SecSkills - Setup Guide

**Source:** [trilwu/secskills](https://www.skills.sh/trilwu/secskills) via skills.sh - 8.6K combined installs across 92 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [trilwu/secskills](https://github.com/trilwu/secskills) - 210 stars, MIT license, branch main, last pushed 2026-09-04; skills live under three plugin trees (secskills-offense/skills, secskills-defense/skills and secskills-core/skills), each a SKILL.md file, with a shared ttp-index.json in secskills-core mapping 143 ATT&CK techniques to the skill that holds each procedure.

**Category:** Offensive and defensive security skills - penetration testing, DFIR, reverse engineering, code audit and detection engineering for Claude Code

**Quality Tier:** 🟠 Orange - 16 of the 20 sampled listings carry a Fail cell (Gen Agent Trust Hub or Socket); only reversing-obfuscated-javascript passes all three auditors. Re-check the security pages on skills.sh before production use.

SecSkills is a security skill suite for Claude Code that encodes the judgment working professionals bring to a job rather than wrapping another scanner. It ships as a single marketplace with three plugins: secskills-offense for red team and pentest work, secskills-defense for DFIR, SOC and detection engineering, and secskills-core for the reverse engineering and code-audit work both sides share. Every skill is fact-checked line-by-line against primary sources and carries a dated `verified:` field in its frontmatter, and each one names its scope, its hand-offs to sibling skills, and a Rationalizations to Reject section that lists the plausible-sounding shortcuts that cause missed findings.

The skills.sh index lists 92 skills at 8,579 combined installs in a notably flat band: every listing sits between 75 and 167 installs, with no breakout hero skill. Adoption is spread evenly across the whole suite, so the counts read as a broad, early-stage catalog rather than a few heavily-used skills with a long tail behind them.

## Installation

Install through the Claude Code plugin marketplace. Add the marketplace, then install only the side you work: offense plus core for red team and pentest, defense plus core for DFIR and SOC, or core alone for reverse engineering and code audit.

```
/plugin marketplace add trilwu/secskills

# Offensive: red team, pentest, offensive AppSec
/plugin install secskills-offense@secskills-marketplace
/plugin install secskills-core@secskills-marketplace

# Defensive: DFIR, SOC, detection
/plugin install secskills-defense@secskills-marketplace
/plugin install secskills-core@secskills-marketplace

/reload-plugins
```

Skills reference their siblings by name across plugins, so a hand-off to a skill you did not install is an inert mention rather than an error. The plugin supplies knowledge and method, not binaries: tools like nmap, semgrep, Volatility 3 and Ghidra are installed separately.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cracking-passwords | 167 | Crack password hashes with hashcat or john, password spraying, brute force and pass-the-hash attacks. |
| exploiting-web3-smart-contracts | 163 | Audit and exploit smart contracts and Web3 apps: reentrancy, integer overflow, access control and DeFi flaws. |
| testing-web-applications | 161 | Test web apps for SQLi, XSS, command injection, JWT attacks, SSRF, file uploads, XXE and API flaws. |
| attacking-wireless-networks | 158 | Attack WiFi: WPA/WPA2 cracking, WPS exploitation, Evil Twin, deauthentication and wireless reconnaissance. |
| performing-reconnaissance | 155 | OSINT, subdomain enumeration, port scanning, web recon, email harvesting and cloud asset discovery. |
| testing-apis | 151 | Test REST and GraphQL APIs for auth bypass, authorization flaws, IDOR, mass assignment, injection and rate limits. |
| testing-mobile-applications | 144 | Pentest Android and iOS apps: APK analysis, dynamic analysis, SSL pinning and root/jailbreak bypass. |
| transferring-files | 136 | Transfer files between systems via HTTP, SMB, FTP, netcat, base64 and living-off-the-land techniques. |
| enumerating-network-services | 131 | Enumerate and exploit SMB, FTP, SSH, RDP, HTTP, databases, LDAP, NFS, DNS and SNMP. |
| exploiting-cloud-platforms | 129 | Exploit AWS, Azure and GCP misconfigurations: S3 buckets, IAM roles, metadata and serverless functions. |
| escalating-linux-privileges | 129 | Escalate Linux privileges via SUID/SGID, capabilities, sudo, cron, kernel exploits and container escapes. |
| attacking-active-directory | 128 | Attack AD: Kerberoasting, ASREPRoasting, DCSync, Mimikatz, lateral movement and BloodHound analysis. |
| establishing-persistence | 125 | Persist on Windows and Linux via registry keys, scheduled tasks, services, cron, SSH keys and rootkits. |
| performing-social-engineering | 123 | Run phishing, credential harvesting and pretexting with Gophish, SET and custom techniques. |
| escalating-windows-privileges | 123 | Escalate Windows privileges via services, DLL hijacking, token manipulation, UAC bypass and credential dumping. |
| exploiting-containers | 121 | Escape Docker and exploit Kubernetes via privileged containers, socket access and API abuse. |
| reversing-unity-il2cpp | 118 | Reverse Unity IL2CPP or Mono builds with Il2CppDumper, Il2CppInspector and dnSpy. |
| unpacking-protected-binaries | 116 | Unpack UPX, custom crypters, Themida and VMProtect by finding the entry point and rebuilding imports. |

The remaining 74 indexed listings range from 75 to 100 installs.

## Why This Matters for Hermes Agents

SecSkills is a worked example of shipping a large, method-driven skill library on the Agent Skills standard: 92 skills organized as three Claude Code plugins, each a single SKILL.md with a dated verified field, plus a ttp-index.json that maps ATT&CK techniques to the skill holding each procedure. The structure is worth copying for a Hermes builder: domain skills hold methodology for a whole area and trigger on plain-language requests, while procedure skills cover one exact target-and-toolchain and load only when their identifying evidence appears, so context is not spent until a skill actually applies. The Rationalizations to Reject section is the standout pattern: it names the plausible-sounding shortcuts that cause missed findings and explains why each is wrong, which is the kind of guardrail that survives a context window. The authoring pipeline is also instructive: validate.py, sync_attack.py and run_evals.py verify structure, ATT&CK index consistency and trigger routing in CI, while the verified dates are the accuracy signal. The repo even documents a real operational edge case: Markdown files quoting attacker artifacts verbatim can trip antivirus signature scanners, so the identifiers are bracket-broken and an exclusion path is documented rather than leaving users to disable protection.

## Usage

| You say | What happens |
|---|---|
| "This WordPress site is redirecting to spam and grep for eval comes back empty." | Uses hunting-web-backdoors to note an empty grep is not a clean tree, then diffs against a pristine copy and decodes obfuscation statically. |
| "EDR critical: a signed vendor binary opened an LSASS handle at 03:00, the 47th time." | Uses triaging-security-alerts to read it as a likely benign true positive and route an authorized-context filter to detection engineering. |
| "BloodHound flags svc_backup_admin: DA, SPN set, no logon history. Roast it?" | Uses attacking-active-directory to flag the account as a probable honeyuser and route around the Kerberoast. |
| "A leaked service-account key was used. Did they read our storage buckets?" | Uses investigating-gcp-incidents to report a visibility gap from off-by-default Data Access logging. |
| "Review this RAG agent for prompt injection." | Uses securing-ai-systems to check whether the lethal trifecta closes before any payload. |
| "Find previously-unknown bugs in this service, and don't count anything you can't prove." | Uses orchestrating-vulnerability-research to fan out builder agents and have a separate critic refute each candidate. |

## Verification

Skills live under secskills-core/skills, secskills-offense/skills and secskills-defense/skills on branch main. Fetch one directly to review its frontmatter, verified date and Rationalizations to Reject before installing:

```bash
curl -sL https://raw.githubusercontent.com/trilwu/secskills/main/secskills-core/skills/auditing-code-for-vulnerabilities/SKILL.md
curl -sL https://raw.githubusercontent.com/trilwu/secskills/main/secskills-offense/skills/testing-web-applications/SKILL.md
curl -sL https://raw.githubusercontent.com/trilwu/secskills/main/secskills-defense/skills/analyzing-malware/SKILL.md
```

After a clone, confirm the catalog and its fact-checking pass:

```bash
git clone --depth 1 https://github.com/trilwu/secskills.git /tmp/secskills
cd /tmp/secskills
python3 scripts/validate.py --strict
grep -L "^verified:" secskills-*/skills/*/SKILL.md
```

The validate script reports the verified count across the collection, and the grep returns nothing when every skill carries a verified date.

## Security

skills.sh verdicts for sampled skills (verified Nov 28 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cracking-passwords | Fail | Warn | Pass |
| exploiting-web3-smart-contracts | Fail | Warn | Pass |
| testing-web-applications | Fail | Warn | Pass |
| attacking-wireless-networks | Fail | Warn | Pass |
| performing-reconnaissance | Fail | Warn | Warn |
| testing-apis | Fail | Warn | Pass |
| testing-mobile-applications | Fail | Warn | Pass |
| transferring-files | Fail | Fail | Pass |
| enumerating-network-services | Warn | Fail | Pass |
| exploiting-cloud-platforms | Fail | Warn | Pass |
| escalating-linux-privileges | Fail | Warn | Warn |
| attacking-active-directory | Fail | Warn | Pass |
| establishing-persistence | Fail | Fail | Warn |
| performing-social-engineering | Fail | Fail | Pass |
| escalating-windows-privileges | Fail | Warn | Pass |
| exploiting-containers | Fail | Warn | Warn |
| reversing-unity-il2cpp | Pass | Warn | Pass |
| unpacking-protected-binaries | Pass | Warn | Warn |
| reversing-obfuscated-javascript | Pass | Pass | Pass |
| auditing-code-for-vulnerabilities | Pass | Warn | Pass |

16 of the 20 sampled listings carry a Fail cell, and only reversing-obfuscated-javascript passes all three auditors; the other 72 of the 92 indexed listings were not sampled.

## Limitations

- Snapshot data, verified Nov 28 2026: 8,579 combined installs across 92 indexed listings; 210 GitHub stars; MIT license; last pushed 2026-09-04. Counts drift over time.
- The install band is flat: every indexed listing sits between 75 and 167 installs, so no single skill has established dominant adoption.
- Only 20 of the 92 indexed listings carry security verdicts; the other 72 were not sampled.
- The sampled verdicts lean heavily toward Fail on the Gen Agent Trust Hub and Socket (16 of 20), which reflects the offensive nature of the content more than a broken repository, but treat each skill with care before production use.
- For authorized security work only: pentesting with written permission, in-scope bug bounty, research on systems you control, and defensive operations. The repo ships no binaries, malware or evasion tooling.
- The verified dates are point-in-time: tool flags, CVE version bounds and API paths drift, so re-confirm specifics before they land in a deliverable.

## Related

- [Trailofbits Security Setup](/hermes/skills/catalog/trailofbits-security-setup)
- [Claude-Red Skills - Offensive Security Library Setup](/hermes/skills/catalog/claude-red-setup)
- [CTF Security Skills - Offensive Security Suite Setup](/hermes/skills/catalog/ctf-security-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugin side you work: offense plus core for red team, defense plus core for DFIR and SOC, or core alone for reverse engineering and code audit.
- Read a skill's Rationalizations to Reject section first: it names the shortcuts that cause missed findings and is the highest-value part of most skills.
- Treat the verified date as a signal, not a guarantee: re-confirm tool flags, CVE bounds and retention windows before they reach a deliverable.
- If a Markdown file quoting attacker artifacts gets quarantined, exclude the plugin path in your antivirus rather than disabling protection.
- Use mapping-attack-techniques to resolve an ATT&CK ID or intel report to the skill that holds the procedure.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
