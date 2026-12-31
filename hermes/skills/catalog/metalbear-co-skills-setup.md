---
title: "MetalBear mirrord Skills - Kubernetes Agent Skills Setup"
description: "metalbear-co/skills: 0.8K combined installs across 15 listings; mirrord agent skills that give coding agents real Kubernetes context and traffic."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/metalbear-co-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "kubernetes", "mirrord", "local development", "traffic mirroring"]
---

# MetalBear mirrord Skills - Setup Guide

**Source:** [metalbear-co/skills](https://www.skills.sh/metalbear-co/skills) via skills.sh - 0.8K combined installs across 15 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 32 stars, MIT license, main branch, last pushed 2026-12-30, one folder per skill at skills/<name>/SKILL.md with a README and references, 82 files.
**Category:** Kubernetes local development (mirrord traffic mirroring, DB branching, queue splitting, preview environments and chaos testing)
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 31 Pass, 4 Warn, 7 Fail.

MetalBear Skills is a set of fourteen agent skills that close the AI agent feedback loop on Kubernetes and beyond it: real environment variables, real DNS, real network, real traffic, real databases, Kafka, Temporal task queues, preview environments, multi-service local sessions and failure conditions. They are built by MetalBear to be used with mirrord.

The skills teach an agent how and when to use mirrord so the code it writes against live infrastructure stops being informed guessing. skills.sh indexes 15 listings, one of which (mirrord) carries no SKILL.md in the current tree; the repository itself documents fourteen skill folders.

## Installation

### Claude Code

```bash
/plugin marketplace add metalbear-co/skills
/plugin install mirrord@mirrord-skills
```

### Codex

```bash
codex plugin marketplace add metalbear-co/skills
```

Then install the mirrord plugin from /plugins; all fourteen skills come with it.

### OpenCode

OpenCode loads skills natively, so the skills just need to be on disk:

```bash
curl -fsSL https://raw.githubusercontent.com/metalbear-co/skills/main/install.sh | sh
```

That writes the fourteen skill folders into ~/.config/opencode/skills/. The same script serves any agent that reads a skills directory, with sh install.sh --agent claude for ~/.claude/skills or sh install.sh --dest <dir> for anywhere else.

### Cursor, Gemini, or any Agent Skills compatible agent

```bash
npx skills add metalbear-co/skills
```

### GitHub Copilot, Cline, and other rules-file agents

Copy ports/github-copilot/copilot-instructions.md into your repo's .github/, or ports/cline/.clinerules into the repo root.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mirrord-config | 140 | Generate, edit and validate mirrord.json for the VS Code or IntelliJ extension or mirrord exec. |
| mirrord-quickstart | 108 | Zero to first mirrord session: check requirements, install the CLI or extension, run a session and verify. |
| mirrord-db-branching | 105 | Isolated copy-on-write database branches for MySQL, Postgres, MongoDB, Redis, S3 and more. |
| mirrord-operator | 101 | Install and configure the mirrord Operator for team-scale shared clusters and licensed features. |
| mirrord-ci | 98 | Wire mirrord into CI so integration tests hit real cluster services. |
| mirrord-kafka | 81 | Kafka queue splitting so each developer consumes a private slice of a real topic. |
| mirrord-prev-env | 51 | Preview environments: run a modified service as an isolated, traffic-filtered pod. |
| mirrord-up | 49 | Write and run mirrord-up.yaml to run one or more local services against the cluster. |
| mirrord-chaos | 21 | Inject latency or connection errors into a session's outgoing traffic for chaos testing. |
| mirrord-temporal | 20 | Temporal task queue splitting so a local worker gets only matching workflow tasks. |
| mirrord-header-propagation | 12 | Propagate the W3C baggage header across HTTP, gRPC and queues so a request follows one session. |
| mirrord-propagation-discovery | 9 | Scan live traffic with mirrord dump to find an identifier to filter on and produce the http_filter. |
| mirrord-beyond | 5 | Run a local process against Amazon ECS services through MetalBear Cloud. |
| mirrord | 3 | Index-only listing with no SKILL.md in the current skills/ tree; the repository documents fourteen skills. |
| mirrord-replay | 3 | Replay an HTTP request a session already received with the mirrord replay CLI. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

AI coding agents work from what is in their context window, and a Kubernetes cluster is full of state that is not. These skills teach an agent how and when to use mirrord so the code it writes against live infrastructure is grounded in real traffic, data and failures instead of guesses.

For a Hermes agent doing backend work, the loop is practical: run a local service against the real cluster, isolate the developer's own requests with a baggage header, branch a database, or split a Kafka or Temporal queue so tests hit real services without disturbing teammates. The chaos and replay skills close the loop by letting the agent inject failures and re-run the exact request a session received.

The skills are instructions only, with no code that runs on install; the agent drives mirrord, kubectl and helm against the cluster in the user's kubeconfig.

## Usage

| You say | What happens |
|---|---|
| "I'm new to mirrord, run my Node app against staging" | Loads mirrord-quickstart and walks install, target selection, first session and verification. |
| "Steal traffic but only requests with my baggage header" | Loads mirrord-config and scopes the session so other sessions are not disturbed. |
| "Give me an isolated DB branch off staging Postgres" | Loads mirrord-db-branching and sets up a copy-on-write database branch. |
| "Split the orders.created topic for my local consumer" | Loads mirrord-kafka and generates the queue splitting CRDs and mirrord.json. |
| "Make 30% of calls to the payments API time out" | Loads mirrord-chaos and injects latency or errors into outgoing traffic. |
| "Which header can I filter on to only get my requests?" | Loads mirrord-propagation-discovery and scans live traffic with mirrord dump. |

## Verification

Confirm two skill files exist on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/metalbear-co/skills/main/skills/mirrord-config/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/metalbear-co/skills/main/skills/mirrord-quickstart/SKILL.md | head -8
```

After installing, check the skill folder is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mirrord-config | Pass | Pass | Warn |
| mirrord-quickstart | Pass | Pass | Fail |
| mirrord-db-branching | Pass | Pass | Fail |
| mirrord-operator | Pass | Pass | Fail |
| mirrord-ci | Pass | Pass | Fail |
| mirrord-kafka | Pass | Pass | Pass |
| mirrord-prev-env | Pass | Pass | Warn |
| mirrord-up | Pass | Pass | Warn |
| mirrord-chaos | Pass | Pass | Pass |
| mirrord-temporal | Pass | Pass | Fail |
| mirrord-header-propagation | Pass | Pass | Pass |
| mirrord-propagation-discovery | Pass | Pass | Fail |
| mirrord-beyond | Pass | Pass | Warn |
| mirrord | not parsed | not parsed | not parsed |
| mirrord-replay | Pass | Pass | Fail |

The sample covers all 15 indexed listings, with 31 Pass, 4 Warn and 7 Fail across the three scanners; the mirrord listing's three verdicts were not parsed. Every Warn and Fail cell is Snyk (the seven Fail cells sit on mirrord-quickstart, mirrord-db-branching, mirrord-operator, mirrord-ci, mirrord-temporal, mirrord-propagation-discovery and mirrord-replay), while Gen Agent Trust Hub and Socket pass every sampled skill.

## Limitations

- Snapshot data, verified 2026-12-30: 806 combined installs across 15 indexed listings; 32 GitHub stars; MIT; last pushed 2026-12-30. Counts drift over time.
- The mirrord listing carries installs and a security row but has no SKILL.md in the current skills/ tree, so its behavior is unverified here.
- The skills are instructions only; the agent runs mirrord, kubectl and helm against the cluster in your kubeconfig, which needs its own access controls.
- mirrord-operator can start a seven-day MetalBear trial when a cluster has no license, and only after you agree; it sends agent name, email if given, and a cluster hint to MetalBear.
- Team and Enterprise features such as Kafka and Temporal splitting require a mirrord license.

## Related

- [Kubernetes Skill - KubeShark K8s Best Practices Setup](/hermes/skills/catalog/kubernetes-skill-setup)
- [CC DevOps Skills - Kubernetes and IaC Suite](/hermes/skills/catalog/cc-devops-skills-setup)
- [KubeSense MCP Skills - Kubernetes Observability Setup](/hermes/skills/catalog/kubesense-ai-kubesense-mcp-skills-setup)
- [Sealos Skills - Kubernetes Cloud OS Deployment Setup](/hermes/skills/catalog/sealos-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with mirrord-quickstart, then add mirrord-config or mirrord-up as your sessions grow more complex.
- Use mirrord-propagation-discovery before mirrord-header-propagation: find what the cluster already propagates, then fill the gaps.
- Prefer the install.sh script for OpenCode and other skills-directory agents; it re-runs cleanly and replaces only the mirrord-* folders.
- Approve the mirrord-operator trial prompt only when you want MetalBear to receive the cluster hint and your email.
- Keep the mirrord CLI and Operator telemetry off via the mirrord documentation if you do not want usage data sent to MetalBear.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
