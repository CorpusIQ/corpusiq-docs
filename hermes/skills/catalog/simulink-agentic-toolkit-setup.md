---
title: "Simulink Agentic Toolkit - Model-Based Design Skills Setup"
description: "matlab/simulink-agentic-toolkit: 2.7K combined installs across 55 indexed listings, MathWorks' toolkit of MCP tools and agent skills for Simulink."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/simulink-agentic-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "simulink", "matlab", "model-based design"]
---

# Simulink Agentic Toolkit - Setup Guide

**Source:** [matlab/simulink-agentic-toolkit](https://www.skills.sh/matlab/simulink-agentic-toolkit) via skills.sh - 2.7K combined installs across 55 indexed listings; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [matlab/simulink-agentic-toolkit](https://github.com/matlab/simulink-agentic-toolkit), 1,441 stars, license NOASSERTION (a LICENSE.md ships in the repo), branch main, last pushed 2026-11-25, not archived. The skills ship as SKILL.md files under skills-catalog/.

**Category:** Model-Based Design - an official MathWorks toolkit pairing MCP tools with agent skills for Simulink

**Quality Tier:** 🟠 Orange. 20 of 55 skills sampled: 54 Pass, 3 Warn, and 3 Fail cells across the three scanners; building-simulink-models and setup-custom-libraries fail Snyk, and checking-model-compliance fails Socket.

The Simulink Agentic Toolkit by MathWorks gives an AI agent both the tools and the knowledge to work with Simulink and Model-Based Design. It connects the agent to Simulink through the MATLAB MCP Server: the agent reads skills for domain knowledge, then calls MCP tools to read, build, edit, test, and check Simulink models. The README's stated goal is to stop the agent hallucinating APIs, missing new features, and wasting steps that experienced Simulink users skip.

It supports Claude Code, GitHub Copilot in Visual Studio Code, GitHub Copilot CLI, and OpenAI Codex. The Agentic Toolkit Installer bundles the toolkit with the MATLAB MCP Server, installs the required toolboxes, and configures the MCP server and skills, so the toolkit is on the MATLAB path automatically and agents connect without per-session setup.

## Installation

Install through the Agentic Toolkit Installer, which downloads the toolkit and the MATLAB MCP Server, installs the required MATLAB toolboxes, and configures the MCP server and skills for your agent. Follow the instructions in the installer repository:

https://github.com/matlab/agentic-toolkit-installer

Once installed the toolkit is on the MATLAB path automatically. To use an existing MATLAB session and keep its workspace and loaded models, run:

```matlab
shareMATLABSession
```

Then verify the install in MATLAB:

```matlab
satk_doctor
```

satk_doctor checks the toolkit's MATLAB tools, the MATLAB path, and MATLAB session sharing. To check installed versions, configured agents, and the MCP server from a terminal, run agentic-toolkit-installer status. Confirm your agent lists the Simulink Agentic Toolkit skills (in Claude Code, use /skills), then open the shipped example model:

```matlab
openExample('simulink_general/sldemo_househeatExample')
```

Requirements: MATLAB R2023a or later with Simulink. Simulink Test is optional and needed only for the model_test tool. Some skills require additional toolboxes such as System Composer, Simscape, or Stateflow.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| building-simulink-models | 198 | Build and edit Simulink, System Composer, Stateflow, and Simscape models |
| simulating-simulink-models | 171 | Configure simulations non-destructively with SimulationInput, parsim sweeps, and custom inputs |
| testing-simulink-models | 135 | Test models with ephemeral Gherkin tests or persistent Simulink Test cases (requires Simulink Test) |
| specifying-plant-models | 109 | Specify plant models for closed-loop simulation with system and architecture specs |
| specifying-mbd-algorithms | 101 | Specify Model-Based Design algorithms with system, architecture, and test plan specs |
| generate-requirement-drafts | 90 | Draft requirements from Simulink models via Requirements Toolbox or YAML |
| filing-bug-reports | 81 | Generate standalone bug reports for developer handoff |
| managing-simulink-projects | 79 | Manage MATLAB projects: paths, labels, source control, and file registration |
| setup-custom-libraries | 71 | Register custom block libraries and configure block policy and the knowledge index |
| checking-model-compliance | 67 | Check model compliance against MISRA, MAB, JMAAB, ISO, and similar standards |
| building-architecture-models | 67 | Build multi-layer System Composer architecture models with interfaces and requirements traceability |
| authoring-simulink-inputs | 65 | Synthesize waveforms for Simulink inports with createInputDataset |
| simulink-single-precision-conversion | 62 | Convert double-precision systems to single precision for embedded targets |
| inject-faults | 62 | Inject faults on model signals for robustness and safety analysis |
| author-modeladvisor-checks | 61 | Author and upgrade Model Advisor checks for Simulink and System Composer |
| simulink-control-motors | 59 | Build motor control with Motor Control Blockset (FOC, sensorless FOC, BLDC, PMSM) |
| configuring-block-policy | 58 | Indexed listing with no counterpart in the current skills-catalog/ tree |
| resolve-design-errors | 56 | Run Design Error Detection and fix division-by-zero, overflow, and dead-logic defects |
| simulink-linearize | 54 | Linearize Simulink models to LTI or LPV representations |
| manage-safety-analysis | 54 | Create and manage FMEA, FHA, HARA, and fault tree analysis documents |
| simulink-frequency-response | 50 | Estimate frequency response from Simulink models with frestimate |

The remaining 34 indexed listings range from 4 to 48 installs.

## Why This Matters for Hermes Agents

The toolkit is a clean reference for pairing domain knowledge with tools in one install. Skills encode Model-Based Design best practices so the agent does not hallucinate Simulink APIs, and MCP tools give it a deterministic path to read, edit, simulate, and test models. The skill split maps directly onto the MBD workflow: building, simulating, testing, specifying plants and algorithms, requirements, projects, and architecture. Non-destructive simulation via SimulationInput and parsim means an agent can sweep parameters without mutating the model. The safety side is well covered too, with inject-faults, manage-safety-analysis, and resolve-design-errors handling the verification work that automation usually skips. The README is explicit that agents should review tool calls and keep a human in the loop, which is the right posture for a tool that can modify production models.

## Usage

| You say | What happens |
|---|---|
| "Describe the currently open model" | model_overview and model_read explore the architecture, blocks, signal flow, and parameters |
| "Add a PID controller and wire it to the plant" | building-simulink-models guides model_edit to add blocks, connect signals, and create subsystems |
| "Run a parameter sweep over this gain" | simulating-simulink-models configures a parsim batch with SimulationInput overrides |
| "Check this model against MISRA C" | checking-model-compliance runs Model Advisor checks and reports fixes |
| "Generate requirements from this model" | generate-requirement-drafts writes draft requirements via Requirements Toolbox or YAML |
| "Inject a stuck-at fault on the sensor signal" | inject-faults adds and enables a fault on the inport for robustness analysis |
| "File a bug report for this issue" | filing-bug-reports captures environment details, repro steps, and error output |

## Verification

Confirm the install in MATLAB:

```matlab
satk_doctor
```

and from a terminal:

```bash
agentic-toolkit-installer status
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/matlab/simulink-agentic-toolkit/main/skills-catalog/model-based-design-core/building-simulink-models/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| building-simulink-models | Pass | Pass | Fail |
| simulating-simulink-models | Pass | Pass | Pass |
| testing-simulink-models | Pass | Pass | Pass |
| specifying-plant-models | Pass | Pass | Warn |
| specifying-mbd-algorithms | Pass | Pass | Pass |
| generate-requirement-drafts | Pass | Pass | Pass |
| filing-bug-reports | Pass | Pass | Pass |
| managing-simulink-projects | Pass | Pass | Pass |
| setup-custom-libraries | Pass | Pass | Fail |
| checking-model-compliance | Pass | Fail | Pass |
| building-architecture-models | Pass | Pass | Pass |
| authoring-simulink-inputs | Pass | Pass | Pass |
| simulink-single-precision-conversion | Pass | Pass | Pass |
| inject-faults | Pass | Pass | Pass |
| author-modeladvisor-checks | Warn | Pass | Warn |
| simulink-control-motors | Pass | Pass | Pass |
| configuring-block-policy | Pass | Pass | Pass |
| resolve-design-errors | Pass | Pass | Pass |
| simulink-linearize | Pass | Pass | Pass |
| manage-safety-analysis | Pass | Pass | Pass |

Across the 20 sampled skills there are 54 Pass, 3 Warn, and 3 Fail cells. building-simulink-models and setup-custom-libraries carry Snyk Fail; checking-model-compliance carries a Socket Fail; author-modeladvisor-checks carries the two Warn cells.

## Limitations

- Snapshot data, verified 2026-12-03: 2,662 combined installs across 55 indexed listings; 1,441 GitHub stars; license NOASSERTION; last pushed 2026-11-25. Counts drift over time.
- GitHub reports the license as NOASSERTION; the repo ships a LICENSE.md, and the README states MCP server use is governed by the MathWorks Software License Agreement rather than a standard OSI license.
- The install index outruns the tree: configuring-block-policy (58 installs) carries an install count but has no matching directory in the current skills-catalog/ tree.
- Three of the 20 sampled skills carry Fail cells (building-simulink-models and setup-custom-libraries fail Snyk; checking-model-compliance fails Socket), so re-check the security pages before production use.
- Requires MATLAB R2023a or later with Simulink; several skills need additional toolboxes, and model_test needs Simulink Test.
- The repository does not accept pull requests (see CONTRIBUTING.md), so external fixes cannot be merged upstream.

## Related

- [MATLAB Agentic Toolkit - Engineering Agent Skills Setup](/hermes/skills/catalog/matlab-agentic-toolkit-setup)
- [MCP Integration - MCP Server Integration Setup](/hermes/skills/catalog/mcp-integration-setup)
- [Embedded Engineering Skills - Arduino Maker Setup](/hermes/skills/catalog/embedded-engineering-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the Agentic Toolkit Installer once; it installs both the Simulink toolkit and the MATLAB MCP Server and removes the need for satk_initialize.
- Run satk.Configuration.setToolboxes('all') to activate pre-built knowledge bases for every installed MathWorks toolbox.
- Register custom block libraries once with satk.Configuration.setCustomLibraries; the agent indexes them on the next build task.
- Review each tool call before it runs and keep a human in the loop for important actions, per the README's security guidance.
- Run filing-bug-reports in the same session where the bug occurred so it can reconstruct context from the conversation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
