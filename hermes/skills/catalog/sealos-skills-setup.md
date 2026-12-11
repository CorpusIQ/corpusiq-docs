---
title: "Sealos Skills - Kubernetes Cloud OS Deployment Setup"
description: "labring/sealos-skills: 3.5K combined installs across 10 indexed listings; deploy apps, databases, and object storage to Sealos Cloud."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sealos-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "kubernetes", "sealos", "cloud deployment"]
---

# Sealos Skills - Setup Guide

**Source:** [labring/sealos-skills](https://www.skills.sh/labring/sealos-skills) via skills.sh - 3.5K combined installs across 10 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [labring/sealos-skills](https://github.com/labring/sealos-skills), 86 stars, no LICENSE file, branch main, last pushed 2026-09-28, not archived. Skills live under plugins/sealos/skills/ (use-sealos, sealos-deploy, k8s-kaniko-job) with a symlinked skills/ directory, plus plugin manifests for Claude Code, Codex, Cursor, and Qoder.

**Category:** Cloud deployment: a Kubernetes cloud OS suite for deploying and operating apps, databases, and object storage on Sealos Cloud.

**Quality Tier:** 🟠 Community. 8 of 10 listings sampled; sealos-deploy carries a Gen Agent Trust Hub Fail with five Warn cells across the rest of the sample, and the repository ships no LICENSE file.

Sealos is a Kubernetes-based cloud OS, and this repository packages the agent skills for deploying and operating applications on it. The current 2.0 release centers on three skills: use-sealos, the interactive entry point that handles sign-in, deploy-path selection, databases, storage, public HTTPS, and post-deploy verification; sealos-deploy, the managed-mode executor for a Brain Devbox sandbox; and k8s-kaniko-job, which builds a container image from source inside the cluster when no Docker daemon is available.

The repository also doubles as a plugin distribution hub, shipping marketplace and plugin manifests for Claude Code, Codex, Cursor, Qoder, CodeBuddy, Gemini CLI, Qwen Code, OpenClaw, and a DeepSeek Harness profile bundle. Most hosts install plugins/sealos as a bundle and expose use-sealos. The README notes that the 2.0 release replaced the previous eight-skill implementation, so the standalone Canvas, Sealos Desktop app builder, cloud-native readiness, Dockerfile, and Compose-conversion skills are archived on a backup branch while deployment, database, object storage, and operations now route through use-sealos.

## Installation

The suite installs through skills.sh, and also ships Claude Code and Codex plugin manifests:

```bash
npx skills add labring/sealos-skills
```

Claude Code:

```
claude plugin marketplace add labring/sealos-skills
claude plugin install sealos@sealos-skills
/reload-plugins
```

Codex:

```sh
codex plugin marketplace add labring/sealos-skills
codex plugin add sealos@sealos
```

After install, say "deploy X to Sealos"; use-sealos checks credentials and signs in via OAuth2 device flow on first run, or you paste a kubeconfig from the Sealos web console into ~/.sealos/kubeconfig.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| docker-to-sealos | 474 | Convert a Docker-based project into a Sealos Cloud deployment. |
| sealos-deploy | 434 | Managed-mode deploy executor that drives the MCP-gated Sealos pipeline. |
| dockerfile-skill | 423 | Author a Dockerfile for a linux/amd64 build with registry push. |
| sealos-app-builder | 421 | Build and package a Sealos Desktop app. |
| cloud-native-readiness | 421 | Check cloud-native readiness ahead of a Sealos deploy. |

The remaining 5 indexed listings range from 11 to 413 installs.

## Why This Matters for Hermes Agents

Deploying to a cloud is exactly where an agent tends to improvise: it invents manifest fields, guesses at credentials, and leaves the deployment in a half-verified state. The use-sealos skill replaces that with a fixed sequence: sign in, pick one of three documented deploy paths (template store, official image, or source build), provision the databases and storage, then verify the public URL is live. Because every path goes through the Sealos Template API, each deployment is tracked as an instance that can be removed as a unit, which gives the agent a clean rollback story instead of a trail of orphaned resources. The managed-mode pair (sealos-deploy and k8s-kaniko-job) matters for sandboxed environments without Docker, where the agent can still build an image with an in-cluster Kaniko Job. For a Hermes builder, the reference material is the real asset: deploy.md, databases.md, and recipes.md encode the per-app patterns for popular self-hosted software, so an agent deploys a known-good recipe rather than reconstructing one from memory.

## Usage

| You say | What happens |
|---|---|
| Deploy this project to Sealos | use-sealos signs you in and picks the fastest deploy path (template store, image, or source). |
| Deploy a PostgreSQL database on Sealos | use-sealos provisions a KubeBlocks database cluster and returns credentials. |
| Give this app object storage | use-sealos provisions an S3-compatible bucket and wires it into the deployment. |
| Build this repo into an image without Docker | k8s-kaniko-job runs an in-cluster Kaniko build and pushes the image to GHCR. |
| Run a managed deploy in a Devbox sandbox | sealos-deploy drives the MCP-gated pipeline through template_ready and deployment_completed. |
| Is my app up after the deploy | use-sealos runs wait-app.sh and verifies readiness and the public URL. |

## Verification

```bash
npx skills add labring/sealos-skills
npx skills list | grep sealos
curl -sL https://raw.githubusercontent.com/labring/sealos-skills/main/plugins/sealos/skills/use-sealos/SKILL.md | head -12
```

The use-sealos SKILL.md path resolves (HTTP 200), and the skills.sh source page resolves (HTTP 200).

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| docker-to-sealos | Pass | Warn | Pass |
| sealos-deploy | Fail | Warn | Pass |
| dockerfile-skill | Pass | Warn | Pass |
| sealos-app-builder | Pass | Pass | Pass |
| cloud-native-readiness | Pass | Pass | Warn |
| sealos-database | Pass | Pass | Warn |
| sealos-s3 | Pass | Pass | Pass |
| k8s-kaniko-job | Pass | Pass | Pass |

8 of 10 indexed listings sampled carry real verdicts. The single Fail is sealos-deploy on the Gen Agent Trust Hub; the rest are Pass or Warn.

## Limitations

- Snapshot data, verified December 11, 2026: 3,525 combined installs across 10 indexed listings; 86 GitHub stars; no LICENSE file; last pushed 2026-09-28. Counts drift over time.
- Only 8 of 10 listings were sampled for security verdicts; sealos-canvas and use-sealos are unverified.
- Seven of the ten indexed listings are pre-2.0 skills archived on a backup branch; deployment, database, object storage, and operations now route through use-sealos.
- sealos-deploy and k8s-kaniko-job are inert outside a managed sandbox (SEALAI_DEPLOY_MODE=managed), so most agents will only exercise use-sealos.
- Deployments require a Sealos account; the source-build path additionally needs docker and gh on the host.
- The repository ships no LICENSE file, so review the terms before redistributing any part of the skill pack.

## Related

- [Kubernetes Skill - KubeShark K8s Best Practices Setup](/hermes/skills/catalog/kubernetes-skill-setup)
- [DevOps Claude Skills - CI/CD and Infrastructure Setup](/hermes/skills/catalog/devops-claude-skills-setup)
- [DevOps Skills - Field Guide Library Setup](/hermes/skills/catalog/devops-skills-setup)
- [VictoriaMetrics Skills - Observability and Query Setup](/hermes/skills/catalog/victoriametrics-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the use-sealos skill if you are not running a Brain Devbox sandbox; sealos-deploy and k8s-kaniko-job sit idle outside managed mode.
- Pick the template store path first when one exists; it deploys in roughly three minutes and stays tracked as a removable instance.
- Use the source-build path only for your own projects, and keep docker and gh on the host before starting.
- Paste a kubeconfig from the Sealos web console into ~/.sealos/kubeconfig when the OAuth2 device flow is not available.
- Treat the archived pre-2.0 skills (docker-to-sealos, dockerfile-skill, and friends) as reference only; they are no longer the current workflow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
