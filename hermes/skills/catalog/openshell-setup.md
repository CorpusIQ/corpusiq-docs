---
title: "OpenShell - Agent Runtime Sandbox Skills Setup"
description: "ai-openshell/openshell: 3.2K combined installs across 4 indexed listings of skills that drive the OpenShell safe, private runtime for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openshell-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "openshell", "sandbox", "runtime"]
---

# OpenShell - Setup Guide

**Source:** [ai-openshell/openshell](https://skills.sh/ai-openshell/openshell) via skills.sh - 3.2K combined installs across 4 indexed listings.

**GitHub:** [ai-openshell/openshell](https://github.com/ai-openshell/openshell), 22,136 stars, Apache-2.0 license, branch main, last pushed 2026-12-02, not archived. 4 skills live in skills/<name>/SKILL.md.

**Category:** Agent Runtime - safe, private sandbox runtime for autonomous AI agents.

**Quality Tier:** 🟠 Orange. 4 of 4 skills sampled: 8 Pass, 2 Warn, 2 Fail verdicts across the three scanners.

ai-openshell/openshell is the safe, private runtime for fleets of autonomous AI agents, packaged here as four agent skills that teach a coding agent to drive it. Agents are most useful when they can read files, install packages, call APIs, and use credentials; OpenShell gives them that capability without unrestricted access to data, secrets, or the network. You declare what each agent can touch in a policy, and OpenShell enforces it through kernel-level controls on file access, system calls, and network connections, plus formal verification that flags risky new access before a policy change is applied.

The four skills load by description match rather than explicit naming. openshell-cli guides an agent through the CLI for sandboxes, gateways, providers, policies, settings, and bring-your-own-container workflows; generate-sandbox-policy turns plain-language requirements into L4 and L7 network policies; debug-openshell-cluster diagnoses an unhealthy gateway; and debug-inference debugs attached-provider inference clients, including host-local Ollama, vLLM, and LM Studio. The install index lists 4 skills; the table below shows all 4.

## Installation

```bash
npx skills add ai-openshell/openshell
```

The skills live in skills/ and work without an OpenShell source checkout, but they still assume the OpenShell CLI and a running gateway. Install the runtime first with the project installer:

```bash
curl -LsSf https://raw.githubusercontent.com/ai-openshell/openshell/main/install.sh | sh
openshell sandbox create --name demo
```

The installer sets up the CLI and a local gateway. OpenShell needs Linux, macOS on Apple Silicon, or Windows with WSL 2 (experimental), plus Docker, Podman, or host virtualization.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openshell-cli | 855 | Drive the CLI for sandboxes, gateways, providers, policies, settings, and BYOC |
| debug-openshell-cluster | 800 | Diagnose an unhealthy gateway that cannot create sandboxes |
| generate-sandbox-policy | 795 | Turn plain-language requirements into L4 and L7 network policies |
| debug-inference | 751 | Debug attached-provider inference clients, including local Ollama and vLLM |

All 4 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

OpenShell is built agent-first: it is developed with the same agent-driven workflows it enables, and development has moved to ai-openshell/openshell under the CNCF. The value to a Hermes agent is a small, focused set of four skills that cover the whole operating surface of a sandboxed runtime: the CLI, policy authoring, gateway debugging, and inference routing. Each skill names trigger keywords that match how a user phrases the problem, so the right skill loads without explicit naming, and the four-skill surface stays cheap to browse in context. For an agent that already operates inside a sandbox, generate-sandbox-policy and openshell-cli are the practical bridge to declaring and iterating on what the agent is allowed to touch, which is the core promise of the runtime.

## Usage

| You say | What happens |
|---|---|
| "Add an allowlist rule so my sandbox can reach one API host" | generate-sandbox-policy produces an L4 or L7 network policy plus ordered middleware |
| "The gateway will not start and sandboxes stay pending" | debug-openshell-cluster checks Docker/Podman, Helm, Kubernetes scheduling, TLS, and supervisor middleware |
| "My local Ollama model is unreachable from the sandbox" | debug-inference checks provider attachment, endpoint policy, and credential substitution |
| "Create a sandbox and forward a port to it" | openshell-cli walks sandbox create, exec, connect, and service expose |
| "Run my own container image as a sandbox" | openshell-cli covers bring-your-own-container workflows |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/ai-openshell/openshell/main/skills/openshell-cli/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openshell-cli | Pass | Pass | Fail |
| debug-openshell-cluster | Pass | Pass | Fail |
| generate-sandbox-policy | Pass | Pass | Warn |
| debug-inference | Pass | Pass | Warn |

All 4 skills were sampled. Two fail Snyk and two warn; none carries all three Pass verdicts.

## Limitations

- Snapshot data, verified 2026-12-02: 3,201 combined installs across 4 indexed listings; 22,136 GitHub stars; Apache-2.0 license; last pushed 2026-12-02. Counts drift over time.
- The suite is four skills that teach an agent to operate an existing OpenShell deployment; it does not install or run the runtime itself.
- Two of the four skills fail Snyk and two warn; none carries all three Pass verdicts.
- The README is English only, and the skills still assume the OpenShell CLI plus a running gateway (Linux, macOS on Apple Silicon, or Windows WSL 2 with Docker, Podman, or host virtualization).

## Related

- [DevOps Skills - Field Guide Library Setup](/hermes/skills/catalog/devops-skills-setup)
- [MCP Ext Apps - Interactive UI Skills Setup](/hermes/skills/catalog/mcp-ext-apps-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Skills load by description match, so phrase the problem and the right skill loads.
- To invoke a skill deliberately, name it: "use the openshell-cli skill."
- Read each SKILL.md's trigger keywords; they list the phrasings a user types.
- Install the whole set and let the four skills hand off rather than hunting for one.
- Re-check skills.sh security verdicts before production use; two skills fail Snyk today.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
