---
title: "Floci CLI - Local Cloud Emulators Setup"
description: "floci-io/floci-cli: 0.9K combined installs across 1 listing; a CLI and skill to run local AWS, GCP, Azure and OCI cloud emulators with no account."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/floci-io-floci-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "cloud emulators", "local development", "CLI"]
---

# Floci CLI - Setup Guide

**Source:** [floci-io/floci-cli](https://www.skills.sh/floci-io/floci-cli) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 199 stars, MIT license, `main` branch, last pushed 2026-12-23, skill under `skills/floci/SKILL.md`, 422 files.
**Category:** Local cloud development (AWS, GCP, Azure and OCI emulators)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 0 Warn, 2 Fail.

Floci (floci-io/floci-cli) is "Any Cloud. Locally." - a free, open-source CLI for running local cloud emulators, with no account, no auth token and no feature gates. The single indexed listing, floci, is an agent skill that teaches coding agents to install and drive the CLI, wire the aws, gcloud, az and oci tools to the emulators without touching real cloud, write docker run commands and Compose files, and run several emulator instances side by side.

The CLI drives four emulators - floci (AWS, port 4566), floci-gcp (GCP, 4588), floci-az (Azure, 4577) and floci-oci (OCI, 4599) - and the skill can also set up the Floci MCP server, which gives the agent tools over every emulator service. Everything runs locally; profiles and state live under ~/.floci.

## Installation

The README installs the skill with skills.sh, or as a Claude Code plugin. The CLI itself installs separately:

```bash
npx skills add floci-io/floci-cli
```

Claude Code, as a plugin:

```text
/plugin marketplace add floci-io/floci-cli
/plugin install floci@floci
```

Install the CLI with Homebrew, an install script, or the JVM fallback:

```bash
brew install floci-io/floci/floci
# or
curl -fsSL https://floci.io/install.sh | sh
# or, with Java 25+ and the release jar
java -jar floci.jar version
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| floci | 861 | Run, wire up and troubleshoot Floci's free local emulators for AWS, GCP, Azure and OCI, driven by floci-cli, docker run or Docker Compose. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Floci removes the account and credential barrier from cloud development, so an agent can write and test real aws, gcloud, az and oci commands against a local emulator instead of a paid cloud account. That turns otherwise destructive or billable experiments into safe, local ones.

The skill encodes the discipline that matters most for agents working with cloud: use only the fake credentials the emulators accept, verify the endpoint, and name the product tree explicitly. That keeps an agent from accidentally aiming a real cloud CLI at production.

The MCP server path is the hook for Hermes agents specifically: instead of shelling out to floci for every operation, the agent gets tools over each emulator service, which is a cleaner integration for a tool-calling agent.

For builders, the four-product CLI tree (one command set, four clouds) is a clean design to copy: the same start, stop, status, env, doctor and snapshot verbs across every cloud, with only the defaults differing.

## Usage

| You say | What happens |
|---|---|
| "Start a local AWS emulator" | Loads floci and runs `floci start`, then exports the endpoint with `eval $(floci env)`. |
| "Point my gcloud at a local emulator" | Runs `floci gcp start` and `eval $(floci gcp env)`, then uses gcloud normally. |
| "Set up the az CLI against the emulator" | Runs `floci az setup` to trust the certificate, register the cloud and log in. |
| "Run several emulator instances side by side" | Creates profiles and starts each with its own container, port and persist dir. |
| "Check why the emulator is not ready" | Runs `floci doctor` for environment diagnostics and exit-code-driven status. |
| "Write a docker-compose file for the emulator" | Loads floci to emit a Compose file with the emulator image and socket mount. |
| "Connect my agent to the emulator through MCP" | Runs the skill's ensure-mcp script or the plugin launcher to register Floci MCP. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/floci-io/floci-cli/main/skills/floci/SKILL.md | head -12
```

After installing the CLI, run `floci version` to confirm the CLI, then `floci start` and `floci doctor` to confirm the emulator and environment are healthy before wiring any SDK.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| floci | Fail | Pass | Fail |

The single sampled listing passes Socket but fails Gen Agent Trust Hub and Snyk. The skill instructs agents to manage local containers and mount the Docker socket, so review its safety rules (fake credentials only, explicit endpoint and product tree) before relying on it, and re-check the security pages on skills.sh.

## Limitations

- Snapshot data, verified 2026-12-23: 861 combined installs across 1 indexed listing; 199 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- The emulators need a Docker-compatible daemon, and some services (Lambda, ECS, EKS, MSK, ECR, CodeBuild, Kafka) mount /var/run/docker.sock by default.
- The CLI does not wrap the cloud CLIs or manage real cloud resources; your usual aws, gcloud, az and oci tools do that against the emulator.
- Snapshot support is uneven: GCP, Azure and OCI snapshots, and AWS snapshot export and import, still require server endpoints that are not yet implemented.
- The skill is a single listing, so the Gen Agent Trust Hub and Snyk Fail verdicts are the whole security picture; treat it as community code pending your own review.

## Related

- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [Browser Control - Local Browser Driver Setup](/hermes/skills/catalog/anomalyco-browser-control-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)
- [Bitbucket CLI (bkt) - Bitbucket Workflows Agent Skill Setup](/hermes/skills/catalog/avivsinai-bitbucket-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set DOCKER_HOST for Podman, rootless or remote daemons instead of fighting the socket mount.
- Use profiles (`floci config profile create`) to run several instances side by side, each with its own container, port and persist dir.
- Run `floci start --persist ./data` to keep emulator state across container recreation.
- Prefer `eval $(floci env)` to export endpoints, and always pass the product tree (`floci gcp`, `floci az`, `floci oci`) for non-AWS commands.
- Read the exit code first when a command prints a document, since `doctor`, `status` and `config validate` report failure states in-band.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
