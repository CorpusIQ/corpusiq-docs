---
title: "Robotics Agent Skills - Production-Grade ROS1/ROS2 Skills"
description: "arpitg1304/robotics-agent-skills: 2.3K combined installs. Production-grade ROS1/ROS2, design patterns, SOLID and testing skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/robotics-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "robotics", "ros2", "ros1"]
---

# Robotics Agent Skills - Setup Guide

**Source:** [arpitg1304/robotics-agent-skills](https://www.skills.sh/arpitg1304/robotics-agent-skills) via skills.sh - 2.3K combined installs across 19 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills) - 409 stars, Apache-2.0 license, branch main, last pushed 2026-11-19; skills live under `skills/<name>/SKILL.md` with a companion `harness/` for the closed-loop robot app workflow.

**Category:** Robotics engineering skills - ROS1/ROS2 development, design patterns, testing, perception, security and robot learning for Claude Code, Cursor, Copilot and SKILL.md-compatible agents

**Quality Tier:** 🟠 Orange - one sampled listing carries a Fail (imitation-learning on the Gen Agent Trust Hub) and three carry Warns (robot-bringup, lerobot and robot-data-quality on Snyk); no other Fails across the 19 sampled listings.

Robotics Agent Skills is a production robotics knowledge layer for AI coding agents: 17 SKILL.md files plus a closed-loop development harness, published as a single Apache-2.0 repository and indexed on skills.sh. Each skill is a self-contained instruction file that teaches an agent the robotics details general-purpose coding models tend to miss, including QoS compatibility, lifecycle nodes, deterministic startup, sensor health checks, safe shutdown and testability, across ROS1, ROS2, design patterns, testing, perception, Docker, security and robot learning.

The skills.sh index lists 19 skills at 2,306 combined installs. The repository tree ships 17 skill directories, so two indexed listings (ros2-development and ros1-development) have no counterpart in the current tree. Alongside the skills, the experimental harness closes the loop: an agent writes robot application code against a rig, runs it in the ARMATURE simulator, reads the evaluator report and iterates until it passes held-out seeds.

## Installation

The README installs selected skills with `install.sh`, which copies whole skill directories into an agent's skills folder. Replace the target path and skill list with your own:

```bash
git clone https://github.com/arpitg1304/robotics-agent-skills.git
cd robotics-agent-skills
./install.sh --target /path/to/your/robot/.claude/skills --skills ros2 robotics-testing robot-bringup
```

Autohand Code uses the same script with an `.autohand/skills` target:

```bash
./install.sh --target /path/to/your/robot/.autohand/skills --skills ros2 robotics-testing robot-bringup
```

Or copy directories by hand:

```bash
cp -R skills/ros2 /path/to/your/robot/.claude/skills/
cp -R skills/robotics-testing /path/to/your/robot/.claude/skills/
```

Claude Code auto-discovers `SKILL.md` files in `.claude/skills/` and triggers them from the YAML description. For Claude Projects, place skill directories in `/mnt/skills/user/`. Custom agent frameworks can load the relevant `SKILL.md` as system-prompt context when a task matches the skill. The harness is separate and experimental: it requires Python 3.10+ and Node.js 22+, an ARMATURE simulator checkout, and its `bin/rah` CLI to probe, run, verify and replay robot app code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ros2-development | 353 | No counterpart in the current repo tree (the repo ships skills/ros2); ROS2 development guidance as indexed on skills.sh only. |
| robot-perception | 296 | Best practices for robot perception: cameras, LiDAR, depth sensors, calibration, point clouds, detection and sensor fusion. |
| robotics-design-patterns | 292 | Architecture patterns and recipes: behavior trees, state machines, HALs, safety systems and multi-robot design. |
| robotics-testing | 244 | Testing strategies for ROS nodes, integration and simulation tests, mock hardware and CI/CD for robotics. |
| robotics-software-principles | 216 | SOLID and clean-architecture principles applied to robotics modules, APIs and code reviews. |
| docker-ros2-development | 169 | Multi-stage Dockerfiles, compose stacks, DDS across containers and GPU passthrough for ROS2. |
| ros2 | 152 | ROS2 development: rclpy/rclcpp, DDS, QoS, lifecycle nodes, components and launch. |
| robot-bringup | 146 | Boot a ROS2 system: systemd services, launch composition, udev rules and watchdogs. |
| ros2-web-integration | 134 | Bridge ROS2 to the web: rosbridge, FastAPI/Flask, WebSocket streaming and dashboards. |
| robotics-security | 125 | Harden robot systems: SROS2/DDS security, network segmentation, secrets and e-stop isolation. |
| ros1-development | 78 | No counterpart in the current repo tree (the repo ships skills/ros1); ROS1 development guidance as indexed on skills.sh only. |
| ros1 | 46 | ROS1 development: catkin, rospy/roscpp, roslaunch, tf, actionlib and migration to ROS2. |
| robot-reinforcement-learning | 9 | RL for robots: MDP and reward design, PPO/SAC, sim-to-real and training-curve debugging. |
| mujoco | 9 | MuJoCo physics simulation: MJCF models, contact tuning, rendering and batched GPU simulation. |
| imitation-learning | 9 | Imitation learning: demo collection, action chunking, ACT, Diffusion Policy, VLAs and evaluation. |
| lerobot | 8 | Hugging Face LeRobot: install, bring-up, recording, training and deploying policies. |
| robot-data-quality | 7 | Judge and clean robot-learning datasets with forge: lint, score, filter, dedup and convert. |
| isaac-sim | 7 | NVIDIA Isaac Sim and Isaac Lab: environments, parallel training, tiled cameras and Mimic. |

The remaining 1 indexed listing is robot-app-harness (6 installs), the closed-loop workflow for writing robot application code against a rig and verifying it in simulation.

## Why This Matters for Hermes Agents

Robotics Agent Skills is a useful reference for building a domain skill layer on top of a general coding agent. General-purpose models know ROS syntax but miss the production details that make robot software reliable, so this repository encodes them as loadable context: correct QoS profiles, lifecycle-managed nodes, bounded callbacks, sensor health checks and graceful shutdown. The install path is deliberately simple: one shell script copies whole skill directories into `.claude`, `.autohand` or custom agent directories, and every skill is a single SKILL.md with frontmatter, trigger descriptions and working examples. The bundled evals comparison is a rare worked illustration of what skills change in practice, showing the same ROS2 package prompt going from zero tests to 601 lines of tests when the skills are loaded. The harness adds the loop most skill libraries lack: after an agent writes robot application code, it runs the code in simulation and iterates against an evaluator report, so the agent proves its code works rather than just asserting it. For a Hermes builder, the takeaway is the coverage map pattern: each skill owns one slice of the robot stack (middleware, behaviors, perception, testing, security, learning) with a trigger description that routes the right slice to the right task.

## Usage

| You say | What happens |
|---|---|
| "Write a safe ROS2 node" | Uses ros2 plus robotics-software-principles for lifecycle nodes, QoS profiles and bounded callbacks. |
| "Bring up a robot on boot" | Uses robot-bringup to compose launch files and systemd services with watchdogs. |
| "Secure our robot fleet" | Uses robotics-security for SROS2, DDS encryption and network segmentation. |
| "Containerize our ROS2 stack" | Uses docker-ros2-development for multi-stage Dockerfiles and DDS across containers. |
| "Stream camera feeds to a web dashboard" | Uses ros2-web-integration for rosbridge and WebSocket streaming. |
| "Train a policy for pick and place" | Uses imitation-learning or robot-reinforcement-learning with lerobot and robot-data-quality. |
| "Prove my robot app works" | Uses robot-app-harness to run the app in simulation and iterate on the evaluator report. |

## Verification

Skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/arpitg1304/robotics-agent-skills/main/skills/ros2/SKILL.md
```

After a clone, confirm the skill directories:

```bash
git clone --depth 1 https://github.com/arpitg1304/robotics-agent-skills.git /tmp/robotics-agent-skills
ls /tmp/robotics-agent-skills/skills/
```

The skills directory holds 17 skill folders. Two indexed listings (ros2-development and ros1-development) are not in the current tree, so `ls` will not show them.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ros2-development | Pass | Pass | Pass |
| robot-perception | Pass | Pass | Pass |
| robotics-design-patterns | Pass | Pass | Pass |
| robotics-testing | Pass | Pass | Pass |
| robotics-software-principles | Pass | Pass | Pass |
| docker-ros2-development | Pass | Pass | Pass |
| ros2 | Pass | Pass | Pass |
| robot-bringup | Pass | Pass | Warn |
| ros2-web-integration | Pass | Pass | Pass |
| robotics-security | Pass | Pass | Pass |
| ros1-development | Pass | Pass | Pass |
| ros1 | Pass | Pass | Pass |
| robot-reinforcement-learning | Pass | Pass | Pass |
| mujoco | Pass | Pass | Pass |
| imitation-learning | Fail | Pass | Pass |
| lerobot | Pass | Pass | Warn |
| robot-data-quality | Pass | Pass | Warn |
| isaac-sim | Pass | Pass | Pass |
| robot-app-harness | Pass | Pass | Pass |

This guide is Orange because one sampled listing carries a Fail and three carry Warns: imitation-learning (Gen Agent Trust Hub) and robot-bringup, lerobot and robot-data-quality (Snyk). 15 of the 19 sampled listings pass all three auditors.

## Limitations

- Snapshot data, verified 2026-11-28: 2,306 combined installs across 19 indexed listings; 409 GitHub stars; Apache-2.0 license; last pushed 2026-11-19. Counts drift over time.
- Two indexed listings (ros2-development and ros1-development) have no counterpart in the current repo tree, which ships skills/ros2 and skills/ros1 instead; treat their install counts as index-level only.
- The harness is explicitly experimental: ARMATURE moves the arm with kinematic servos and approximate collision, so passing the evaluator shows the logic and sensor integration are sound, not that the code transfers to hardware.
- The README's evals comparison is a single-task, single-run, self-assessed illustration rather than a benchmark, and neither package was built against a real ROS2 distribution.
- Install counts are modest across the board (the top listing has 353 installs), so treat this as an early-stage specialist library rather than a heavily adopted suite.

## Related

- [Embedded Engineering Skills - Arduino Maker Setup](/hermes/skills/catalog/embedded-engineering-skills-setup)
- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing: it is one file with frontmatter, trigger descriptions and working examples, so a quick curl gives you the whole skill to review.
- Use the README's Recommended Bundles table to pick a starting set instead of installing all 17 skills at once; the ROS2 application bundle (ros2, robotics-software-principles, robotics-testing, robot-bringup) is a good default.
- Keep installs reproducible with `./install.sh --target` and `--skills`; the manual `cp` path pins you to whatever is in your checkout at that moment.
- Load the relevant SKILL.md as system-prompt context in custom frameworks when a task matches the skill's trigger description.
- Treat the harness as a dev-time check, not a hardware substitute: the simulator's kinematic servos and approximate collision mean a pass proves the logic, not the physical transfer.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
