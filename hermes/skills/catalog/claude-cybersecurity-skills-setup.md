---
title: "Claude Cybersecurity Skills - Security Operations Setup"
description: "masriyan/claude-code-cybersecurity-skill: 4.2K combined installs across 45 indexed listings. 22 skills for offensive and defensive security."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/claude-cybersecurity-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "cybersecurity", "penetration testing", "threat hunting"]
---

# Claude Cybersecurity Skills - Setup Guide

**Source:** [masriyan/claude-code-cybersecurity-skill](https://www.skills.sh/masriyan/claude-code-cybersecurity-skill) via skills.sh - 4.2K combined installs across 45 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [Masriyan/Claude-Code-CyberSecurity-Skill](https://github.com/Masriyan/Claude-Code-CyberSecurity-Skill), 621 stars, GitHub reports NOASSERTION while the README states MIT with a LICENSE and NOTICE file, branch main, last pushed 2026-12-01, not archived. 22 numbered skill directories live under skills/<NN>-<name>/SKILL.md.

**Category:** Cybersecurity - offensive and defensive security operations

**Quality Tier:** 🟠 Orange. 12 of 45 skills sampled: all 12 returned not parsed on every scanner, so no verdicts are published.

This is Masriyan's 22-skill cybersecurity collection for Claude Code, version 3.3.0, covering offensive security, defensive operations, reverse engineering, threat hunting, threat intelligence, purple team and adversary emulation, CSOC automation, AI/LLM security, mobile, OT/ICS, GRC, and software supply chain security. Each skill ships a structured SKILL.md with methodology, output templates, and ready-to-run Python automation scripts, plus authorization gates on the offensive skills.

skills.sh indexes the collection under two naming schemes: the 22 numbered directory names (01-recon-osint through 22-purple-team) and a set of descriptive display names (Threat Hunting & IOC Analysis and so on) that map to the same directories. The install counts below use the descriptive skillId form; the Use For column names the display name and its numbered skill directory.

## Installation

The README installs skills by cloning and copying into the Claude Code skills directory:

```bash
git clone https://github.com/Masriyan/Claude-Code-CyberSecurity-Skill.git
cd Claude-Code-CyberSecurity-Skill

# Global install (available in every project)
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/

# Or symlink for development (changes auto-sync)
ln -sf "$(pwd)/skills/"* ~/.claude/skills/

# Or install to a single project
mkdir -p /path/to/project/.claude/skills
cp -r skills/* /path/to/project/.claude/skills/
```

Requirements: Claude Code, Python 3.10+, and Git. Optional tools such as nmap, Ghidra, Wireshark, and YARA are pulled in per skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threat-hunting-ioc-analysis | 220 | Threat Hunting & IOC Analysis (skill 06): IOC extraction, MITRE ATT&CK mapping, hunt hypotheses, and Sigma + SIEM query building |
| reverse-engineering-binary-analysis | 162 | Reverse Engineering & Binary Analysis (skill 04): binary triage, assembly interpretation, firmware RE, and protocol reversing |
| incident-response-digital-forensics | 152 | Incident Response & Digital Forensics (skill 07): PICERL playbooks, evidence collection, timeline analysis, and memory forensics |
| cryptographic-analysis-assessment | 150 | Cryptographic Analysis & Assessment (skill 13): TLS auditing, cipher analysis, hash identification, crypto code review, and PQC guidance |
| web-application-security-testing | 148 | Web Application Security Testing (skill 09): OWASP Top 10, injection testing, API security, JWT analysis, and security headers |
| reconnaissance-osint-automation | 145 | Reconnaissance & OSINT Automation (skill 01): subdomain enumeration, DNS analysis, technology fingerprinting, and WHOIS |
| log-analysis-siem-integration | 145 | Log Analysis & SIEM Integration (skill 12): SIEM query library, Sigma rules, anomaly detection, and correlation |
| network-security-traffic-analysis | 145 | Network Security & Traffic Analysis (skill 08): PCAP analysis, Suricata/Snort rules, firewall auditing, and beaconing detection |
| malware-analysis-sandboxing | 144 | Malware Analysis & Sandboxing (skill 05): static analysis, YARA generation, sandbox setup, behavioral analysis, and IOC extraction |
| blue-team-defense-hardening | 143 | Blue Team Defense & Hardening (skill 15): Linux and Windows hardening, detection engineering, baselines, and patch management |
| exploit-development-payload-engineering | 142 | Exploit Development & Payload Engineering (skill 03): PoC templates, payload generation, buffer overflow, and web exploit payloads |
| vulnerability-scanning-assessment | 142 | Vulnerability Scanning & Assessment (skill 02): dependency auditing, config review, CVSS scoring, and structured vulnerability reports |
| cloud-security-container-hardening | 139 | Cloud Security & Container Hardening (skill 10): AWS/Azure/GCP audit, Dockerfile review, Kubernetes hardening, and IaC scanning |
| csoc-operations-playbook-automation | 137 | CSOC Operations & Playbook Automation (skill 11): alert triage, playbook YAML, escalation workflows, shift reports, and KPI tracking |
| red-team-operations-engagement-planning | 121 | Red Team Operations & Engagement Planning (skill 14): engagement planning, C2 design, AD attacks, OPSEC, and reporting |

The remaining 30 indexed listings range from 21 to 115 installs.

## Why This Matters for Hermes Agents

The collection is a reference for how much of a security workflow can be encoded as structured instruction plus a small script per skill. Every skill carries an explicit activation trigger list, a step-by-step methodology, output templates, and a pointer to its own Python script, which is a clean, repeatable shape for a Hermes skill author to copy. The built-in authorization gates on offensive and high-risk skills are a concrete example of safety-first design: the skill refuses to assist without explicit confirmation of legal scope. The engineering discipline is also worth studying, since each of the roughly 35 scripts ships an offline --demo self-test so a tool can be proven to work before it is pointed at a target. For a Hermes builder the key caveat is naming drift: skills.sh lists both numbered directory names and descriptive display names for the same skills, so install counts split across two naming schemes.

## Usage

| You say | What happens |
|---|---|
| "Enumerate subdomains and fingerprint this site" | reconnaissance-osint-automation runs the recon methodology and its scripts |
| "Audit my Python dependencies for known CVEs" | vulnerability-scanning-assessment scores findings and produces a structured report |
| "Generate YARA rules from this PE file" | malware-analysis-sandboxing extracts IOCs and builds detection rules |
| "Map these TTPs to MITRE ATT&CK and hunt for them" | threat-hunting-ioc-analysis maps techniques and builds SIEM queries |
| "Harden this Ubuntu server to CIS Level 1" | blue-team-defense-hardening produces hardening commands and checks |
| "Threat-model this RAG chatbot for prompt injection" | ai-llm-security applies the OWASP LLM Top 10 and MITRE ATLAS |

## Verification

After copying the skills, confirm the directories landed:

```bash
ls ~/.claude/skills/
```

Review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/Masriyan/Claude-Code-CyberSecurity-Skill/main/skills/06-threat-hunting/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| Threat Hunting & IOC Analysis | not parsed | not parsed | not parsed |
| Reverse Engineering & Binary Analysis | not parsed | not parsed | not parsed |
| Incident Response & Digital Forensics | not parsed | not parsed | not parsed |
| Cryptographic Analysis & Assessment | not parsed | not parsed | not parsed |
| Web Application Security Testing | not parsed | not parsed | not parsed |
| Reconnaissance & OSINT Automation | not parsed | not parsed | not parsed |
| Log Analysis & SIEM Integration | not parsed | not parsed | not parsed |
| Network Security & Traffic Analysis | not parsed | not parsed | not parsed |
| Malware Analysis & Sandboxing | not parsed | not parsed | not parsed |
| Blue Team Defense & Hardening | not parsed | not parsed | not parsed |
| Exploit Development & Payload Engineering | not parsed | not parsed | not parsed |
| Vulnerability Scanning & Assessment | not parsed | not parsed | not parsed |

None of the sampled skills were parsed by the scanners, so treat verdicts as unknown and review the repo before production use.

## Limitations

- Snapshot data, verified 2026-12-01: 4,160 combined installs across 45 indexed listings; 621 GitHub stars; NOASSERTION license (MIT per README); last pushed 2026-12-01. Counts drift over time.
- skills.sh indexes the same skills under two naming schemes, the 22 numbered directories and a set of descriptive display names, so the install counts split across both.
- License metadata is ambiguous: GitHub reports NOASSERTION, the README states MIT, and the repo ships a LICENSE plus a NOTICE requiring attribution. Confirm before redistribution.
- The README warns that some antivirus engines flag the repository for its security testing payload templates, which are string constants for authorized pentesting rather than executable malware.
- Offensive skills require explicit authorization confirmation before the agent will assist, which is a safety gate rather than a missing feature.
- The 12 sampled skills all returned not parsed from the scanners, so there are no published security verdicts to lean on.

## Related

- [Bagelhole DevOps Security Skills - Setup](/hermes/skills/catalog/bagelhole-devops-security-skills-setup)
- [ClawHub Skill Vetting - Security Scanner Setup](/hermes/skills/catalog/clawhub-skill-vetting-setup)
- [Reverse Engineering Skills - Frida and IDA Setup](/hermes/skills/catalog/p4nda0s-reverse-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `make check` after `pip install -r requirements-dev.txt` to exercise the repo's own quality gates before relying on a skill.
- Every automation script ships an offline `--demo`; run it first to prove the tool works before pointing it at a real target.
- Install via symlink during development so edits to the skills directory propagate to Claude Code automatically.
- Match the descriptive display names to their numbered directories before cross-referencing a skill elsewhere.
- Remember the offensive skills gate on authorization, so expect a confirmation prompt before exploitation guidance is produced.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
