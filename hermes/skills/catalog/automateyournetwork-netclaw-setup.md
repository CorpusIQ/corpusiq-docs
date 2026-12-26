---
title: "NetClaw Skills - Network Automation Agent Setup"
description: "automateyournetwork/netclaw: 1.2K combined installs across 96 listings; network automation skills for pyATS, cloud, diagrams and observability."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/automateyournetwork-netclaw-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "network automation", "pyats", "observability", "network diagrams"]
---

# NetClaw Skills - Setup Guide

**Source:** [automateyournetwork/netclaw](https://www.skills.sh/automateyournetwork/netclaw) via skills.sh - 1.2K combined installs across 96 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 767 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-25, skills in `workspace/skills/<name>/SKILL.md`, 7,843 files.
**Category:** Network automation and observability (pyATS, Juniper, AWS, diagrams, packet analysis, subnetting)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 51 Pass, 8 Warn, 1 Fail.

NetClaw is a CCIE-level AI network engineering coworker that runs on OpenClaw or Hermes. The README counts 269 skills and 199 MCP integrations across the full product, of which skills.sh indexes 96 listings under the `workspace/skills/` tree. The indexed skills cover pyATS device automation, AWS and GCP cloud ops, Juniper JunOS, diagram generation, packet analysis and live BGP/OSPF control-plane participation.

Installation goes through a bundled installer rather than a per-skill package manager: the installer copies `workspace/skills/` into the selected runtime's skills directory and sets up the matching MCP servers. The skills themselves are plain Markdown plus supporting scripts and references.

## Installation

The skills.sh listing command is:

```bash
npx skills add automateyournetwork/netclaw
```

The README carries no `npx skills add` line; its supported path is the repository installer, run as your normal user (not with sudo):

```bash
./scripts/install.sh
./scripts/install.sh --profile recommended
./scripts/install.sh --components "pyats netbox"
./scripts/install.sh --all
./scripts/install.sh --list
```

Choose the agent runtime during install. For a Hermes runtime with a component preflight check:

```bash
./scripts/install.sh --runtime hermes --preflight --components "panorama zabbix zoom-rtms"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| drawio-diagram | 70 | Generate draw.io network diagrams as native .drawio files with CLI export to PNG, SVG or PDF. |
| pyats-topology | 35 | Discover network topology from CDP/LLDP neighbors, ARP tables and routing peers to build network maps. |
| grafana-observability | 33 | Query Grafana dashboards, Prometheus PromQL and Loki LogQL with alerting and OnCall schedules. |
| aws-architecture-diagram | 31 | Generate visual network topology diagrams from supplied AWS resource data. |
| pyats-health-check | 30 | Cross-platform device health checks (CPU, memory, interfaces, NTP, logging, environment, uptime). |
| junos-network | 27 | Automate Juniper JunOS devices via PyEZ and NETCONF (CLI, config management, Jinja2 rendering). |
| aws-security-audit | 27 | Audit AWS IAM users, roles and policies and trace API activity in CloudTrail. |
| subnet-calculator | 21 | IPv4 and IPv6 subnet calculator with CIDR breakdown, usable hosts and VLSM planning. |
| pyats-routing | 21 | CCIE-level routing analysis for Cisco (OSPF, BGP, EIGRP, IS-IS, RIB/FIB verification). |
| aws-cloud-monitoring | 20 | AWS CloudWatch monitoring (metrics, alarms, log queries, VPC flow log analysis). |
| pyats-linux-vmware | 19 | VMware ESXi host operations via pyATS (VM inventory, snapshots, hypervisor inspection). |
| uml-diagram | 18 | UML and diagram generation via Kroki (class, sequence, deployment, network, ER, C4, Mermaid). |
| rfc-lookup | 16 | Search and retrieve IETF RFC documents by number or keyword and extract sections. |
| aws-network-ops | 16 | AWS cloud networking (VPC, Transit Gateway, Cloud WAN, VPN, Network Firewall, flow logs). |
| packet-analysis | 15 | Analyze packet captures (.pcap/.pcapng) with Packet Buddy MCP. |
| protocol-participation | 14 | Live BGP and OSPF control-plane participation where NetClaw acts as a protocol speaker. |
| markmap-viz | 14 | Create interactive mind map visualizations of network inventory, OSPF areas and BGP topology. |

The remaining 79 indexed listings range from 7 to 13 installs.

## Why This Matters for Hermes Agents

NetClaw gives a Hermes agent a ready vocabulary for network work: device health checks, topology discovery, routing analysis and diagram export are each a single skill rather than a pile of CLI scripts. The pyATS skills encode Cisco and Juniper device operations behind one interface, so an agent can read routing state or compare rollback versions without re-learning per-vendor syntax.

The diagram skills matter for communication: drawio-diagram, aws-architecture-diagram, uml-diagram and markmap-viz all turn structured data into reviewable visuals, which is what a network investigation needs to hand off to a human. The control-plane skills go further, letting NetClaw participate in BGP and OSPF itself to inject or withdraw routes in a lab, which is a dangerous capability that demands the agent keep approval gates on.

Because the installer binds skills to their MCP servers together, a Hermes agent gets the tools and the procedural knowledge in one step. The Apache-2.0 license keeps the whole thing safe to vendor.

## Usage

| You say | What happens |
|---|---|
| "Map my network and draw it" | Loads pyats-topology to discover neighbors, then drawio-diagram to render a topology file. |
| "Check CPU and memory on my routers" | Loads pyats-health-check and runs cross-platform health checks across the testbed. |
| "Why is my OSPF neighbor down?" | Loads pyats-routing and inspects OSPF state, RIB and FIB on the Cisco devices. |
| "Audit our AWS IAM permissions" | Loads aws-security-audit and reviews IAM users, roles, policies and CloudTrail events. |
| "What subnet fits 400 hosts?" | Loads subnet-calculator and returns the CIDR breakdown and usable host count. |
| "Analyze this packet capture" | Loads packet-analysis and opens the .pcap through Packet Buddy MCP. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/automateyournetwork/netclaw/main/workspace/skills/drawio-diagram/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/automateyournetwork/netclaw/main/workspace/skills/pyats-topology/SKILL.md | head -8
```

After installing, confirm the skills landed in the runtime's skills directory and that the matching MCP servers are registered.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| drawio-diagram | Pass | Pass | Pass |
| pyats-topology | Pass | Pass | Warn |
| grafana-observability | Pass | Pass | Warn |
| aws-architecture-diagram | Pass | Pass | Pass |
| pyats-health-check | Pass | Pass | Pass |
| junos-network | Pass | Pass | Pass |
| aws-security-audit | Pass | Pass | Pass |
| subnet-calculator | Pass | Pass | Warn |
| pyats-routing | Pass | Pass | Pass |
| aws-cloud-monitoring | Pass | Pass | Pass |
| pyats-linux-vmware | Pass | Pass | Pass |
| uml-diagram | Pass | Pass | Pass |
| rfc-lookup | Warn | Pass | Warn |
| aws-network-ops | Pass | Pass | Pass |
| packet-analysis | Pass | Pass | Pass |
| protocol-participation | Pass | Warn | Warn |
| markmap-viz | Pass | Pass | Fail |
| pyats-junos-routing | Pass | Pass | Pass |
| pyats-junos-interfaces | Pass | Pass | Pass |
| nvd-cve | Pass | Pass | Warn |

The sample covers 20 of 96 indexed listings with 51 Pass, 8 Warn and 1 Fail. The single Fail is markmap-viz on Snyk. The Warn cells land on pyats-topology, grafana-observability, subnet-calculator and nvd-cve (Snyk), plus rfc-lookup (Gen Agent Trust Hub and Snyk) and protocol-participation (Socket and Snyk). The other 76 listings were not sampled, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 1,160 combined installs across 96 indexed listings; 767 GitHub stars; Apache-2.0; last pushed 2026-12-25. Counts drift over time.
- The README counts 269 skills across the full NetClaw product, while skills.sh indexes only 96 of the `workspace/skills/` tree; the exact catalog size differs by source.
- Installation is installer-based, not `npx skills add`; the bundled installer pulls skills and MCP servers together and expects a chosen runtime.
- Only 20 of the 96 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Some skills assume network hardware or lab infrastructure (CML, GNS3, Juniper, pyATS testbeds), so they only make sense in a lab or production network context.

## Related

- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup)
- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)
- [Microsoft Fabric Skills - Power BI Agent Suite](/hermes/skills/catalog/microsoft-fabric-skills-setup)
- [VoiceStudio Skills - Local Voice Platform Setup](/hermes/skills/catalog/voicestudio-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the components a job needs with `--components`; the full install pulls a large MCP surface.
- Run the installer as your normal user, never with sudo, or skills and keys land under `/root`.
- Pair protocol-participation with explicit approval gates; it can inject or withdraw routes.
- Use `--preflight` first to see which declared prerequisites are missing before installing.
- Keep the network skills scoped to a lab testbed until the change gates are reviewed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
