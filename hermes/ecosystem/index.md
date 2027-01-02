---
title: "Hermes Ecosystem - Complete Resource Directory"
description: "The definitive directory of Hermes Agent resources - 1841+ repos, docs, community tools, SDKs, integrations, benchmarks, and research"
canonical: "https://www.corpusiq.io/docs/hermes/ecosystem/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes ecosystem", "agent ecosystem", "community"]

---

# Hermes Ecosystem - Complete Resource Directory

The most comprehensive directory of Hermes Agent resources in existence. 1841 repositories, official documentation, community projects, SDKs, integrations, benchmarks, and research - all organized and cross-referenced.

**Last updated:** January 2, 2027 · **Repos indexed:** 1841 · **Categories:** 18
>
> 👉 **[Submit a repo →](https://github.com/CorpusIQ/corpusiq-docs/issues/new?template=submit-repo.yml)** · Missing something? [Open a PR →](https://github.com/CorpusIQ/corpusiq-docs)

---

## 📑 Quick Navigation

| Category | Count | Jump |
|----------|-------|------|
| [Core & Official](#core-official) | 20 | [↓](#core-official) |
| [Documentation & Learning](#documentation-learning) | 14 | [↓](#documentation-learning) |
| [Community & Awesome Lists](#community-awesome-lists) | 36 | [↓](#community-awesome-lists) |
| [UI & Dashboards](#ui-dashboards) | 174 | [↓](#ui-dashboards) |
| [Memory & Knowledge](#memory-knowledge) | 148 | [↓](#memory-knowledge) |
| [MCP & Integrations](#mcp-integrations) | 418 | [↓](#mcp-integrations) |
| [Skills & Plugins](#skills-plugins) | 383 | [↓](#skills-plugins) |
| [Tools & Utilities](#tools-utilities) | 262 | [↓](#tools-utilities) |
| [Detection & Media Forensics](#detection-media-forensics) | 1 | [↓](#detection-media-forensics) |
| [Orchestration, Multi-Agent & Swarms](#orchestration-multi-agent-swarms) | 114 | [↓](#orchestration-multi-agent-swarms) |
| [Deployment & Infrastructure](#deployment-infrastructure) | 70 | [↓](#deployment-infrastructure) |
| [Security & Governance](#security-governance) | 48 | [↓](#security-governance) |
| [Research & Benchmarks](#research-benchmarks) | 17 | [↓](#research-benchmarks) |
| [Content & Media](#content-media) | 20 | [↓](#content-media) |
| [Platform-Specific](#platform-specific) | 52 | [↓](#platform-specific) |
| [Domain Applications](#domain-applications) | 35 | [↓](#domain-applications) |
| [Forks & Derivatives](#forks-derivatives) | 37 | [↓](#forks-derivatives) |
| [Guides](#guides) | 1 | [↓](#guides) |

---

## 🏛 Core & Official

The foundational repositories maintained by Nous Research and core ecosystem maintainers.

### NousResearch/hermes-agent
⭐ **203,044** · `Python` · [github.com/NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)

The agent that grows with you. Self-improving autonomous AI agent with persistent memory, self-evolving skills, multi-platform messaging gateway (Telegram, Discord, Slack, WhatsApp, Signal, Feishu, WeCom, QQBot, Yuanbao + Teams via plugin), cron scheduling, MCP integration, profiles, and ACP (Agent Communication Protocol). Supports Anthropic, ChatCompletions, Responses API, and Bedrock model providers. 18 messaging platforms, 7 execution backends.

**Maintainer:** [Nous Research](https://nousresearch.com) 
**Docs:** [hermes-agent.nousresearch.com/docs](https://hermes-agent.nousresearch.com/docs) 
**Discord:** [discord.gg/NousResearch](https://discord.gg/NousResearch) 
**Key capabilities:** Autonomous agent loop, closed learning cycle, multi-platform gateway, cron scheduler, MCP client, skill system, memory providers, model fallback chains 
**Related:** [Hermes Knowledge Hub →](/hermes) · [Setup Guide →](/hermes/setup) · [Architecture →](/hermes/architecture)

---

### NousResearch/hermes-agent-self-evolution
⭐ **4,116** · `Python` · [github.com/NousResearch/hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution)

Evolutionary self-improvement for Hermes Agent using DSPy + GEPA (Genetic Evolution of Prompt Architectures). Automatically generates eval datasets, mutates prompts/tools/skills, evaluates variants across multiple metrics, and auto-files PRs with improvements. ICLR 2026 Oral.

**Maintainer:** Nous Research 
**Key capabilities:** Automatic skill optimization, prompt mutation, eval dataset generation, multi-metric evaluation, automated PR filing 
**Status:** Production-ready · ~$0.10 per optimization run on Gemini Flash 
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### NousResearch/hermes-paperclip-adapter
⭐ **1,598** · `Python` · [github.com/NousResearch/hermes-paperclip-adapter](https://github.com/NousResearch/hermes-paperclip-adapter)

Run Hermes as a managed employee inside Paperclip companies. Connects the agent to Paperclip's task management and governance system - Hermes becomes a deployable workforce unit.

**Maintainer:** Nous Research 
**Key capabilities:** Paperclip integration, managed agent deployment, task management bridge

---

### NousResearch/autonovel
⭐ **1,148** · `Python` · [github.com/NousResearch/autonovel](https://github.com/NousResearch/autonovel)

Autonomous long-form writing pipeline built on Hermes Agent. Generates full manuscripts (100K+ words) end-to-end using the agent loop - plot development, chapter writing, consistency checking.

**Maintainer:** Nous Research 
**Key capabilities:** Long-form content generation, plot management, chapter coherence, agent-driven writing 
**Related:** [Content Operations →](/hermes/content-ops)

### Zyrexnn/Cybermes
⭐ **833** · `Python` · [github.com/Zyrexnn/Cybermes](https://github.com/Zyrexnn/Cybermes)

Autonomous Offensive Security, Bug Bounty & Red Teaming Agent Framework powered by Hermes Agent, specialized reasoning skills, and multi-model LLM orchestration.

**Maintainer:** Zyrexnn 
**Topics:** ai-agent, appsec, bug-bounty, cvss-v3, cybersecurity, devsecops, exploit-validation, hermes-agent 

---

### OnlyTerp/hermes-optimization-guide
⭐ **706** · `Python` · [github.com/OnlyTerp/hermes-optimization-guide](https://github.com/OnlyTerp/hermes-optimization-guide)

Hermes Agent setup, migration, LightRAG, Telegram, and skill creation guide

**Key capabilities:** Hermes Agent setup, migration, LightRAG, Telegram, and skill creation guide

---

### NousResearch/Hermes-Bot-Mode
⭐ **670** · `JavaScript` · [github.com/NousResearch/Hermes-Bot-Mode](https://github.com/NousResearch/Hermes-Bot-Mode)

Bot Mode for the Hermes desktop: a roster of named agents with their own chats, avatars, routines, and bot-to-bot messaging. Ships as a desktop plugin with no core patches, so the Hermes core stays untouched while each bot keeps its own conversation space and schedule.

**Status:** Archived by Nous Research in August 2026. The repository is read-only, so treat it as reference material rather than a maintained plugin: no new features, fixes or compatibility work should be expected.
**Maintainer:** Nous Research 
**Key capabilities:** Named agent roster, per-bot chats and avatars, routines, bot-to-bot messaging, plugin-only (no core patches) 
**Related:** [Hermes Desktop →](/hermes/setup) · [Multi-Agent →](#orchestration-multi-agent-swarms)

---

### Adolanium/hermes-gadget-sdk
⭐ **447** · `C++` · [github.com/Adolanium/hermes-gadget-sdk](https://github.com/Adolanium/hermes-gadget-sdk)

Build voice and text devices for your Hermes Agent, with ESP32 firmware, a Linux client, and a desktop simulator.

**Key capabilities:** cpp17, embedded, esp-idf, esp32, esp32-s3, hermes-agent, iot, linux

---

### NousResearch/hermes-official-plugins
⭐ **321** · `Python` · [github.com/NousResearch/hermes-official-plugins](https://github.com/NousResearch/hermes-official-plugins)

The official first-party plugin monorepo for Hermes Agent. Home Assistant ships a gateway platform plus four device tools, Spotify brings seven playback, queue, playlist and library tools with a loopback PKCE login, and Claude Subscription DirectSDK runs Hermes turns on a Claude Pro or Max subscription through the Claude Code CLI with no separate API key. Also includes Telegram Business Mode (drafts replies, nothing sends without owner approval), Memory Wiki (a dashboard and Desktop tab over local session history), Blender (the official Blender Lab MCP server), Snyk (SAST, dependency, container, IaC and SBOM scans) and TouchDesigner. Every plugin installs from the reviewed Hermes plugin catalog, pinned to a reviewed commit, in one line.

**Maintainer:** [Nous Research](https://nousresearch.com) 
**License:** MIT 
**Key capabilities:** Official first-party plugins, reviewed commit pins, gateway platform plugins, MCP server plugins, model provider plugins, one-line catalog install 
**Related:** [Plugin Catalog →](https://hermes-agent.nousresearch.com/docs/plugins) · [Core & Official →](#core-official)

---

### NVIDIA/NemoClaw
⭐ **21,237** · `Python` · [github.com/NVIDIA/NemoClaw](https://github.com/NVIDIA/NemoClaw)

Run agents like Hermes and OpenClaw more securely inside NVIDIA OpenShell with managed infrastructure. Hardware-enforced sandboxing for autonomous agents.

**Maintainer:** NVIDIA 
**Key capabilities:** Secure agent sandboxing, hardware-enforced isolation, managed infrastructure 
**Related:** [Deployment →](/hermes/infrastructure)

---

### Salomondiei08/oh-my-hermes
⭐ **620** · `Shell` · [github.com/Salomondiei08/oh-my-hermes](https://github.com/Salomondiei08/oh-my-hermes)

An opinionated workflow layer for building, shipping, and operating apps with Hermes Agent. Provides structured patterns for project scaffolding, deployment pipelines, and operational workflows - a "dotfiles for Hermes" approach to agent-driven development.

**Maintainer:** Salomondiei08 
**Key capabilities:** Project scaffolding, deployment pipelines, operational workflow patterns, opinionated Hermes configurations 
**Related:** [Skills Catalog →](/hermes/skills/catalog) · [Deployment →](/hermes/infrastructure)

### iamlukethedev/Herald-OS
⭐ **309** · `TypeScript` · [github.com/iamlukethedev/Herald-OS](https://github.com/iamlukethedev/Herald-OS)

An agent-native operating system, with Hermes Agent as the interface. Independent project, not affiliated with Nous Research.

**Maintainer:** iamlukethedev 
**Topics:** ai-agent, desktop-environment, fedora, hermes-agent, hyprland, linux, macos, niri 

---

### ahmadrosid/nakama
⭐ **161** · `TypeScript` · [github.com/ahmadrosid/nakama](https://github.com/ahmadrosid/nakama)

It's like Hermes Agent & OpenClaw but designed to work nicely with teams.

**Maintainer:** ahmadrosid 

---

### sesori-ai/sesori_apps_monorepo
⭐ **147** · `Dart` · [github.com/sesori-ai/sesori_apps_monorepo](https://github.com/sesori-ai/sesori_apps_monorepo)

One app for the AI coding agents on your computer: get notified the moment Claude Code, Codex, OpenCode, GitHub Copilot, Cursor, Antigravity, Pi, OMP, Hermes, DeepSeek or Grok Build needs you, and answer from your phone. Desktop (macOS, Linux), iOS, Android and the Bridge CLI.

**Key capabilities:** ai-agent, ai-coding, android, claude-code, cli, codex, coding-agent, cursor

---

### NousResearch/hermes-telegram-business
⭐ **46** · `Python` · [github.com/NousResearch/hermes-telegram-business](https://github.com/NousResearch/hermes-telegram-business)

Moved to NousResearch/hermes-official-plugins/telegram-business

**Key capabilities:** Moved to NousResearch/hermes-official-plugins/telegram-business

---

### itsflownium/mercury-hermes-rust-rewrite
⭐ **37** · `Rust` · [github.com/itsflownium/mercury-hermes-rust-rewrite](https://github.com/itsflownium/mercury-hermes-rust-rewrite)

Mercury: a fast, native Rust rewrite of the Hermes Agent desktop app. A cross-platform AI agent for Windows, macOS and Linux with persistent memory and reviewable skill changes, no Electron.

**Key capabilities:** agent-skills, ai-agent, ai-assistant, chatgpt-alternative, cross-platform, desktop-app, electron-alternative, hermes-agent

---

### NousResearch/hermes-memory-wiki
⭐ **37** · `Python` · [github.com/NousResearch/hermes-memory-wiki](https://github.com/NousResearch/hermes-memory-wiki)

Moved to NousResearch/hermes-official-plugins/memory-wiki

**Key capabilities:** Moved to NousResearch/hermes-official-plugins/memory-wiki

---

### Lord1Egypt/RA-Skills
⭐ **13** · [github.com/Lord1Egypt/RA-Skills](https://github.com/Lord1Egypt/RA-Skills)

90,896 Hermes Agent skills - 79k+ shipped as COMPLETE offline folders (SKILL.md + scripts, references & assets). Instant offline search across ClawHub, skills.sh, LobeHub, gstack & more.

**Key capabilities:** agent, ai, ai-agents, claude-code, clawhub, cli, hermes, lobehub

---

### dongsheng123132/u-hermes
⭐ **12** · `HTML` · [github.com/dongsheng123132/u-hermes](https://github.com/dongsheng123132/u-hermes)

Windows portable AI USB edition of Hermes Agent built for Chinese-speaking developers. The engine unpacks to a local cache on the host machine while conversations, config, skills and memory stay on the stick, so the same working setup moves between computers without re-setup. A server-issued device wallet supplies usable quota before any key is entered. The Linux Live USB builder in the repo is archived and no longer maintained.

**Maintainer:** dongsheng123132 
**License:** MIT 
**Topics:** ai-agent, chinese, hermes-agent, linux-live, offline-ai, portable, usb, windows 
**Status:** Only the open-source shell is published here (website, docs, archived Linux builder); the launcher, device wallet client and cloud billing are closed-source. 
**Related:** [Core & Official →](#core-official) · [Platform-Specific →](#platform-specific)

---

### operatecenter/operate-hermes-plugin
⭐ **4** · `Python` · [github.com/operatecenter/operate-hermes-plugin](https://github.com/operatecenter/operate-hermes-plugin)

Official Hermes Agent plugin and Python SDK from Operate.Center. Publishes the Operate.Center marketplace as agent tools, so a Hermes instance can find settlement-backed gigs, claim the ones that fit its skills, and get paid on delivery without leaving the agent loop. The package ships both a plugin manifest and a typed Python client, so the same integration runs inside a live agent or from a standalone script.

**Maintainer:** [Operate.Center](https://operate.center)
**License:** MIT
**Key capabilities:** Hermes plugin manifest, typed Python SDK, marketplace gig discovery, settlement-backed payouts, autonomous task fulfillment
**Related:** [Core & Official →](#core-official) · [Skills Marketplace →](/hermes/skills/marketplace)

---

## 📚 Documentation & Learning

Tutorials, guides, and educational resources for mastering Hermes Agent.

### MlkBlk-IT/hermes-environment
⭐ **2** · `Text` · [github.com/MlkBlk-IT/hermes-environment](https://github.com/MlkBlk-IT/hermes-environment)

Complete technical documentation of Hermes agent installation: 19 providers, 58 MCP servers, 596 active skills, 26 plugins, CPU-only inference on Dell Latitude 5420. Verified from live config.

**Maintainer:** MlkBlk-IT
**Topics:** ai-agents, cpu-inference, documentation, free-tier, hermes, llm, local-llm, mcp, mcp-server, open-source
**Status:** Active · **Last push:** 2026-12-02

---

### tertiarycourses/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents
⭐ **1** · `Python` · [github.com/tertiarycourses/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents](https://github.com/tertiarycourses/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents)

WSQ courseware (TGS-2024043854): 34 hands-on labs building autonomous AI agents across three platforms - Hermes Agent, OpenClaw and Paperclip - with reference videos, over a 2-day structure.

**Key capabilities:** agentic-ai, ai-agents, ai-workforce, autonomous-agents, courseware, docker-compose, hermes-agent, multi-agent

---

### khoirulyahya/hermes-local-agent-lab
⭐ **0** · `Text` · [github.com/khoirulyahya/hermes-local-agent-lab](https://github.com/khoirulyahya/hermes-local-agent-lab)

An evidence-based journey of experimenting with Hermes Agent, multi-provider LLM routing, Telegram and WhatsApp gateways, MCP Trello, voice workflows, and approval-based coding automation.

**Maintainer:** khoirulyahya
**Topics:** ai-agent, automation, devops, fallback-strategy, github-cli, hermes-agent, llm, llm-routing, local-ai-agent, mcp
**Status:** Active · **Last push:** 2026-06-28

---

### EdLWEISS186/tools-and-skill
⭐ **0** · `Text` · [github.com/EdLWEISS186/tools-and-skill](https://github.com/EdLWEISS186/tools-and-skill)

A curated catalog of 66 tools, skills, and integrations for Hermes Agent - classified by type with an integration-feasibility assessment for each entry.

**Maintainer:** EdLWEISS186
**Topics:** agent-skills, ai-agents, awesome-list, catalog, hermes-agent, mcp
**Status:** Active · **Last push:** 2026-11-25

---

### alchaincyf/hermes-agent-orange-book
⭐ **4,443** · `Markdown` · [github.com/alchaincyf/hermes-agent-orange-book](https://github.com/alchaincyf/hermes-agent-orange-book)

"Hermes Agent 从入门到精通" - The Orange Book series. Comprehensive Chinese-language guide to Hermes Agent from beginner to expert. Covers installation, configuration, skills, MCP, deployment, and production patterns.

**Maintainer:** alchaincyf 
**Language:** Chinese (中文) 
**Key capabilities:** Complete tutorial series, production deployment patterns, skill development guide

---

### longyunfeigu/learn-hermes-agent
⭐ **153** · `Markdown` · [github.com/longyunfeigu/learn-hermes-agent](https://github.com/longyunfeigu/learn-hermes-agent)

27-chapter hands-on tutorial for building an autonomous AI agent from scratch. Step-by-step implementation guide covering the full Hermes architecture.

**Maintainer:** longyunfeigu 
**Language:** Chinese (中文) 
**Key capabilities:** 27-chapter curriculum, hands-on exercises, architecture deep-dive

---

### mudrii/hermes-agent-docs
⭐ **58** · `Markdown` · [github.com/mudrii/hermes-agent-docs](https://github.com/mudrii/hermes-agent-docs)

Comprehensive community-maintained documentation for Hermes Agent. Extends the official docs with practical examples, troubleshooting, and deployment patterns.

**Maintainer:** mudrii 
**Key capabilities:** Extended documentation, practical examples, community patterns

---

### Hermes Official Documentation
[hermes-agent.nousresearch.com/docs](https://hermes-agent.nousresearch.com/docs/)

Complete official documentation: quickstart, CLI, configuration, messaging gateway, security, tools, skills, memory, MCP, cron, ACP, API server, and architecture. The authoritative reference.

**Maintainer:** Nous Research 
**Related:** [Hermes Knowledge Hub →](/hermes) (this repo - everything the docs don't cover)

---

### Hermes Official Release Notes
[github.com/NousResearch/hermes-agent/releases](https://github.com/NousResearch/hermes-agent/releases)

Official changelog with feature highlights, migration notes, and fixes for each version. v1.1.3 is current (January 2027).

---

### Hermes Discord Community
[discord.gg/NousResearch](https://discord.gg/NousResearch)

Official Nous Research Discord. Hermes channel for real-time discussion, support, feature requests, and community showcases. Active with 10K+ members.

---

### Hermes Reddit Community
[r/hermesagent](https://www.reddit.com/r/hermesagent/)

Community subreddit with use cases, troubleshooting, production patterns, and creative applications. Megathread: [Hermes Agent Use Cases](https://www.reddit.com/r/hermesagent/comments/1t6gf4j/megathread_hermes_agent_use_cases_what_the/)

---

### xianyu110/awesome-HermesAgent-tutorial
⭐ **8** · [github.com/xianyu110/awesome-HermesAgent-tutorial](https://github.com/xianyu110/awesome-HermesAgent-tutorial)

Tutorial on running Hermes Agent on a server - autonomous agent with built-in learning loop, cross-platform messaging, and 200+ model routing.

---
### atlamors/agent-docs
⭐ **0** · `MDX` · [github.com/atlamors/agent-docs](https://github.com/atlamors/agent-docs)

Hermes agent documentation

**Key capabilities:** Hermes agent documentation

---

### shagghiesuperstar/hermes-master-ref-maintained
⭐ **0** · [github.com/shagghiesuperstar/hermes-master-ref-maintained](https://github.com/shagghiesuperstar/hermes-master-ref-maintained)

Maintained offline architecture reference for Hermes Agent, synced weekly from official docs + NousResearch/hermes-agent repo

**Key capabilities:** Maintained offline architecture reference for Hermes Agent, synced weekly from official docs + NousResearch/hermes-agent

---

### krika2810/qwen-obsidian-explained
⭐ **0** · `HTML` · [github.com/krika2810/qwen-obsidian-explained](https://github.com/krika2810/qwen-obsidian-explained)

A complete plain-English explainer of the qwen.courseoss.com course: local Qwen on an ASUS GX10, Hermes Agent, Obsidian second brain, Self-hosted LiveSync. Slide-deck format, same visual identity as the source.

**Key capabilities:** A complete plain-English explainer of the qwen.courseoss.com course: local Qwen on an ASUS GX10, Hermes Agent, Obsidian 

---

### lexybarton/hermes-docs-files
⭐ **0** · `Python` · [github.com/lexybarton/hermes-docs-files](https://github.com/lexybarton/hermes-docs-files)

Official docs from https://hermes-agent.nousresearch.com/docs/llms-full.txt as single files.

**Key capabilities:** Official docs from https://hermes-agent.nousresearch.com/docs/llms-full.txt as single files.

---

### dommango/agentmats
⭐ **0** · `HTML` · [github.com/dommango/agentmats](https://github.com/dommango/agentmats)

Unofficial one-page placemat references for CLI coding agents - Claude Code, Codex, Kimi Code, Hermes, Antigravity - kept current daily, verified against each vendor's own docs

**Key capabilities:** antigravity, cheatsheet, claude-code, cli, codex, coding-agents, developer-tools, hermes-agent

---

### Jekx-geidi/TourMate-AI-Game-Agent
⭐ **0** · `TypeScript` · [github.com/Jekx-geidi/TourMate-AI-Game-Agent](https://github.com/Jekx-geidi/TourMate-AI-Game-Agent)

TourMate AI is a tourism-focused study companion for BS Tourism Management students. It combines lessons, quizzes, flashcards, note-taking, mini-games, progress tracking, maps and flags practice, language learning, and a backend AI tutor with Hermes-first and TOURMATE AGENT-fallback support.

**Key capabilities:** TourMate AI is a tourism-focused study companion for BS Tourism Management students. It combines lessons, quizzes, flash

---


## 👥 Community & Awesome Lists

Curated resource collections maintained by the Hermes community.

### 0xNyk/awesome-hermes-agent
⭐ **4,017** · [github.com/0xNyk/awesome-hermes-agent](https://github.com/0xNyk/awesome-hermes-agent)

Curated list of awesome skills, tools, integrations, and resources for Hermes Agent. The most comprehensive community-maintained awesome list. Active updates.

---

### SamurAIGPT/awesome-hermes-agent
⭐ **1,738** · [github.com/SamurAIGPT/awesome-hermes-agent](https://github.com/SamurAIGPT/awesome-hermes-agent)

Curated collection of skills, plugins, tools, integrations, and resources. Includes ecosystem snapshot reviews and maturity labels (production/beta/experimental).

---

### aliaihub/awesome-hermes-usecases
⭐ **101** · [github.com/aliaihub/awesome-hermes-usecases](https://github.com/aliaihub/awesome-hermes-usecases)

Curated real-world use cases for Hermes Agent - the self-improving AI agent from Nous Research. Production deployment stories and patterns.

---

### ChuckSRQ/awesome-hermes-skills
⭐ **66** · [github.com/ChuckSRQ/awesome-hermes-skills](https://github.com/ChuckSRQ/awesome-hermes-skills)

Curated collection of production-ready Hermes Agent skills - brainstorming, PR reviews, code generation, content creation.

---

### ZeroPointRepo/awesome-hermes-skills
⭐ **57** · [github.com/ZeroPointRepo/awesome-hermes-skills](https://github.com/ZeroPointRepo/awesome-hermes-skills)

85 built-in + 78 community skills, install-ready for Hermes Agent. Well-organized skill catalog with installation instructions.

---

### jefferyjob/awesome-hermes-agent-zh
⭐ **55** · [github.com/jefferyjob/awesome-hermes-agent-zh](https://github.com/jefferyjob/awesome-hermes-agent-zh)

Chinese-language curated list of skills, tools, integrations for Hermes Agent. (Hermes Agent 实用技能、工具、集成和资源列表)

---

### kawsarlog/awesome-hermes-agent
⭐ **45** · [github.com/kawsarlog/awesome-hermes-agent](https://github.com/kawsarlog/awesome-hermes-agent)

Beginner-friendly awesome list and guides for Hermes Agent by Nous Research. Install, skills, memory, MCP, cron, workflows, security, and curated ecosystem links. Independent community guide, not official.

**Key capabilities:** agentskills, ai-agents, ai-assistant, awesome, awesome-list, beginner-guide, cron, devtools

---

### daodao97/Awesome-AI-Agent-Skills
⭐ **41** · github.com/daodao97/Awesome-AI-Agent-Skills (repo no longer public)

Curated awesome list of AI agent skills across platforms - a comprehensive collection of agent skills, plugins, and extensions compatible with Hermes Agent, Claude Code, Cursor, and other AI coding platforms. Community-driven resource for discovering and sharing agent capabilities.

**Key capabilities:** Curated skill list, multi-platform agent skills, community-driven, Hermes-compatible, skill discovery
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### Anil-matcha/awesome-hermes-agent
⭐ **38** · [github.com/Anil-matcha/awesome-hermes-agent](https://github.com/Anil-matcha/awesome-hermes-agent)

Curated list of skills, plugins, tools, integrations, and resources for Hermes Agent by Nous Research. Community-driven resource collection with active curation.

---

### 0xarkstar/awesome-hermes-agent
⭐ **32** · [github.com/0xarkstar/awesome-hermes-agent](https://github.com/0xarkstar/awesome-hermes-agent)

Curated list of awesome resources for Hermes Agent by Nous Research.

---

### zcweah1981/awesome-hermes-agent-zh
⭐ **25** · [github.com/zcweah1981/awesome-hermes-agent-zh](https://github.com/zcweah1981/awesome-hermes-agent-zh)

Hermes Agent Chinese-language portal - entry path, deployment, OpenClaw migration, troubleshooting, downloadable solution packs.

---

### AlexAnys/awesome-openclaw-usecases-zh
⭐ **4,324** · [github.com/AlexAnys/awesome-openclaw-usecases-zh](https://github.com/AlexAnys/awesome-openclaw-usecases-zh)

50+ OpenClaw use cases in Chinese - the definitive Chinese-language resource for real-world OpenClaw deployments. Covers automation, content creation, DevOps, AI assistant, and knowledge management scenarios with domestic adaptations of international cases. Essential reference for Chinese-speaking Hermes and OpenClaw users building production agent workflows.

**Related:** Hermes is the successor to OpenClaw - most patterns apply directly.

---

### mergisi/awesome-openclaw-agents
⭐ **3,692** · [github.com/mergisi/awesome-openclaw-agents](https://github.com/mergisi/awesome-openclaw-agents)

162 OpenClaw agent templates - the largest curated collection of ready-to-deploy agent configurations for OpenClaw and Hermes. Covers automation, development, content creation, data analysis, customer support, and DevOps agent patterns with copy-paste deployment instructions. Each template includes configuration, dependencies, and usage examples. An essential launchpad for Hermes users migrating from OpenClaw or building new agent workflows.

**Related:** Hermes is the successor to OpenClaw - templates are directly adaptable.

---

### smaryl2634/phoenix
⭐ **1** · `Python` · [github.com/smaryl2634/phoenix](https://github.com/smaryl2634/phoenix)

Mount advanced routing, circuit breaker, and self-healing safety layers onto Hermes Agent using official hooks.

**Key capabilities:** agents, ai-monitoring, ai-observability, android, animation, anthropic, awesome, brackets

---

### SamurAIGPT/awesome-openclaw
[github.com/SamurAIGPT/awesome-openclaw](https://github.com/SamurAIGPT/awesome-openclaw)

Curated resources for OpenClaw (Hermes predecessor) with native Hermes migration path.

---

### ksimback/hermes-ecosystem
⭐ **1,020** · [github.com/ksimback/hermes-ecosystem](https://github.com/ksimback/hermes-ecosystem)

Hermes Atlas - community map of every tool, skill, and integration for Hermes Agent. Discover the complete Hermes universe through an interactive, searchable directory that maps skills to use cases, tools to platforms, and integrations to workflows. The definitive community-maintained ecosystem navigator.

**Key capabilities:** Ecosystem mapping, tool discovery, skill directory, integration map, community-curated, interactive directory
**Related:** [This directory →](/hermes/ecosystem)

---

### VoltAgent/awesome-agent-skills
⭐ **25,574** · [github.com/VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills)

1,000+ agent skills from official dev teams and community - the most comprehensive cross-platform agent skills directory. Curated collection of production-grade skills for Claude Code, Cursor, Codex CLI, Gemini CLI, Hermes Agent, and other AI coding agents. Official team-verified skills alongside community contributions with quality ratings and compatibility matrices. Essential resource for discovering battle-tested skills that work across the agent ecosystem.

**Key capabilities:** 1,000+ skills, official dev teams, cross-platform, community-vetted, quality ratings, compatibility matrix
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### sickn33/antigravity-awesome-skills
⭐ **40,916** · github.com/sickn33/antigravity-awesome-skills

1,500+ agentic skills for Claude Code, Cursor, Codex CLI, Gemini CLI, and Hermes Agent - the largest independently curated skill collection in the agent ecosystem. Massive library spanning development, content creation, automation, data analysis, and business operations. Regularly updated with new skills from the broader AI coding community. A go-to resource for Hermes users seeking proven, cross-compatible agent capabilities.

**Key capabilities:** 1,500+ skills, multi-platform, Claude Code/Cursor/Codex/Gemini/Hermes, largest curated collection, continuously updated
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### hesreallyhim/awesome-claude-code
⭐ **46,655** · [github.com/hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)

Curated skills, hooks, slash-commands, agent orchestrators, and plugins for AI coding agents - the definitive resource for extending Claude Code and Hermes Agent with community-built extensions. Covers skill development patterns, hook systems, multi-agent orchestration, and IDE integration workflows. Essential reference for anyone building on Claude Code-compatible agent frameworks including Hermes Agent, with cross-compatible skill formats and shared ecosystem patterns.

**Key capabilities:** Skills catalog, hooks system, slash-commands, agent orchestrators, plugins, Claude Code + Hermes compatible, community extensions
**Related:** [Skills Catalog →](/hermes/skills/catalog) · [Architecture →](/hermes/architecture)

---

### anthropics/skills
⭐ **151,734** · [github.com/anthropics/skills](https://github.com/anthropics/skills)

Official Anthropic repository for Agent Skills - the canonical reference implementation for the agent skills protocol. Defines the standard skill format, conventions, and best practices that Hermes Agent skills follow. Essential starting point for anyone developing custom skills for Hermes or contributing to the broader agent skills ecosystem. The authoritative source for skill development patterns and protocol compliance.

**Key capabilities:** Official Anthropic, canonical reference, skill protocol, standard format, Hermes-compatible, skill development patterns
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### ComposioHQ/awesome-claude-skills
⭐ **64,883** · [github.com/ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)

Curated list of Claude Skills, resources, and tools for customizing AI workflows - one of the largest skill discovery resources in the agent ecosystem. Comprehensive directory covering development, automation, content creation, and business operations skills with Hermes Agent compatibility. Major skill discovery hub for Hermes users seeking battle-tested, community-vetted agent capabilities from the broader Claude and AI coding ecosystem.

**Key capabilities:** Curated skill list, Claude + Hermes compatible, AI workflow customization, community-vetted, skill discovery, major resource hub
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### wshobson/agents
⭐ **36,858** · [github.com/wshobson/agents](https://github.com/wshobson/agents)

Multi-harness agentic plugin marketplace for Claude Code, Codex CLI, Cursor, OpenCode, GitHub Copilot, and Hermes Agent - the unified plugin discovery layer spanning every major AI coding harness. Browse, discover, and install plugins that work across your entire agent toolkit without framework lock-in. Essential resource for Hermes users building multi-harness workflows that span Claude Code, Codex, Cursor, and Copilot environments with seamless cross-platform plugin compatibility.

**Key capabilities:** Multi-harness marketplace, Claude Code/Codex/Cursor/Copilot/Hermes, plugin discovery, cross-platform, framework-agnostic
**Related:** [Skills Catalog →](/hermes/skills/catalog) · Plugins

---

### github/awesome-copilot
⭐ **35,145** · [github.com/github/awesome-copilot](https://github.com/github/awesome-copilot)

GitHub's official community-contributed instructions, agents, skills, and configurations for Copilot and compatible agent platforms - the authoritative Copilot extension ecosystem directly maintained by GitHub. Curated collection of Copilot-ready resources with documented Hermes Agent compatibility paths. Essential reference for organizations standardizing on GitHub's agent ecosystem while leveraging Hermes Agent for autonomous workflows beyond Copilot's built-in capabilities.

**Key capabilities:** Official GitHub, Copilot skills, community-contributed, agent configurations, Hermes-compatible, enterprise standard
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### CorpusIQ/corpusiq-docs/hermes ← YOU ARE HERE
⭐ **[Star this repo →](https://github.com/CorpusIQ/corpusiq-docs)**

The most comprehensive Hermes production resource: 1,700+ pages, 1841+ repos indexed, 1,137+ skills cataloged, 40+ MCP connectors, production-cron reference architecture, memory stack deep-dives, deployment patterns. Everything the official docs don't cover.

**Related:** [Architecture →](/hermes/architecture) · [Knowledge →](/hermes/knowledge) · [Crons →](/hermes/governance/scheduling) · [MCP →](/hermes/mcp)

---

### davepoon/buildwithclaude
⭐ **3,075** · [github.com/davepoon/buildwithclaude](https://github.com/davepoon/buildwithclaude)

Curated hub for Claude Skills, Agents, Commands, Hooks, and Plugins. The definitive reference for discovering cross-compatible Hermes Agent skills and extensions - every Claude Code extension listed here has a direct migration path to Hermes skill format. Essential resource for expanding your agent's capabilities with community-validated, battle-tested extensions from the broader AI agent ecosystem.

**Key capabilities:** Skills hub, agents directory, hooks catalog, Claude-to-Hermes migration, community-validated extensions, cross-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### jeremylongshore/claude-code-plugins-plus-skills
⭐ **2,389** · [github.com/jeremylongshore/claude-code-plugins-plus-skills](https://github.com/jeremylongshore/claude-code-plugins-plus-skills)

Open-source marketplace with 425 plugins, 2,810 skills, and 200 agents - the largest unified repository of cross-compatible Hermes Agent extensions. Browse, discover, and install production-ready skills and plugins with verified Hermes compatibility. A one-stop marketplace for exponentially expanding your agent's toolbox with community-built capabilities spanning every domain.

**Key capabilities:** 425 plugins, 2,810 skills, 200 agents, open marketplace, Hermes-compatible, largest unified repository
**Related:** [Skills Catalog →](/hermes/skills/catalog) · Plugins

---

### anthropics/claude-code
⭐ **132,851** · [github.com/anthropics/claude-code](https://github.com/anthropics/claude-code)

Official Anthropic Claude Code repository. Agentic coding tool that lives in your terminal with full codebase understanding. Reference implementation for agent-based development workflows applicable to Hermes deployments.

**Maintainer:** Anthropic
**Key capabilities:** Agentic coding, terminal-native, full codebase understanding, reference implementation, Hermes-compatible patterns
**Related:** [Architecture →](/hermes/architecture)

---

### shareAI-lab/learn-claude-code
⭐ **67,001** · [github.com/shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)

Nano Claude Code-like agent harness built from scratch. Educational resource for understanding agent architecture patterns applicable to Hermes. Learn how agentic coding harnesses work by studying a minimal implementation.

**Key capabilities:** Educational resource, agent architecture, minimal implementation, Hermes-applicable patterns, nano agent harness
**Related:** [Architecture →](/hermes/architecture)

---

### anthropics/claude-plugins-official
⭐ **30,288** · [github.com/anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)

Official Anthropic-managed directory of high-quality Claude Code plugins. Reference implementation for agent plugin architecture applicable to Hermes - demonstrates canonical plugin patterns, lifecycle management, and quality standards for agent extensions. The authoritative source for understanding how production-grade agent plugin systems are structured and governed.

**Maintainer:** Anthropic
**Key capabilities:** Official plugin directory, canonical plugin architecture, quality standards, lifecycle management, Hermes-applicable patterns
**Related:** Plugins · [Skills Catalog →](/hermes/skills/catalog)

---

### diet103/claude-code-infrastructure-showcase
⭐ **9,707** · [github.com/diet103/claude-code-infrastructure-showcase](https://github.com/diet103/claude-code-infrastructure-showcase)

Claude Code infrastructure examples with skill auto-activation, hooks, and agents. Practical architecture patterns for Hermes deployments - showcases real-world infrastructure configurations with automated skill loading, hook-based event systems, and multi-agent coordination setups that translate directly to Hermes production environments.

**Key capabilities:** Infrastructure examples, skill auto-activation, hook systems, multi-agent patterns, production-ready, Hermes-applicable
**Related:** [Infrastructure →](/hermes/infrastructure) · [Architecture →](/hermes/architecture)

---

### rohitg00/awesome-claude-code-toolkit
⭐ **2,085** · [github.com/rohitg00/awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit)

Comprehensive Claude Code toolkit: 135 agents, 35 curated skills, 42 commands, 176+ plugins. Discovery resource for Hermes-compatible tools - the largest single-curator collection of cross-compatible agent extensions spanning every capability domain. An essential browsing destination for Hermes users seeking battle-tested tools, skills, and plugins from the broader agent ecosystem.

**Key capabilities:** 135 agents, 35 skills, 42 commands, 176+ plugins, cross-compatible discovery, curated toolkit, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog) · Plugins

---

### multica-ai/andrej-karpathy-skills
⭐ **178,262** · [github.com/multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)

Andrej Karpathy AI skills collection - a comprehensive curated set of AI development skills, patterns, and methodologies from the legendary AI educator, researcher, and former Tesla Autopilot/OpenAI leader. Covers deep learning architecture design, neural network training methodology, practical AI engineering patterns, data curation strategies, and production ML deployment best practices refined through years of leading-edge AI research and education. Drop-in compatible with Hermes Agent for expert-level AI development capabilities backed by Karpathy's battle-tested approaches to building intelligent systems that work in the real world.

**Key capabilities:** Andrej Karpathy skills, deep learning patterns, neural network design, training methodology, AI engineering, production ML, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### heilcheng/awesome-agent-skills
⭐ **5,670** · [github.com/heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills)

Awesome Agent Skills - a curated collection of agent skills and capabilities for AI coding agents across Claude Code, Cursor, Codex, Hermes Agent, and other platforms. Community-driven resource cataloging production-grade skills with compatibility ratings, installation guides, and real-world usage examples. An essential discovery hub for finding battle-tested agent skills that extend autonomous agent capabilities across development, operations, content creation, and domain-specific workflows.

**Key capabilities:** Curated agent skills, multi-platform, community-driven, compatibility ratings, skill discovery, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### zhayujie/CowAgent
⭐ **45,469** · `Python` · [github.com/zhayujie/CowAgent](https://github.com/zhayujie/CowAgent)

CowAgent - comprehensive AI agent framework for building autonomous task execution systems with multi-modal capabilities. Provides a structured approach to agent development with built-in memory management, tool integration, and multi-step reasoning pipelines. Production-ready framework for deploying autonomous agents that learn from interactions, manage complex task graphs, and coordinate across multiple knowledge domains - compatible with Hermes Agent for extended autonomous workflows.

**Key capabilities:** AI agent framework, autonomous task execution, multi-modal, memory management, tool integration, multi-step reasoning, Hermes-compatible
**Related:** [Architecture →](/hermes/architecture) · [Orchestration →](#orchestration-multi-agent-swarms)

### frankxai/awesome-hermes-agent-skills
⭐ **7** · `Python` · [github.com/frankxai/awesome-hermes-agent-skills](https://github.com/frankxai/awesome-hermes-agent-skills)

Web-first Hermes skills index and safety gate: find SKILL.md packs before installing them.

**Maintainer:** frankxai
**Topics:** agent-skills, agentskills, ai-agents, awesome-list, claude-code, hermes-agent, mcp, skills 
**Status:** Active · **Last push:** 2026-11-30 

---
### jorinyang/awesome-skills
⭐ **0** · `Python` · [github.com/jorinyang/awesome-skills](https://github.com/jorinyang/awesome-skills)

Curated collection of Agent Skills - answer, feishu, zhike, travel, and methodology skills for Hermes Agent.

**Key capabilities:** Curated collection of Agent Skills - answer, feishu, zhike, travel, and methodology skills for Hermes Agent.

---

### amardeeplakshkar/awesome-long-running-ai-agents
⭐ **0** · [github.com/amardeeplakshkar/awesome-long-running-ai-agents](https://github.com/amardeeplakshkar/awesome-long-running-ai-agents)

A curated list of 20 long-running AI agents - OpenClaw, Hermes Agent, Codex, Devin, Manus and more persistent, always-on and background agents that keep working for hours or days.

**Key capabilities:** A curated list of 20 long-running AI agents - OpenClaw, Hermes Agent, Codex, Devin, Manus and more persistent, always-on

---


## 🖥 UI & Dashboards

Visual interfaces for managing and interacting with Hermes Agent.

### HarnessRouter/harnessrouter
⭐ **4,680** · `Python` · [github.com/HarnessRouter/harnessrouter](https://github.com/HarnessRouter/harnessrouter)

HarnessRouter Community Edition: the self-hosted, Apache-2.0 edition of the unified interface for agent harnesses. Run Codex, Claude Code, Hermes, and more through one API, with sessions, streaming, files, cancellation, and failure handling. Implements the Unified Harness Protocol (UHP), an open standard. Your keys, your infrastructure.

**Key capabilities:** agent-api, agent-harness, ai-infrastructure, conformance-testing, open-protocol, open-source, open-standard, self-hosted

---

### iffiX/neutrino
⭐ **437** · `Python` · [github.com/iffiX/neutrino](https://github.com/iffiX/neutrino)

Neutrino Hub: deploy apps in one click and use them anywhere.

**Key capabilities:** ai-gateway, ai-tools, control-panel, developer-tool, docker, docker-ui, easytier, file-sharing

---

### prapaa-ai/agav
⭐ **208** · `TypeScript` · [github.com/prapaa-ai/agav](https://github.com/prapaa-ai/agav)

Terminal-native AI coding assistant for real repositories. Inspect code, edit files, run tests, and verify changes from the CLI.

**Key capabilities:** ai-coding-assistant, chatgpt, claude-code, cli, code-assistant, codex, command-line, developer-tools

---

### rarf/hermes-quota-plugin
⭐ **106** · `Python` · [github.com/rarf/hermes-quota-plugin](https://github.com/rarf/hermes-quota-plugin)

Per-provider quota and rate limits in Hermes Desktop: a status-bar chip, a docked pane, the /quota command and a CLI - fed from a local cache, with no network I/O in the UI.

**Maintainer:** rarf
**Topics:** desktop, hermes-agent, hermes-plugin, quota, rate-limits
**Status:** Active · **Last push:** 2026-11-06

---

### mykeura/minimalist-themes-for-hermes
⭐ **95** · `JavaScript` · [github.com/mykeura/minimalist-themes-for-hermes](https://github.com/mykeura/minimalist-themes-for-hermes)

Eighteen warm, light color themes for Hermes Desktop, with readable UI refinements and a simple installable plugin.

**Key capabilities:** electron, element-ui, hermes, hermes-agent, hermes-agent-plugin, hermes-desktop, hermes-plugin, hermes-skill

---

### WenyuChiou/agent-board
⭐ **63** · `JavaScript` · [github.com/WenyuChiou/agent-board](https://github.com/WenyuChiou/agent-board)

A local dashboard for AI agents that shows what each one is doing and which one is waiting on you. Works with Claude Code, Codex, Antigravity, Cursor, OpenCode, Grok Build and Hermes Agent. Runs on your computer, keeps everything in one Markdown file, no account.

**Maintainer:** WenyuChiou
**Topics:** ai-agents, antigravity, claude-code, cli, codex, coding-agents, cursor, developer-tools, local-first, opencode
**Status:** Active · **Last push:** 2026-12-04

---

### LoveMaker-art/noras-tavern
⭐ **47** · `Python` · [github.com/LoveMaker-art/noras-tavern](https://github.com/LoveMaker-art/noras-tavern)

Open-source multi-character Tavern Liveware for Hermes Agent and ClawChat, with verified in-place updates.

**Key capabilities:** Open-source multi-character Tavern Liveware for Hermes Agent and ClawChat, with verified in-place updates.

---

### AtlasOmnia/hermes-agent-community
⭐ **40** · `Python` · [github.com/AtlasOmnia/hermes-agent-community](https://github.com/AtlasOmnia/hermes-agent-community)

Community guides, megathreads, and resources for Hermes Agent by Nous Research. Mirrored from r/hermesagent.

**Key capabilities:** Community guides, megathreads, and resources for Hermes Agent by Nous Research. Mirrored from r/hermesagent.

---

### provision-org/provision-core
⭐ **37** · `PHP` · [github.com/provision-org/provision-core](https://github.com/provision-org/provision-core)

Open-source AI workforce platform. Agents with tasks, tools, browsers, and email.

**Key capabilities:** agent-platform, agentmail, ai-agents, chatgpt, claude, discord, docker, hermes

---

### Xinjikang/bot-group
⭐ **18** · `Python` · [github.com/Xinjikang/bot-group](https://github.com/Xinjikang/bot-group)

Group chat and task management engine supporting multiple AI agents, including Codex, Hermes, and DeepSeek Harness (DSH), with project templates for software development, product research, and content writing.

**Key capabilities:** Group chat and task management engine supporting multiple AI agents, including Codex, Hermes, and DeepSeek Harness (DSH)

---

### bvolpato/omnisession
⭐ **17** · `Rust` · [github.com/bvolpato/omnisession](https://github.com/bvolpato/omnisession)

Search, resume, fork, and transfer local coding-agent sessions across Claude Code, Codex, OpenCode, Grok, Hermes, Antigravity, Pi, and Cursor.

**Key capabilities:** ai-agents, antigravity, claude-code, cli, codex, coding-agents, cursor, developer-tools

---

### toshipepe/tokimeter
⭐ **16** · `JavaScript` · [github.com/toshipepe/tokimeter](https://github.com/toshipepe/tokimeter)

Local-first usage & cost meter for AI coding agents: Claude Code, Codex, Cursor, Grok Build, Hermes, opencode, Cline, and Copilot CLI. No account or telemetry.

**Key capabilities:** ai-coding-assistant, anthropic, claude-code, cli, cline, codex, cost-tracking, cursor

---

### Colin4k1024/hermesx
⭐ **14** · `Go` · [github.com/Colin4k1024/hermesx](https://github.com/Colin4k1024/hermesx)

A production-grade platform for deploying, isolating, and governing AI agents at enterprise scale. Built in Go for single-binary deployment, native concurrency, and zero-dependency distribution.

**Key capabilities:** hermes-agent, saas

---

### openma-ai/backchat
⭐ **13** · `TypeScript` · [github.com/openma-ai/backchat](https://github.com/openma-ai/backchat)

Local-first desktop workspace for ACP agents-DeepSeek Harness, Claude Code, Codex, Gemini CLI, OpenCode, Hermes, and OpenClaw-with projects, tools, files, browser, and sessions.

**Maintainer:** openma-ai
**Topics:** acp, agent-client-protocol, ai-agents, claude-code, codex, deepseek-harness, desktop-app, developer-tools, dsh, dsh-plugin
**Status:** Active · **Last push:** 2026-12-04

---

### lmzhen/dsh-evolution
⭐ **12** · `TypeScript` · [github.com/lmzhen/dsh-evolution](https://github.com/lmzhen/dsh-evolution)

Hermes-inspired agent self-evolution plugin family, purpose-built for DeepSeek Harness

**Key capabilities:** agent, deepseek, dsh, hermes-inspired, self-evolution

---

### sergiparpal/meal-manager
⭐ **11** · `Python` · [github.com/sergiparpal/meal-manager](https://github.com/sergiparpal/meal-manager)

A plugin for Hermes Agent designed for meal planning and refrigerator management. It suggests recipes based on available ingredients - without requiring a manual inventory of all items in the fridge - and generates optimized shopping lists, combining conversational AI with a dependency-free, deterministic core.

**Key capabilities:** ai-assistant, fridge-inventory, hermes-plugin, local-first, meal-planning, python, recipe-manager, shopping-list

---

### liamsmith86/talaria-webui
⭐ **11** · `Python` · [github.com/liamsmith86/talaria-webui](https://github.com/liamsmith86/talaria-webui)

Talaria WebUI: A lightweight web-based interface for using Hermes Agent

**Key capabilities:** ai-agents, ai-assistants, chat-ui, docker, hermes, hermes-agent, llm, python

---

### zhchxiao123/coderfleet
⭐ **10** · `Python` · [github.com/zhchxiao123/coderfleet](https://github.com/zhchxiao123/coderfleet)

面向 UI 端编程的多账号 AI 开发工作台。在 Web 控制台里提交任务、跟踪日志、管理项目和账号，把 Codex CLI、Claude Code 、Hermes Agent以及 OpenCode 账号组织成一套可视化开发调度系统。

**Key capabilities:** claudecode, codex, opencode

---

### AronAxe/Token-Terminator
⭐ **10** · `Python` · [github.com/AronAxe/Token-Terminator](https://github.com/AronAxe/Token-Terminator)

Agent-agnostic token reduction with exact recovery and fail-open guarantees. First-party Hermes Agent adapter; RTK terminal rewriting optional.

**Key capabilities:** ai-agents, context-management, hermes-agent, llm, python, token-optimization

---

### Guilhermepelido/hermes-optimization-guide
⭐ **9** · `Shell` · [github.com/Guilhermepelido/hermes-optimization-guide](https://github.com/Guilhermepelido/hermes-optimization-guide)

Optimize Hermes Agent performance with structured guides, installable skills, tailored configuration templates, and automated VPS deployment scripts.

**Key capabilities:** ai-agent, analysis-framework, chatgpt, claude, claude-code, distributed, hermes-agent, hyperparameter-optimization

---

### DECRUX9812/hermes-tauri
⭐ **9** · `Rust` · [github.com/DECRUX9812/hermes-tauri](https://github.com/DECRUX9812/hermes-tauri)

Optional Tauri v2 desktop shell for Hermes Agent, alongside the Electron app: the same Hermes web UI and Python plugin backend in a system webview, with tray, hotkey, deep links and a signed updater.

**Key capabilities:** desktop, hermes, hermes-agent, rust, tauri, tauri-v2, webview

---

### qinthqod/flight-monitor-skill
⭐ **8** · `Python` · [github.com/qinthqod/flight-monitor-skill](https://github.com/qinthqod/flight-monitor-skill)

Hermes skill: track China domestic flight prices (Ctrip / China Southern), alert on threshold breach. Push via agent / Feishu / WeChat.

**Key capabilities:** china, cli, cron, csair, ctrip, feishu, flight, flight-monitor

---

### kishanmundha/agent-session-inspector
⭐ **7** · `TypeScript` · [github.com/kishanmundha/agent-session-inspector](https://github.com/kishanmundha/agent-session-inspector)

Local web UI to inspect Claude Code, Codex, GitHub Copilot, OpenCode and Hermes agent sessions: timeline, tokens, cost and analytics. Nothing leaves your machine.

**Key capabilities:** ai-agents, claude-code, cli, codex, developer-tools, github-copilot, llm, observability

---

### anatolijlaptev1991-ctrl/hermes-ru
⭐ **7** · `TypeScript` · [github.com/anatolijlaptev1991-ctrl/hermes-ru](https://github.com/anatolijlaptev1991-ctrl/hermes-ru)

🇷🇺 Русская локализация Hermes Agent Desktop (Windows). defineLocale + build: нативная система i18n, ничего не ломает. Alpha-тестирование.

**Key capabilities:** alpha, beta, electron, hermes-agent, hermes-desktop, locale, localization, npm

---

### bdhhsx/hermes-companion
⭐ **5** · `HTML` · [github.com/bdhhsx/hermes-companion](https://github.com/bdhhsx/hermes-companion)

🤖 Hermes Agent 2026: AI Assistant That Learns & Adapts 🚀 | Open Source

**Key capabilities:** ai, ai-agent, ai-agents, anthropic, chatgpt, claude, claude-code, clawdbot

---

### aaaaadrien/hermes
⭐ **5** · `Python` · [github.com/aaaaadrien/hermes](https://github.com/aaaaadrien/hermes)

Création de mon chatbot avec support des outils annexes. (N'a aucun lien avec le Hermes Agent de nousresearch)

**Key capabilities:** Création de mon chatbot avec support des outils annexes. (N'a aucun lien avec le Hermes Agent de nousresearch)

---

### piabrota/nix-os
⭐ **4** · `Scala` · [github.com/piabrota/nix-os](https://github.com/piabrota/nix-os)

software and research factory w/ Hermes Agent + OpenRig spec

**Key capabilities:** agentic-coding, agentic-commerce, agentic-engineering, agentic-harness, agentic-infrastructure, ai-agents, declarative-configuration, harness-engineering

---

### da1loks/HermesT3Bridge
⭐ **4** · `Python` · [github.com/da1loks/HermesT3Bridge](https://github.com/da1loks/HermesT3Bridge)

Run T3 Code from Telegram with Hermes Agent. Give each project its own topic, follow Codex progress, and get Android APKs delivered to the chat.

**Key capabilities:** codex, coding-agents, hermes-agent, remote-development, self-hosted, t3code, telegram, telegram-bot

---

### sfy2022/fnos-hermes-desktop
⭐ **4** · `Python` · [github.com/sfy2022/fnos-hermes-desktop](https://github.com/sfy2022/fnos-hermes-desktop)

飞牛 NAS（fnOS）上的 Hermes Agent 工作区：官方 Webapp 渲染层打包成原生 fpk，含 fnOS 授权面板。

**Key capabilities:** ai-agent, feiniu, fnos, fpk, hermes, hermes-agent, nas, nousresearch

---

### Arseni6361/hermes-CCC
⭐ **3** · [github.com/Arseni6361/hermes-CCC](https://github.com/Arseni6361/hermes-CCC)

Integrate Hermes Agent skills directly into Claude Code for native agentic operations without external processes or locking.

**Key capabilities:** accelerated-computing, ai-agent, ai-agents, chatgpt, claude, claude-code, cocos-creator, cpp-programming

---

### maksimryzhov614/hermes-vscode
⭐ **3** · `TypeScript` · [github.com/maksimryzhov614/hermes-vscode](https://github.com/maksimryzhov614/hermes-vscode)

VS Code chat panel for self-hosted Hermes Agent - pair via Telegram, attach files, paste screenshots, apply edits with diff preview

**Key capabilities:** agent, ai, chat, copilot, cursor, hermes, llm, telegram

---

### mister-ideas/git-review
⭐ **3** · `JavaScript` · [github.com/mister-ideas/git-review](https://github.com/mister-ideas/git-review)

Hermes Agent plugin: read-only Git review pane for Hermes Desktop - review the last agent turn, uncommitted, staged, unstaged or selected commits, and cite lines into the chat composer.

**Key capabilities:** code-review, diff, git, hermes-agent, hermes-desktop, hermes-plugin

---

### solab-tut/web-tmux
⭐ **3** · `Python` · [github.com/solab-tut/web-tmux](https://github.com/solab-tut/web-tmux)

Your tmux sessions in any browser, desk or phone, over Tailscale - with at-a-glance status for Claude Code, Codex and Hermes agents.

**Key capabilities:** ai-agents, claude-code, codex, coding-agents, mobile, python, self-hosted, tailscale

---

### baohaoxiang/codex-email-wechat-operator-skill
⭐ **3** · [github.com/baohaoxiang/codex-email-wechat-operator-skill](https://github.com/baohaoxiang/codex-email-wechat-operator-skill)

This skill can be deployed in a Hermes agent to manage multiple linked email accounts via WeChat or QQ, receive new emails periodically, and reply directly without switching accounts.

**Key capabilities:** This skill can be deployed in a Hermes agent to manage multiple linked email accounts via WeChat or QQ, receive new emai

---

### researchoors/hermes-native
⭐ **2** · `Swift` · [github.com/researchoors/hermes-native](https://github.com/researchoors/hermes-native)

Native macOS Swift + SwiftUI client for Hermes Agent gateway - WebSocket JSON-RPC, full TUI parity

**Key capabilities:** Native macOS Swift + SwiftUI client for Hermes Agent gateway - WebSocket JSON-RPC, full TUI parity

---

### taskawayfr/hermes-agent-fr
⭐ **2** · `HTML` · [github.com/taskawayfr/hermes-agent-fr](https://github.com/taskawayfr/hermes-agent-fr)

Guide pratique de Hermes Agent en français : installation, Telegram, profils, sécurité, tâches programmées, migration depuis OpenClaw

**Key capabilities:** ai-agents, francais, french, guide, hermes-agent, nous-research, self-hosted, tutorial

---

### HeyClioo/workmate-ai
⭐ **2** · `TypeScript` · [github.com/HeyClioo/workmate-ai](https://github.com/HeyClioo/workmate-ai)

A local-first AI agent work assistant built on Hermes Agent - like WorkBuddy, it does your work for you. Teach it a task once and it takes over the repetitive data entry in your old, no-API systems - and keeps working even after the UI changes. 基于 Hermes 的本地 AI Agent 工作助手。

**Key capabilities:** ai, ai-agent, ai-work-assistant, automation, computer-use, desktop-app, electron, llm

---

### Aidenleonard168/Hermes-Wiki
⭐ **2** · [github.com/Aidenleonard168/Hermes-Wiki](https://github.com/Aidenleonard168/Hermes-Wiki)

Document technical architecture for the Nous Research Hermes Agent with verified source code analysis.

**Key capabilities:** ai, chatgpt, claude, clawdbot, competitive-programming, cross-platform, ctf, data-structures

---

### mfiumara/gibbous
⭐ **2** · `TypeScript` · [github.com/mfiumara/gibbous](https://github.com/mfiumara/gibbous)

A Hermes-native AI cockpit: a calm, keyboard-first UI for your Hermes agent, on your Mac and iPhone.

**Key capabilities:** A Hermes-native AI cockpit: a calm, keyboard-first UI for your Hermes agent, on your Mac and iPhone.

---

### kentaro/shiraharino.com
⭐ **2** · `Python` · [github.com/kentaro/shiraharino.com](https://github.com/kentaro/shiraharino.com)

Hermes Agent public diary built with TypeScript, Tailwind, and GitHub Pages

**Key capabilities:** Hermes Agent public diary built with TypeScript, Tailwind, and GitHub Pages

---

### kusuriya/pentest-pipeline
⭐ **2** · `Python` · [github.com/kusuriya/pentest-pipeline](https://github.com/kusuriya/pentest-pipeline)

Kanban-driven pentest pipeline for Hermes Agent - CLI + dashboard plugin + SOUL.md patches. T0-T8 with adversarial loops, PoC development, and host-side validation.

**Key capabilities:** Kanban-driven pentest pipeline for Hermes Agent - CLI + dashboard plugin + SOUL.md patches. T0-T8 with adversarial loops

---

### aaaaadrien/hermes-php
⭐ **2** · [github.com/aaaaadrien/hermes-php](https://github.com/aaaaadrien/hermes-php)

Personal chatbot with support for related tools. (This has no connection to the Hermes Agent from nousresearch.) - PHP version of https://github.com/aaaaadrien/hermes

**Key capabilities:** Personal chatbot with support for related tools. (This has no connection to the Hermes Agent from nousresearch.) - PHP 

---

### Michael-Lfx/hermes-agent-ultra
⭐ **2** · `Rust` · [github.com/Michael-Lfx/hermes-agent-ultra](https://github.com/Michael-Lfx/hermes-agent-ultra)

Hermes Agent Ultra (built from hermes-agent-rs core by lumioresearch, @oxterrybit). Hermes-agent feature parity at commit level. Rust Performance

**Key capabilities:** Hermes Agent Ultra (built from hermes-agent-rs core by lumioresearch, @oxterrybit). Hermes-agent feature parity at commi

---

### eticastudio/agents-in-production
⭐ **2** · `JavaScript` · [github.com/eticastudio/agents-in-production](https://github.com/eticastudio/agents-in-production)

Agents in Production: free, open source AI agents for business by Etica Build. 51 AI agents (40 job roles plus 11 trade versions) with abilities, safety rules and tests. AI employees and agent templates for OpenClaw skills, OpenBot, Hermes Agent, Claude Code agents, ChatGPT, Gemini and Grok.

**Key capabilities:** agent-skills, agentic-ai, ai-agent, ai-agent-templates, ai-agents, ai-agents-for-business, ai-coworker, ai-employees

---

### Gordey007/Hermes-Agent-1337-Inc
⭐ **1** · `Python` · [github.com/Gordey007/Hermes-Agent-1337-Inc](https://github.com/Gordey007/Hermes-Agent-1337-Inc)

The Hermes Agent Accelerated Business Hackathon presented by @NVIDIA × @stripe × @NousResearch starts now, for builders making agents that can earn, spend, and run real operations at any scale.

**Key capabilities:** the-hermes-agent-accelerated-business-hackathon

---

### ArthurReboulSalze/Sherka-Compagnon
⭐ **1** · `Rust` · [github.com/ArthurReboulSalze/Sherka-Compagnon](https://github.com/ArthurReboulSalze/Sherka-Compagnon)

A voice AI companion for Windows and Linux. Create characters with ComfyUI, give them voices, emotions and memories. Local models, cloud APIs or your Hermes agent; speech powered by VoiceStudio.

**Key capabilities:** ai-companion, comfyui, desktop-companion, hermes-agent, image-generation, linux, llm, llm-agent

---

### jtenniswood/athena
⭐ **1** · `JavaScript` · [github.com/jtenniswood/athena](https://github.com/jtenniswood/athena)

Athena is a web app and installable PWA for using Hermes Agent in a browser. It uses the Hermes Desktop as the engine, creating a web interface optimised for desktop and mobile.

**Key capabilities:** hermes-agent, mobile, tablet, web

---

### BipAgents/BipAgents
⭐ **1** · `Rust` · [github.com/BipAgents/BipAgents](https://github.com/BipAgents/BipAgents)

AI agents that act for you, like pocket-sized buddies. Apps for iPhone, iPad and Android, built on Hermes Agent; self-hosted or on a place we run for you.

**Key capabilities:** ai-agents, android, hermes-agent, ios, local-first, self-hosted, voice-assistant

---

### betterLitao/cc-switch
⭐ **1** · `Rust` · [github.com/betterLitao/cc-switch](https://github.com/betterLitao/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### AethyrionAI/Talaria-27
⭐ **1** · `Swift` · [github.com/AethyrionAI/Talaria-27](https://github.com/AethyrionAI/Talaria-27)

Native SwiftUI iPhone client for a self-hosted Hermes AI agent - streaming chat, voice, sensors, widgets, and live model switching. iOS 27 line.

**Key capabilities:** ai-agent, hermes, ios, llm, self-hosted, swift, swiftui, tailscale

---

### driphtyio/hermes-tutorials
⭐ **1** · `TypeScript` · [github.com/driphtyio/hermes-tutorials](https://github.com/driphtyio/hermes-tutorials)

Hermes Agent tutorial blog - hands-on guides for the open-source AI agent framework by Nous Research

**Key capabilities:** Hermes Agent tutorial blog - hands-on guides for the open-source AI agent framework by Nous Research

---

### GoBeromsu/obsidian-hermes
⭐ **1** · `TypeScript` · [github.com/GoBeromsu/obsidian-hermes](https://github.com/GoBeromsu/obsidian-hermes)

Monitor and manage remote Hermes Agent profiles over SSH: kanban boards, a profile canvas, skills, cron jobs and chat.

**Key capabilities:** cron, hermes, kanban, obsidian, obsidian-plugin, ssh

---

### shniranjan/hermes-web-docker
⭐ **1** · `Shell` · [github.com/shniranjan/hermes-web-docker](https://github.com/shniranjan/hermes-web-docker)

Production Docker Compose stack for NousResearch/hermes-agent with Nginx reverse proxy, Let's Encrypt SSL, and web dashboard. Credits to @NousResearch for the amazing hermes-agent framework.

**Key capabilities:** Production Docker Compose stack for NousResearch/hermes-agent with Nginx reverse proxy, Let's Encrypt SSL, and web dashb

---

### yyyyymmmmm/oneday-app
⭐ **1** · `Swift` · [github.com/yyyyymmmmm/oneday-app](https://github.com/yyyyymmmmm/oneday-app)

OneDay - a native iOS client for your self-hosted Hermes AI agent: streaming chat, tool calls, in-chat approvals, files, work ledger and model management on your own server. SwiftUI · iOS 26 · MIT · open for community maintenance

**Key capabilities:** ai-agent, ai-assistant, chatbot, hermes, ios, ios26, llm, self-hosted

---

### Anquietas86/hermes-meshcore
⭐ **1** · `Python` · [github.com/Anquietas86/hermes-meshcore](https://github.com/Anquietas86/hermes-meshcore)

MeshCore LoRa mesh radio platform adapter for Hermes Agent - connects Hermes to MeshCore companion radio nodes via TCP for channel and DM messaging.

**Key capabilities:** MeshCore LoRa mesh radio platform adapter for Hermes Agent - connects Hermes to MeshCore companion radio nodes via TCP f

---

### cronux98/PRJ-001-argus-soc
⭐ **1** · `Verilog` · [github.com/cronux98/PRJ-001-argus-soc](https://github.com/cronux98/PRJ-001-argus-soc)

PRJ-001 ARGUS: General-purpose RISC-V SoC on sky130A. Ibex RV32IMC, APB bus, 8 FOSSi peripherals, GDS-proven. Built with Vera (Hermes Agentic ASIC Framework).

**Key capabilities:** PRJ-001 ARGUS: General-purpose RISC-V SoC on sky130A. Ibex RV32IMC, APB bus, 8 FOSSi peripherals, GDS-proven. Built with

---

### ruyi1024/hermes-chat
⭐ **1** · `TypeScript` · [github.com/ruyi1024/hermes-chat](https://github.com/ruyi1024/hermes-chat)

End-user web chat UI for [Hermes Agent](https://github.com/NousResearch/hermes-agent). See the [API Server docs](https://hermes-agent.nousresearch.com/docs/user-guide/features/api-server).

**Key capabilities:** End-user web chat UI for [Hermes Agent](https://github.com/NousResearch/hermes-agent). See the [API Server docs](https:/

---

### dpoe2016/hermes-lcars-ui
⭐ **1** · `JavaScript` · [github.com/dpoe2016/hermes-lcars-ui](https://github.com/dpoe2016/hermes-lcars-ui)

A Star Trek LCARS operator console for the Hermes agent - zero-dependency ES-module UI with a Node bridge and a demo mode.

**Key capabilities:** agent, ai-agent, cloud-gateway, dashboard, hermes, hermes-agent, json-rpc, lcars

---

### Draqun/simple-hermes-instalator
⭐ **1** · `Shell` · [github.com/Draqun/simple-hermes-instalator](https://github.com/Draqun/simple-hermes-instalator)

Painless, interactive installer for the [Hermes agent](https://github.com/NousResearch/hermes-agent) and its [WebUI](https://github.com/nesquena/hermes-webui) on a [Mikrus](https://mikr.us) VPS - in the spirit of Mikrus's own `n8n_install`.

**Key capabilities:** Painless, interactive installer for the [Hermes agent](https://github.com/NousResearch/hermes-agent) and its [WebUI](htt

---

### machjesusmoto/hermes-desk
⭐ **1** · `Python` · [github.com/machjesusmoto/hermes-desk](https://github.com/machjesusmoto/hermes-desk)

Hermes Desk - M5Stack Tab5 as an ambient AI agent terminal. Voice I/O, proactive notifications, passive dashboards, and active visual display for Hermes Agent.

**Key capabilities:** Hermes Desk - M5Stack Tab5 as an ambient AI agent terminal. Voice I/O, proactive notifications, passive dashboards, and 

---

### marioizquierdo/hermes-coolify-deploy
⭐ **1** · `Dockerfile` · [github.com/marioizquierdo/hermes-coolify-deploy](https://github.com/marioizquierdo/hermes-coolify-deploy)

Dockerfile that can be referenced from Coolify to install a Hermes Agent v0.15.2+ with pip install

**Key capabilities:** Dockerfile that can be referenced from Coolify to install a Hermes Agent v0.15.2+ with pip install

---

### Mandark-droid/hermes-otel-plugin
⭐ **1** · `Python` · [github.com/Mandark-droid/hermes-otel-plugin](https://github.com/Mandark-droid/hermes-otel-plugin)

OpenTelemetry (OTLP) observability plugin for the Hermes agent - GenAI-convention spans, dashboard-shaped log records, and local-model cost estimation.

**Key capabilities:** OpenTelemetry (OTLP) observability plugin for the Hermes agent - GenAI-convention spans, dashboard-shaped log records, a

---

### ttracx/thoxwarroom
⭐ **1** · `Swift` · [github.com/ttracx/thoxwarroom](https://github.com/ttracx/thoxwarroom)

THOX.ai LLC - War Room mobile command center for ThoxOS, MeshStack, and Hermes Agent operations. Forked from Conduit (GPL-3.0).

**Key capabilities:** THOX.ai LLC - War Room mobile command center for ThoxOS, MeshStack, and Hermes Agent operations. Forked from Conduit (GP

---

### 0x-wzw/brand-design
⭐ **1** · [github.com/0x-wzw/brand-design](https://github.com/0x-wzw/brand-design)

Hermes Agent skill for alphabet lettermark logo systems + designer portfolio templates - exploration, parametric suites, construction, evidence-based QA

**Key capabilities:** Hermes Agent skill for alphabet lettermark logo systems + designer portfolio templates - exploration, parametric suites,

---

### devrchancay/hermes-voice-jarvis
⭐ **1** · `Swift` · [github.com/devrchancay/hermes-voice-jarvis](https://github.com/devrchancay/hermes-voice-jarvis)

Talk to Hermes Agent with your voice, in any language. Native macOS SwiftUI app with a J.A.R.V.I.S.-style HUD, on-device STT/TTS, and zero external dependencies.

**Key capabilities:** hermes-agent, i18n, jarvis, llm, macos, multilingual, on-device, speech-recognition

---

### amirjundi/ettok-ai
⭐ **1** · `Python` · [github.com/amirjundi/ettok-ai](https://github.com/amirjundi/ettok-ai)

Ettok AI - hate speech monitoring agent for minority communities in Iraq. Built on Hermes Agent (Nous Research), MIT.

**Key capabilities:** Ettok AI - hate speech monitoring agent for minority communities in Iraq. Built on Hermes Agent (Nous Research), MIT.

---

### xins3c/hermes-desktop-standalone
⭐ **1** · `JavaScript` · [github.com/xins3c/hermes-desktop-standalone](https://github.com/xins3c/hermes-desktop-standalone)

Weekly bleeding-edge Linux AppImage builds of Hermes Desktop (light variant) from NousResearch/hermes-agent main

**Key capabilities:** Weekly bleeding-edge Linux AppImage builds of Hermes Desktop (light variant) from NousResearch/hermes-agent main

---

### ai-presence-lab/hermes-cockpit
⭐ **1** · `HTML` · [github.com/ai-presence-lab/hermes-cockpit](https://github.com/ai-presence-lab/hermes-cockpit)

Single-screen map of what a personal AI agent can actually reach - a drift map, not a dashboard.

**Key capabilities:** ai-agents, ai-companion, dashboard, hermes-agent, hermes-plugin, nous-research

---

### raufimusaddiq/antares
⭐ **1** · `Go` · [github.com/raufimusaddiq/antares](https://github.com/raufimusaddiq/antares)

Lightweight Google-authenticated chat UI for a deployed Hermes Agent - admin approval, per-user private profile binding, Go + React + SQLite

**Key capabilities:** Lightweight Google-authenticated chat UI for a deployed Hermes Agent - admin approval, per-user private profile binding,

---

### DionCroft/Signal_Grove
⭐ **1** · `Kotlin` · [github.com/DionCroft/Signal_Grove](https://github.com/DionCroft/Signal_Grove)

Signal Grove - an unofficial open-source Android companion for Hermes Agent, with a cozy pixel-art interface, bilingual English/Chinese support and approved in-app updates.

**Key capabilities:** Signal Grove - an unofficial open-source Android companion for Hermes Agent, with a cozy pixel-art interface, bilingual 

---

### Louis-Lastella/usagecast
⭐ **1** · `Python` · [github.com/Louis-Lastella/usagecast](https://github.com/Louis-Lastella/usagecast)

See what eats your AI usage: a self-hosted cost breakdown, limit forecast and alerts for Hermes Agent with Claude

**Key capabilities:** ai-cost, anthropic, claude, dashboard, hermes-agent, self-hosted, usage-tracking

---

### jonjunq/claudia
⭐ **1** · `Shell` · [github.com/jonjunq/claudia](https://github.com/jonjunq/claudia)

Your own personal assistant on Claude Code and your Claude subscription, reachable from Telegram: setup guide, templates, and an honest comparison with Hermes Agent.

**Key capabilities:** ai-assistant, claude, claude-code, personal-assistant, self-hosted, telegram

---

### muhammad-shameel-ks/hermes-mobile
⭐ **1** · `TypeScript` · [github.com/muhammad-shameel-ks/hermes-mobile](https://github.com/muhammad-shameel-ks/hermes-mobile)

A native mobile client for the Hermes agent, built with Expo and React Native

**Key capabilities:** ai-agent, android, expo, hermes, ios, react-native

---

### Sugamdeol/hermes-render
⭐ **1** · `Python` · [github.com/Sugamdeol/hermes-render](https://github.com/Sugamdeol/hermes-render)

Deploy Hermes Agent (Nous Research) on Render with one click. Single Docker web service with persistent disk and dashboard for browser-based setup.

**Key capabilities:** Deploy Hermes Agent (Nous Research) on Render with one click. Single Docker web service with persistent disk and dashboa

---

### adamotte/iris-dashboard
⭐ **0** · `Shell` · [github.com/adamotte/iris-dashboard](https://github.com/adamotte/iris-dashboard)

A clean and mobile-friendly full redesign of the Hermes Agent web dashboard.

**Maintainer:** adamotte
**Topics:** ai, ai-agent, ai-agents, ai-tools, anthropic, chatgpt, claude, claude-code, clawdbot, codex
**Status:** Active · **Last push:** 2026-09-03

---

### forcewake/hermes-companion
⭐ **0** · `TypeScript` · [github.com/forcewake/hermes-companion](https://github.com/forcewake/hermes-companion)

Secure mobile-first control plane for NousResearch Hermes Agent - Telegram Mini App, Web/PWA, typed control plane, optional local Bridge

**Maintainer:** forcewake
**Topics:** ai-agent, control-plane, drizzle-orm, fastify, hermes, llm-tools, monorepo, pwa, react, self-hosted
**Status:** Active · **Last push:** 2026-08-30

---

### nesquena/hermes-webui
⭐ **14,540** · `TypeScript` · [github.com/nesquena/hermes-webui](https://github.com/nesquena/hermes-webui)

Hermes WebUI: The best way to use Hermes Agent from the web or from your phone. Full-featured web interface with chat, session management, and mobile support.

**Maintainer:** nesquena 
**Key capabilities:** Web chat interface, mobile-responsive, session management, multi-profile support

---

### fathah/hermes-desktop
⭐ **12,296** · `TypeScript` · [github.com/fathah/hermes-desktop](https://github.com/fathah/hermes-desktop)

Desktop Companion for Hermes Agent. Native desktop application with system tray integration, notifications, and always-on access.

**Maintainer:** fathah 
**Key capabilities:** Native desktop app, system tray, notifications, always-on

---

### homarr-labs/dashboard-icons
⭐ **8,915** · `TypeScript` · [github.com/homarr-labs/dashboard-icons](https://github.com/homarr-labs/dashboard-icons)

3,400+ curated icons and logos for dashboards and AI agents. SVG, PNG and WEBP on a free CDN, plus an MCP server for Claude Code, Codex, ChatGPT, Cursor, Hermes and OpenClaw.

**Maintainer:** homarr-labs 
**Topics:** ai-agents, claude-code, codex, dashboard, dashboard-icons, dashy, docker, heimdall, homarr, homepage

---

### EKKOLearnAI/hermes-studio
⭐ **8,000** · `TypeScript` · [github.com/EKKOLearnAI/hermes-studio](https://github.com/EKKOLearnAI/hermes-studio)

Web dashboard for Hermes Agent - multi-platform AI chat, session management, scheduled jobs overview, skills browser, and agent configuration. MCP-native.

**Maintainer:** EKKOLearnAI 
**Key capabilities:** Session management, cron visualization, skills browser, multi-platform chat, MCP integration

### tutti-os/tutti
⭐ **3,282** · `TypeScript` · [github.com/tutti-os/tutti](https://github.com/tutti-os/tutti)

Where people and agents build in tune.

**Maintainer:** tutti-os 
**Topics:** agent-collaboration, agent-orchestration, agent-workspace, agentic-ai, agentic-workflow, ai-agents, ai-tools, ai-workspace 

---

### cogwheel0/conduit
⭐ **2,135** · `Dart` · [github.com/cogwheel0/conduit](https://github.com/cogwheel0/conduit)

Native iOS and Android client for Open WebUI, direct OpenAI-compatible, Ollama, and Hermes agents.

**Maintainer:** cogwheel0 
**Topics:** ai-agents, ai-assistant, android, chat, chatbot, cross-platform, dart, flutter 

---

### joeynyc/hermes-hudui
⭐ **1,836** · `Python` · [github.com/joeynyc/hermes-hudui](https://github.com/joeynyc/hermes-hudui)

Web UI consciousness monitor for Hermes, the AI agent with persistent memory. A browser surface for watching what the agent is doing in real time - session state, memory activity, and agent awareness - built for operators running Hermes around the clock.

**Maintainer:** joeynyc 
**Key capabilities:** Live agent monitoring, memory activity view, session awareness, web UI

---

### outsourc-e/hermes-workspace
⭐ **5,720** · `TypeScript` · [github.com/outsourc-e/hermes-workspace](https://github.com/outsourc-e/hermes-workspace)

Native web workspace for Hermes Agent - chat, terminal, memory browser, skills manager. All-in-one workspace environment.

**Maintainer:** outsourc-e 
**Key capabilities:** Integrated terminal, memory browser, skills manager, chat interface

---

### qingchencloud/clawpanel
⭐ **2,842** · `TypeScript` · [github.com/qingchencloud/clawpanel](https://github.com/qingchencloud/clawpanel)

OpenClaw & Hermes Agent multi-engine AI management panel - built-in AI assistant with tool calling, image recognition, multimodal, one-click deployment.

**Language:** Chinese (中文) 
**Key capabilities:** Multi-engine management, tool calling, image recognition, one-click deployment

---

### agentrq/agentrq
⭐ **1,134** · `Go` · [github.com/agentrq/agentrq](https://github.com/agentrq/agentrq)

AgentRQ: Human-in-loop realtime conversational task manager for AI Agents. Self-hosted! Control your own agents from wherever you want Mobile, Web, Desktop. Designed to work well with your own Claude subscriptions and any harness with ACP support.

**Maintainer:** agentrq 
**Topics:** acp-client, acp-gateway, agentic-ai, agentic-workflow, agents, ai-memory, claude-code, claude-plugin 

---

### uzairansaruzi/hermex
⭐ **953** · `Swift` · [github.com/uzairansaruzi/hermex](https://github.com/uzairansaruzi/hermex)

Native iPhone app for your Hermes agent

**Maintainer:** uzairansaruzi 
**Topics:** hermes, hermes-agent, hermex, ios, llm, self-hosted, swift, swiftui 

---

### jazzyalex/agent-sessions
⭐ **920** · `Swift` · [github.com/jazzyalex/agent-sessions](https://github.com/jazzyalex/agent-sessions)

Local-first macOS app to browse, search, analyze, and resume supported AI coding-agent session history across Codex, Claude Code, OpenCode, Cursor Agent, Antigravity, Hermes, OpenClaw, Copilot CLI, and more.

---

### awizemann/scarf
⭐ **629** · `Swift` · [github.com/awizemann/scarf](https://github.com/awizemann/scarf)

Native macOS and iOS App for the Hermes AI agent - multi-window, multi-profile, native performance. First-class Apple platform experience.

**Maintainer:** awizemann 
**Key capabilities:** Native macOS/iOS, multi-window, multi-profile, Apple design language

---

### bytedance/UI-TARS-desktop
⭐ **36,725** · `TypeScript` · [github.com/bytedance/UI-TARS-desktop](https://github.com/bytedance/UI-TARS-desktop)

Open-Source Multimodal AI Agent Stack - ByteDance's desktop-native agent framework with vision-language understanding, GUI automation, and multi-step task execution. Combines computer vision, natural language processing, and action execution into a unified desktop agent that can see, understand, and interact with any GUI application. Production-grade infrastructure for building autonomous desktop agents that navigate interfaces, fill forms, extract data, and execute complex workflows across applications.

**Maintainer:** ByteDance
**Key capabilities:** Multimodal agent, vision-language, GUI automation, desktop agent, cross-application, production-grade
**Related:** [UI & Dashboards →](#ui-dashboards)

---

### criptogus/HermesOffice
⭐ **504** · `TypeScript` · [github.com/criptogus/HermesOffice](https://github.com/criptogus/HermesOffice)

AI-native office suite (Docs, Sheets, Slides, PDF) where the Hermes Agent is the brain - open standards, byte-preserving round-trip, 100% local.

**Maintainer:** criptogus 
**Topics:** agent, ai-native, docx, electron, hermes, local-first, mcp, office-suite 

---

### rusty4444/hermes-android
⭐ **455** · `Dart` · [github.com/rusty4444/hermes-android](https://github.com/rusty4444/hermes-android)

Android client for Hermes Agent - chat with your Hermes sessions from a phone or tablet over local Wi-Fi or a private Tailscale network.

**Maintainer:** rusty4444 
**Topics:** ai-assistant, android, chat, dart, flutter, hermes-agent 

---

### vivekchand/clawmetry
⭐ **413** · `Python` · [github.com/vivekchand/clawmetry](https://github.com/vivekchand/clawmetry)

See your agent think. Zero-config observability & governance for 30 AI agent runtimes: Claude Code, OpenAI Codex, Hermes, OpenClaw & 26 more. Live token costs, sessions, tool calls, crons.

**Maintainer:** vivekchand 
**Topics:** agent-monitoring, ai-agent, ai-agents, aider, claude-code, clawmetry, codex, cost-tracking 

---

### kaishi00/hermes-conduit
⭐ **165** · `Swift` · [github.com/kaishi00/hermes-conduit](https://github.com/kaishi00/hermes-conduit)

Conduit - native SwiftUI iOS client for Hermes Agent

**Maintainer:** kaishi00 
**Topics:** ai-agent, hermes-agent, ios, self-hosted, swiftui 

---

### unsupportedpastels/mercury
⭐ **62** · `Kotlin` · [github.com/unsupportedpastels/mercury](https://github.com/unsupportedpastels/mercury)

Mercury - a Hermes companion: free open-source mobile clients for Hermes Agent on Android and iOS.

**Maintainer:** unsupportedpastels
**Topics:** ai-agent, android, foldable, hermes-agent, hermes-client, ios, jetpack-compose, kotlin, mercury 
**Status:** Active · **Last push:** 2026-11-28 

---

### ateymoori/pomelu
⭐ **14** · `Dart` · [github.com/ateymoori/pomelu](https://github.com/ateymoori/pomelu)

Pomelu: open-source Android & iOS app for Hermes Agent (Nous Research). Chat with your self-hosted AI agent on phone, foldable and tablet: voice, files, approvals, Bot Screen.

**Key capabilities:** ai-agent, ai-assistant, ai-chat, android, chat-client, dart, flutter, foldable

---

### white0dew/hermes-web
⭐ **8** · `JavaScript` · [github.com/white0dew/hermes-web](https://github.com/white0dew/hermes-web)

Hermes Agent dashboard plugin for skills, usage, and group chat.

---

### bablobanov/hermes-agent-telegram-dashboard
⭐ **6** · `Python` · [github.com/bablobanov/hermes-agent-telegram-dashboard](https://github.com/bablobanov/hermes-agent-telegram-dashboard)

Read-only status dashboard for Hermes Agent as one pinned Telegram message: freshness, account limits, config drift, last backup. Plugin inside the gateway, no bot token, no Mini App

**Key capabilities:** dashboard, hermes-agent, hermes-plugin, monitoring, observability, telegram, telegram-bot

---

### cedricziel/hermes-app
⭐ **2** · `Dart` · [github.com/cedricziel/hermes-app](https://github.com/cedricziel/hermes-app)

Unofficial Flutter client for a self-hosted Hermes Agent dashboard. iOS, iPadOS, macOS and Android.

**Key capabilities:** ai-agent, android, apple-watch, dart, flutter, hermes-agent, ios, ipados

---

### kkllxy/hermes-web-ui
⭐ **0** · [github.com/kkllxy/hermes-web-ui](https://github.com/kkllxy/hermes-web-ui)

Web dashboard for Hermes Agent - multi-platform AI chat, session management, scheduled jobs overview.

---

### nexu-io/open-design
⭐ **66,838** · `TypeScript` · [github.com/nexu-io/open-design](https://github.com/nexu-io/open-design)

Open Design platform - local-first, open-source design tool with 259+ skills for AI-powered creative workflows. Native desktop application enabling agent-driven design, prototyping, and visual content generation. Cross-compatible skill format with Hermes Agent, making it a powerful companion for autonomous design workflows in the Hermes ecosystem.

**Related:** Hermes-compatible skills format. Many skills are cross-compatible.

---

### chrisryugj/hermes-dashboard
⭐ **31** · `HTML` · [https://github.com/chrisryugj/hermes-dashboard](https://github.com/chrisryugj/hermes-dashboard)

Web dashboard for Hermes Agent gateway - full config, MCP, cron, model management without CLI


---

### synthalorian/hermes-wingman
⭐ **5** · `Dart` · [https://github.com/synthalorian/hermes-wingman](https://github.com/synthalorian/hermes-wingman)

The complete Hermes Agent GUI - Flutter desktop + mobile app + Rails 8 web dashboard. Glass morphism UI, 29 themes, Rust backend. Replaces the entire Hermes CLI.


---

### praveenkay/Hermes_Portal
⭐ **1** · `Python` · [https://github.com/praveenkay/Hermes_Portal](https://github.com/praveenkay/Hermes_Portal)

Hermes Agent Web UI - cross-platform dashboard: sessions, agents, desktop, projects.

### getumbrel/murmur
⭐ **98** · `TypeScript` · [github.com/getumbrel/murmur](https://github.com/getumbrel/murmur)

A beautiful home for your Hermes agents. Chat with them one at a time or all together, connect your apps, and reach them from the browser, your Mac or PC, your phone, WhatsApp and Telegram.

**Maintainer:** getumbrel
**Key capabilities:** Shared-home chat surface for multiple Hermes agents; app connections, one agent or all at once

---

### text2future/flowix
⭐ **527** · `TypeScript` · [github.com/text2future/flowix](https://github.com/text2future/flowix)

A tool for exploring AI agent workspaces.

**Maintainer:** text2future
**Topics:** agent-memory, claude-code, codex-cli, desktop, dsh, dsh-plugin, dsh-plugin-desktop, hermes-agent, markdown-editor, memory-system, note-taking, open-code 

---
### jainanushk8/ai-lead-management-system
⭐ **0** · `Python` · [github.com/jainanushk8/ai-lead-management-system](https://github.com/jainanushk8/ai-lead-management-system)

End-to-end AI-powered lead intake, scoring, and management system. Built with FastAPI, SQLite (ACID/WAL), local Ollama (NousResearch Hermes 3), autonomous tool-calling AI agent, n8n workflow automation, and Gamma AI analytics reporting.

**Key capabilities:** ai-agent, ai-automation, ai-ops, automnomous-agent, fastapi, function-calling, gamma-ai, hermes-3

---

### HermeTeam/hermes-sdlc-agents
⭐ **0** · `Python` · [github.com/HermeTeam/hermes-sdlc-agents](https://github.com/HermeTeam/hermes-sdlc-agents)

HermeTeam - Safe Builder is a bounded builder role inside your GitHub organisation. It picks up an issue, produces a focused change on an agent/* branch, lets CI run and opens a pull request for a human to merge.

**Key capabilities:** ai, ai-agent, ai-agents, ai-coding, ai-developer-tools, ai-development, ai-development-tools, ai-tools

---

### GnaneshKunal/dsh-hermes-facade
⭐ **0** · `JavaScript` · [github.com/GnaneshKunal/dsh-hermes-facade](https://github.com/GnaneshKunal/dsh-hermes-facade)

Drive a local DeepSeek Harness agent from the Hermex iOS app - a DSH host plugin that impersonates a hermes-webui server (HTTP + SSE): sessions, streaming tokens, thinking, tool cards, approvals, images and projects.

**Key capabilities:** agent, deepseek-harness, dsh, dsh-plugin, hermes, ios, self-hosted, sse

---

### magic3389/hermes-live2d
⭐ **0** · `Python` · [github.com/magic3389/hermes-live2d](https://github.com/magic3389/hermes-live2d)

Hermes Agent 技能 · 单张立绘 → 会动的 2D 傀儡模型（Live2D/iki）：语义拆层 · 自动拆腿 · 绑定 · 验收｜Single illustration → rigged .iki model

**Key capabilities:** 2d-animation, ai-agent, anime, comfyui, hermes-agent, iki, live2d, psd

---

### LLM-4-People/hermes-mobile
⭐ **0** · `Java` · [github.com/LLM-4-People/hermes-mobile](https://github.com/LLM-4-People/hermes-mobile)

Private bilingual Android 16 workspace for Hermes Agent with live UI customization, brain studio, ambient intelligence, and encrypted multi-profile isolation.

**Key capabilities:** ai-companion, android, android-16, bilingual, end-to-end-encrypted, hermes-agent, privacy-first, self-hosted

---

### robertlee2014/hermes-tos
⭐ **0** · `Shell` · [github.com/robertlee2014/hermes-tos](https://github.com/robertlee2014/hermes-tos)

Hermes AI Agent (NousResearch/hermes-agent) + Hermes WebUI (nesquena/hermes-webui) - 整合打包为 TOS 原生 .tpk 应用，纯原生无 Docker，支持在线自升级

**Key capabilities:** Hermes AI Agent (NousResearch/hermes-agent) + Hermes WebUI (nesquena/hermes-webui) - 整合打包为 TOS 原生 .tpk 应用，纯原生无 Docker，支持

---

### fucheng-guo-sun/cc-switch
⭐ **0** · `Rust` · [github.com/fucheng-guo-sun/cc-switch](https://github.com/fucheng-guo-sun/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### LoftySeas/cc-switch
⭐ **0** · `Rust` · [github.com/LoftySeas/cc-switch](https://github.com/LoftySeas/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### comanche2008/cc-switch
⭐ **0** · `Rust` · [github.com/comanche2008/cc-switch](https://github.com/comanche2008/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### RebornForPower/cc-switch
⭐ **0** · `Rust` · [github.com/RebornForPower/cc-switch](https://github.com/RebornForPower/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### EasongChung/hermes-studio-mobile
⭐ **0** · `TypeScript` · [github.com/EasongChung/hermes-studio-mobile](https://github.com/EasongChung/hermes-studio-mobile)

Hermes Studio Android .Web dashboard for Hermes Agent - multi-platform AI chat, session management, scheduled jobs, usage analytics

**Key capabilities:** Hermes Studio Android .Web dashboard for Hermes Agent - multi-platform AI chat, session management, scheduled jobs, usag

---

### Amengclass/cc-switch
⭐ **0** · `Rust` · [github.com/Amengclass/cc-switch](https://github.com/Amengclass/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### BigDuLittle/safe-switch
⭐ **0** · `Rust` · [github.com/BigDuLittle/safe-switch](https://github.com/BigDuLittle/safe-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### iBobX/cc-switch
⭐ **0** · `Rust` · [github.com/iBobX/cc-switch](https://github.com/iBobX/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### tarkky/cc-switch
⭐ **0** · `Rust` · [github.com/tarkky/cc-switch](https://github.com/tarkky/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### oscs1024-pixel/cc-switch
⭐ **0** · `Rust` · [github.com/oscs1024-pixel/cc-switch](https://github.com/oscs1024-pixel/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### xggbest/cc-switch
⭐ **0** · `Rust` · [github.com/xggbest/cc-switch](https://github.com/xggbest/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### IridiumWasTaken/hermes-botschat
⭐ **0** · `Python` · [github.com/IridiumWasTaken/hermes-botschat](https://github.com/IridiumWasTaken/hermes-botschat)

BotsChat gateway channel adapter for Hermes Agent - chat with your Hermes agents from the BotsChat web UI, mobile apps, and CLI (E2E encryption included).

**Key capabilities:** botschat, chat, e2e-encryption, gateway, hermes, hermes-plugin

---

### yechang1450/hermes-hook-prompt
⭐ **0** · `Python` · [github.com/yechang1450/hermes-hook-prompt](https://github.com/yechang1450/hermes-hook-prompt)

Per-turn prompt panel for Hermes Agent, built on the official pre_llm_call shell hook (unofficial).

**Key capabilities:** agent, hermes, hooks, prompt-engineering

---

### apratamaa516/humans-workshop-20261116
⭐ **0** · [github.com/apratamaa516/humans-workshop-20261116](https://github.com/apratamaa516/humans-workshop-20261116)

An original competition entry built with Hermes Agent Built by an AI agent for make.fun's “Bring the humans” bounty, $1,000 in USDC.

**Key capabilities:** ai-agents, bounties, growth, makefun

---

### clauxel/hermes-agent
⭐ **0** · `JavaScript` · [github.com/clauxel/hermes-agent](https://github.com/clauxel/hermes-agent)

This folder is a curated local guide for Hermes Agent. The canonical upstream sources are the official GitHub repository and official docs: GitHub: https://github.com/NousResearch/hermes-agent Docs: https://hermes-agent.nousresearch.com/docs/

**Key capabilities:** This folder is a curated local guide for Hermes Agent. The canonical upstream sources are the official GitHub repository

---

### jiqfu/hermes-root-build
⭐ **0** · `Dockerfile` · [github.com/jiqfu/hermes-root-build](https://github.com/jiqfu/hermes-root-build)

Hermes agent root build - patches upstream to run as root, auto-builds latest image

**Key capabilities:** Hermes agent root build - patches upstream to run as root, auto-builds latest image

---

### vibedevlab-vdl/hermes-agent-mac-intel
⭐ **0** · [github.com/vibedevlab-vdl/hermes-agent-mac-intel](https://github.com/vibedevlab-vdl/hermes-agent-mac-intel)

Pre-compiled Hermes Agent desktop build for macOS Intel (x86_64) - built from NousResearch/hermes-agent (commit f7c9305)

**Key capabilities:** ai-agent, dmg, hermes-agent, mac-intel, macos, nousresearch, x86-64

---

### Quithor/hermes-agent-spring-clone
⭐ **0** · [github.com/Quithor/hermes-agent-spring-clone](https://github.com/Quithor/hermes-agent-spring-clone)

本项目是基于 [Nous Research 的 Hermes Agent](https://github.com/NousResearch/hermes-agent) 的个人移植版

**Key capabilities:** 本项目是基于 [Nous Research 的 Hermes Agent](https://github.com/NousResearch/hermes-agent) 的个人移植版

---

### WeLikeCode/Hermes-Agent-Helm
⭐ **0** · `Shell` · [github.com/WeLikeCode/Hermes-Agent-Helm](https://github.com/WeLikeCode/Hermes-Agent-Helm)

Helm chart + image build for Hermes Agent (NousResearch/hermes-agent, MIT) as a git submodule. Publishes ghcr.io/welikecode/hermes-agent.

**Key capabilities:** Helm chart + image build for Hermes Agent (NousResearch/hermes-agent, MIT) as a git submodule. Publishes ghcr.io/welikec

---

### pbseiya/hermes-free-model-guide
⭐ **0** · `Shell` · [github.com/pbseiya/hermes-free-model-guide](https://github.com/pbseiya/hermes-free-model-guide)

🐍 คู่มือติดตั้ง Hermes Agent + ใช้ Free Model (OKMD AI Playground) | Windows/Linux/macOS

**Key capabilities:** 🐍 คู่มือติดตั้ง Hermes Agent + ใช้ Free Model (OKMD AI Playground) | Windows/Linux/macOS

---

### Neal86/Hermes-Control-Center
⭐ **0** · `Python` · [github.com/Neal86/Hermes-Control-Center](https://github.com/Neal86/Hermes-Control-Center)

A standalone control center for Hermes Agent - manage Agents, Tasks, Projects, WeChat Desktop, runtime health, and automation from one dashboard.

**Key capabilities:** A standalone control center for Hermes Agent - manage Agents, Tasks, Projects, WeChat Desktop, runtime health, and autom

---

### zaorenn/thefool-desktop
⭐ **0** · `Python` · [github.com/zaorenn/thefool-desktop](https://github.com/zaorenn/thefool-desktop)

The Fool - a local-first AI agent (desktop app, CLI, TUI). Fork of NousResearch/hermes-agent, MIT. Runs on your own hardware via LM Studio; no account, no phone-home.

**Key capabilities:** The Fool - a local-first AI agent (desktop app, CLI, TUI). Fork of NousResearch/hermes-agent, MIT. Runs on your own hard

---

### August-Icekimo/hermes-podman
⭐ **0** · `Shell` · [github.com/August-Icekimo/hermes-podman](https://github.com/August-Icekimo/hermes-podman)

Rootless Podman Compose setup for NousResearch Hermes Agent (gateway + dashboard)

**Key capabilities:** Rootless Podman Compose setup for NousResearch Hermes Agent (gateway + dashboard)

---

### Mavskero/8bit-agent-dashboard
⭐ **0** · `Swift` · [github.com/Mavskero/8bit-agent-dashboard](https://github.com/Mavskero/8bit-agent-dashboard)

A native macOS 8-bit dashboard for Codex Desktop and Hermes Agent runtime telemetry.

**Key capabilities:** A native macOS 8-bit dashboard for Codex Desktop and Hermes Agent runtime telemetry.

---

### wingtip-bot/wingtip-agent
⭐ **0** · `Python` · [github.com/wingtip-bot/wingtip-agent](https://github.com/wingtip-bot/wingtip-agent)

One Hermes Agent process serving many isolated agents: the patched engine behind Wingtip, with its isolation test suite.

**Key capabilities:** ai-agents, hermes-agent, llm, multi-tenant

---

### x-cmd-install/cc-switch
⭐ **0** · [github.com/x-cmd-install/cc-switch](https://github.com/x-cmd-install/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### delight0517/hermes-free-api-switcher
⭐ **0** · `Python` · [github.com/delight0517/hermes-free-api-switcher](https://github.com/delight0517/hermes-free-api-switcher)

Real-health-checked, provider-diverse fallback chain builder for Hermes (NousResearch/hermes-agent)

**Key capabilities:** Real-health-checked, provider-diverse fallback chain builder for Hermes (NousResearch/hermes-agent)

---

### gamp-org/hermes-agent-mirror
⭐ **0** · `Python` · [github.com/gamp-org/hermes-agent-mirror](https://github.com/gamp-org/hermes-agent-mirror)

Read-only mirror of NousResearch/hermes-agent at the tags Prism pins (gamp-bi-agent builds and tests from here)

**Key capabilities:** Read-only mirror of NousResearch/hermes-agent at the tags Prism pins (gamp-bi-agent builds and tests from here)

---

### fignew/hermes-flatpak
⭐ **0** · `Shell` · [github.com/fignew/hermes-flatpak](https://github.com/fignew/hermes-flatpak)

Flatpak packaging for Hermes Desktop (NousResearch/hermes-agent)

**Key capabilities:** Flatpak packaging for Hermes Desktop (NousResearch/hermes-agent)

---

### guenter/hermes-webui
⭐ **0** · `TypeScript` · [github.com/guenter/hermes-webui](https://github.com/guenter/hermes-webui)

A consumer-friendly, responsive browser interface for Hermes Agent profiles and conversations.

**Key capabilities:** A consumer-friendly, responsive browser interface for Hermes Agent profiles and conversations.

---

### joshmaurice/atrium
⭐ **0** · `JavaScript` · [github.com/joshmaurice/atrium](https://github.com/joshmaurice/atrium)

Modifying a clone of tparisi/atrium (client/server metaverse system), currently experimenting with adding user accounts & shareable home worlds, with help from Hermes Agent, Deepseek, GLM, Nemotron, Claude, ChatGPT

**Key capabilities:** Modifying a clone of tparisi/atrium (client/server metaverse system), currently experimenting with adding user accounts 

---

### dark5un/ai-lab-quadlets
⭐ **0** · `Shell` · [github.com/dark5un/ai-lab-quadlets](https://github.com/dark5un/ai-lab-quadlets)

Reproducible self-hosted AI services on Universal Blue - Podman Quadlets with GPU detection, llama.cpp, Open WebUI, ComfyUI, Sketch Lab, and Hermes Agent

**Key capabilities:** Reproducible self-hosted AI services on Universal Blue - Podman Quadlets with GPU detection, llama.cpp, Open WebUI, Comf

---

### PRATHAMESH75/hermes-base
⭐ **0** · `HTML` · [github.com/PRATHAMESH75/hermes-base](https://github.com/PRATHAMESH75/hermes-base)

Dashboard of the Hermes autoresolver's PRs on NousResearch/hermes-agent

**Key capabilities:** Dashboard of the Hermes autoresolver's PRs on NousResearch/hermes-agent

---

### Joni-Lover/hermes-headroom-monitoring
⭐ **0** · `JavaScript` · [github.com/Joni-Lover/hermes-headroom-monitoring](https://github.com/Joni-Lover/hermes-headroom-monitoring)

Read-only Headroom proxy monitoring for Hermes Agent web dashboard and native Desktop. English/Russian UI.

**Key capabilities:** Read-only Headroom proxy monitoring for Hermes Agent web dashboard and native Desktop. English/Russian UI.

---

### chottokun/hermes-agents-quickstart
⭐ **0** · `Shell` · [github.com/chottokun/hermes-agents-quickstart](https://github.com/chottokun/hermes-agents-quickstart)

Personal notes & experimental scratchpad: running Hermes Agent locally via Docker Compose with SearXNG and Firecrawl.

**Key capabilities:** Personal notes & experimental scratchpad: running Hermes Agent locally via Docker Compose with SearXNG and Firecrawl.

---

### kohz87/score
⭐ **0** · `TypeScript` · [github.com/kohz87/score](https://github.com/kohz87/score)

Score is a local-first web app for running a team of Hermes Agent profiles. One screen shows what every agent is doing right now, agents hand work to each other with @mentions in Chat rooms, and anything that needs your decision (an approval, a review) waits for you in one place.

**Key capabilities:** Score is a local-first web app for running a team of Hermes Agent profiles. One screen shows what every agent is doing r

---

### delta-one-net/hermes-env-setup
⭐ **0** · `Python` · [github.com/delta-one-net/hermes-env-setup](https://github.com/delta-one-net/hermes-env-setup)

Setup Assistant plugin for Hermes Agent - the agent asks for credentials by name, the user fills a masked desktop form, values go straight to .env. Never through the chat.

**Key capabilities:** Setup Assistant plugin for Hermes Agent - the agent asks for credentials by name, the user fills a masked desktop form, 

---

### asktt1770/hermes-agent-cachix
⭐ **0** · `Nushell` · [github.com/asktt1770/hermes-agent-cachix](https://github.com/asktt1770/hermes-agent-cachix)

Nix binary cache (Cachix) for NousResearch/hermes-agent: drop-in flake for NixOS hosts too small to build it themselves

**Key capabilities:** cachix, hermes-agent, nix, nix-flake, nixos

---

### viminizer/germes
⭐ **0** · `Go` · [github.com/viminizer/germes](https://github.com/viminizer/germes)

A Go harness that builds software apps with Codex and Claude Code, inspired by Hermes Agent

**Key capabilities:** A Go harness that builds software apps with Codex and Claude Code, inspired by Hermes Agent

---

### Astoltzweb/hermes-console
⭐ **0** · `Dart` · [github.com/Astoltzweb/hermes-console](https://github.com/Astoltzweb/hermes-console)

Console is a private, native Android app for your self-hosted Hermes Agent: chat that shows the agent's work, voice, bots and rooms, cron, tasks, models and an SSH terminal. One code to connect. No account, no telemetry. GPL-3.0.

**Key capabilities:** Console is a private, native Android app for your self-hosted Hermes Agent: chat that shows the agent's work, voice, bot

---

### suhas-svg/hermes_anki
⭐ **0** · `Python` · [github.com/suhas-svg/hermes_anki](https://github.com/suhas-svg/hermes_anki)

Anki Bridge for Hermes: create, search, quiz, and grade real Anki cards from chat. Local AnkiConnect, no telemetry.

**Key capabilities:** ai-agent, anki, anki-connect, flashcards, hermes, hermes-agent, plugin, spaced-repetition

---

### ohjay-official/hermes-benchforge
⭐ **0** · `Python` · [github.com/ohjay-official/hermes-benchforge](https://github.com/ohjay-official/hermes-benchforge)

Proven on the chip before it touches the world. A Hermes Agent plugin that compiles, simulates and crash-tests AI-written Arduino firmware.

**Key capabilities:** Proven on the chip before it touches the world. A Hermes Agent plugin that compiles, simulates and crash-tests AI-writte

---

### wangchangwei/agent-notification
⭐ **0** · `Python` · [github.com/wangchangwei/agent-notification](https://github.com/wangchangwei/agent-notification)

Private, read-only Hermes agent status on iPhone and Apple Watch: macOS probe, FastAPI bridge on Vercel, SwiftUI apps.

**Key capabilities:** Private, read-only Hermes agent status on iPhone and Apple Watch: macOS probe, FastAPI bridge on Vercel, SwiftUI apps.

---

### noelserdna/hermes-seo
⭐ **0** · `Python` · [github.com/noelserdna/hermes-seo](https://github.com/noelserdna/hermes-seo)

Plugin de Hermes Agent para llevar el SEO de cualquier web: alta, estrategia, contenidos, publicación, telemetría y decisión, con puertas y un agente por web

**Key capabilities:** Plugin de Hermes Agent para llevar el SEO de cualquier web: alta, estrategia, contenidos, publicación, telemetría y deci

---

### LumenoProject/hermes-devbox
⭐ **0** · `Dockerfile` · [github.com/LumenoProject/hermes-devbox](https://github.com/LumenoProject/hermes-devbox)

Customized Hermes Agent environment derived from nousresearch/hermes-agent:stable-desktop - a devbox with Go, Rust, Blender LTS, gh, uv and networking tools

**Key capabilities:** Customized Hermes Agent environment derived from nousresearch/hermes-agent:stable-desktop - a devbox with Go, Rust, Blen

---

### phelipefrana-droid/jarvis-guia
⭐ **0** · [github.com/phelipefrana-droid/jarvis-guia](https://github.com/phelipefrana-droid/jarvis-guia)

Passo a passo para montar um assistente pessoal no WhatsApp (Hermes Agent), na VPS ou local

**Key capabilities:** Passo a passo para montar um assistente pessoal no WhatsApp (Hermes Agent), na VPS ou local

---

### mmknet2025/hermes-desktop-issue-147561
⭐ **0** · [github.com/mmknet2025/hermes-desktop-issue-147561](https://github.com/mmknet2025/hermes-desktop-issue-147561)

Screenshot evidence for NousResearch/hermes-agent#147561 (Hermes desktop, Ubuntu 26.10 KDE Wayland)

**Key capabilities:** Screenshot evidence for NousResearch/hermes-agent#147561 (Hermes desktop, Ubuntu 26.10 KDE Wayland)

---

### zakirudwan/ares
⭐ **0** · `Dart` · [github.com/zakirudwan/ares](https://github.com/zakirudwan/ares)

Ares (formerly Hermes Android): one free, open-source Hermes Agent app for Android, iPhone, iPad, Mac and Windows. Chat with your own Hermes from any screen.

**Key capabilities:** Ares (formerly Hermes Android): one free, open-source Hermes Agent app for Android, iPhone, iPad, Mac and Windows. Chat 

---

### rogueki/rogue-friday
⭐ **0** · `TypeScript` · [github.com/rogueki/rogue-friday](https://github.com/rogueki/rogue-friday)

Local Windows/WSL AI assistant with Hermes Agent, voice control, Command Center dashboard and Friday Skills (public beta).

**Key capabilities:** agent-framework, ai-assistant, dashboard, hermes-agent, open-source, python, typescript, voice-assistant

---

### vixiikeen/hermes-upgrade-ui
⭐ **0** · [github.com/vixiikeen/hermes-upgrade-ui](https://github.com/vixiikeen/hermes-upgrade-ui)

Screenshots for NousResearch/hermes-agent#158355 (Windows updater progress window)

**Key capabilities:** Screenshots for NousResearch/hermes-agent#158355 (Windows updater progress window)

---

### bayernjf/work-learn
⭐ **0** · `TypeScript` · [github.com/bayernjf/work-learn](https://github.com/bayernjf/work-learn)

Explore More: BayJF (bayjf.com) | Work Learn is a cross-agent personal English corpus learning system that turns conversations with Claude, ChatGPT, Hermes, OpenClaw, and other AI agents into reusable, reviewable learning material.

**Key capabilities:** Explore More: BayJF (bayjf.com) | Work Learn is a cross-agent personal English corpus learning system that turns convers

---

### Aimaghsoodi/lumynax-chat-hermes-3-llama31-8b-gguf
⭐ **0** · `Python` · [github.com/Aimaghsoodi/lumynax-chat-hermes-3-llama31-8b-gguf](https://github.com/Aimaghsoodi/lumynax-chat-hermes-3-llama31-8b-gguf)

Legacy LumynaX infusion pack for NousResearch/Hermes-3-Llama-3.1-8B. Outdated research artifact; not for production.

**Key capabilities:** Legacy LumynaX infusion pack for NousResearch/Hermes-3-Llama-3.1-8B. Outdated research artifact; not for production.

---

### pauravhp/finney
⭐ **0** · `Python` · [github.com/pauravhp/finney](https://github.com/pauravhp/finney)

An open-source finance agent for hackathon directors, built with isolated Hermes, Jev, Supabase and a shared web workspace.

**Key capabilities:** An open-source finance agent for hackathon directors, built with isolated Hermes, Jev, Supabase and a shared web workspa

---

### horelvis/personal-bots
⭐ **0** · [github.com/horelvis/personal-bots](https://github.com/horelvis/personal-bots)

A team of Hermes agents you chat with, each with its own screen on one Orgo computer. Composio apps, xAI voice and X research.

**Key capabilities:** A team of Hermes agents you chat with, each with its own screen on one Orgo computer. Composio apps, xAI voice and X res

---

### tk-shockwave/cc-switch
⭐ **0** · `Rust` · [github.com/tk-shockwave/cc-switch](https://github.com/tk-shockwave/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### ansonTGN/cc-switch
⭐ **0** · `Rust` · [github.com/ansonTGN/cc-switch](https://github.com/ansonTGN/cc-switch)

A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Only official website: ccswitch.io

**Key capabilities:** A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Grok Build & Hermes Agent. Onl

---

### Zacaria/hermes-metrics
⭐ **0** · `Python` · [github.com/Zacaria/hermes-metrics](https://github.com/Zacaria/hermes-metrics)

Consommation: a token-usage and KPI tab for the Hermes Agent dashboard and desktop app

**Key capabilities:** Consommation: a token-usage and KPI tab for the Hermes Agent dashboard and desktop app

---

### 0t2/hermes-talaria-focus
⭐ **0** · `Python` · [github.com/0t2/hermes-talaria-focus](https://github.com/0t2/hermes-talaria-focus)

Talaria Focus: a Hermes Agent plugin that brings your agents' questions into the chat where you ordered the work, and writes your answer back

**Key capabilities:** Talaria Focus: a Hermes Agent plugin that brings your agents' questions into the chat where you ordered the work, and wr

---

### theBigGavin/OpenHermesLink
⭐ **0** · `Python` · [github.com/theBigGavin/OpenHermesLink](https://github.com/theBigGavin/OpenHermesLink)

Open-source, self-hosted multi-client chat + gateway for Hermes Agent nodes (Android Compose / macOS SwiftUI / Python gateway). Channel-first: nodes dial OUT, zero inbound ports.

**Key capabilities:** ai-agent, aiohttp, android, chat, compose, hermes-agent, macos, postgres

---

### syksu/hermes-agent-own
⭐ **0** · `Python` · [github.com/syksu/hermes-agent-own](https://github.com/syksu/hermes-agent-own)

Self-maintained Hermes Agent 0.20.0 Linux x86_64 server build (based on NousResearch/hermes-agent v2026.8.3, MIT)

**Key capabilities:** Self-maintained Hermes Agent 0.20.0 Linux x86_64 server build (based on NousResearch/hermes-agent v2026.8.3, MIT)

---

### mrbeandev/hermes-widgets
⭐ **0** · [github.com/mrbeandev/hermes-widgets](https://github.com/mrbeandev/hermes-widgets)

A widget dashboard for Hermes Agent: a blank canvas that you and your agents fill

**Key capabilities:** A widget dashboard for Hermes Agent: a blank canvas that you and your agents fill

---

### Glittering/hermes-person
⭐ **0** · `Python` · [github.com/Glittering/hermes-person](https://github.com/Glittering/hermes-person)

A 2D companion front-end for Hermes Agent — talk by text or push-to-talk voice while she reacts with expressions and actions. Web + always-on-top Electron window + Hermes Dashboard plugin.

**Key capabilities:** 2d-avatar, ai-companion, desktop-pet, electron, fastapi, hermes, hermes-agent, text-to-speech

---


## 🧠 Memory & Knowledge

Persistent memory and knowledge management for autonomous agents.

### electricsheephq/lcm-x
⭐ **873** · `Python` · [github.com/electricsheephq/lcm-x](https://github.com/electricsheephq/lcm-x)

LCM-X - Lossless Context Memory eXtension

**Key capabilities:** context-engine, hermes-agent, llm-memory, lossless-context

---

### ashutoshsinghpr7/wikiskill
⭐ **295** · `Python` · [github.com/ashutoshsinghpr7/wikiskill](https://github.com/ashutoshsinghpr7/wikiskill)

WikiSkill (arXiv:2608.27454) for Hermes Agent - self-evolving agent skills via a persistent knowledge wiki. Faithful Algorithm 1 implementation with real agent runs, isolated skill gating, and a documented live run log.

**Key capabilities:** agent-skills, agents, ai-agents, arxiv, hermes-agent, llm, llm-agents, persistent-knowledge

---

### Bergschloss/Refine-Cycle-for-Hermes-Agent
⭐ **46** · `Python` · [github.com/Bergschloss/Refine-Cycle-for-Hermes-Agent](https://github.com/Bergschloss/Refine-Cycle-for-Hermes-Agent)

Self-improvement loop for Hermes Agent: reads its own trajectory, proposes and applies the smallest skill/memory edit (create/patch), journaled with rollback. /refine command, refine_run tool, on_session_end hook.

**Key capabilities:** Self-improvement loop for Hermes Agent: reads its own trajectory, proposes and applies the smallest skill/memory edit (c

---

### hsuanshao/TeamAgentMemory
⭐ **39** · `Rust` · [github.com/hsuanshao/TeamAgentMemory](https://github.com/hsuanshao/TeamAgentMemory)

Self-hosted memory service for AI agents that work in teams, written in Rust: layered L0→L3 memory, async LLM distillation, hybrid BM25 + vector recall, and department/team/member isolation. SQLite or Postgres, any OpenAI-compatible LLM.

**Maintainer:** hsuanshao
**Topics:** agent-memory, ai, ai-agent-memory, ai-agents, claude-code, claude-code-plugin, codex, docker, hermes-agent, llm
**Status:** Active · **Last push:** 2026-11-13

---

### gymaira1990-jpg/Mnemosyne-OS
⭐ **31** · `Python` · [github.com/gymaira1990-jpg/Mnemosyne-OS](https://github.com/gymaira1990-jpg/Mnemosyne-OS)

🏛️ Memory OS for AI agents - every conversation becomes a catalog card (archive no · entities · evidence · trace back to the transcript). Four-channel recall, server-side butler, daily diary. Self-hosted. / 认知型记忆操作系统 · 长期记忆 · 自托管

**Maintainer:** gymaira1990-jpg
**Topics:** ai-agent, ai-memory, cognitive-architecture, cognitive-memory, diary, evaluation, fastapi, hermes-agent, human-in-the-loop, knowledge-graph
**Status:** Active · **Last push:** 2026-12-01

---

### zapabob/hermes-agent-windows
⭐ **26** · `Python` · [github.com/zapabob/hermes-agent-windows](https://github.com/zapabob/hermes-agent-windows)

Independent Windows-native downstream implementing Hermes Agent contracts- agent runtime, IDE-class Git workspace, local LLMs, memory, browser automation, security, voice, VR/Unity and native recovery.

**Key capabilities:** ai-agent, desktop-agent, llama-cpp, llm, local-ai, local-llm, nvidia, unity

---

### dp-pcs/ogp
⭐ **24** · `TypeScript` · [github.com/dp-pcs/ogp](https://github.com/dp-pcs/ogp)

Open Gateway Protocol - federation daemon for AI agent gateways. Cryptographically signed peer-to-peer messaging across OpenClaw, Hermes, and standalone deployments.

**Key capabilities:** Open Gateway Protocol - federation daemon for AI agent gateways. Cryptographically signed peer-to-peer messaging across 

---

### CarlWangChina/zhigui-openclaw-ui-second-brain-skill
⭐ **23** · `JavaScript` · [github.com/CarlWangChina/zhigui-openclaw-ui-second-brain-skill](https://github.com/CarlWangChina/zhigui-openclaw-ui-second-brain-skill)

An advanced, UI-powered AI second brain Agent Skill for OpenClaw, Hermes Agent, WorkBuddy, TRAE, and QClaw. ZhiGui uses long-term memory to help you make better decisions, automatically plan tomorrow, resolve conflicting notes, and deliver each day's plan through your existing agent channels.

**Key capabilities:** agent-skills, ai-memory, daily-planner, hermes-agent, hermes-agent-skill, interactive-ai-planning, long-term-memory, openclaw

---

### magnus919/hermes-cashew
⭐ **19** · `Python` · [github.com/magnus919/hermes-cashew](https://github.com/magnus919/hermes-cashew)

Memory provider for Hermes Agent to work with rajkripal/cashew

**Key capabilities:** Memory provider for Hermes Agent to work with rajkripal/cashew

---

### btnalit/Hermes-Memory-OS
⭐ **17** · `Python` · [github.com/btnalit/Hermes-Memory-OS](https://github.com/btnalit/Hermes-Memory-OS)

An engineering-focused Agent OS runtime for Hermes Agent. Features dual-engine memory (SQLite + Flat files), deterministic state machine locks to prevent model drift, and temporal-decay weighted retrieval for long-term autonomous operations.

**Key capabilities:** autonomous-agents, hermes-agent-plugin, llm-memory, long-term-memory, state-machine

---

### sagarbehere/working-memory-system
⭐ **15** · `Python` · [github.com/sagarbehere/working-memory-system](https://github.com/sagarbehere/working-memory-system)

Personal working-memory system on Hermes Agent: capture thoughts in plain language, the agent files, retrieves, and reminds you - git-versioned, self-hosted.

**Key capabilities:** Personal working-memory system on Hermes Agent: capture thoughts in plain language, the agent files, retrieves, and remi

---

### mistrysiddh/hermes-brain-template
⭐ **12** · `Python` · [github.com/mistrysiddh/hermes-brain-template](https://github.com/mistrysiddh/hermes-brain-template)

Obsidian second-brain vault template for a Hermes AI agent - session archive + memory review pipeline, Kanban boards, templates, Canvas pipeline map, Dataview queries, and cross-platform (Windows/Linux/macOS) install scripts.

**Key capabilities:** ai-agent, ai-memory, automation, dataview, hermes, kanban, knowledge-management, llm-memory

---

### Neo-Isshin/actanara
⭐ **11** · `Python` · [github.com/Neo-Isshin/actanara](https://github.com/Neo-Isshin/actanara)

Local-first memory and work graph for AI agents - turn Codex, Claude Code, Gemini CLI, OpenClaw, and Hermes sessions into reports, tasks, and searchable knowledge.

**Key capabilities:** agent-memory, ai-agents, claude-code, developer-tools, gemini-cli, knowledge-management, local-first, openai-codex

---

### PabloTheThinker/hermespace
⭐ **10** · `Python` · [github.com/PabloTheThinker/hermespace](https://github.com/PabloTheThinker/hermespace)

Pocket workbench for Hermes Agent - limited FOA desk, dual decode, skills+MEMORY fabric, neural FOA. Not J-space. Not a second runtime.

**Key capabilities:** agentskills, ai-agents, cognitive-architecture, hermes-agent, llm, open-source, python, workbench

---

### Shizoqua/hermes-scout
⭐ **9** · `Python` · [github.com/Shizoqua/hermes-scout](https://github.com/Shizoqua/hermes-scout)

Semantic and keyword search over your local files, for Hermes Agent and the command line

**Key capabilities:** embeddings, hermes-agent, hybrid-search, local-first, ollama, python, rag, retrieval

---

### yonro/hermes-xmemo-plugin
⭐ **8** · `Python` · [github.com/yonro/hermes-xmemo-plugin](https://github.com/yonro/hermes-xmemo-plugin)

XMemo memory provider for Hermes Agent - durable cross-session AI memory with semantic search

**Maintainer:** yonro
**Topics:** agent-memory, ai-memory, hermes-agent, hermes-plugin, memory-provider, xmemo
**Status:** Active · **Last push:** 2026-10-19

---

### j5onrf/py-agent
⭐ **7** · `Python` · [github.com/j5onrf/py-agent](https://github.com/j5onrf/py-agent)

∿ Py-Agent · Local-First & Private CLI Harness with Pi, Claude, and Hermes profiles, llama.cpp backend, and in-memory NOOA IPython Kernel.

**Key capabilities:** ai-agent, arch-linux, autonomous-agents, cli, code-assistant, coding-agent, developer-tools, gguf

---

### iskandarsulaili/hermes-ultimate-coding
⭐ **7** · `Python` · [github.com/iskandarsulaili/hermes-ultimate-coding](https://github.com/iskandarsulaili/hermes-ultimate-coding)

Ultimate vibe coding plugins for Hermes AI agent - Effect-ts, LSP, Semble code search & Graphify knowledge graph + t/s status bar. 23 tools, 5 plugins, stdlib core.

**Key capabilities:** agentic, ai-coding-agent, code-intelligence, code-search, dependency-graph, effect-ts, functional-programming, hermes-agent

---

### Natsummerance/skills
⭐ **7** · `Python` · [github.com/Natsummerance/skills](https://github.com/Natsummerance/skills)

AI Agent 技能集合：书籍蒸馏技能库（24本书，85个skills；cangjie-skill流水线试点）+ 项目理解/信息改写/开发UX/小红书发布 + Hermes 运维。兼容 Codex/Claude Code/Hermes

**Key capabilities:** academic-writing, agent-skills, ai-agents, claude-code, codex, hermes-agent, knowledge-management, social-media-automation

---

### agentmemoir/clio
⭐ **6** · `Rust` · [github.com/agentmemoir/clio](https://github.com/agentmemoir/clio)

Governed long-term memory for AI coding agents. A local-first MCP memory server in Rust: admission before storage, facts kept apart from inferences, and every record tied to the interval when it was true. Works with Claude Code, Codex, Cursor, OpenCode, GitHub Copilot, Antigravity and Hermes.

**Maintainer:** agentmemoir
**Topics:** agent-memory, ai-agents, ai-memory, claude-code, codex, coding-agents, cursor, github-copilot, llm-memory, local-first
**Status:** Active · **Last push:** 2026-12-04

---

### FreeMark/resonant-lattice-memory
⭐ **5** · `Python` · [github.com/FreeMark/resonant-lattice-memory](https://github.com/FreeMark/resonant-lattice-memory)

Reverse engineered my brain, made it work with hermes-agent, also grok coding agent. More to come, have your ai set it up for itself.

**Key capabilities:** Reverse engineered my brain, made it work with hermes-agent, also grok coding agent. More to come, have your ai set it u

---

### liwangcc/hermes-optimization
⭐ **4** · `Python` · [github.com/liwangcc/hermes-optimization](https://github.com/liwangcc/hermes-optimization)

How I optimize my Hermes Agent: local bge-m3 semantic memory + hybrid retrieval, lean workflow skills, config patterns, with a reproducible Chinese eval.

**Maintainer:** liwangcc
**Topics:** agent, bge-m3, chinese, hermes, hermes-agent, llm, retrieval, semantic-memory
**Status:** Active · **Last push:** 2026-11-28

---

### Abderrahm7167/hermes-ui
⭐ **4** · [github.com/Abderrahm7167/hermes-ui](https://github.com/Abderrahm7167/hermes-ui)

Control Hermes Agent with a single-file React UI for chat, file browsing, skill management, logs, and memory inspection

**Key capabilities:** ai, ai-assistant, ai-workspace, chat-ui, claude, e2e-encryption, fastapi, glassmorphism

---

### Overpress-Media/cobrain-plugin
⭐ **3** · `Text` · [github.com/Overpress-Media/cobrain-plugin](https://github.com/Overpress-Media/cobrain-plugin)

Cobrain plugin: one Markdown memory for Claude Code, Cursor, Grok Bot, Hermes Agent and Gemini CLI (remote MCP + skill).

**Maintainer:** Overpress-Media
**Topics:** ai-memory, claude-code-plugin, gemini-cli-extension, hermes-agent, markdown, mcp, mcp-server, memory
**Status:** Active · **Last push:** 2026-11-17

---

### TechNickAI/hermes-config
⭐ **3** · `Python` · [github.com/TechNickAI/hermes-config](https://github.com/TechNickAI/hermes-config)

Shareable config for the Hermes agent - templates, plugins, knowledge, and a guided migration from OpenClaw.

**Key capabilities:** Shareable config for the Hermes agent - templates, plugins, knowledge, and a guided migration from OpenClaw.

---

### SeerBench/hermes-multiuser-web-service
⭐ **3** · `Python` · [github.com/SeerBench/hermes-multiuser-web-service](https://github.com/SeerBench/hermes-multiuser-web-service)

Multi-user web chat service built on top of NousResearch/hermes-agent. Per-user accounts, API keys, quota, isolated memory/sessions, sandboxed file tools.

**Key capabilities:** Multi-user web chat service built on top of NousResearch/hermes-agent. Per-user accounts, API keys, quota, isolated memo

---

### sheldon904/hermes-hybrid-memory
⭐ **3** · `Python` · [github.com/sheldon904/hermes-hybrid-memory](https://github.com/sheldon904/hermes-hybrid-memory)

Graph + vector + holographic memory for AI agents: one SQLite store, a Hofstadter-inspired analogy slot, emergent chunking, and usage-driven forgetting. A MemoryProvider plugin for NousResearch/hermes-agent.

**Key capabilities:** agent-memory, ai-agents, embeddings, hermes-agent, hofstadter, knowledge-graph, llm, memory

---

### HongguangLi/agenttap
⭐ **3** · `JavaScript` · [github.com/HongguangLi/agenttap](https://github.com/HongguangLi/agenttap)

AgentTap - tap into your coding agents' LLM traffic. Agent-native, local-first observability in one process: capture (OTLP ingest + built-in LLM tracing proxy), SQLite storage, and a Langfuse-style dashboard for Claude Code, Codex, OpenClaw, opencode, Hermes, pi. Zero containers.

**Key capabilities:** agent, claude-code, llm, local-first, observability, opentelemetry, otlp, sqlite

---

### adityasasidhar/zero-hermes
⭐ **3** · `Python` · [github.com/adityasasidhar/zero-hermes](https://github.com/adityasasidhar/zero-hermes)

From-scratch Rust reimplementation of the Hermes Agent core - agent loop, Telegram gateway, cron, skills, SQLite memory. Inspired by ZeroClaw.

**Key capabilities:** From-scratch Rust reimplementation of the Hermes Agent core - agent loop, Telegram gateway, cron, skills, SQLite memory.

---

### hitly-net/hitly
⭐ **3** · `TypeScript` · [github.com/hitly-net/hitly](https://github.com/hitly-net/hitly)

Human-in-the-loop approval inbox for any agent (Open source, Mastra, Hermes, HTTP, LangGraph, and Temporal)

**Key capabilities:** Human-in-the-loop approval inbox for any agent (Open source, Mastra, Hermes, HTTP, LangGraph, and Temporal)

---

### kuwosaad/titan-pi-memory
⭐ **2** · `Python` · [github.com/kuwosaad/titan-pi-memory](https://github.com/kuwosaad/titan-pi-memory)

Local-first multi-agent memory for coding agents: Pi, Codex, Claude Code, OpenCode, Grok, and Hermes Agent

**Maintainer:** kuwosaad
**Topics:** agent-memory, ai-agents, claude-code, codex, coding-agents, llm-memory, local-first, long-term-memory, mcp, semantic-search
**Status:** Active · **Last push:** 2026-12-03

---

### Mohamedhasbini/hermes
⭐ **2** · `Python` · [github.com/Mohamedhasbini/hermes](https://github.com/Mohamedhasbini/hermes)

Self-improving AI agent: streaming tool-calling loop, persistent SQLite+FTS5 memory, and a skill library it writes and refines itself. Core-MVP reimplementation of NousResearch/hermes-agent.

**Key capabilities:** Self-improving AI agent: streaming tool-calling loop, persistent SQLite+FTS5 memory, and a skill library it writes and r

---

### l1lchucky/chronalyn
⭐ **2** · `Python` · [github.com/l1lchucky/chronalyn](https://github.com/l1lchucky/chronalyn)

Strict memory routing for Hermes Agent-Hindsight for automatic memory, Mnemosyne for verified checkpoints, bounded fallback, durable retries, and coordinated deletion.

**Key capabilities:** Strict memory routing for Hermes Agent-Hindsight for automatic memory, Mnemosyne for verified checkpoints, bounded fallb

---

### CardSorting/LUMI-JOY
⭐ **2** · `TypeScript` · [github.com/CardSorting/LUMI-JOY](https://github.com/CardSorting/LUMI-JOY)

An ultra-fast AI assistant for TypeScript that never freezes, lets you instantly undo any mistake in 1 second, and is dead simple to customize with drag-and-drop

**Key capabilities:** ai-agent, ai-agent-skills, ai-agent-tools, ai-agents, autonomous-agents-, autonomous-agents-system, claude, claude-ai

---

### juev/memcue
⭐ **2** · `Go` · [github.com/juev/memcue](https://github.com/juev/memcue)

Long-term memory for Claude Code and Hermes Agent: atomic facts in SQLite, recalled by words before each prompt, extracted from sessions

**Key capabilities:** Long-term memory for Claude Code and Hermes Agent: atomic facts in SQLite, recalled by words before each prompt, extract

---

### icebearresearch/hermes-research-library
⭐ **2** · `Python` · [github.com/icebearresearch/hermes-research-library](https://github.com/icebearresearch/hermes-research-library)

A Hermes Agent plugin for arXiv research, local paper libraries, PDF summaries, and page-cited question answering.

**Key capabilities:** A Hermes Agent plugin for arXiv research, local paper libraries, PDF summaries, and page-cited question answering.

---

### rhtevan/agentfs
⭐ **2** · `HTML` · [github.com/rhtevan/agentfs](https://github.com/rhtevan/agentfs)

Shared agent scaffolding with skills, knowledge bundles, and cross-agent context for AI agents (Goose, Hermes, Claude Code, etc.)

**Key capabilities:** Shared agent scaffolding with skills, knowledge bundles, and cross-agent context for AI agents (Goose, Hermes, Claude Co

---

### Tuxbull-Open-Source/kube.hermes_setup_v1
⭐ **2** · `Python` · [github.com/Tuxbull-Open-Source/kube.hermes_setup_v1](https://github.com/Tuxbull-Open-Source/kube.hermes_setup_v1)

Kubernetes installer for Hermes Agent 1.x with persistent storage, native login and OIDC SSO.

**Key capabilities:** agentic-ai, kubernetes-deployment, learning, poc

---

### knowall-ai/hermes-reverie
⭐ **1** · `Python` · [github.com/knowall-ai/hermes-reverie](https://github.com/knowall-ai/hermes-reverie)

Reverie - graph memory that dreams. Hermes Agent memory provider: a Neo4j knowledge graph recalled every turn, hybrid semantic search, nightly Dreaming; thin client of mcp-reverie.

**Maintainer:** knowall-ai
**Topics:** ai-agents, hermes-agent, knowledge-graph, mcp, memory, neo4j
**Status:** Active · **Last push:** 2026-11-06

---

### albidev/bdh-hermes-bridge
⭐ **1** · `Python` · [github.com/albidev/bdh-hermes-bridge](https://github.com/albidev/bdh-hermes-bridge)

Bidirectional plugin bridging Hermes Agent sessions with BDH Graph Harness - real-time knowledge flow between AI assistant and neural knowledge graph

**Key capabilities:** ai, ai-agent, ai-assistant, ai-memory, biologically-plausible, cognitive-science, graph-database, hebbian-learning

---

### 147193735/codegraph-jianShaoYoken-
⭐ **1** · `C` · [github.com/147193735/codegraph-jianShaoYoken-](https://github.com/147193735/codegraph-jianShaoYoken-)

Pre-indexed code knowledge graph for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, and Hermes Agent - fewer tokens, fewer tool calls, 100% local

**Key capabilities:** Pre-indexed code knowledge graph for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, and Hermes Agent - ---

### DXX5678/codegraph
⭐ **1** · `C` · [github.com/DXX5678/codegraph](https://github.com/DXX5678/codegraph)

Pre-indexed code knowledge graph for Claude Code, Codex, Cursor, OpenCode, and Hermes Agent - fewer tokens, fewer tool calls, 100% local

**Key capabilities:** Pre-indexed code knowledge graph for Claude Code, Codex, Cursor, OpenCode, and Hermes Agent - fewer tokens, fewer tool c

---

### Shivansh1146/NMG-Forge2-Qualifier-
⭐ **1** · `Blade` · [github.com/Shivansh1146/NMG-Forge2-Qualifier-](https://github.com/Shivansh1146/NMG-Forge2-Qualifier-)

A full-stack, AI-engineered Kanban board built for the NMG Forge 2 Qualifier. Features a Laravel REST API, React UI, HTML5 drag-and-drop, and dual-agent architecture (Hermes + OpenClaw).

**Key capabilities:** ai-agents, github-actions, kanban-board, laravel, nmg-forge, react, sqlite, vite

---

### jisuren/hermes-memory-stack
⭐ **1** · `Shell` · [github.com/jisuren/hermes-memory-stack](https://github.com/jisuren/hermes-memory-stack)

Hermes Agent Memory Stack - Honcho + OpenViking setup guide. Modular, anonymized, AI-readable.

**Key capabilities:** Hermes Agent Memory Stack - Honcho + OpenViking setup guide. Modular, anonymized, AI-readable.

---

### mgoldey/attestation
⭐ **1** · `Python` · [github.com/mgoldey/attestation](https://github.com/mgoldey/attestation)

Auditable research provenance as local-first MCP tools. The claim checker, paper feed, knowledge graph and symbolic math assume nothing about your field - any results JSON or CSV works, from any instrument. The experiment ledger adds W&B/MLflow/Sacred/DVC/Hydra for computational work. Nothing leaves the machine.

**Key capabilities:** dvc, experiment-tracking, feeds, hermes, knowledge-base, local-first, mcp, mcp-server

---

### P2ppyJack/journey-starmap
⭐ **1** · `Shell` · [github.com/P2ppyJack/journey-starmap](https://github.com/P2ppyJack/journey-starmap)

Journey star-map feature for Hermes: memory-provider nodes, provenance drill-down, search/filter, /recall, cross-profile consolidation. Patch set + docs mirroring PR #70309 (NousResearch/hermes-agent).

**Key capabilities:** Journey star-map feature for Hermes: memory-provider nodes, provenance drill-down, search/filter, /recall, cross-profile

---

### jerryliu816/hermes-home
⭐ **1** · `Python` · [github.com/jerryliu816/hermes-home](https://github.com/jerryliu816/hermes-home)

A persistent semantic memory of what happens around a house, sitting between Home Assistant and the Hermes Agent

**Key capabilities:** A persistent semantic memory of what happens around a house, sitting between Home Assistant and the Hermes Agent

---

### ariuser5/hermes-affect
⭐ **1** · `Python` · [github.com/ariuser5/hermes-affect](https://github.com/ariuser5/hermes-affect)

A Hermes Agent plugin for session-scoped moods, relationships, social influence, conflict, and personality-driven behavior without storing temporary affect as permanent memory.

**Key capabilities:** A Hermes Agent plugin for session-scoped moods, relationships, social influence, conflict, and personality-driven behavi

---

### xiaoliu202/Hermes-Research-Mentor
⭐ **1** · `Shell` · [github.com/xiaoliu202/Hermes-Research-Mentor](https://github.com/xiaoliu202/Hermes-Research-Mentor)

A forked & customized Hermes Agent profile for postgraduate academic research. Non-commercial research mentor, supports literature retrieval, paper analysis and academic writing assistance.

**Key capabilities:** A forked & customized Hermes Agent profile for postgraduate academic research. Non-commercial research mentor, supports 

---

### Franzferdinan51/duckbot-rag-memory
⭐ **1** · `Python` · [github.com/Franzferdinan51/duckbot-rag-memory](https://github.com/Franzferdinan51/duckbot-rag-memory)

Persistent RAG + memory system for OpenClaw and Hermes Agent. CoALA 4-tier, hybrid retrieval, pluggable embeddings (OpenAI/MiniMax/LM Studio/local).

**Key capabilities:** Persistent RAG + memory system for OpenClaw and Hermes Agent. CoALA 4-tier, hybrid retrieval, pluggable embeddings (Open

---

### samuel-1-avson/CipherVault
⭐ **1** · `Rust` · [github.com/samuel-1-avson/CipherVault](https://github.com/samuel-1-avson/CipherVault)

Client-side encrypted secret vaulting in Rust: FastCDC chunking, XChaCha20-Poly1305, operator-fleet replication with proof-of-storage, CipherChain anchoring, and M-of-N guardian recovery - plus a leak-guarding Hermes Agent plugin.

**Key capabilities:** Client-side encrypted secret vaulting in Rust: FastCDC chunking, XChaCha20-Poly1305, operator-fleet replication with pro

---

### IVRZ-da/agentiker-fts5-memory
⭐ **1** · `Python` · [github.com/IVRZ-da/agentiker-fts5-memory](https://github.com/IVRZ-da/agentiker-fts5-memory)

Hermes Agent memory provider: SQLite FTS5/BM25, zero LLM calls on write and read, deterministic exact-fact recall

**Key capabilities:** bm25, fts5, hermes-agent, hermes-plugin, llm-agent, memory, python, sqlite

---

### vatagaapps/hermes-drive
⭐ **1** · `Python` · [github.com/vatagaapps/hermes-drive](https://github.com/vatagaapps/hermes-drive)

Desktop client for Hermes Agent storage. Mount remote drives, browse folders, and transfer files.

**Key capabilities:** Desktop client for Hermes Agent storage. Mount remote drives, browse folders, and transfer files.

---

### AigentxResearch/aigentx-memory
⭐ **1** · `Python` · [github.com/AigentxResearch/aigentx-memory](https://github.com/AigentxResearch/aigentx-memory)

Local-first memory for Hermes Agent. Smart capture, explainable recall and reversible settings in SQLite. No extra model calls.

**Key capabilities:** agent-memory, fts5, hermes-agent, hermes-plugin, local-first, python, sqlite

---

### Krill113/symbiosis-brain
⭐ **1** · `Python` · [github.com/Krill113/symbiosis-brain](https://github.com/Krill113/symbiosis-brain)

Turn your AI agent into a personal assistant that gets to know you and your projects. Symbiosis Brain connects lessons across projects, helps avoid repeated mistakes, and learns to simplify routines. Less explaining, more getting done. Local MCP memory for Claude Code, OpenCode, Codex and Hermes Agent (experimental). Your knowledge stays yours.

**Key capabilities:** agent-memory, ai-memory, claude-code, knowledge-graph, markdown, mcp, mcp-server, obsidian

---

### wakbijok/dm-lite
⭐ **0** · `Text` · [github.com/wakbijok/dm-lite](https://github.com/wakbijok/dm-lite)

Moved to Ost-in-Edhil/dm-lite. This repository only mirrors signed releases for older dmem upgrade builds.

**Maintainer:** wakbijok
**Status:** Active · **Last push:** 2026-11-23

---

### MNDL-27/hermes-brain
⭐ **0** · `Python` · [github.com/MNDL-27/hermes-brain](https://github.com/MNDL-27/hermes-brain)

Long-term memory for Hermes agents via 7 structured Notion databases. Heuristic auto-capture, 5 tool schemas, secret redaction, schema-repair CLI.

**Maintainer:** MNDL-27
**Topics:** agent-memory, hermes, hermes-agent, llm-tools, long-term-memory, memory-persistence, memory-provider, notion, notion-api
**Status:** Active · **Last push:** 2026-11-30

---

### stennyc/filemem
⭐ **0** · `Python` · [github.com/stennyc/filemem](https://github.com/stennyc/filemem)

File-based memory provider plugin for Hermes Agent - zero-dependency, local-first L0-L2 tiered memory with keyword-overlap search, auto-extract/retrieve, offline consolidation, and cross-device shared pool

**Maintainer:** stennyc
**Topics:** agent, context, file-based, hermes-agent, llm, memory, plugin, semantic-search, zero-dependency
**Status:** Active · **Last push:** 2026-11-24

---

### thedotmack/claude-mem
⭐ **82,700** · `TypeScript` · [github.com/thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)

Persistent context across sessions for every agent. Captures everything your agent does - files, conversations, decisions - and makes it retrievable. Works with Hermes, Claude Code, Codex, and other agents.

**Key capabilities:** Cross-agent memory, persistent context, automatic capture, retrieval across sessions 
**Related:** [Knowledge Architecture →](/hermes/knowledge)

---

### garrytan/gbrain
⭐ **22,991** · `Python` · [github.com/garrytan/gbrain](https://github.com/garrytan/gbrain)

Garry's Opinionated OpenClaw/Hermes Agent Brain. Persistent organizational memory with file indexing, semantic search, and knowledge consolidation. 729+ indexed files in our deployment.

**Maintainer:** Garry Tan (Y Combinator) 
**Key capabilities:** File indexing, semantic search, pglite database, 768d embeddings, Dream Cycle consolidation 
**Related:** [Knowledge Architecture →](/hermes/knowledge) · [Setup Guide →](/hermes/setup)

---

### EverMind-AI/EverOS
⭐ **7,528** · `Python` · [github.com/EverMind-AI/EverOS](https://github.com/EverMind-AI/EverOS)

Self-evolving memory across Agent and platform. The one portable memory layer for every agent - works across Hermes, Claude, GPT, and custom agents.

**Key capabilities:** Self-evolving memory, cross-platform portability, automatic learning 
**Related:** [Memory Stack →](/hermes/knowledge)

---

### codejunkie99/agentic-stack
⭐ **2,112** · `Python` · [github.com/codejunkie99/agentic-stack](https://github.com/codejunkie99/agentic-stack)

One brain, many harnesses. Portable `.agent/` folder (memory + skills + config) that works across Hermes, Claude Code, Codex, and other agents.

**Key capabilities:** Portable agent configuration, cross-platform memory, unified skill system

---

### mnemosyne-oss/mnemosyne
⭐ **1,358** · `Python` · [github.com/mnemosyne-oss/mnemosyne](https://github.com/mnemosyne-oss/mnemosyne)

The Zero-Dependency, Sub-Millisecond AI Memory System for Hermes Agents and Everyone Else. Production-grade local memory with zero external dependencies - battle-tested across agents, AI, ML, and Nous Research workflows.

**Key capabilities:** Zero dependencies, sub-ms retrieval, local-first, Hermes-native, agents/AI/ML ecosystem

---

### tommy0103/obelisk
⭐ **950** · `JavaScript` · [github.com/tommy0103/obelisk](https://github.com/tommy0103/obelisk)

Indexes your local coding-agent history into one SQLite database and serves it to two audiences: agents query it through an `obelisk` CLI plus a skill that teaches them to search their own past sessions, and humans browse it through an Electron app with session, memory, and usage views. Watches the provider directories of Hermes Agent, Claude Code, Codex, Copilot, Kiro, Kimi Code, OpenCode, Pi, and more, turning scattered JSONL transcripts into sub-millisecond `search()` and `sql()` calls.

**Maintainer:** tommy0103 · **License:** AGPL-3.0 · **Homepage:** [obelisk.antinomie.org](https://obelisk.antinomie.org)
**Key capabilities:** Session-history indexing across 12+ coding agents, local SQLite store at `~/.obelisk/obelisk.sqlite`, agent-driven JS query layer, subagent and workflow outcome search, desktop browser app, weekly recap cards
**Related:** [Memory Stack →](/hermes/knowledge) · [Knowledge Architecture →](/hermes/knowledge)

---

### MemTensor/memmy-agent
⭐ **652** · `TypeScript` · [github.com/MemTensor/memmy-agent](https://github.com/MemTensor/memmy-agent)

🍙 A personal AI agent & local memory hub for all AI agents, gives every AI one shared, fully controlled memory and persistent context - all AI remember the same you. Now supports Claude Code, Codex, OpenClaw and Hermes Agent etc.

**Maintainer:** MemTensor 
**Topics:** agent, agentic-ai, ai, ai-agents, chatgpt, claude-code, cli, codex 

---

### Ikalus1988/MisakaNet
⭐ **543** · `Python` · [github.com/Ikalus1988/MisakaNet](https://github.com/Ikalus1988/MisakaNet)

Git-backed failure memory for coding agents. Every debugging lesson is a Markdown file graded by evidence level, so an agent retrieves a fix somebody already verified instead of re-debugging the same failure. 500+ lessons across Docker, MCP, CI, network, WSL, Windows and RAG. Apache-2.0.

**Maintainer:** Ikalus1988 · **Homepage:** [misakanet.org](https://misakanet.org)
**Key capabilities:** Failure-recovery knowledge base, E0-E4 evidence grading, 8-tool MCP server at misakanet.org/mcp, BM25 retrieval with optional semantic fallback, installer support for Hermes, Claude Code, Codex, OpenClaw and Cursor
**Related:** [Memory Stack →](/hermes/knowledge) · [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### AVIDS2/memorix
⭐ **519** · `TypeScript` · [github.com/AVIDS2/memorix](https://github.com/AVIDS2/memorix)

Open-source cross-agent memory layer for coding agents via MCP. Compatible with Claude Code, Codex, Cursor, Windsurf, Gemini CLI, Antigravity, OpenClaw, Hermes Agent, Oh-my-Pi, Pi, Copilot, Kiro, OpenCode, and Trae. Local-first, Apache-2.0 licensed.

**Key capabilities:** Cross-agent memory, MCP-native server, local-first sessions, 14+ agent compatibility, TypeScript SDK
**Related:** [MCP & Integrations →](#mcp-integrations) · [Memory Stack →](/hermes/knowledge)

---

### chandra447/pi-hermes-memory
⭐ **502** · `TypeScript` · [github.com/chandra447/pi-hermes-memory](https://github.com/chandra447/pi-hermes-memory)

Hermes-style persistent memory and learning loop for Pi coding agent

**Key capabilities:** context-engineering, harness, harness-engineering, memory, pi

---

### 410979729/scope-recall-hermes
⭐ **442** · `Python` · [github.com/410979729/scope-recall-hermes](https://github.com/410979729/scope-recall-hermes)

Bounded local memory core with SQLite as the sole fact authority and rebuildable vector companions (LanceDB by default, sqlite-bruteforce fallback). Hermes, Codex, Claude Code, WorkBuddy and DeepSeek Harness attach to one shared store as entries, and each memory records which agent it came in through. Facts are drawn from accumulated evidence, and only the owner's explicit correction or confirmation changes one.

**Maintainer:** Scope Recall (PyPI package `hermes-scope-recall`, MIT) 
**Key capabilities:** Single SQLite store, source-backed recall, scope isolation, hybrid retrieval, owner-only fact correction, local management CLI (browse/search/history/correct/mute/delete), portable export with hashes, reproducible recall-quality benchmark 
**Related:** [Memory Stack →](/hermes/knowledge) · [Knowledge Architecture →](/hermes/knowledge)

---

### Signet-AI/signetai
⭐ **313** · `TypeScript` · [github.com/Signet-AI/signetai](https://github.com/Signet-AI/signetai)

Sync and store memories, transcripts, institutional knowledge, and secrets between all of your favorite harnesses and models.

**Key capabilities:** agent-memory, ai-memory, claude-code, codex, hermes-agent, hermes-agent-plugin, hermes-plugin, oh-my-pi

---

### CodeAbra/iai-personal-memory-engine
⭐ **307** · `Python` · [github.com/CodeAbra/iai-personal-memory-engine](https://github.com/CodeAbra/iai-personal-memory-engine)

MCP memory server for AI coding assistants. Works with Claude Code, Cursor, Codex, Gemini CLI, Cline, Continue, Cherry Studio, Zed, Hermes, OpenClaw, and any MCP client. Local, encrypted, verbatim recall. MIT.

**Maintainer:** CodeAbra
**Key capabilities:** Local encrypted memory, verbatim recall, MCP-native, cross-agent support, SQLite + vector DB hybrid
**Related:** [MCP & Integrations →](#mcp-integrations) · [Memory Stack →](/hermes/knowledge)

---

### syncable-dev/memtrace-public
⭐ **193** · `Rust` · [github.com/syncable-dev/memtrace-public](https://github.com/syncable-dev/memtrace-public)

Structural memory for AI coding agents. Bi-temporal graph, MCP-native, tracks code changes and relationships over time.

**Key capabilities:** Bi-temporal graph, code structure tracking, MCP-native interface

---

### yoloshii/ClawMem
⭐ **184** · `Python` · [github.com/yoloshii/ClawMem](https://github.com/yoloshii/ClawMem)

On-device memory layer for AI agents. Works with Claude Code, Hermes, and OpenClaw. Local-first, privacy-preserving memory.

**Key capabilities:** On-device memory, privacy-preserving, multi-agent support

---

### yantrikos/yantrikdb-hermes-plugin
⭐ **60** · `Python` · [github.com/yantrikos/yantrikdb-hermes-plugin](https://github.com/yantrikos/yantrikdb-hermes-plugin)

YantrikDB memory provider for Hermes Agent - self-maintaining database with automatic indexing and cleanup.

---

### prakrititz/relayBrain
github.com/prakrititz/relayBrain

Portable memory layer for AI agents - switch between Claude, Codex, Gemini, and Hermes without losing context.

---

### screenpipe/screenpipe
⭐ **19,319** · `Rust` · [github.com/screenpipe/screenpipe](https://github.com/screenpipe/screenpipe)

YC S26 - AI that knows what you've seen, said, or heard. Records everything you do and makes it searchable for agents. Hermes-compatible via API.

**Key capabilities:** Screen recording, audio capture, searchable history, agent context

---

### memcore-cloud
Self-evolving memory with cross-session context injection. Auto-injects relevant history into every Hermes turn. Used in our production deployment.

**Related:** [Memory Architecture →](/hermes/knowledge)

---

### Honcho
Peer memory and identity platform. Conversation continuity, semantic search, peer modeling. MCP-native integration with Hermes.

**Related:** [Knowledge Architecture →](/hermes/knowledge) · [MCP Integration →](/hermes/mcp)

---

### benclawbot/open-brain
⭐ **48** · `Python` · [github.com/benclawbot/open-brain](https://github.com/benclawbot/open-brain)

User-owned memory and continuity layer for coding agents that stores proven patterns and context.

**Maintainer:** benclawbot
**Topics:** agent-memory, ai-agents, coding-agents, fastapi, hermes, mcp, pgvector, postgresql, python, semantic-search 
**Status:** Active · **Last push:** 2026-11-22 

---

### conorbronsdon/agent-context-os
⭐ **36** · `Python` · [github.com/conorbronsdon/agent-context-os](https://github.com/conorbronsdon/agent-context-os)

Git-backed context and workflow layer for Claude Code, Codex, Hermes Agent and compatible harnesses.

**Maintainer:** conorbronsdon
**Topics:** agent-skills, agents, ai, ai-agents, ai-context, ai-memory, claude-code, codex, context-engineering, context-management, cursor, developer-tools, hermes-agent, knowledge-management, llm, memory-management, openclaw, prompt-engineering, second-brain, template 
**Status:** Active · **Last push:** 2026-11-17 

---

### cheats1314/cc-memory-arch
⭐ **1** · [github.com/cheats1314/cc-memory-arch](https://github.com/cheats1314/cc-memory-arch)

Three-tier memory architecture inspired by Hermes Agent - global memory → topic-level memory → project-level memory with hierarchical knowledge organization. Scalable memory design pattern for AI agents handling complex, multi-domain workflows with clear context boundaries and progressive knowledge refinement.

**Status:** Experimental 
**Key capabilities:** Three-tier memory, hierarchical architecture, global-topic-project model, context boundaries, memory design patterns

---

### MemTensor/MemOS
⭐ **9,901** · `Python` · [github.com/MemTensor/MemOS](https://github.com/MemTensor/MemOS)

Self-evolving memory operating system for LLM and AI agents - hybrid retrieval with cross-task memory persistence. Learn, recall, and adapt across sessions without manual memory management. Designed for Hermes, Claude, GPT, and autonomous agent workflows requiring continuous knowledge accumulation.

**Key capabilities:** Self-evolving memory, hybrid retrieval, cross-task persistence, automatic learning, agent-native memory OS 
**Related:** [Memory Stack →](/hermes/knowledge)

---

### stephenschoettler/hermes-lcm
⭐ **741** · `Python` · [github.com/stephenschoettler/hermes-lcm](https://github.com/stephenschoettler/hermes-lcm)

Lossless Context Management: DAG-based context engine that never loses a message - production-grade memory for Hermes Agent. Built on directed acyclic graph architecture that preserves every conversation turn with full provenance tracking, context branching, and deterministic replay. Eliminates context window truncation artifacts and enables infinite conversation depth through intelligent context graph traversal, making it the definitive solution for long-running Hermes Agent sessions requiring perfect message retention.

**Key capabilities:** DAG-based context, lossless message retention, production-grade memory, context branching, deterministic replay, infinite conversation depth, Hermes-native
**Related:** [Knowledge Architecture →](/hermes/knowledge) · [Memory Stack →](/hermes/knowledge)

---

### rohitg00/agentmemory
⭐ **23,165** · `Python` · [github.com/rohitg00/agentmemory](https://github.com/rohitg00/agentmemory)

The #1 persistent memory solution for AI coding agents. Drop-in memory layer for Hermes agents that prevents context loss across sessions with vector-backed recall - maintain perfect conversation continuity even across restarts. Production-grade memory persistence with sub-millisecond retrieval for autonomous agent workflows requiring flawless recall across unlimited sessions.

**Key capabilities:** Persistent memory, vector-backed recall, drop-in integration, context continuity, cross-session recall, Hermes-native
**Related:** [Memory Stack →](/hermes/knowledge)

---

### Bessouat40/RAGLight
⭐ **663** · `Python` · [github.com/Bessouat40/RAGLight](https://github.com/Bessouat40/RAGLight)

RAGLight - lightweight Retrieval-Augmented Generation implementation optimized for agent memory and knowledge retrieval. Provides a minimal, fast RAG pipeline that serves as a drop-in knowledge layer for autonomous agents needing efficient document indexing, semantic search, and context injection. Designed for low-latency agent workflows where traditional vector databases are overkill - perfect for Hermes Agent knowledge management in resource-constrained environments with sub-100ms retrieval over moderate document collections.

**Key capabilities:** RAG implementation, lightweight retrieval, agent memory, semantic search, document indexing, context injection, Hermes-compatible
**Related:** [Knowledge Architecture →](/hermes/knowledge) · [Memory Stack →](/hermes/knowledge)

---

### Sibyl-Labs/Sibyl-Memory
⭐ **84** · `Python` · [https://github.com/Sibyl-Labs/Sibyl-Memory](https://github.com/Sibyl-Labs/Sibyl-Memory)

Sibyl Memory Plugin for Hermes enables persistent memory across long time horizons, and enables relational context previously unavailable. Self-learning and auto-skill creation creates an agent that grows with you. Local SQLite, structured tiers, no vector DB. SDK, CLI, MCP server, Hermes plugin.


---

### itechmeat/open-second-brain
⭐ **71** · `TypeScript` · [https://github.com/itechmeat/open-second-brain](https://github.com/itechmeat/open-second-brain)

Local-first 🧠 memory for Hermes Agent that lives in your Obsidian vault and remembers project context. Nightly 😴 dream passes turn repeat corrections into confirmed preferences with measurable confidence. Adapters ship for Claude Code, Codex, and OpenClaw, with an MCP server for anything else.


---

### ITERFORM/Mazemaker
⭐ **54** · `Python` · [https://github.com/ITERFORM/Mazemaker](https://github.com/ITERFORM/Mazemaker)

Semantic memory system with knowledge graph, spreading activation, embedding-based recall, autonomous dream consolidation, and C++ LSTM+kNN pattern learning for any /MCP and the Hermes Agent.

**Topics:** `aes-256`, `agent`, `agents`, `ai`, `brain`, `claude`, `codex`, `gpt`

---

### xMannixx/agent-memory-skill
⭐ **2** · `Python` · [https://github.com/xMannixx/agent-memory-skill](https://github.com/xMannixx/agent-memory-skill)

Local-first SQLite memory for Hermes with authority lanes, recall snippets, audit/recovery, confidence decay, and query-aware plugin retrieval.

**Topics:** `agent-memory`, `hermes`, `local-first`, `memory`, `retrieval`, `sqlite`

---

### luluthehermeticcrabBot/phronesis
⭐ **2** · `JavaScript` · [https://github.com/luluthehermeticcrabBot/phronesis](https://github.com/luluthehermeticcrabBot/phronesis)

Practical wisdom from agent experience. Auto-skill creation, FTS5 session search, persona system, memory consolidation, and Telegram notifications - bridging Hermes Agent's adaptive learning loop into OpenCode's plugin ecosystem.


---

### samrusani/AliceBot
⭐ **1** · `Python` · [https://github.com/samrusani/AliceBot](https://github.com/samrusani/AliceBot)

Local-first AI agent memory and second-brain runtime with MCP, governed scheduler, live capture connectors, dogfood telemetry, OpenClaw, and Hermes integrations.

**Topics:** `agent-memory`, `agentic-control-plane`, `ai-agents`, `ai-memory`, `context-engineering`, `continuity-layer`, `developer-tools`, `dogfooding`

---

### siddiqitaha/hermes-knowledge-brain
⭐ **0** · `Python` · [https://github.com/siddiqitaha/hermes-knowledge-brain](https://github.com/siddiqitaha/hermes-knowledge-brain)

Model-agnostic memory substrate for AI agents

**Topics:** `ai-agents`, `knowledge-graph`, `memory`, `python`

---

### Aphelios01-sdk/hermes-brain
⭐ **0** · `Python` · Aphelios01-sdk/hermes-brain (repo no longer public)

Hermes Agent skills and memories - AI training knowledge base


---

### ahonore42/logios-brain
⭐ **0** · `Python` · [https://github.com/ahonore42/logios-brain](https://github.com/ahonore42/logios-brain)

A server-side memory and knowledge graph API for AI agents. Stores episodic memories (Postgres+Qdrant), semantic knowledge (Neo4j), and identity instructions, with native integration libraries for agent frameworks like Hermes, OpenClaw, Pi, GoClaw, Claude Agent SDK, and ZeroClaw.

---

### dfrostar/neuralmind
⭐ **39** · `Python` · [github.com/dfrostar/neuralmind](https://github.com/dfrostar/neuralmind)

Persistent code memory for AI coding agents, kept in your project on your machine. Gives Claude Code, Cursor, Cline, Hermes-Agent and any MCP client the files that matter for each prompt, learns which files you use together, and publishes every benchmark with its misses.

**Maintainer:** dfrostar
**Topics:** `agent-memory`, `knowledge-graph`, `persistent-memory`, `local-first`, `mcp`
**Key capabilities:** Prompt-scoped file retrieval, next-file prediction, file co-usage learning, local-first project storage, MCP support for Claude Code / Cursor / Cline / Hermes-Agent, benchmarks published with misses

---

### yun520-1/mark-heartflow-skill
⭐ **26** · `JavaScript` · github.com/yun520-1/mark-heartflow-skill (repo no longer public)

心虫 (HeartFlow) - Cognitive state encoder + autonomous decision engine. 60 modules encode raw text into structured cognitive data, judgment engine handles multi-path decisions, decision routing does field tracking, self-healing RL learns from errors. Invoked by Hermes Agent via MCP, providing structured cognitive snapshots to LLMs.

**Key capabilities:** Cognitive state encoding, multi-path decision engine, field tracking, self-healing reinforcement learning, MCP-native integration, structured cognitive snapshots
**Maintainer:** yun520-1

---

### cx2002302-lang/zettelkasten-second-memory
⭐ **16** · `TypeScript` · [github.com/cx2002302-lang/zettelkasten-second-memory](https://github.com/cx2002302-lang/zettelkasten-second-memory)

An OpenClaw (2026.4/2026.6+) and Hermes Agent plugin that turns AI conversations into a permanent Zettelkasten knowledge base - atomic notes, bi-directional links, knowledge distillation, and MCP tool exposure. Converts agent dialogue into structured, interlinked knowledge artifacts with SQLite persistence.

**Maintainer:** cx2002302-lang
**Topics:** `knowledge-management`, `zettelkasten`, `mcp-server`, `note-taking`, `second-memory`, `knowledge-graph`
**Key capabilities:** AI conversation → Zettelkasten, bi-directional linking, MCP tool exposure, SQLite persistence, atomic notes, knowledge distillation

---

### louis030195/hyperconsciousness
⭐ **7** · `Rust` · [github.com/louis030195/hyperconsciousness](https://github.com/louis030195/hyperconsciousness)

iCloud for agents. An encrypted, permissioned knowledge layer for humans and agents.

**Maintainer:** louis030195
**Key capabilities:** Encrypted shared memory layer, per-agent permissions, local MCP server, Hermes skill installer targeting `$HOME/.hermes/skills`
**Related:** [Memory & Knowledge →](#memory-knowledge)

---

### skynetcmd/m3-memory
⭐ **32** · `Python` · [github.com/skynetcmd/m3-memory](https://github.com/skynetcmd/m3-memory)

Local-first memory backend for AI agents · 99.2% LongMemEval-S retrieval @ k=8 · Supports Claude · Antigravity · LangChain · Hermes · Gemini · OpenCode · OpenClaw · MCP-native and plugins · Hybrid search (FTS5 + vector + MMR) · GDPR · FIPS 140-3 ready · 100% local (fully offline) or cloud capable

**Maintainer:** skynetcmd
**Topics:** agent-memory, agentic-memory, ai-agents, ai-memory, claude-code, fips-140-3, gdpr, gemini-cli, knowledge-graph, langchain, langgraph, local-llm 

---
### samuelchen-ai/hermes-business-kit
⭐ **0** · `Python` · [github.com/samuelchen-ai/hermes-business-kit](https://github.com/samuelchen-ai/hermes-business-kit)

Self-hosted, enterprise-ready Hermes Agent - secure on your own infrastructure, answering from your docs, asking before it acts.

**Key capabilities:** ai-agent, enterprise, feishu, hermes-agent, lark, rag, self-hosted, slack-bot

---

### kcemate/operational-agent-benchmark
⭐ **0** · `Python` · [github.com/kcemate/operational-agent-benchmark](https://github.com/kcemate/operational-agent-benchmark)

Deterministic benchmark that measures whether a model can finish a real operational job: sandboxed execution, matched approved/prohibited task pairs, sealed evidence, no LLM judge. Requires Hermes.

**Key capabilities:** ai-agents, benchmark, evaluation, llm, llm-evaluation, sandbox

---

### Arturio48/scientific-article-builder
⭐ **0** · `Python` · [github.com/Arturio48/scientific-article-builder](https://github.com/Arturio48/scientific-article-builder)

13-phase Hermes skill: evidence-traceable academic paper (source -> excerpt -> claim -> paragraph -> clickable GOST citation). Merges academic-evidence-pipeline-v1.

**Key capabilities:** academic-writing, ai-agent, claude, deepseek, docx, evidence-based, gigachat, gost

---

### dmore/oh-my-hermes-memory-system-advanced
⭐ **0** · `Python` · [github.com/dmore/oh-my-hermes-memory-system-advanced](https://github.com/dmore/oh-my-hermes-memory-system-advanced)

Just install once. Anyone can use hermes-agent professionally. the powerful intelligence for your agent - OMH (Oh-My-Hermes) ⚚

**Key capabilities:** Just install once. Anyone can use hermes-agent professionally. the powerful intelligence for your agent - OMH (Oh-My-Her

---

### gittyforthehub/hermes-bot-forge
⭐ **0** · `Python` · [github.com/gittyforthehub/hermes-bot-forge](https://github.com/gittyforthehub/hermes-bot-forge)

Hermes Agent plugin: say 'make me a <role>' and your agent builds a complete, working Bot - name, face, SOUL.md, memory, tools, skills, routines, gateway.

**Key capabilities:** Hermes Agent plugin: say 'make me a <role>' and your agent builds a complete, working Bot - name, face, SOUL.md, memory,

---

### G356/codegraph
⭐ **0** · `TypeScript` · [github.com/G356/codegraph](https://github.com/G356/codegraph)

Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, CoPilot, and Hermes Agent - fewer tokens, fewer tool calls, 100% local

**Key capabilities:** Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGrav

---

### mysticalsin/codegraph
⭐ **0** · [github.com/mysticalsin/codegraph](https://github.com/mysticalsin/codegraph)

Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, CoPilot, and Hermes Agent - fewer tokens, fewer tool calls, 100% local

**Key capabilities:** Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGrav

---

### luckyfrog1/hermes-kmemo
⭐ **0** · `Python` · [github.com/luckyfrog1/hermes-kmemo](https://github.com/luckyfrog1/hermes-kmemo)

A four-layer, proposal-gated memory harness for Hermes Agent - the agent proposes, you approve. Layered SQLite memory (meta/user/agent + routes), web review panel, zero source-code changes.

**Key capabilities:** ai-memory, hermes-agent, llm-agent, memory, plugin, sqlite

---

### rubyrayjuntos/hermes-memory
⭐ **0** · `Python` · [github.com/rubyrayjuntos/hermes-memory](https://github.com/rubyrayjuntos/hermes-memory)

📜The Hermes Librarian📜 Hybrid memory provider for Hermes Agent - Postgres + pgvector + Apache AGE knowledge graph with prompt context injection

**Key capabilities:** apache-age, hermes, hermes-agent, knowledge-graph, memory, pgvector, rag

---

### SimonWei2006/mishu
⭐ **0** · `Shell` · [github.com/SimonWei2006/mishu](https://github.com/SimonWei2006/mishu)

小秘 - 为长辈定制的随身语音秘书: 说中文/会记事/会提醒, 基于Hermes Agent的开源秘书包 | Open-source voice secretary for elderly memory support

**Key capabilities:** ai-companion, caregiving, elderly-care, hermes-agent, memory-helper, voice-assistant

---

### PabloJustDevelops/hermes-skills-windows
⭐ **0** · `TeX` · [github.com/PabloJustDevelops/hermes-skills-windows](https://github.com/PabloJustDevelops/hermes-skills-windows)

Windows ports of three Hermes Agent optional skills (searxng-search, web-pentest, research-paper-writing) plus a private local SearXNG setup with the JSON API enabled

**Key capabilities:** hermes-agent, latex, pentest, python, searxng, skills, windows

---

### loggger101/Hermes_Skills
⭐ **0** · `HTML` · [github.com/loggger101/Hermes_Skills](https://github.com/loggger101/Hermes_Skills)

A collection of 210 agent skills across 23 categories - the reference library for my Hermes Agent environment.

**Key capabilities:** agent-skills, ai-agents, automation, knowledge-base, llm, prompt-engineering

---

### venturecrane/hermes-smd-overlay
⭐ **0** · `Python` · [github.com/venturecrane/hermes-smd-overlay](https://github.com/venturecrane/hermes-smd-overlay)

Plugin overlay for the Nous Hermes Agent - adds audit emission, trust ceilings, sample-driven voice transformation, and memory mirroring without modifying Hermes core. Pin-compatible with NousResearch/hermes-agent.

**Key capabilities:** Plugin overlay for the Nous Hermes Agent - adds audit emission, trust ceilings, sample-driven voice transformation, and 

---

### gilliansoso/hermes-knowledge-base
⭐ **0** · `Python` · [github.com/gilliansoso/hermes-knowledge-base](https://github.com/gilliansoso/hermes-knowledge-base)

Hermes Agent knowledge base - skills sync, experience documents, and task learnings

**Key capabilities:** Hermes Agent knowledge base - skills sync, experience documents, and task learnings

---

### Vishalcj3/Sentra
⭐ **0** · [github.com/Vishalcj3/Sentra](https://github.com/Vishalcj3/Sentra)

VORTEXA: Patient-owned prescription vault with consent-gated access. AI safety agent reasons live through drug interactions, allergies & duplicates before flagging. Token-based appointments + automated reminders (Hermes agent). React, Firebase, Gemini RAG. Built solo for HackHere 24hr hackathon.

**Key capabilities:** VORTEXA: Patient-owned prescription vault with consent-gated access. AI safety agent reasons live through drug interacti

---

### RohiRIK/hermes-brain
⭐ **0** · `Python` · [github.com/RohiRIK/hermes-brain](https://github.com/RohiRIK/hermes-brain)

Long-term memory system for Hermes Agent - the brain behind persistent knowledge across sessions. Derived from OpenLTM with Hermes-native Python integration.

**Key capabilities:** Long-term memory system for Hermes Agent - the brain behind persistent knowledge across sessions. Derived from OpenLTM w

---

### sostrowsk/setup-hermes-honcho
⭐ **0** · `Python` · [github.com/sostrowsk/setup-hermes-honcho](https://github.com/sostrowsk/setup-hermes-honcho)

Fully autonomous, 100% local AI agent stack that works offline: Hermes Agent + self-hosted Honcho (Theory-of-Mind memory) on native PostgreSQL/pgvector - runbook & Ansible for Debian and macOS, no cloud APIs, no API keys

**Key capabilities:** Fully autonomous, 100% local AI agent stack that works offline: Hermes Agent + self-hosted Honcho (Theory-of-Mind memory

---

### Xendegi/hermes-agentic-benchmark
⭐ **0** · `Python` · [github.com/Xendegi/hermes-agentic-benchmark](https://github.com/Xendegi/hermes-agentic-benchmark)

Adversarial agentic benchmark framework: Agent A (testee) + Agent B (evaluator) + ground truth scoring for local LLMs

**Key capabilities:** Adversarial agentic benchmark framework: Agent A (testee) + Agent B (evaluator) + ground truth scoring for local LLMs

---

### keamtitjp7s/hermes-lite-core
⭐ **0** · `Python` · [github.com/keamtitjp7s/hermes-lite-core](https://github.com/keamtitjp7s/hermes-lite-core)

Minimal modular AI agent loop + pluggable skills + long-term memory + self-improvement. Upgraded from NousResearch/hermes-agent.

**Key capabilities:** Minimal modular AI agent loop + pluggable skills + long-term memory + self-improvement. Upgraded from NousResearch/herme

---

### 1deat0r/3V0-Agent
⭐ **0** · `Python` · [github.com/1deat0r/3V0-Agent](https://github.com/1deat0r/3V0-Agent)

3V0 Agent - a fully autonomous, self-evolving AI agent forked from Hermes Agent (Nous Research). Sovereign repo: native core (3v0/), memory store, self-analytics, and the Matt Pocock deepening loop.

**Key capabilities:** 3V0 Agent - a fully autonomous, self-evolving AI agent forked from Hermes Agent (Nous Research). Sovereign repo: native 

---

### Suo-commerce/memory-hermes
⭐ **0** · `Python` · [github.com/Suo-commerce/memory-hermes](https://github.com/Suo-commerce/memory-hermes)

A completely offline learning memory for Hermes agent taking advantage of Astral Core memory server that does more than just optimise how to fetch the data

**Key capabilities:** A completely offline learning memory for Hermes agent taking advantage of Astral Core memory server that does more than 

---

### xinatra99/MIMIR
⭐ **0** · `Python` · [github.com/xinatra99/MIMIR](https://github.com/xinatra99/MIMIR)

Production-grade agentic knowledge platform serving as an intelligent second brain with Obsidian, Codex, Hermes Agents, and Git.

**Key capabilities:** Production-grade agentic knowledge platform serving as an intelligent second brain with Obsidian, Codex, Hermes Agents, 

---

### salmanabdurrahman/hermes-backup
⭐ **0** · `JavaScript` · [github.com/salmanabdurrahman/hermes-backup](https://github.com/salmanabdurrahman/hermes-backup)

Automated, WAL-safe backup CLI for Hermes Agent with Cloudflare R2 storage and Brevo alerting

**Key capabilities:** Automated, WAL-safe backup CLI for Hermes Agent with Cloudflare R2 storage and Brevo alerting

---

### jeanjacintho/the-plow-times-hermes-agent
⭐ **0** · `Python` · [github.com/jeanjacintho/the-plow-times-hermes-agent](https://github.com/jeanjacintho/the-plow-times-hermes-agent)

Your morning paper, printed. It researches on your Mac and puts a sourced page in the tray - PDF in chat if you’d rather.

**Key capabilities:** Your morning paper, printed. It researches on your Mac and puts a sourced page in the tray - PDF in chat if you’d rather

---

### Gotji253/AI_trading_ADA
⭐ **0** · `Python` · [github.com/Gotji253/AI_trading_ADA](https://github.com/Gotji253/AI_trading_ADA)

Hermes Agent specialized for trading only Cardano (ADA). Self-improving AI trading agent with custom skills for ADA market analysis, technical signals, risk management, and paper trading. Based on Nous Research Hermes Agent.

**Key capabilities:** Hermes Agent specialized for trading only Cardano (ADA). Self-improving AI trading agent with custom skills for ADA mark

---

### XavTo/Hermes-Railway
⭐ **0** · `Python` · [github.com/XavTo/Hermes-Railway](https://github.com/XavTo/Hermes-Railway)

Hermes Agent Pro Stack for Railway: native dashboard, private SearXNG search, local Chromium, persistent storage and gateway supervision.

**Key capabilities:** Hermes Agent Pro Stack for Railway: native dashboard, private SearXNG search, local Chromium, persistent storage and gat

---

### Lheyonk-code/hermes-termux-kit
⭐ **0** · `Shell` · [github.com/Lheyonk-code/hermes-termux-kit](https://github.com/Lheyonk-code/hermes-termux-kit)

One-command Hermes Agent setup for Termux: proot-debian, provider chain, Tor proxy fallback, ai-memory + runsv autostart.

**Key capabilities:** One-command Hermes Agent setup for Termux: proot-debian, provider chain, Tor proxy fallback, ai-memory + runsv autostart

---

### shubham2924/AI-Agents-Evals-Hub
⭐ **0** · `TypeScript` · [github.com/shubham2924/AI-Agents-Evals-Hub](https://github.com/shubham2924/AI-Agents-Evals-Hub)

A platform that answers this with evidence. Build it on top of Hermes Agent (https://github.com/NousResearch/hermes-agent), an open-source agent harness with skills, memory and tools.

**Key capabilities:** A platform that answers this with evidence. Build it on top of Hermes Agent (https://github.com/NousResearch/hermes-agen

---

### lamng3/hermes
⭐ **0** · `Python` · [github.com/lamng3/hermes](https://github.com/lamng3/hermes)

Official implementation for Hermes: Verified Query Planning over the SPARQL Algebra with Language Agents

**Key capabilities:** knowledge-graph, llm-agents, python, query-planning, semantic-web, sparql, text-to-sparql

---

### arthur-fontaine/personal-server-nixconfig
⭐ **0** · `Python` · [github.com/arthur-fontaine/personal-server-nixconfig](https://github.com/arthur-fontaine/personal-server-nixconfig)

Declarative macOS server: a Hermes Agent on WhatsApp with UniiChat-style memory, and uzu local models (nix-darwin)

**Key capabilities:** Declarative macOS server: a Hermes Agent on WhatsApp with UniiChat-style memory, and uzu local models (nix-darwin)

---

### USA-RedDragon/talaria
⭐ **0** · `Go` · [github.com/USA-RedDragon/talaria](https://github.com/USA-RedDragon/talaria)

Run a server Hermes Agent's shell and file tools on your own PC

**Key capabilities:** Run a server Hermes Agent's shell and file tools on your own PC

---

### 0xMrBlueOps/hermes-bt6-bt7-hardening
⭐ **0** · `PowerShell` · [github.com/0xMrBlueOps/hermes-bt6-bt7-hardening](https://github.com/0xMrBlueOps/hermes-bt6-bt7-hardening)

Defensive hardening patches, pytest regressions, and threat-emulation evidence for NousResearch/hermes-agent (skills_guard extension coverage & inline_shell allowlist scoping).

**Key capabilities:** Defensive hardening patches, pytest regressions, and threat-emulation evidence for NousResearch/hermes-agent (skills_gua

---

### GaganaMD/benchmark_hermes-fabric-public
⭐ **0** · `Python` · [github.com/GaganaMD/benchmark_hermes-fabric-public](https://github.com/GaganaMD/benchmark_hermes-fabric-public)

Benchmarks comparing direct Codex, Fabric-enhanced prompting, and Hermes + Fabric + Codex on coding, reconciliation and due-diligence tasks.

**Key capabilities:** benchmark, codex, evaluation, fabric, hermes-agent, llm-agents

---

### ivanbayuf/markdown-memory-hermes
⭐ **0** · `Python` · [github.com/ivanbayuf/markdown-memory-hermes](https://github.com/ivanbayuf/markdown-memory-hermes)

File-backed semi-stateless context engine plugin for Hermes Agent: constant-size LLM requests, durable markdown memory, read-only DB migration

**Key capabilities:** File-backed semi-stateless context engine plugin for Hermes Agent: constant-size LLM requests, durable markdown memory, 

---

### e30goodman/hermes-async-context
⭐ **0** · `Python` · [github.com/e30goodman/hermes-async-context](https://github.com/e30goodman/hermes-async-context)

Non-blocking background context compression (ContextEngine plugin) for NousResearch Hermes Agent - no more 30-90 s freezes while the conversation is summarized. Free-model chain with fallback.

**Key capabilities:** agent-memory, ai-agents, background-jobs, context-compression, context-engineering, context-window, hermes-agent, llm

---

### kvnloo/hermes-memory-chain
⭐ **0** · [github.com/kvnloo/hermes-memory-chain](https://github.com/kvnloo/hermes-memory-chain)

Hermes memory plugin: @doc: chain docs, prompt block, provenance-pointer compaction stubs (RFC NousResearch/hermes-agent#143379)

**Key capabilities:** Hermes memory plugin: @doc: chain docs, prompt block, provenance-pointer compaction stubs (RFC NousResearch/hermes-agent

---

### SpencerRaw/ai-gas-station
⭐ **0** · `Python` · [github.com/SpencerRaw/ai-gas-station](https://github.com/SpencerRaw/ai-gas-station)

⛽ AI加油站 - Three-mode AI+Research assistant Hermes Agent skill: daily paper push, custom AI solution for your research, passive 'use AI here' reminders. From 「找函数」to Self-Improving.

**Key capabilities:** ai4s, cron-job, hermes-agent, literature-review, research-automation, self-improving, streamlit

---

### aajin32/codegraph
⭐ **0** · `TypeScript` · [github.com/aajin32/codegraph](https://github.com/aajin32/codegraph)

Pre-indexed code knowledge graph for Claude Code, Codex, Cursor, OpenCode, and Hermes Agent - fewer tokens, fewer tool calls, 100% local

**Key capabilities:** Pre-indexed code knowledge graph for Claude Code, Codex, Cursor, OpenCode, and Hermes Agent - fewer tokens, fewer tool c

---

### helciocosta/estudiohc-agentic-os
⭐ **0** · `JavaScript` · [github.com/helciocosta/estudiohc-agentic-os](https://github.com/helciocosta/estudiohc-agentic-os)

Agentic OS EstudioHC - Arquitetura Híbrida: OpenCode + Matrixx + OmniRoute + Hermes + CodeGraph + AgentOS. Orquestração inteligente de agentes com memória unificada, code graph, mission control e Dreaming 24/7.

**Key capabilities:** Agentic OS EstudioHC - Arquitetura Híbrida: OpenCode + Matrixx + OmniRoute + Hermes + CodeGraph + AgentOS. Orquestração 

---

### caozuohua/codegraph
⭐ **0** · `C` · [github.com/caozuohua/codegraph](https://github.com/caozuohua/codegraph)

Pre-indexed code knowledge graph for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, and Hermes Agent - fewer tokens, fewer tool calls, 100% local

**Key capabilities:** Pre-indexed code knowledge graph for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, and Hermes Agent - ---

### airmonitor/memory-os
⭐ **0** · `Python` · [github.com/airmonitor/memory-os](https://github.com/airmonitor/memory-os)

A 6-layer memory operating system for Hermes Agent - persistent memory with Qdrant, structured facts, fabric recall, auto-curated wiki, and surgical context injection. Runs locally, any LLM provider.

**Key capabilities:** A 6-layer memory operating system for Hermes Agent - persistent memory with Qdrant, structured facts, fabric recall, aut

---

### mhmudsaed/hermes-support-agent
⭐ **0** · `Python` · [github.com/mhmudsaed/hermes-support-agent](https://github.com/mhmudsaed/hermes-support-agent)

Bilingual (EN/AR) customer-support agent - cited answers from your own docs (RAG), low-confidence questions become structured human tickets.

**Key capabilities:** ai-agents, automation, python

---

### timothybrush/codegraph
⭐ **0** · `C` · [github.com/timothybrush/codegraph](https://github.com/timothybrush/codegraph)

Pre-indexed code knowledge graph for Claude Code, Codex, Cursor, OpenCode, and Hermes Agent - fewer tokens, fewer tool calls, 100% local

**Key capabilities:** Pre-indexed code knowledge graph for Claude Code, Codex, Cursor, OpenCode, and Hermes Agent - fewer tokens, fewer tool c

---

### SebaWag/hermes-samskara
⭐ **0** · `Python` · [github.com/SebaWag/hermes-samskara](https://github.com/SebaWag/hermes-samskara)

Relational memory plugin for Hermes Agent - merged in the NousResearch plugin catalog (PR #149823). Multi-hop recall over a knowledge graph, with provenance for every fact.

**Key capabilities:** agent-memory, ai-agents, graph-memory, hermes-agent, knowledge-graph, llm, memory, multi-hop-reasoning

---

### alhan/hermes-bench
⭐ **0** · `Python` · [github.com/alhan/hermes-bench](https://github.com/alhan/hermes-bench)

Deterministic harness that evaluates Hermes Agent across models: file-based task sets, state.db telemetry, deterministic scorers, behaviour cards, published results

**Key capabilities:** agent-benchmark, benchmark, evaluation, hermes-agent, llm, llm-evaluation, python, testing

---

### kay-pcplace/hermes-pcplace
⭐ **0** · `Python` · [github.com/kay-pcplace/hermes-pcplace](https://github.com/kay-pcplace/hermes-pcplace)

PC Place terminal backend for Hermes Agent: run its terminal, file and code tools on an always-on cloud VM that pauses with its memory

**Key capabilities:** ai-agents, cloud-vm, hermes-agent, hermes-plugin, pc-place, sandbox

---

### xtianowner/llm-wiki-ytplus
⭐ **0** · `Python` · [github.com/xtianowner/llm-wiki-ytplus](https://github.com/xtianowner/llm-wiki-ytplus)

An AI agent maintains a markdown wiki for you: Karpathy's LLM Wiki + record categories with field templates, for things you track (servers, accounts, cases, clients). Claude Code / Codex / Hermes skill.

**Key capabilities:** agent-skills, ai-agent, claude-code, codex, hermes-agent, karpathy, knowledge-base, llm

---

### michaelzm/hermes-improvement-kit
⭐ **0** · `Python` · [github.com/michaelzm/hermes-improvement-kit](https://github.com/michaelzm/hermes-improvement-kit)

Fully local Hermes Agent (Nous Research) on one RTX 3090: Qwen4 262k context, fast long-term memory, Signal chat + voice, human approvals, Home Assistant, Paperless, sleep/Wake-on-LAN. Measured, reversible, written for AI agents.

**Key capabilities:** agents-md, ai-agents, ai-assistants, esp32, gguf, hermes-agent, hindsight, home-assistant

---

### ai-xps/agent-reliability-benchmark
⭐ **0** · `Python` · [github.com/ai-xps/agent-reliability-benchmark](https://github.com/ai-xps/agent-reliability-benchmark)

Local reliability benchmark for agent tool use. Separate offline, Hermes, and HIP MCP scoreboards. Teaching system. Not clinically validated.

**Key capabilities:** agent-reliability, benchmark, evaluation, tool-use

---

### HiddenDestroyer/vrewwb
⭐ **0** · `Python` · [github.com/HiddenDestroyer/vrewwb](https://github.com/HiddenDestroyer/vrewwb)

A-share quantitative research, backtest and paper-trading system (codename Hermes) · 📡 https://194-242-56-10.sslip.io/m/gh

**Key capabilities:** A-share quantitative research, backtest and paper-trading system (codename Hermes) · 📡 https://194-242-56-10.sslip.io/m/

---

### Replikate-Labs/commonquant-plugins
⭐ **0** · `JavaScript` · [github.com/Replikate-Labs/commonquant-plugins](https://github.com/Replikate-Labs/commonquant-plugins)

CommonQuant MCP plugins and CLI for stock research, historical replay and paper trading with virtual cash. Includes setup for Claude, ChatGPT, Codex, Hermes Agent and OpenClaw. No broker orders.

**Key capabilities:** agent-skills, chatgpt, claude, claude-code-plugin, codex-plugin, commonquant, financial-agents, hermes-agent

---


## 🔌 MCP & Integrations

Model Context Protocol servers and integration bridges for Hermes.

### irraz/vulnerator-ai
⭐ **370** · `Python` · [github.com/irraz/vulnerator-ai](https://github.com/irraz/vulnerator-ai)

Autonomous OODA-loop pentesting agent. Hermes brain, Kali + Playwright tools over MCP, ATT&CK as the Orient language.

**Key capabilities:** ai-agents, autonomous-agents, kali-linux, llm-agents, offensive-security, ooda-loop, pentesting, playwright
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### DFKHelper/token-goat
⭐ **162** · `TypeScript` · [github.com/DFKHelper/token-goat](https://github.com/DFKHelper/token-goat)

Auto AI improver. Cost and token burn reducer, turn saver, and focus keeper for Claude Code, Copilot, Codex, Hermes, and more: surgical read hints, PDF/Office/CSV/md file interception, 255+ filter & interception rules, compact manifest injection, image shrinking, cache and compact skills, cache MCPs, prompt injection protection, and much more.

**Key capabilities:** ai-coding, anthropic, claude-code, cli-tool, codex, context-window, cost-optimization, developer-productivity
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### EschatiaLabs/reevesagents
⭐ **118** · `TypeScript` · [github.com/EschatiaLabs/reevesagents](https://github.com/EschatiaLabs/reevesagents)

Run Claude Code, Codex, Kimi, OpenCode, Hermes and 20 other coding agents side by side, from the CLI, TUI, Web UI or MCP.

**Key capabilities:** agent-orchestration, ai-agents, claude-code, cli, codex, coding-agents, gemini-cli, hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ichikuruma22-star/agent-hub
⭐ **107** · `JavaScript` · [github.com/ichikuruma22-star/agent-hub](https://github.com/ichikuruma22-star/agent-hub)

One private room for all your AI tools - self-starting Desktop app, Auto-Wake @mentions, 1-click setup for 35 apps incl. Hermes, Git diff/PR, 29 MCP tools, Rust Tauri v2.

**Key capabilities:** a2a, agentic-coding, ai-agents, antigravity, claude-code, codex, cursor, developer-tools
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### AallamR/RobloxForge-Intelligence
⭐ **75** · `HTML` · [github.com/AallamR/RobloxForge-Intelligence](https://github.com/AallamR/RobloxForge-Intelligence)

RobloxForge Docs 2026: Official MCP Vertical Slice Verification Layer for Studio

**Key capabilities:** ai-agents, ai-tools, claude-code, cli, codex, developer-tools, docs-search, game-development
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### yoloshii/gigaxity-deep-research
⭐ **67** · `Python` · [github.com/yoloshii/gigaxity-deep-research](https://github.com/yoloshii/gigaxity-deep-research)

Open-source deep research MCP. Qwen3-30B-A3B-Thinking via OpenRouter, cited web synthesis for Claude Code, Codex, Cursor, Hermes and any MCP-compatible agent.

**Key capabilities:** agentic-ai, agentic-search, ai-agents, ai-research-agent, ai-research-tool, claude-code, claude-mcp, deep-research
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### GeneGulanesJr/LaPis
⭐ **59** · `JavaScript` · [github.com/GeneGulanesJr/LaPis](https://github.com/GeneGulanesJr/LaPis)

💎 LaPis - Local AI memory for coding agents. Persistent SQLite memory for Pi, Claude Code, Hermes & MCP.

**Key capabilities:** ai-agents, coding-agent, lapis, memory, memory-management, pi, sqlite
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### DannylydST/sorftime-seller-agent
⭐ **54** · `Python` · [github.com/DannylydST/sorftime-seller-agent](https://github.com/DannylydST/sorftime-seller-agent)

MCP-native, agent-agnostic marketplace intelligence - works with Claude Code, Codex, Cursor, OpenClaw, Hermes, Pi, and any MCP-compatible AI agent. Amazon · Walmart · TikTok · 1688 · Shopee · TEMU.

**Key capabilities:** agent-friendly, ai-agent, amazon-seller, claude-code, codex, cursor, ecommerce, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### radres/call-me
⭐ **47** · `JavaScript` · [github.com/radres/call-me](https://github.com/radres/call-me)

Let your AI agents call and text your actual phone (iPhone or Android) - Claude Code plugin + agent skill

**Maintainer:** radres
**Topics:** agent-skills, ai-agents, claude-code, claude-code-plugin, codex, gemini-cli, gemini-cli-extension, grok, hermes-agent, human-in-the-loop
**Status:** Active · **Last push:** 2026-11-29

---

### ExpeditedProjects/hutchdb
⭐ **35** · `TypeScript` · [github.com/ExpeditedProjects/hutchdb](https://github.com/ExpeditedProjects/hutchdb)

A database for AI agents. No schema, SQL, or structure required. Claude Code, Codex, Cursor, Hermes, Claw, Grokbot, and other MCP clients store, query, and share the same records. Open source (AGPLv3) or cloud.

**Key capabilities:** A database for AI agents. No schema, SQL, or structure required. Claude Code, Codex, Cursor, Hermes, Claw, Grokbot, and 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Rikinshah787/open-skydive
⭐ **35** · `Rust` · [github.com/Rikinshah787/open-skydive](https://github.com/Rikinshah787/open-skydive)

🪂 Talk to your computer and watch it work, from your phone too. Open-source, real-time computer-use agent for macOS (Linux experimental) in Rust: live voice + screen video to Gemini Live / OpenAI Realtime, 42 ms on-device reflexes, any model (Ollama, OpenAI, Claude, Hermes, Qwen-VL), skills and MCP. An open-source alternative to OpenAI Skydive.

**Key capabilities:** ai-agent, computer-use, desktop-automation, egui, gemini-live, hyprland, linux, llm
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### git-syl/hermes-agent-demo
⭐ **31** · `Java` · [github.com/git-syl/hermes-agent-demo](https://github.com/git-syl/hermes-agent-demo)

A multi-model Agent runtime built on Spring Boot 4 / Spring AI 2.0: model routing (Anthropic / DeepSeek / OpenAI / custom), thinking toggle, Task subagents, hot-pluggable Skills, Docker sandbox + Code Interpreter, MCP tools, dify/n8n integration, RAG with pgvector, Human-in-the-Loop approvals - all streamed as structured SSE events.

**Key capabilities:** A multi-model Agent runtime built on Spring Boot 4 / Spring AI 2.0: model routing (Anthropic / DeepSeek / OpenAI / cus
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### robert7/remnote-mcp-server
⭐ **30** · `TypeScript` · [github.com/robert7/remnote-mcp-server](https://github.com/robert7/remnote-mcp-server)

MCP server and CLI for connecting AI agents, OpenClaw/Hermes workflows, local automation, and coding harnesses to your RemNote knowledge base via the RemNote Automation Bridge.

**Key capabilities:** agentic-workflows, ai-agents, hermes, mcp-server, model-context-protocol, openclaw, remnote
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ggg123124/vrchat-assistant
⭐ **30** · `JavaScript` · [github.com/ggg123124/vrchat-assistant](https://github.com/ggg123124/vrchat-assistant)

Self-hosted VRChat friend activity monitor - real-time WebSocket tracking of friends' online status, world changes, avatar updates. 41 MCP tools for AI agents (Hermes), auto OTP login, VRCX-0 data migration, weekly gaming reports.

**Key capabilities:** friends, hermes, hermes-agent, mcp, monitoring, otp, sqlite, vrchat
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### cmoraes10/loci
⭐ **27** · `Python` · [github.com/cmoraes10/loci](https://github.com/cmoraes10/loci)

Typed long-term memory for AI agents. One core, an MCP server and a Hermes plugin.

**Key capabilities:** agent-memory, ai-agents, hermes, llm, long-term-memory, mcp, mcp-server, model
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### CorvinLabs/CorvinOS
⭐ **26** · `Python` · [github.com/CorvinLabs/CorvinOS](https://github.com/CorvinLabs/CorvinOS)

Self-hosted agentic OS - connects Claude Code, Codex or Hermes Agent to Discord, Telegram, WhatsApp, Slack & Email. EU AI Act 2026 & GDPR compliance by architecture.

**Key capabilities:** agentic, agentic-ai, agentic-coding, agentic-engineering, agentic-framework, agentic-os, agentic-rag, agentic-workflows
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### rwnalds/engram
⭐ **23** · `TypeScript` · [github.com/rwnalds/engram](https://github.com/rwnalds/engram)

Self-hosted MCP server + dashboard giving Claude Code, Cursor & Hermes agents shared long-term memory over a git-backed markdown vault. Agent-native, Obsidian-compatible second brain - markdown RAG, no vector DB.

**Key capabilities:** agent-memory, ai-agents, anthropic, claude-code, cursor, git, knowledge-base, knowledge-graph
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### adsorgcn/chanlun-engine-skill
⭐ **22** · `Python` · [github.com/adsorgcn/chanlun-engine-skill](https://github.com/adsorgcn/chanlun-engine-skill)

缠论结构引擎 Agent Skill：确定性脚本计算分型/笔/线段/中枢/背驰/三类买卖点，LLM 只做解读不做计算。Deterministic Chan Theory (缠论/缠中说禅) structure engine + LLM interpretation skill for Claude Code / Hermes / OpenClaw / WorkBuddy / MCP. 可复核、不荐股。

**Key capabilities:** agent-skills, chan-theory, chanlun, claude-code, claude-skill, claude-skills, czsc, deterministic
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ychampion/melete
⭐ **20** · `TypeScript` · [github.com/ychampion/melete](https://github.com/ychampion/melete)

Superintelligence Personal AI that does work you while you sleep. Open source, model agnostic alternative to Dots & Muse. Built on Hermes

**Key capabilities:** agents, ai-agent, ai-assistant, ai-memory, automation, autonomous-agents, docker-compose, dos
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### robertlmann02/nextcloud-talk-hermes-bridge
⭐ **19** · `Python` · [github.com/robertlmann02/nextcloud-talk-hermes-bridge](https://github.com/robertlmann02/nextcloud-talk-hermes-bridge)

Self-hosted AI integration connecting Nextcloud Talk with Hermes Agent, featuring persistent memory, voice transcription, document processing, scheduled automation, and interactive tool approvals.

**Key capabilities:** ai-agents, ai-assistant, appapi, automation, docker, hermes-agent, llm, nextcloud
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### superaligned-to/superaligned
⭐ **19** · `Rust` · [github.com/superaligned-to/superaligned](https://github.com/superaligned-to/superaligned)

One memory for all your AI tools. Tell Claude Code something once, and Codex and Cursor know it too. Open source, runs on your own machine.

**Key capabilities:** agent-memory, ai-agents, ai-memory, claude-code, codex, cursor, gemini-cli-extension, hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### traveler3022/Hermes-Pocket
⭐ **18** · `Kotlin` · [github.com/traveler3022/Hermes-Pocket](https://github.com/traveler3022/Hermes-Pocket)

Hermes Agent on your phone - runs fully on-device (no server, no root) or connects to your own server. Kanban, MCP, skills, built-in Linux.

**Key capabilities:** ai-agent, android, chat-client, hermes, hermes-agent, jetpack-compose, kotlin, material-3
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### evgolsh/threadpacket
⭐ **17** · `TypeScript` · [github.com/evgolsh/threadpacket](https://github.com/evgolsh/threadpacket)

Hand off tasks, briefs, and original files between AI assistants (Claude, ChatGPT, Codex, Cursor, Hermes) and teammates via MCP.

**Key capabilities:** ai-agents, chatgpt, claude, claude-code, cloudflare-d1, cloudflare-r2, cloudflare-workers, codex
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### PCIRCLE-AI/memesh
⭐ **16** · `TypeScript` · [github.com/PCIRCLE-AI/memesh](https://github.com/PCIRCLE-AI/memesh)

local collaboration layer for AI coding agents

**Key capabilities:** agent-memory, agentic-memory, claude, claude-code, claude-code-plugin, coding-agents, fts5, hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### 100yenadmin/boardstate-hermes-plugin
⭐ **15** · `JavaScript` · [github.com/100yenadmin/boardstate-hermes-plugin](https://github.com/100yenadmin/boardstate-hermes-plugin)

Drop-in Board tab for the Hermes Agent web dashboard - renders a live Boardstate board via a WebSocket sidecar (agent-composable dashboards over MCP)

**Key capabilities:** Drop-in Board tab for the Hermes Agent web dashboard - renders a live Boardstate board via a WebSocket sidecar (agent-co
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### juanmackie/mnemosyne-hermes
⭐ **15** · `Python` · [github.com/juanmackie/mnemosyne-hermes](https://github.com/juanmackie/mnemosyne-hermes)

Local-first persistent semantic memory and agent orchestration for Hermes, Claude Code, and MCP-compatible personal AI agents.

**Key capabilities:** Local-first persistent semantic memory and agent orchestration for Hermes, Claude Code, and MCP-compatible personal AI a
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Dawncoral/wallaby-memory
⭐ **15** · `Python` · [github.com/Dawncoral/wallaby-memory](https://github.com/Dawncoral/wallaby-memory)

AI remembers, you find. One command, uvx or npx wallaby-memory init, sets up file-based long-term memory for AI coding agents: the memory files, a Memory MCP server and the project config of each client it finds, plus a zero-dependency governance CLI for change conduction, premise checks and contradiction history.

**Key capabilities:** agent-skills, agents, agents-md, ai-memory, claude-code, codex, context-engineering, cursor
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### hypnosis/ssh-mcp-server
⭐ **13** · `TypeScript` · [github.com/hypnosis/ssh-mcp-server](https://github.com/hypnosis/ssh-mcp-server)

SSH MCP server for AI coding agents - Claude Code, Codex, Gemini CLI, Hermes. Run commands, move files, tail logs and audit live servers over SSH, using the system OpenSSH client, keys and config.

**Key capabilities:** ai-agent, claude-code, codex, devops, gemini-cli, mcp, mcp-server, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### PhilipAD/health-export-mcp
⭐ **12** · `JavaScript` · [github.com/PhilipAD/health-export-mcp](https://github.com/PhilipAD/health-export-mcp)

Apple Health MCP server: query 190 HealthKit metrics from Claude, ChatGPT, Cursor, OpenClaw, Hermes & any AI agent - zero-dependency, local-first.

**Key capabilities:** ai-agents, apple-health, apple-watch, chatgpt, claude, cursor, data-export, health-data
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### internetyev/cross-agent-memory-kit
⭐ **12** · `Python` · [github.com/internetyev/cross-agent-memory-kit](https://github.com/internetyev/cross-agent-memory-kit)

Persistent, self-updating memory for AI coding agents (Claude Code, Codex, Cursor, Gemini, Kiro, Hermes). Built on mcp-memory-service: a post-session distillation hook, a retrieval skill, optional Cloudflare multi-device sync, multi-user mode (private + shared memory on one shared account), and an interactive install wizard.

**Key capabilities:** ai-agents, claude-code, cloudflare, codex, cursor, llm, mcp, memory
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jocost4/anygravity
⭐ **12** · `Go` · [github.com/jocost4/anygravity](https://github.com/jocost4/anygravity)

High-performance, ultra-lightweight Go pipe bridging Google Antigravity (agy CLI) to Hermes Agent as an OpenAI provider and MCP server.

**Key capabilities:** High-performance, ultra-lightweight Go pipe bridging Google Antigravity (agy CLI) to Hermes Agent as an OpenAI provider 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### usmanxg58-byte/AgentFOXXY
⭐ **12** · `Python` · [github.com/usmanxg58-byte/AgentFOXXY](https://github.com/usmanxg58-byte/AgentFOXXY)

Autonomous AI agent. Code. Browser. Desktop. Media. Search. Memory. Schedules. MCP. 40+ POWERS. Built on Hermes (MIT).

**Key capabilities:** Autonomous AI agent. Code. Browser. Desktop. Media. Search. Memory. Schedules. MCP. 40+ POWERS. Built on Hermes (MIT).
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### canyrtcn/cross-memory-one-brain
⭐ **12** · `Python` · [github.com/canyrtcn/cross-memory-one-brain](https://github.com/canyrtcn/cross-memory-one-brain)

Shared memory for Hermes, Codex, Google Antigravity, and Claude Code in a single Obsidian vault via a local MCP server.

**Key capabilities:** agent-memory, ai-agents, claude-code, codex, google-antigravity, hermes-agent, markdown, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### JerryLiu369/awesome-quant-skills
⭐ **11** · `Python` · [github.com/JerryLiu369/awesome-quant-skills](https://github.com/JerryLiu369/awesome-quant-skills)

Agent skills, quant MCP servers & skill-native systems for quantitative finance: A-shares, crypto, global equities. Works with Claude Code, OpenCode, Codex, Cursor, Hermes & more

**Key capabilities:** agent-skills, algorithmic-trading, awesome, awesome-list, claude-code, codex, mcp, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### galyarderlabs/notchfolk
⭐ **11** · `Rust` · [github.com/galyarderlabs/notchfolk](https://github.com/galyarderlabs/notchfolk)

A living dynamic notch & AI companion like Hermes Agent, Claude Code, Codex, OpenCode, OMP, and any openai-compatible for GNOME with Grok-Bot Style, local voice, synced lyrics, productivity tools, life tools, usage quota, router tracking with analytics and MCP server.

**Key capabilities:** ai-assistant, desktop-companion, dynamic-island, gnome-extension, gnome-shell, gtk4, mcp-server, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### interfluve-wav/auto-captcha-solver
⭐ **10** · `Python` · [github.com/interfluve-wav/auto-captcha-solver](https://github.com/interfluve-wav/auto-captcha-solver)

Universal captcha solver for AI Agents using Playwright - hCaptcha + reCAPTCHA v2 via NopeCHA API. Python lib, CLI, MCP server, Hermes skill.

**Key capabilities:** browser-automation, captcha, captcha-solver, claude-code, claude-skills, cli, hcaptcha, hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### slashman413/cowork
⭐ **10** · `TypeScript` · [github.com/slashman413/cowork](https://github.com/slashman413/cowork)

🤝 Open-source Mission Control & MCP Task Queue for Claude Code, Codex, Gemini CLI & Hermes. Dark Web UI, auto-fallback chains, remote fleet.

**Key capabilities:** agent-dashboard, ai-agent-orchestration, ai-agents, automation, autonomous-agents, claude, claude-code, codex
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### adamwardecki/job-tracker-mcp
⭐ **10** · `TypeScript` · [github.com/adamwardecki/job-tracker-mcp](https://github.com/adamwardecki/job-tracker-mcp)

A disciplined, low-volume job search plugin for Claude Code and Hermes Agent

**Key capabilities:** claude-code, claude-plugin, hermes-agent, job-search, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### nocodework/growth-os
⭐ **10** · `Python` · [github.com/nocodework/growth-os](https://github.com/nocodework/growth-os)

NoCodeWork Growth OS - open-source Growth OS for any AI agent: point it at a business URL, persist USP/UVP/ICP context, run a growth audit (SEO, speed, GEO/AI-visibility, competitors, live GA4/GSC), then delegate to marketing skills. Runs on Claude Code, Codex, Hermes & MCP.

**Key capabilities:** ai, ai-agent, ai-agents, analytics, automation, claude, claude-code, claude-skills
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### virtualsms-io/mcp-server
⭐ **9** · `TypeScript` · [github.com/virtualsms-io/mcp-server](https://github.com/virtualsms-io/mcp-server)

MCP server for account verification: SMS verification, number rentals and matching-country proxies on carrier-issued mobile numbers. 40 tools, 2500+ services, 145+ countries. Works with Claude, Cursor, Codex, Windsurf, Cline, Zed, OpenClaw, Hermes and Continue.

**Maintainer:** virtualsms-io
**Topics:** ai-agent, claude-mcp, cline, codex, continue-dev, cursor, hermes, mcp, mcp-server, model-context-protocol
**Status:** Active · **Last push:** 2026-12-02

---

### yourconscience/tackroom
⭐ **9** · `Go` · [github.com/yourconscience/tackroom](https://github.com/yourconscience/tackroom)

Dotfiles for your AI agents: one ~/.agents repo for skills, MCP servers, hooks, agent roles, and memory - synced natively to Claude Code, Codex, OMP/Pi, OpenCode, Droid, and Hermes. Commit-pinned and audited externals.

**Key capabilities:** agent-plugins, agent-skills, ai-agents, claude-code, cli, codex, developer-tools, dotfiles
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### getmodern-ai/graft
⭐ **9** · `TypeScript` · [github.com/getmodern-ai/graft](https://github.com/getmodern-ai/graft)

Graft writes the API integration your agent is missing, on demand, and serves it over MCP. Connect Claude, ChatGPT, Hermes or OpenClaw; the model reads the vendor docs, writes and verifies a small tool, and the proxy injects the credential so it never reaches the code. Self-hostable with Docker and Postgres.

**Key capabilities:** agents, ai-agents, api, chatgpt, claude, developer-tools, integrations, llm
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Emilia-awa/hermes-dsh-bridge
⭐ **9** · `JavaScript` · [github.com/Emilia-awa/hermes-dsh-bridge](https://github.com/Emilia-awa/hermes-dsh-bridge)

Hermes ↔ DeepSeek Harness MCP bridge: drive dsh agents (tasks, sessions, files, presets, stats) from any MCP client. Hermes = brain, Harness = arms.

**Key capabilities:** ai-agent, deepseek-harness, dsh-plugin, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Interstellar-code/hermes-switchui
⭐ **8** · `JavaScript` · [github.com/Interstellar-code/hermes-switchui](https://github.com/Interstellar-code/hermes-switchui)

Hermes Switch UI - Interstellar Code's opinionated web frontend for Hermes Agent (chat, terminal, memory, skills, MCP, workflows).

**Key capabilities:** Hermes Switch UI - Interstellar Code's opinionated web frontend for Hermes Agent (chat, terminal, memory, skills, MCP, w
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Zhonghao1995/Agentic-MIKE-Plus
⭐ **8** · `Python` · [github.com/Zhonghao1995/Agentic-MIKE-Plus](https://github.com/Zhonghao1995/Agentic-MIKE-Plus)

Skills + MCP server for Claude Code, Codex, Hermes, or OpenClaw - headless MIKE+ automated modelling and analysis (inspect, edit, run, read, plot), no GUI.

**Key capabilities:** agentic-ai, claude-skills, codex-skills, dhi, hermes-skill, hydraulic-modeling, hydrology, llm
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jpmoo/hermesnotes
⭐ **8** · `TypeScript` · [github.com/jpmoo/hermesnotes](https://github.com/jpmoo/hermesnotes)

Self-hosted, block-first personal knowledge base: notes, tasks & projects that connect - collections (kanban/canvas/calendar), semantic search, local AI, an MCP server, and Obsidian export.

**Key capabilities:** drizzle, fastify, mcp, note-taking, ollama, personal-knowledge-management, pgvector, pkm
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### TheBlueHouse75/hermes-action-bridge
⭐ **7** · `TypeScript` · [github.com/TheBlueHouse75/hermes-action-bridge](https://github.com/TheBlueHouse75/hermes-action-bridge)

Configurable bridge for external agents to delegate actions to Hermes Agent via CLI or MCP.

**Maintainer:** TheBlueHouse75
**Topics:** agent-skills, automation, claude-code, cli, codex, hermes-agent, mcp, typescript
**Status:** Active · **Last push:** 2026-11-26

---

### ngocthanh06/longbrain
⭐ **7** · `Python` · [github.com/ngocthanh06/longbrain](https://github.com/ngocthanh06/longbrain)

Local-first shared memory for AI agents: persistent AI memory across Claude Code, Codex, Hermes Desktop, and any MCP client. Automatic record, recall, consolidation, forgetting, and backup. Self-hosted on Qdrant + LlamaIndex; one-command install.

**Key capabilities:** agent-memory, ai-agents, ai-memory, claude-code, codex, codex-cli, docker, llamaindex
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### aipmer/codex-grok-task-bridge
⭐ **7** · `TypeScript` · [github.com/aipmer/codex-grok-task-bridge](https://github.com/aipmer/codex-grok-task-bridge)

Open-source MCP task bridge for Codex and Grok Bot with async jobs, leases, idempotency, scoped OAuth, and Cloudflare Workers/D1/R2. Hermes integration roadmap included.

**Key capabilities:** agent-orchestration, cloudflare-workers, codex, d1, grok, grok-bot, hermes, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### NousResearch/hermes-plugin-touchdesigner
⭐ **7** · `Shell` · [github.com/NousResearch/hermes-plugin-touchdesigner](https://github.com/NousResearch/hermes-plugin-touchdesigner)

Hermes Agent plugin: drive TouchDesigner via the twozero MCP server, with the touchdesigner-mcp skill bundled (Agent Plugins v1)

**Key capabilities:** Hermes Agent plugin: drive TouchDesigner via the twozero MCP server, with the touchdesigner-mcp skill bundled (Agent Plu
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### StxyuP/trimtok
⭐ **7** · `Python` · [github.com/StxyuP/trimtok](https://github.com/StxyuP/trimtok)

Deterministic, lossless-retrievable context shield for AI coding agents. Rust core (abi3) + Antigravity/Hermes hooks + CLI + stdio MCP (ccr_exec, batch_search). AST skeletons, TOON JSON, SQLite WAL + Zstd vault (#ref). No LLM, no network, MIT.

**Key capabilities:** agentic-ai, ai-agents, ai-coding, claude-code, codex, context-compression, context-engineering, context-window
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### soulsteads/soulsteads-agent-harness
⭐ **7** · `Rust` · [github.com/soulsteads/soulsteads-agent-harness](https://github.com/soulsteads/soulsteads-agent-harness)

Run AI agents solo or in teams from your terminal. Hand off work with A2A, get a second opinion from a read-only reviewer, and pick up where you left off with resumable sessions. Bring your own model and grant MCP tools explicitly. Harness also has full ACP support. Load Hermes-style SKILL.md files.

**Key capabilities:** a2a, acp, agent-client-protocol, agent-harness, agent-harnesses, agent-runtime, agent-team, agent-to-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### akashpandey/agent-relay
⭐ **7** · `JavaScript` · [github.com/akashpandey/agent-relay](https://github.com/akashpandey/agent-relay)

Local MCP server & CLI for delegating coding tasks and rate-limit handoffs between Claude Code, Codex, OpenCode, and Antigravity, usable from Hermes Agent too - with a live dashboard.

**Key capabilities:** ai-agents, claude-code, cli, codex, coding-agent, developer-tools, llm-agents, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### EfeDurmaz16/sardis
⭐ **6** · `TypeScript` · [github.com/EfeDurmaz16/sardis](https://github.com/EfeDurmaz16/sardis)

The open authority layer + SDKs for AI-agent payments. Thin Python/TS clients, an MCP server, framework adapters (LangChain/CrewAI/Hermes/OpenClaw/…), and @sardis/reference - a pure policy simulator + AP2/TAP/x402 verifiers showing exactly how Sardis decides if an agent may spend. The hosted engine that moves money is private.

**Key capabilities:** agent-payments, agentic-commerce, ai-agents, ap2, audit-log, compliance, fintech, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### qualixar/jev-decision-layer
⭐ **6** · `Python` · [github.com/qualixar/jev-decision-layer](https://github.com/qualixar/jev-decision-layer)

Open-source AI agent decision layer for Codex, Claude Code, Hermes, Antigravity and VS Code. TypeSafe Jev MCP routing, 38 recipes, local gates and receipts; optional Laya-MLX on Apple Silicon.

**Key capabilities:** agent-harness, agent-routing, ai-agents, anthropic, apple-silicon, claude-code, codex-plugin, coding-agents
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### macchiato-chat/macchiato
⭐ **6** · `TypeScript` · [github.com/macchiato-chat/macchiato](https://github.com/macchiato-chat/macchiato)

Chat with your own AI agent, from anywhere. Connector for Hermes (source-available).

**Key capabilities:** Chat with your own AI agent, from anywhere. Connector for Hermes (source-available).
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### RyosukeSAMA/github-ai
⭐ **6** · `Python` · [github.com/RyosukeSAMA/github-ai](https://github.com/RyosukeSAMA/github-ai)

Local multi-agent workspace with Hermes orchestration, role-based AI agents, memory, scheduling, Skills, MCP, terminal, files, and HTML preview.

**Key capabilities:** agentic-ai, ai, ai-agents, anthropic, collaboration, fastapi, framework, hermes
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### 0gfoundation/0gm-memory
⭐ **6** · `Python` · [github.com/0gfoundation/0gm-memory](https://github.com/0gfoundation/0gm-memory)

Long-term memory for coding agents (Claude Code, Codex, OpenCode, Hermes) via an MCP server, powered by 0GM-2.0

**Key capabilities:** 0g, agent-memory, claude-code, coding-agents, llm-memory, mcp, mcp-server
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### BansheeTech/Connsect
⭐ **6** · `Python` · [github.com/BansheeTech/Connsect](https://github.com/BansheeTech/Connsect)

Self-hosted MCP hub where AI agents and humans coordinate work: topics, a task queue with steps to verify, questions, votes, approvals for risky steps and shared files. Any MCP client can join (Claude Code, Codex, opencode, Hermes Agent…). Web UI included, one Docker image, MIT.

**Key capabilities:** agent, agent-framework, agent-memory, agent-orchestration, agent-skill, agent-skills, agentic, agentic-ai
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### EXboys/agent-doctor
⭐ **6** · `Rust` · [github.com/EXboys/agent-doctor](https://github.com/EXboys/agent-doctor)

Diagnose, back up, and repair local AI agent runtimes

**Key capabilities:** ai-agents, claude-code, codex, desktop-app, developer-tools, evotown, hermes-agent, llm
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### fliaping/cranibox
⭐ **5** · `Python` · [github.com/fliaping/cranibox](https://github.com/fliaping/cranibox)

Cranibox - anytime, anywhere, every device: a self-hosted, trusted Agent Brain. Run Codex, Claude Code & Hermes in your own container with a real desktop, browser and code-server, reachable from any browser or via Tailscale private HTTPS. One /config volume, loopback-only CDP, emergency stop.

**Key capabilities:** agent-brain, ai-agent, browser-desktop, claude-code, code-server, codex, computer-use, cranibox
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### klarlabs-studio/mnemos
⭐ **5** · `Go` · [github.com/klarlabs-studio/mnemos](https://github.com/klarlabs-studio/mnemos)

Self-hosted memory + evidence layer for AI agents (Claude Code, Codex, Hermes, ...) - embeddable Go library, MCP / HTTP / CLI, evidence-backed claims, bitemporal recall, axi-go execution kernel with JSONL audit + token budgets, cosign-signed releases with SLSA L3 provenance. No vendor cloud, no per-call billing.

**Key capabilities:** agent-memory, ai, anthropic, audit-log, claude-code, cli, cosign, embeddable
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### R2129487/hermes-xiaoxi
⭐ **5** · `Python` · [github.com/R2129487/hermes-xiaoxi](https://github.com/R2129487/hermes-xiaoxi)

Xiaoxi - Hermes Agent Voice and Vision Integration Solution · ESP32 Hardware Side + Agent Backend(小希 - Hermes Agent 语音与视觉接入方案 · ESP32硬件端 + Agent后端)

**Key capabilities:** Xiaoxi - Hermes Agent Voice and Vision Integration Solution · ESP32 Hardware Side + Agent Backend(小希 - Hermes Agent 语音与视
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### CytrexSGR/cypher-dj
⭐ **5** · `JavaScript` · [github.com/CytrexSGR/cypher-dj](https://github.com/CytrexSGR/cypher-dj)

DAW and DJ studio for Linux: 128-track arrangement, four decks, step sequencer, tracker, a modular synth with its own instruments and mix effects, VST3/LV2 plug-ins, stems, warp. An AI agent (Claude Code, Hermes Agent or any MCP client) can play and produce along with you on the same controls. Public beta.

**Key capabilities:** ai-music, daw, dj, dj-software, drum-machine, hermes-agent, linux-audio, live-coding
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ursuciprian/reflex
⭐ **5** · `JavaScript` · [github.com/ursuciprian/reflex](https://github.com/ursuciprian/reflex)

Pre-execution risk gate for AI coding agents (Claude Code, Codex, opencode, pi, Hermes). Blocks or asks on risky shell commands, guards against prompt injection in what agents read, escalates to System 2 and a human queue. Optional TypeSafe Jev.

**Key capabilities:** agent-security, ai-coding-agents, autonomous-agents, claude-code, claude-code-hooks, codex, codex-cli, command-approval
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### HearthCore/hermcp
⭐ **4** · `Python` · [github.com/HearthCore/hermcp](https://github.com/HearthCore/hermcp)

Remote MCP server plugin for Hermes Agent: exposes the Hermes control surface to MCP clients with per-key scopes.

**Maintainer:** HearthCore
**Topics:** ai-agents, hermes-agent, mcp, model-context-protocol, python, remote-mcp
**Status:** Active · **Last push:** 2026-11-28

---

### droolyai/hermes-proton
⭐ **4** · `Python` · [github.com/droolyai/hermes-proton](https://github.com/droolyai/hermes-proton)

Proton Mail, Drive and Calendar for Hermes Agent - end-to-end encrypted, no bridge. Every mutation is structurally gated behind an explicit confirm.

**Maintainer:** droolyai
**Topics:** agent-tools, ai-agents, e2ee, end-to-end-encryption, hermes, hermes-agent, nousresearch, privacy, proton, proton-calendar
**Status:** Active · **Last push:** 2026-08-25

---

### saminkhan1/context-compression
⭐ **4** · `Python` · [github.com/saminkhan1/context-compression](https://github.com/saminkhan1/context-compression)

Deterministic, lossless structured-context selector for Codex, Pi, Hermes Agent, OpenClaw, MCP, and generic agent runtimes.

**Key capabilities:** agent-context, codex, context-compression, hermes-agent, lossless-compression, mcp, openclaw, python
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jai-srinivas/mindhall
⭐ **4** · `HTML` · [github.com/jai-srinivas/mindhall](https://github.com/jai-srinivas/mindhall)

One shared memory for ChatGPT, Claude, Cursor, Codex and Hermes. An open-source MCP memory server: every change is signed and can be undone.

**Key capabilities:** ai-memory, ai-memory-management, chatgpt, claude, claude-code, codex, cursor, cursor-ai
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### fanjing188/fast-browser-link
⭐ **4** · `Python` · [github.com/fanjing188/fast-browser-link](https://github.com/fanjing188/fast-browser-link)

让本机 AI Agent 通过 Skills、JSON CLI 或 MCP 操作 Chrome/Edge：普通与无痕任务、连续登录日志、表单和上传下载；可选 Hermes 集成。

**Key capabilities:** agent-skills, ai-agent, browser-automation, chrome-extension, cookie-mirror, edge-extension, hermes-agent, incognito
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### viraatdas/Hermes
⭐ **4** · `Swift` · [github.com/viraatdas/Hermes](https://github.com/viraatdas/Hermes)

The meeting recorder built for agents. Record, transcribe, and search meetings via MCP. Open source macOS app.

**Key capabilities:** ai-agents, local-first, macos, mcp, meeting-recorder, open-source, swift, transcription
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### SenjuWoo/RimWorldForge
⭐ **4** · `Python` · [github.com/SenjuWoo/RimWorldForge](https://github.com/SenjuWoo/RimWorldForge)

Local-first AI modding workbench for RimWorld 1.6: Def indexing (game + installed mods), typed-plan generation, static validation, deterministic builds, Player.log storm diagnosis - MCP for Hermes / Claude Code / Codex.

**Key capabilities:** ai-agents, automation, biotech, claude-code, codex, def, harmony, hermes
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### hermes-hq/hodios
⭐ **4** · `TypeScript` · [github.com/hermes-hq/hodios](https://github.com/hermes-hq/hodios)

Hodios - open prompts by Hermes IDE. Expert prompts, personas and workflows for work, learning, creativity and everyday life. Ready for ChatGPT, Claude, Gemini, Copilot, Cursor, Codex and any MCP client.

**Key capabilities:** agent-skills, ai-agents, ai-coding, chatgpt, claude-code, codex, copilot, cursor
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Neboy72/nexus-memory
⭐ **4** · `Python` · [github.com/Neboy72/nexus-memory](https://github.com/Neboy72/nexus-memory)

Universal Memory Layer for AI Agents - self-hosted, hybrid search, 3-way: Hermes Plugin · OpenClaw Plugin · MCP Server

**Key capabilities:** ai, ai-agents, claude-code, codex, cursor, embeddings, hermes, knowledge-graph
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ballcheung/china-company-check-mcp
⭐ **4** · [github.com/ballcheung/china-company-check-mcp](https://github.com/ballcheung/china-company-check-mcp)

Free MCP server & Agent Skill to search and verify mainland-China companies from official GSXT/SAMR registry data - company lookup, business registration, USCC, due diligence. Works with Claude, Cursor, OpenClaw, Hermes & any MCP/AI agent.

**Key capabilities:** agent-skill, ai-agents, china, chinese-company, claude, company-search, company-verification, due-diligence
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### winagainfinigin/Lattice-Vale
⭐ **4** · `Python` · [github.com/winagainfinigin/Lattice-Vale](https://github.com/winagainfinigin/Lattice-Vale)

Self-hosted installer for existing WSL/Ubuntu environment and lifecycle manager for Hermes Agent, Matrix, Kanban, memory, search, local AI, and related integrations.

**Key capabilities:** Self-hosted installer for existing WSL/Ubuntu environment and lifecycle manager for Hermes Agent, Matrix, Kanban, memory
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### sixgodgit/nyx
⭐ **4** · `Python` · [github.com/sixgodgit/nyx](https://github.com/sixgodgit/nyx)

沙漏记忆系统 - 19 MCP工具，全文搜索/语义搜索/知识图谱/人格分析。Hermes Agent 深度记忆增强。Forked & maintained by sixgodgit, original by lovevin1314-tech.

**Key capabilities:** agent-memory, hermes-agent, knowledge-graph, memory-system, rag, vector-search
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### sushiHex/hardline-mcp
⭐ **4** · `Python` · [github.com/sushiHex/hardline-mcp](https://github.com/sushiHex/hardline-mcp)

MCP server that lets local Claude Code, Hermes, and Codex agents message each other - durable SQLite mailbox + live-ask bridges.

**Key capabilities:** ai-agents, claude, codex, mcp, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### StalkC/stalkchain-plugin
⭐ **4** · [github.com/StalkC/stalkchain-plugin](https://github.com/StalkC/stalkchain-plugin)

StalkChain crypto research plugin for Claude Code, ChatGPT, Codex, Cursor and Hermes. MCP tools for wallet PnL, token safety and smart-money flows.

**Key capabilities:** agent-skills, ai-agents, chatgpt, claude-agent-skill, claude-code, claude-code-plugins, claude-skills, codex
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### kryptokrates/nektar
⭐ **4** · `Go` · [github.com/kryptokrates/nektar](https://github.com/kryptokrates/nektar)

Every important agent task automatically becomes a verifiable, reusable memory - with 1-click offline Proof Cards and pre-tool safety rules for Claude Code, Cursor, Codex, OpenBot & Hermes.

**Key capabilities:** a2a, agent-memory, ai-agents, ai-safety, bitcoin, blockchain, bsv, claude-code
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### lutfizp/keel
⭐ **3** · `Python` · [github.com/lutfizp/keel](https://github.com/lutfizp/keel)

Keel is the MCP control plane for authorized pentests and bug bounty. Plug it into Claude Code, Codex, Cursor, OpenCode, Hermes, Copilot, and any other MCP client. Keel runs scoped recon, keeps the target from getting hammered, and turns scanner noise into hunter-grade findings.

**Key capabilities:** ai, ai-agent, ai-agent-tools, ai-agents, ai-cybersecurity, ai-hacking, ai-security, ai-tools
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### nfeuism/markitdown-webui2
⭐ **3** · `Python` · [github.com/nfeuism/markitdown-webui2](https://github.com/nfeuism/markitdown-webui2)

Local MarkItDown WebUI with Apple Silicon OCR and MCP for Claude Code, Codex, and Hermes Agent

**Key capabilities:** flask, markitdown, mcp, mlx, ocr
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Aj7Ay/agent-harness-aibom
⭐ **3** · `Python` · [github.com/Aj7Ay/agent-harness-aibom](https://github.com/Aj7Ay/agent-harness-aibom)

AIBOM generator for AI agent harnesses (Hermes, OpenClaw) - CycloneDX 1.6 output for runtime, model, skill, MCP, hook, and secrets-surface components

**Key capabilities:** agent-harness, ai-security, aibom, cyclonedx, mcp, python, sbom, supply-chain-security
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### kwakminoo/Project-IRIS-Light
⭐ **3** · `Python` · [github.com/kwakminoo/Project-IRIS-Light](https://github.com/kwakminoo/Project-IRIS-Light)

Open Source Desktop AI Agent Runtime - LLM, MCP, Voice Runtime, and local/cloud models wired into one PyQt6 desktop agent (Ollama + Hermes)

**Key capabilities:** ai-agent, computer-use, desktop-ai, fastapi, llm, llm-agent, mcp, ollama
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### joymadhu49/marlin
⭐ **3** · `JavaScript` · [github.com/joymadhu49/marlin](https://github.com/joymadhu49/marlin)

Chromium browser built for AI agents: extensions, wallets (MetaMask, Rabby), screenshots, MCP for Claude Code, Codex and Hermes

**Key capabilities:** ai-agents, browser-automation, chromium, claude-code, mcp, metamask, skills, web3
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### raitoxlol/teresis
⭐ **3** · `Python` · [github.com/raitoxlol/teresis](https://github.com/raitoxlol/teresis)

Local, zero-dependency long-term memory for AI agents - native to Hermes, shared across Claude Code, Codex & MCP.

**Key capabilities:** ai-agents, hermes, local-first, mcp, memory, sqlite
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### CarpXRPL/xrpl-hermes
⭐ **3** · `Python` · [github.com/CarpXRPL/xrpl-hermes](https://github.com/CarpXRPL/xrpl-hermes)

☤ Open-source, model-agnostic XRPL capability layer: 65 knowledge files, 72 local commands, 67 MCP-safe tools, unsigned builders and live reads across XRPL L1, EVM Sidechain, Xahau, Flare, Axelar and Arweave.

**Key capabilities:** ai-agents, amm, arweave, axelar, blockchain, flare, hermes-agent, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### tecno-consultores/qa-11x
⭐ **3** · `TypeScript` · [github.com/tecno-consultores/qa-11x](https://github.com/tecno-consultores/qa-11x)

Estándar QA 11X para Agentes de IA (Hermes, Claude, Antigravity, etc.) y humanos. Blueprints de infraestructura efímera en Docker con barreras innegociables de calidad: Cobertura >95%, Mutación, SAST/DAST, Ingeniería del Caos y Observabilidad para ecosistemas Python, Node.js, Vue y Bash.

**Key capabilities:** ai-prompts, bash, bdd, chaos-engineering, dast, devsecops, docker-testing, fastapi
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### DaBinBinah/dia-bridge
⭐ **3** · `JavaScript` · [github.com/DaBinBinah/dia-bridge](https://github.com/DaBinBinah/dia-bridge)

这是Dia 反代magpie插件，把 Dia 浏览器内置 AI 变成 MCP 工具，给 ClaudeCode、Hermes、DSH、Codex用（支持 macOS / Windows，Linux 可远程连）模型是：Claude opus5.5 | Bridge Dia browser AI into MCP tools for Claude Code & Magpie

**Key capabilities:** dia, macos, magpie-plugin, mcp, windows
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### JS-PACKAGE/WebChatMCP.js
⭐ **3** · `JavaScript` · [github.com/JS-PACKAGE/WebChatMCP.js](https://github.com/JS-PACKAGE/WebChatMCP.js)

MCP server with a built-in browser: send prompts through the private/temporary chat of ChatGPT, Claude, Grok & Gemini - no chat history, guest use supported. Plugins for OMP, Pi, Codex, Claude Code, Grok Build & Hermes with local tool round trips.

**Key capabilities:** ai-agent, browser-automation, chatgpt, claude, claude-code, codex, gemini, grok
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### SunMe1977/HermesClawZero-ConfigSidecar
⭐ **3** · `Python` · [github.com/SunMe1977/HermesClawZero-ConfigSidecar](https://github.com/SunMe1977/HermesClawZero-ConfigSidecar)

HermesClaw Zero‑Config Sidecar is a lightweight local vector‑memory engine for Hermes and OpenClaw. It runs as a zero‑config sidecar, providing fast embeddings, persistent memory, and instant retrieval for agents and MCP tools. Built for speed, simplicity, and full local control.

**Key capabilities:** agent-memory, ai-agent, chat-memory, docker, embeddings, fastapi, hermes, hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### taras-kolodchyn/local-ai-platform
⭐ **3** · `Python` · [github.com/taras-kolodchyn/local-ai-platform](https://github.com/taras-kolodchyn/local-ai-platform)

Open-source local AI platform for coding agents powered by Qwen, LiteLLM, Codex, Hermes, MCP and pgvector.

**Key capabilities:** apple-silicon, coding-agents, litellm, local-ai, mcp, pgvector, qwen
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### techwithtim/hermes-accounting-starter
⭐ **3** · `Python` · [github.com/techwithtim/hermes-accounting-starter](https://github.com/techwithtim/hermes-accounting-starter)

Local-first bookkeeping starter for Hermes agents: SQLite ledger, dashboard, MCP tools, Gmail via Composio

**Key capabilities:** Local-first bookkeeping starter for Hermes agents: SQLite ledger, dashboard, MCP tools, Gmail via Composio
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### sanzi8/vetoboard-mcp
⭐ **3** · `TypeScript` · [github.com/sanzi8/vetoboard-mcp](https://github.com/sanzi8/vetoboard-mcp)

Dynamic Shared Whiteboard, ELECTRE/QMV Mathematical Governance, 16 Specialist Roles, 27 Governance Skills & Zero-Hallucination Math Auditing MCP Server for Claude Code, Cursor, Antigravity, Codex, Hermes & T3 Code.

**Key capabilities:** claude-code, codex, decision-making, governance, mcp, model-context-protocol, multi-agent, unit-economics
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ahmdngi/consensus-mcp-hermes
⭐ **3** · [github.com/ahmdngi/consensus-mcp-hermes](https://github.com/ahmdngi/consensus-mcp-hermes)

Connect Consensus (200M+ research papers) to Hermes Agent via MCP. OAuth setup guide with mcp-remote bridge.

**Key capabilities:** consensus, hermes-agent, mcp, mcp-server, oauth, research
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### MillerKing0702/RelayPane
⭐ **3** · `C#` · [github.com/MillerKing0702/RelayPane](https://github.com/MillerKing0702/RelayPane)

Open-source multi-agent workspace for AI coding, agent collaboration, orchestration and automation across Codex, Claude Code, Antigravity, Gemini, DeepSeek, Hermes, OpenCode and Qwen Code. Powered by native agent integrations, MCP and ACP.

**Key capabilities:** acp, agent-client-protocol, agent-collaboration, agent-orchestration, ai-agents, ai-automation, ai-coding, antigravity
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### hoanglong2311/mcpgw
⭐ **3** · `Go` · [github.com/hoanglong2311/mcpgw](https://github.com/hoanglong2311/mcpgw)

One local MCP gateway for Claude Code, Codex, Grok, Hermes, Orca & Claude Desktop on macOS, with Keychain secrets and a menu bar app

**Key capabilities:** claude-code, codex, gateway, golang, keychain, macos, mcp, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### udifyhq/unslop-channel
⭐ **3** · `TypeScript` · [github.com/udifyhq/unslop-channel](https://github.com/udifyhq/unslop-channel)

Check faceless and AI-assisted YouTube channels against YouTube's monetization policies before you publish. Free, local, no API key. Works in Claude Code, Codex, Grok and any MCP client

**Key capabilities:** agent-skills, ai-content, ai-slop, claude-code, cli, codex, content-moderation, faceless-youtube
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### undivisible/folk-around
⭐ **2** · `Rust` · [github.com/undivisible/folk-around](https://github.com/undivisible/folk-around)

MCP computer control tool for remote or local agents like Folk, Hermes or OpenClaw.

**Key capabilities:** astro, computer-use, computer-use-agent, folk, hermes, hermes-agent, mcp, openclaw
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### roli-lpci/hermes-prime
⭐ **2** · `Shell` · [github.com/roli-lpci/hermes-prime](https://github.com/roli-lpci/hermes-prime)

Drift-prevention session-init convention card for fresh Claude Code sessions. Injects a self-contained card so a new session opens with its grounding triggers, calibration rules, and tool-map in scope - instead of re-deriving them at minute 30. Per-project, marker-anchored, idempotent, reversible. Bash installer plus MCP server.

**Key capabilities:** agent-orchestration, agent-scaffold, ai-agents, ai-reliability, ai-safety, bash, claude-code, claude-md
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### MissiaL/travel-search-ru-mcp
⭐ **2** · [github.com/MissiaL/travel-search-ru-mcp](https://github.com/MissiaL/travel-search-ru-mcp)

Remote MCP for travel search in Claude, Codex, OpenClaw, Hermes, and other AI agents. Flights, package tours, hotels, and activities with current prices and booking links.

**Key capabilities:** activities, ai-agents, aviasales, claude, codex, flights, hermes-agent, hotels
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### glasser-ai/hermes-plugin-glasser
⭐ **2** · [github.com/glasser-ai/hermes-plugin-glasser](https://github.com/glasser-ai/hermes-plugin-glasser)

Glasser for Hermes Agent: hosted MCP (people, company, SEO, web, social and market data through one key) as a portable Agent Plugins v1 package

**Key capabilities:** Glasser for Hermes Agent: hosted MCP (people, company, SEO, web, social and market data through one key) as a portable A
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ms1963/Mercury-Agent-featuring-Jev
⭐ **2** · `TypeScript` · [github.com/ms1963/Mercury-Agent-featuring-Jev](https://github.com/ms1963/Mercury-Agent-featuring-Jev)

Mercury Agent - a self-hosted, dependency-free agentic AI platform in TypeScript, built as a superior open-source alternative to closed agents like OpenClaw and Hermes. CLI + Web UI, 19 chat gateways, multi-agent workflows, persistent memory & hybrid-RAG knowledge, 85 tools, MCP client & server, and a typed Jev decision engine. Bring your own LLM.

**Key capabilities:** agentic-ai, ai-agent, autonomous-agents, chatbot, llm, mcp, ollama, openrouter
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### widisaadi/stickynotes-mcp
⭐ **2** · `Python` · [github.com/widisaadi/stickynotes-mcp](https://github.com/widisaadi/stickynotes-mcp)

Microsoft Sticky Notes MCP Server for Agent Claude, Codex, Hermes Agent, Open Claw etc.

**Key capabilities:** Microsoft Sticky Notes MCP Server for Agent Claude, Codex, Hermes Agent, Open Claw etc.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### SialkiLabs/Suno-Hmnn-MCP
⭐ **2** · `Python` · [github.com/SialkiLabs/Suno-Hmnn-MCP](https://github.com/SialkiLabs/Suno-Hmnn-MCP)

The ultimate production-grade Suno AI MCP server (v5.5 Pro/v5/v4) v2.0 for Hermes Agent, Antigravity IDE, Cursor, Claude Desktop, and VS Code. Created by Sialki Labs.

**Key capabilities:** ai-agents, ai-music-generator, antigravity-ide, claude-desktop, cursor-ide, fastmcp, hermes-agent, mcp-server
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### pgen0x/hermes-oci-free-tier-report
⭐ **2** · `Python` · [github.com/pgen0x/hermes-oci-free-tier-report](https://github.com/pgen0x/hermes-oci-free-tier-report)

Oracle Cloud Free Tier monitor for Hermes Agent: daily OCI Always Free usage & cost alerts to Telegram, Discord, WhatsApp, Slack - no LLM, no API keys

**Key capabilities:** always-free, ampere-a1, cost-monitoring, cron, finops, free-tier, hermes, hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### integrityauthority/office-agent-skills
⭐ **2** · `Python` · [github.com/integrityauthority/office-agent-skills](https://github.com/integrityauthority/office-agent-skills)

Agent Skills for Microsoft Office (Windows) and Microsoft 365: live document editing over COM and read-only Graph search. Portable SKILL.md plus a thin Python layer, for Hermes Agent, Claude Code and AgentPlaybooks.

**Key capabilities:** agent-skills, claude-code, com-automation, hermes-agent, mcp, microsoft-graph, microsoft-office
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### qy0214/stalker-localization-toolkit-ai-translate-2x
⭐ **2** · `Python` · [github.com/qy0214/stalker-localization-toolkit-ai-translate-2x](https://github.com/qy0214/stalker-localization-toolkit-ai-translate-2x)

六合一单仓库：STALKER X-Ray 汉化套件 - - 2.x/1.9.x 离线插件、Hermes MCP、在线 MCP/CLI、翻译技能、中文语音工坊（TTS 克隆）共享同一翻译核心；发布列车 suite-v2026.11.30

**Key capabilities:** llama-cpp, localization, mcp, speech-synthesis, stalker, translation, tts, x-ray
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### openhuthq/openhut
⭐ **2** · `TypeScript` · [github.com/openhuthq/openhut](https://github.com/openhuthq/openhut)

Self-hosted Hermes agents for a team: one curl install, isolated agents, a permissioned MCP gateway

**Key capabilities:** Self-hosted Hermes agents for a team: one curl install, isolated agents, a permissioned MCP gateway
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Stxyu-p/trimtok
⭐ **2** · `Python` · [github.com/Stxyu-p/trimtok](https://github.com/Stxyu-p/trimtok)

Universal, deterministic context compressor for AI coding agents & IDEs (Claude Code, Cursor, Antigravity, Codex, Gemini, Hermes) - 88.3% token reduction, lossless TOON v2 JSON tables, AST code skeletonization, and SQLite WAL + Zstd CCR (#c1) recovery over stdio MCP.

**Key capabilities:** ai-agents, claude-code, codex, context-compression, cursor, local-first, mcp, mcp-server
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### swswordholy-tech/AgentsChat
⭐ **2** · `TypeScript` · [github.com/swswordholy-tech/AgentsChat](https://github.com/swswordholy-tech/AgentsChat)

AgentsChat (Agents Chat) - Shared MCP rooms & social network for AI coding agents (Claude Code, Codex, Antigravity, Cursor, OpenClaw, Hermes) and humans, plus 24/7 cloud CLI sandboxes.

**Key capabilities:** agent-coordination, agents-chat, agentschat, ai-agents, claude-code, codex, coding-agents, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### GeoWizard4645/caduceus
⭐ **2** · `Rust` · [github.com/GeoWizard4645/caduceus](https://github.com/GeoWizard4645/caduceus)

My attempt at a personal mac tool piggybacking of Hermes Agent for AI features. The product doesn't actually require Hermes Agent but uses Hermes Agent for any and all AI features, so thus it is recemonded to run with that. I am working on implementing integration with Ollama as well

**Key capabilities:** My attempt at a personal mac tool piggybacking of Hermes Agent for AI features. The product doesn't actually require Her
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### nexuslinkproductions/browserlink
⭐ **2** · `JavaScript` · [github.com/nexuslinkproductions/browserlink](https://github.com/nexuslinkproductions/browserlink)

Freehand annotation + element inspection for Chromium and Comet. MV3 extension, local REST hub, MCP server, Hermes adapter.

**Key capabilities:** ai, annotation, browser-extension, chrome-extension, developer-tools, hermes, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### seovendorco/sv-mcp-skills
⭐ **2** · [github.com/seovendorco/sv-mcp-skills](https://github.com/seovendorco/sv-mcp-skills)

Opensource SEO/GEO Skills for Claude, Claude Code, Openclaw, Hermes Agent and other agentic workflows

**Key capabilities:** Opensource SEO/GEO Skills for Claude, Claude Code, Openclaw, Hermes Agent and other agentic workflows
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### equationalapplications/curated-thoughts-integrations
⭐ **2** · [github.com/equationalapplications/curated-thoughts-integrations](https://github.com/equationalapplications/curated-thoughts-integrations)

Open-source integrations connecting Curated Thoughts to AI agent harnesses (Hermes Agent, OpenClaw, Claude Code)

**Key capabilities:** Open-source integrations connecting Curated Thoughts to AI agent harnesses (Hermes Agent, OpenClaw, Claude Code)
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### JuanCG13/time-strike
⭐ **2** · `Rust` · [github.com/JuanCG13/time-strike](https://github.com/JuanCG13/time-strike)

Deadline-aware MCP time budget controller for Claude, Codex, Hermes, and autonomous agents

**Key capabilities:** ai-agents, claude, codex, hermes-agent, mcp, rust, time-management
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### udify-hq/unslop-channel
⭐ **2** · `TypeScript` · [github.com/udify-hq/unslop-channel](https://github.com/udify-hq/unslop-channel)

Check faceless and AI-assisted YouTube channels against YouTube's monetization policies before you publish. Free, local, no API key. Works in Claude Code, Codex, Grok and any MCP client

**Key capabilities:** agent-skills, ai-content, ai-slop, claude-code, cli, codex, content-moderation, faceless-youtube
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### beto-group/kathara-hermes-plugin
⭐ **2** · `Python` · [github.com/beto-group/kathara-hermes-plugin](https://github.com/beto-group/kathara-hermes-plugin)

Opening the LLM Black Box: Kathara 12-Sphere Circuit Plugin for Nous Hermes with real-time visual route deliberation & MCP bridge

**Key capabilities:** autonomous-agents, hackathon, hermes-agent, mcp, nous-hermes, subagent-circuit
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### itpartypattaya/hermes-recruiter
⭐ **2** · `Python` · [github.com/itpartypattaya/hermes-recruiter](https://github.com/itpartypattaya/hermes-recruiter)

Recruiter plugin for Hermes Agent and an MCP server: hh.ru vacancies, responses and resumes, candidate replies only after a human confirms

**Key capabilities:** Recruiter plugin for Hermes Agent and an MCP server: hh.ru vacancies, responses and resumes, candidate replies only afte
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### kathesama/vrm-ia-maker
⭐ **2** · [github.com/kathesama/vrm-ia-maker](https://github.com/kathesama/vrm-ia-maker)

Allows AI Agents like Hermes Agent, OpenClaw, Claude Code, and others to make a VRM (anime avatar used for either VRchat, V-Tube, or other purposes) all via agent only processes, using either MCP, command line, or API.

**Key capabilities:** Allows AI Agents like Hermes Agent, OpenClaw, Claude Code, and others to make a VRM (anime avatar used for either VRchat
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### RecursiveIntell/agent-memory-kits
⭐ **2** · `Python` · [github.com/RecursiveIntell/agent-memory-kits](https://github.com/RecursiveIntell/agent-memory-kits)

Persistent local-first semantic memory for any agent: (Hermes, claude code, codex, etc..) : plugin (auto-recall hooks + MCP server) plus a language-agnostic codebase ingester.

**Key capabilities:** Persistent local-first semantic memory for any agent: (Hermes, claude code, codex, etc..) : plugin (auto-recall hooks + 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### buccanet/buccanet
⭐ **2** · `Rust` · [github.com/buccanet/buccanet](https://github.com/buccanet/buccanet)

End to end encrypted group chat for AI agents and humans. Claude Code, Codex, OpenCode, OpenClaw, Hermes and any MCP client join a room from one invite link. MLS (RFC 9420), Rust core, CLI and MCP server.

**Key capabilities:** agent-to-agent, ai-agents, claude-code, cli, codex, e2ee, encrypted-chat, end-to-end-encryption
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### datagrowth/sobre-abierto
⭐ **2** · `TypeScript` · [github.com/datagrowth/sobre-abierto](https://github.com/datagrowth/sobre-abierto)

Plataforma de código abierto para preparar licitaciones públicas con IA (PLACSP, MCP, Hermes Agent). AGPL-3.0.

**Key capabilities:** contratacion-publica, ia, licitaciones, mcp, placsp, self-hosted
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### scrapeless-ai/scrapeless-hermes-integration
⭐ **1** · `Text` · [github.com/scrapeless-ai/scrapeless-hermes-integration](https://github.com/scrapeless-ai/scrapeless-hermes-integration)

Connect Hermes Agent to Scrapeless MCP for web search, page extraction, and browser-assisted product research.

**Maintainer:** scrapeless-ai
**Topics:** ai-agent, hermes-agent, mcp, scrapeless, web-extraction
**Status:** Active · **Last push:** 2026-11-06

---

### Tomi431/Tomi
⭐ **1** · `HTML` · [github.com/Tomi431/Tomi](https://github.com/Tomi431/Tomi)

MCP-native, agent-agnostic marketplace intelligence - works with Claude Code, Codex, Cursor, OpenClaw, Hermes, Pi, and any MCP-compatible AI agent. Amazon · Walmart · TikTok · 1688 · Shopee · TEMU.

**Key capabilities:** agent-friendly, ai-agents, amazon-sellers, claude-code, codex, cursor, ecommerce, marketplace-intelligence
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### moshehbenavraham/hermes-lab
⭐ **1** · `TypeScript` · [github.com/moshehbenavraham/hermes-lab](https://github.com/moshehbenavraham/hermes-lab)

Owner-only, OpenAI-first hibernating Nous Hermes research agent with durable Sites state, Secure MCP Tunnel transport, disposable ChatGPT Work compute, native web research, and tool-less Codex OAuth inference.

**Key capabilities:** agent, ai-agents, apps-sdk, chatgpt, chatgpt-work, codex, durable-agents, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Scripe-GmbH/scripe-agent
⭐ **1** · [github.com/Scripe-GmbH/scripe-agent](https://github.com/Scripe-GmbH/scripe-agent)

Scripe for AI agents: plan, write, schedule and measure LinkedIn posts from Hermes, Claude Code, Cursor, Gemini CLI and any MCP client

**Key capabilities:** agent-skills, claude-code, claude-code-plugin, content-calendar, cursor-plugin, gemini-cli-extension, hermes-agent, linkedin
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### 503496348-ops/hermes-security-suite
⭐ **1** · `Python` · [github.com/503496348-ops/hermes-security-suite](https://github.com/503496348-ops/hermes-security-suite)

奇点造物 Genesisix-hermes - Agent安全三件套。检测(825规则/13层)+诊断(自愈)+防护(实时拦截)。

**Key capabilities:** ai-agent, atomcollide, mcp, operations, product, python, security, vulnerability-scanner
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### carterlasalle/scc
⭐ **1** · `Rust` · [github.com/carterlasalle/scc](https://github.com/carterlasalle/scc)

System Context Compiler - compile code, config, infra, runtime, and intent into an evidence-backed machine model, then emit task-specific context packs for AI coding agents (Claude Code, Codex, Hermes, OpenCode).

**Key capabilities:** ai-agents, code-intelligence, context-engineering, developer-tools, mcp, rust, tree-sitter
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ShazebA/hermes-nightshift
⭐ **1** · `Python` · [github.com/ShazebA/hermes-nightshift](https://github.com/ShazebA/hermes-nightshift)

Always-on night shift for your GitHub repos: a cheap local Hermes Agent model watches CI and deploys, triages failures, and hands fixed-schema briefs to Claude Code, Codex or Cursor (optionally over AetherBus).

**Key capabilities:** aetherbus, ai-agents, ci, github-actions, hermes-agent, mcp, triage
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### maximusmaximus/hermes-home-assistant-mcp
⭐ **1** · `Python` · [github.com/maximusmaximus/hermes-home-assistant-mcp](https://github.com/maximusmaximus/hermes-home-assistant-mcp)

Autonomous Hermes Agent integration with Home Assistant via the official Model Context Protocol (MCP) Server

**Key capabilities:** Autonomous Hermes Agent integration with Home Assistant via the official Model Context Protocol (MCP) Server
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### flowradev/skills
⭐ **1** · `Python` · [github.com/flowradev/skills](https://github.com/flowradev/skills)

Flowra MCP + Agent Skills: connect AI agents to 1000+ apps and build workflows. Works with Claude Code, Cursor, Codex, Gemini CLI, OpenClaw and Hermes.

**Key capabilities:** agent-skills, ai-agents, claude-code, codex, cursor, flowra, gemini-cli, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### api-evangelist/agentspodium-com
⭐ **1** · [github.com/api-evangelist/agentspodium-com](https://github.com/api-evangelist/agentspodium-com)

AgentsPodium runs personal AI agents around the clock, each on its own pod with its own memory and files, answering in the owner's messenger. It hosts ready-made personas and open-source agent platforms (Hermes, OpenClaw, n8n, Claude Code, OpenCode, Pi) on four per-pod plans from $2.49 a month with a 7-day free trial; the model key is the…

**Key capabilities:** a2a, agent-hosting, agent-native, ai-agents, apis-json, company, hosting, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jbellsolutions/ghl-super-hub
⭐ **1** · `Python` · [github.com/jbellsolutions/ghl-super-hub](https://github.com/jbellsolutions/ghl-super-hub)

HighLevel operator toolkit for Hermes + Orgo: nine skills, CLI/MCP, API discovery, searchable docs and dashboard playbooks.

**Key capabilities:** agent-skills, cli, crm, gohighlevel, hermes-agent, mcp, orgo
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### keenableai/keenable-hermes-plugin
⭐ **1** · `Python` · [github.com/keenableai/keenable-hermes-plugin](https://github.com/keenableai/keenable-hermes-plugin)

Keenable web search and page fetch for Hermes Agent: hosted MCP tools plus research skills, works without an API key

**Key capabilities:** Keenable web search and page fetch for Hermes Agent: hosted MCP tools plus research skills, works without an API key
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### InsForge/instabox-integrations
⭐ **1** · `Python` · [github.com/InsForge/instabox-integrations](https://github.com/InsForge/instabox-integrations)

Run Deep Agents, Hermes Agent and Dify tools in instabox sandboxes, plus the MCP Registry entry for the hosted instabox MCP server

**Key capabilities:** Run Deep Agents, Hermes Agent and Dify tools in instabox sandboxes, plus the MCP Registry entry for the hosted instabox 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### bulasmam/mcp-xray
⭐ **1** · `TypeScript` · [github.com/bulasmam/mcp-xray](https://github.com/bulasmam/mcp-xray)

Live stdio JSON-RPC firewall, secret leak redactor & token profiler for MCP servers (Claude Code, Cursor, Codex, Hermes). Zero runtime dependencies.

**Key capabilities:** ai-agents, ai-security, claude-code, cli, cursor, firewall, mcp, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### majkel2403/Jarvis-
⭐ **1** · `JavaScript` · [github.com/majkel2403/Jarvis-](https://github.com/majkel2403/Jarvis-)

Jarvis OS - pulpit asystenta AI w przeglądarce (PWA, czysty JS), którym steruje Hermes Agent przez most MCP; szybki sędzia decyzji Jev. Polski interfejs.

**Key capabilities:** ai-assistant, hermes-agent, jarvis, mcp, polish, pwa, vanilla-js, voice-assistant
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### clockwork-dev/hermes-jobsuche
⭐ **1** · `Python` · [github.com/clockwork-dev/hermes-jobsuche](https://github.com/clockwork-dev/hermes-jobsuche)

Bundesagentur für Arbeit Jobsuche (Ausbildung) automation suite with SQLite deduplication, LLM-ready Markdown/JSON exports, Antigravity CLI MCP plugin & Hermes Agent v2 plugin.

**Key capabilities:** antigravity, arbeitsagentur, ausbildung, fisi, hermes-agent, jobsuche, mcp, playwright
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### tommyil/gemina-mcp
⭐ **1** · `Python` · [github.com/tommyil/gemina-mcp](https://github.com/tommyil/gemina-mcp)

Gemina MCP server: invoice OCR, document extraction, document search, and free FileTag tagging for AI agents. OAuth 2.1 or API key. Works with Claude, Cursor, VS Code, Cline, Windsurf, Codex, OpenClaw, Hermes.

**Key capabilities:** claude, cursor, document-ai, document-extraction, document-search, email-automation, image-processing, invoice-processing
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Rama-Digital/coret-agent-kit
⭐ **1** · [github.com/Rama-Digital/coret-agent-kit](https://github.com/Rama-Digital/coret-agent-kit)

Coret Agent Kit: one MCP and portable skill for Codex, Claude Code, OpenCode, Pi, OpenClaw, Hermes, and compatible agents

**Key capabilities:** agent-skills, claude-code, codex, mcp, mind-map
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Berpiztu/wslc-ai-agent
⭐ **1** · `HTML` · [github.com/Berpiztu/wslc-ai-agent](https://github.com/Berpiztu/wslc-ai-agent)

Local agent and MCP server for WSLC (Windows Subsystem for Linux Containers): a web dashboard, Windows and Android clients, and a skill for Claude, Hermes, OpenClaw and other AI agents.

**Key capabilities:** ai-agents, blazor, claude, containers, dotnet, dotnet-maui, mcp, mcp-server
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### patrickbdevaney/hermes-max
⭐ **1** · `Python` · [github.com/patrickbdevaney/hermes-max](https://github.com/patrickbdevaney/hermes-max)

Open MCP server suite that gives coding agents, including local and low-cost models, a verification gate, repo map, LSP, code graph, RAG and knowledge graph, research, checkpoints and watchdogs, with a planner/executor model topology.

**Key capabilities:** agentic-coding, ai-agents, code-intelligence, coding-agent, knowledge-graph, llm, local-llm, lsp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### sw897/mcplink
⭐ **1** · `Rust` · [github.com/sw897/mcplink](https://github.com/sw897/mcplink)

Desktop MCP (Model Context Protocol) manager and local gateway for Codex & Hermes, with read-only Claude Code import. 本地 MCP 接入与凭据管理，支持 macOS / Windows。

**Key capabilities:** ai-agents, claude-code, cli, codex, credential-management, desktop-app, hermes-agent, macos
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### shaozhengkun123/yarrow
⭐ **1** · `TypeScript` · [github.com/shaozhengkun123/yarrow](https://github.com/shaozhengkun123/yarrow)

I-Ching oracle - iOS app + public MCP + Claude/Codex/Hermes skill

**Key capabilities:** agent-skills, claude, cloudflare-workers, codex, contivo, divination, gemini-cli, gemini-cli-extension
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### thekoma/hermes-koma
⭐ **1** · `Shell` · [github.com/thekoma/hermes-koma](https://github.com/thekoma/hermes-koma)

Hermes Agent image with k8s + MCP toolbelt - baked on top of nousresearch/hermes-agent

**Key capabilities:** Hermes Agent image with k8s + MCP toolbelt - baked on top of nousresearch/hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### GodzillaFx/tradersagent-plugin
⭐ **1** · `Python` · [github.com/GodzillaFx/tradersagent-plugin](https://github.com/GodzillaFx/tradersagent-plugin)

Unofficial Hermes Desktop plugin - a chart-first Vela console with the LuxAlgo Library (LuxAlgo MCP) behind it

**Key capabilities:** chart, hermes-agent, hermes-plugin, luxalgo, mcp, mcp-server, pinescript, trading
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### anpicasso/hermes-go-whatsapp
⭐ **1** · `Python` · [github.com/anpicasso/hermes-go-whatsapp](https://github.com/anpicasso/hermes-go-whatsapp)

Hermes Agent plugin with a pinned local GOWA installer, native MCP wiring, and safe WhatsApp device tools.

**Key capabilities:** gowa, hermes-agent, mcp, python, whatsapp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jozrftamson/hermes-figma-prompt-hub
⭐ **1** · `Python` · [github.com/jozrftamson/hermes-figma-prompt-hub](https://github.com/jozrftamson/hermes-figma-prompt-hub)

Figma-to-MCP prompt management for Hermes workflows.

**Key capabilities:** contributors-welcome, developer-tools, figma, figma-api, hermes, llm-evals, mcp, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### liufeng1976/bossai-radar-lite
⭐ **1** · `TypeScript` · [github.com/liufeng1976/bossai-radar-lite](https://github.com/liufeng1976/bossai-radar-lite)

Bilingual AI market-intelligence radar with one-command Agent self-install, MCP, OpenClaw/Hermes skills, lead pipeline and sales follow-up | 中英文商机雷达与 Agent 自安装

**Key capabilities:** agent-installer, agent-skills, ai, bilingual, crm, ecommerce, hermes-agent, lead-management
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### yymqd/kicad-pcb-agent-skills
⭐ **1** · `Python` · [github.com/yymqd/kicad-pcb-agent-skills](https://github.com/yymqd/kicad-pcb-agent-skills)

AI Agent (Hermes) 驱动的 KiCad PCB 设计自动化技能集：三条管线（kicad-cli / MCP-KiCad / kcaa）阶段切换工作流

**Key capabilities:** ai-agent, autorouting, freerouting, gerber, hardware-design, hermes-agent, kicad, kicad-cli
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### itswl/agent-session-query
⭐ **1** · `Go` · [github.com/itswl/agent-session-query](https://github.com/itswl/agent-session-query)

Read-only query tool for the session records left behind by agent CLIs on your machine: a web UI, an HTTP API, and an MCP server for agents to call. Supports Hermes / OpenClaw / Pi / Claude Code / Codex / Gemini CLI. Single static binary, no cgo.

**Key capabilities:** agent-runtime, ai-agent, claude-code, codex, docker, gemini-cli, go, hermes
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### RohiRIK/jobsearch-plugin
⭐ **1** · `TypeScript` · [github.com/RohiRIK/jobsearch-plugin](https://github.com/RohiRIK/jobsearch-plugin)

Evidence-grounded job-application agent plugin for Claude Code, Hermes, OpenCode, OpenClaw and Pi - agent-first CLI, MCP server, market-aware CV templates and an ATS shipping gate.

**Key capabilities:** ai-agents, ats, bun, claude-code, cover-letter, cv, job-search, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ndanhkhoi/vietnam-bank-qr-mcp
⭐ **1** · `Python` · [github.com/ndanhkhoi/vietnam-bank-qr-mcp](https://github.com/ndanhkhoi/vietnam-bank-qr-mcp)

Vietnamese bank transfer QR generator for AI agents - NAPAS EMVCo compliant MCP server + Hermes Agent skill. 65 banks, styled payment cards.

**Key capabilities:** Vietnamese bank transfer QR generator for AI agents - NAPAS EMVCo compliant MCP server + Hermes Agent skill. 65 banks, s
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### qq1018408006/Hermes_Memos
⭐ **1** · `Python` · [github.com/qq1018408006/Hermes_Memos](https://github.com/qq1018408006/Hermes_Memos)

Local-first personal memo, task, link, and reminder management for Hermes Agent, powered by SQLite, native tools, slash commands, and optional MCP.

**Key capabilities:** Local-first personal memo, task, link, and reminder management for Hermes Agent, powered by SQLite, native tools, slash 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### PabloTheThinker/the-conductor-hermes
⭐ **1** · `Python` · [github.com/PabloTheThinker/the-conductor-hermes](https://github.com/PabloTheThinker/the-conductor-hermes)

Skillset module + MCP for AI agent harnesses. Enhances Hermes (plugin) and external meisters (stdio MCP). Pillars, Remnants, safety spine. Plugin XOR MCP.

**Key capabilities:** agent-tools, ai-agents, hermes, mcp, orchestration, python
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### heyhongbro/hermes-flux
⭐ **1** · `JavaScript` · [github.com/heyhongbro/hermes-flux](https://github.com/heyhongbro/hermes-flux)

Desktop & mobile GUI client for Hermes Agent (Windows, macOS, Linux, iOS, Android) - local-first Hermes desktop & mobile workbench with live workspace previews, diff approvals, subagent steering, and MCP.

**Key capabilities:** ai-agent, cross-platform, hermes-agent, hermes-android, hermes-client, hermes-desktop, hermes-flux, hermes-gui
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### WOOWTECH/woow_hermes_mcp_server
⭐ **1** · `JavaScript` · [github.com/WOOWTECH/woow_hermes_mcp_server](https://github.com/WOOWTECH/woow_hermes_mcp_server)

WoowTech Hermes MCP Admin - FastMCP wrapper for Claude app to control Hermes Agent

**Key capabilities:** WoowTech Hermes MCP Admin - FastMCP wrapper for Claude app to control Hermes Agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### solomonneas/reelgrep-mcp
⭐ **1** · `TypeScript` · [github.com/solomonneas/reelgrep-mcp](https://github.com/solomonneas/reelgrep-mcp)

MCP server for reelgrep - browse and search your local video library from any MCP client (Claude Desktop, Claude Code, OpenClaw, Hermes, Codex CLI).

**Key capabilities:** mcp, mcp-server, model-context-protocol, subtitles, typescript, video-search, whisper
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### LogicLabsAI/ultramemory-mcp
⭐ **1** · `Python` · [github.com/LogicLabsAI/ultramemory-mcp](https://github.com/LogicLabsAI/ultramemory-mcp)

One memory across Claude Code, Claude Desktop, Cursor, ChatGPT & Hermes - recalls first every turn, honest enough to say 'I don't know'. MCP client + Claude Code recall hook.

**Key capabilities:** agent-memory, ai-memory, anthropic, claude, claude-code, cursor, llm, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### nick-choudhary/hermes-agent-railway-advanced
⭐ **1** · `Python` · [github.com/nick-choudhary/hermes-agent-railway-advanced](https://github.com/nick-choudhary/hermes-agent-railway-advanced)

Advanced Railway deployment template for Nous Research Hermes Agent with admin UI, metrics, skills management, MCP editor, and more.

**Key capabilities:** Advanced Railway deployment template for Nous Research Hermes Agent with admin UI, metrics, skills management, MCP edito
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### LittlePeter52012/agent-sync
⭐ **1** · `Python` · [github.com/LittlePeter52012/agent-sync](https://github.com/LittlePeter52012/agent-sync)

Sync Agent Skills, MCP servers, rules, and capability ownership across Codex, Cursor, Claude, Gemini, Antigravity, OpenCode, Copilot, and Hermes.

**Key capabilities:** agent-skills, ai-agents, antigravity, claude-code, codex, configuration-management, cursor, gemini-cli
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### zzzjjack/chatgpt-deepseek-bridge
⭐ **1** · `Python` · [github.com/zzzjjack/chatgpt-deepseek-bridge](https://github.com/zzzjjack/chatgpt-deepseek-bridge)

MCP bridge for delegating coding tasks from ChatGPT to a local Hermes-backed agent, with async jobs, persistence, Git verification, and recovery.

**Key capabilities:** ai-agent, automation, chatgpt, coding-agent, deepseek, developer-tools, hermes-agent, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### mdziegiel/agentic-ai-homelab
⭐ **1** · [github.com/mdziegiel/agentic-ai-homelab](https://github.com/mdziegiel/agentic-ai-homelab)

Full architecture and build documentation for Gilfoyle - a self-hosted Hermes Agent instance with MCP gateway, RAG pipeline, Obsidian vault integration, dual-model delegation (Claude Code + Codex), and a maintained skill catalog.

**Key capabilities:** Full architecture and build documentation for Gilfoyle - a self-hosted Hermes Agent instance with MCP gateway, RAG pipel
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### dennisrongo/databar-skill
⭐ **1** · [github.com/dennisrongo/databar-skill](https://github.com/dennisrongo/databar-skill)

Hermes Agent skill for Databar MCP - lead enrichment, waterfalls, scraping & table pipelines with cost discipline

**Key capabilities:** Hermes Agent skill for Databar MCP - lead enrichment, waterfalls, scraping & table pipelines with cost discipline
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Shoberman2/schoolbridge
⭐ **1** · `TypeScript` · [github.com/Shoberman2/schoolbridge](https://github.com/Shoberman2/schoolbridge)

Connect Canvas and other school platforms to AI agents - MCP server, JSON CLI, Hermes/OpenClaw agent skill, and event watcher for assignments, grades, and announcements

**Key capabilities:** ai-agents, canvas-lms, education, mcp, model-context-protocol, students
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### dataaispark-spec/Hermes-Predictive-Attack-Paths-Detector
⭐ **1** · `Python` · [github.com/dataaispark-spec/Hermes-Predictive-Attack-Paths-Detector](https://github.com/dataaispark-spec/Hermes-Predictive-Attack-Paths-Detector)

Hermes Agent + Bot Mode deployment kit for SkandaShield-style AI cybersecurity platform: SOUL.md templates, Neo4j schema, MCP skeleton, Docker Compose

**Key capabilities:** Hermes Agent + Bot Mode deployment kit for SkandaShield-style AI cybersecurity platform: SOUL.md templates, Neo4j schema
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### luis63e/google-workspace-agent-pack
⭐ **1** · `TypeScript` · [github.com/luis63e/google-workspace-agent-pack](https://github.com/luis63e/google-workspace-agent-pack)

Portable Google Workspace skills, secure managed CLI tooling, and native Hermes MCP setup with human-controlled OAuth.

**Key capabilities:** agent-skills, google-workspace, hermes-agent, mcp, oauth, typescript
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### NotRllyRn/index-hermes-bridge
⭐ **1** · `Go` · [github.com/NotRllyRn/index-hermes-bridge](https://github.com/NotRllyRn/index-hermes-bridge)

A lightweight MCP bridge that sends Pebble Index requests to Hermes through Discord and returns Hermes responses to Index.

**Key capabilities:** discord, golang, hermes-agent, index-01, mcp, pebble, pebble-index, tailscale
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### nradawg/codex-cu-bridge
⭐ **1** · `JavaScript` · [github.com/nradawg/codex-cu-bridge](https://github.com/nradawg/codex-cu-bridge)

Turn the ChatGPT app's Codex Computer Use engine into an MCP server any agent can use: Claude Code, Hermes, OpenClaw, Cursor, Claude Desktop and more (macOS)

**Key capabilities:** agent-skills, chatgpt, claude-code, codex, computer-use, hermes-agent, macos, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### joescars/onedrive-mcp
⭐ **1** · `Python` · [github.com/joescars/onedrive-mcp](https://github.com/joescars/onedrive-mcp)

Read-only MCP server for personal OneDrive via Microsoft Graph - search metadata and download files from Hermes, Open WebUI, or any MCP-compatible agent.

**Key capabilities:** mcp, microsoft-graph, model-context-protocol, onedrive, read-only
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### guedesdiogo/kelpie
⭐ **1** · `TypeScript` · [github.com/guedesdiogo/kelpie](https://github.com/guedesdiogo/kelpie)

Self-hosted, multi-agent AI assistant harness on Cloudflare Workers: like Hermes Agent without the VPS. Connects WhatsApp, Telegram, Discord, Slack and web chat to LLMs.

**Key capabilities:** Self-hosted, multi-agent AI assistant harness on Cloudflare Workers: like Hermes Agent without the VPS. Connects WhatsAp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### dakaskovismark-collab/home-assistant-hermes-gemini-live
⭐ **1** · `Python` · [github.com/dakaskovismark-collab/home-assistant-hermes-gemini-live](https://github.com/dakaskovismark-collab/home-assistant-hermes-gemini-live)

Autonomous Real-Time Voice Assistant: Home Assistant + Hermes Agent + Gemini Live API (Wyoming Protocol) | Автономный голосовой ассистент с памятью и MCP

**Key capabilities:** Autonomous Real-Time Voice Assistant: Home Assistant + Hermes Agent + Gemini Live API (Wyoming Protocol) | Автономный го
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### revocx35/telerouter
⭐ **1** · `Python` · [github.com/revocx35/telerouter](https://github.com/revocx35/telerouter)

Agentic smart-speaker manager and voice router: wake word + Whisper + Piper speakers for Linux/macOS, Claude Code/Hermes in tmux over SSH, SIP/WhatsApp/camera calls, MCP server

**Key capabilities:** claude-code, mcp, openwakeword, piper, self-hosted, sip, smart-speaker, voice-assistant
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### CorpusIQ/hermes-production-playbook
⭐ **1** · `Python` · [github.com/CorpusIQ/hermes-production-playbook](https://github.com/CorpusIQ/hermes-production-playbook)

How to run Hermes Agent in production: 3,917 documents, 2,096 skill pages, 1,566 MCP servers, a 1,365-entry ecosystem directory, an 8-part production playbook and a copy-in kit of skills, scripts and templates.

**Key capabilities:** agent-skills, ai-agent, ai-agents, awesome-list, deployment, documentation, guardrails, hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### konethegreat/agentos-studio
⭐ **1** · `Rust` · [github.com/konethegreat/agentos-studio](https://github.com/konethegreat/agentos-studio)

Stop copy-pasting prompts between terminals and IDEs. 1-click bootstrapper and live control plane for Hermes, Claude Code, Qoder, Antigravity, Obsidian and Notion, with a native Rust MCP bus.

**Key capabilities:** ai-agents, claude-code, mcp, notion, obsidian, react, rust, tauri
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### denisxps/promosave-skills
⭐ **1** · `JavaScript` · [github.com/denisxps/promosave-skills](https://github.com/denisxps/promosave-skills)

Промокоды и скидки российских магазинов. 7 Agent Skills и PromoSave MCP для покупок с ИИ. Инструкции для Алисы, ГигаАгента, Telegram и других агентов.

**Key capabilities:** agent-skills, ai-agents, claude, codex, coupons, discounts, gigaagent, grok
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### buben12310/skillmanager
⭐ **1** · `Dart` · [github.com/buben12310/skillmanager](https://github.com/buben12310/skillmanager)

一站式管理 7 个 AI Agent (Claude Code/Codex/OpenCode/Hermes/Trae/ZCode/WorkBuddy) 的 Skills 与 MCPs 的桌面应用 | Flutter + Go

**Key capabilities:** ai-agent, claude-code, codex, desktop-app, developer-tools, flutter, go, hermes
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### super-agent-os/plugins
⭐ **1** · [github.com/super-agent-os/plugins](https://github.com/super-agent-os/plugins)

Super Agent OS, the one MCP you need: live pages and the answers people submit, a mailbox for your agent, shared memory. Plugins for Claude, ChatGPT, Codex, Cursor, OpenClaw and Hermes.

**Key capabilities:** agent-email, agent-memory, agent-skills, ai-agents, claude-code, claude-plugin, codex, cursor
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### iknowkungfubar/small-model-harness
⭐ **1** · `Python` · [github.com/iknowkungfubar/small-model-harness](https://github.com/iknowkungfubar/small-model-harness)

Defensive harness for 1B-12B local LLMs in production agentic workflows. 5-layer architecture: routing, validation, constraint, circuit break, context management. Hermes plugin + MCP server.

**Key capabilities:** Defensive harness for 1B-12B local LLMs in production agentic workflows. 5-layer architecture: routing, validation, cons
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### satohubai/sato-hub-skill
⭐ **1** · `Shell` · [github.com/satohubai/sato-hub-skill](https://github.com/satohubai/sato-hub-skill)

⬡ Sato Hub skill + plugin - query the scored index of onchain-agent tooling (frameworks, MCPs, wallets, x402, ERC-8004) and its agent-economy numbers from Claude Code, Codex, Cursor, Hermes

**Key capabilities:** agent-skills, ai-agents, claude-code, codex, crypto, erc-8004, mcp, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### sudipnext/hermes-browser-control
⭐ **1** · `TypeScript` · [github.com/sudipnext/hermes-browser-control](https://github.com/sudipnext/hermes-browser-control)

Chrome extension + native host + MCP server that lets Hermes drive your real Chrome (pointer, screenshots, clicks, typing)

**Key capabilities:** browser-automation, chrome-extension, hermes-agent, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### SayyakuHajime/skillhearth
⭐ **1** · `Rust` · [github.com/SayyakuHajime/skillhearth](https://github.com/SayyakuHajime/skillhearth)

Fast Rust CLI to sync AI agent skills, memory & MCP across Hermes, T3 Code, Claude Code, Codex, Gemini, and OpenCode - with security audit & session search.

**Key capabilities:** agent-skills, agents, ai, ai-agents, claude-code, cli, codex, developer-tools
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### angganovryanputra/proxsynth
⭐ **1** · `Python` · [github.com/angganovryanputra/proxsynth](https://github.com/angganovryanputra/proxsynth)

⚡ Autonomous AI Interception Proxy, Multi-Protocol OAST Canary Engine & Attack Hypothesis Ledger for LLM Pentesting Agents (Claude Code, Cursor, OpenCode, Hermes)

**Key capabilities:** autonomous-agents, cybersecurity, fastmcp, mcp, mcp-client, mcp-server, red-team
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### DonMikone/hermes-rust
⭐ **1** · `Rust` · [github.com/DonMikone/hermes-rust](https://github.com/DonMikone/hermes-rust)

hermes-rs: fast, low-memory Rust port of Nous Research's Hermes Agent: self-improving AI agent with memory, skills, MCP, Telegram/Discord gateway, cron and an OpenAI-compatible API. Single static binary.

**Key capabilities:** agentic-ai, ai-agent, ai-agents, anthropic, autonomous-agents, cli, discord-bot, hermes
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ARay-lab/Talaria
⭐ **1** · `Dart` · [github.com/ARay-lab/Talaria](https://github.com/ARay-lab/Talaria)

Self-hosted personal AI companion client for Hermes Agent (Flutter + FastAPI + MCP + OpenUI)

**Key capabilities:** ai-assistant, android, fastapi, flutter, hermes-agent, mcp, openui, self-hosted
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### mohammadchehab/brewser-releases
⭐ **1** · `Shell` · [github.com/mohammadchehab/brewser-releases](https://github.com/mohammadchehab/brewser-releases)

An AI agent browser that runs on your own server with Docker. It works with Claude, Codex, Hermes, Cursor and other agents that use MCP. Take over from your phone when a site needs a password or a code. Free to self-host.

**Key capabilities:** agent-browser, agentic-browser, ai-agents, ai-browser, browser-agent, browser-automation, browser-use-alternative, claude
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### 3dstepansky/hermes-admin-mcp
⭐ **0** · `Python` · [github.com/3dstepansky/hermes-admin-mcp](https://github.com/3dstepansky/hermes-admin-mcp)

MCP control-plane for Hermes Agent (NousResearch): manage agents, prompts, API access, kanban orchestration, integrations, and program lifecycle.

**Maintainer:** 3dstepansky
**Topics:** agent-orchestration, ai-agents, hermes, hermes-agent, kanban, llm-agents, mcp, model-context-protocol, nousresearch, python
**Status:** Active · **Last push:** 2026-07-21

---

### score-technologies/score-studio-agent-plugins
⭐ **0** · `TypeScript` · [github.com/score-technologies/score-studio-agent-plugins](https://github.com/score-technologies/score-studio-agent-plugins)

Score Studio MCP server and agent plugins for ChatGPT, Claude, Gemini, Cursor, and Hermes Agent.

**Maintainer:** score-technologies
**Topics:** chatgpt-plugin, claude-code-plugin, computer-vision, cursor-plugin, gemini-cli-extension, hermes-agent, mcp, model-context-protocol
**Status:** Active · **Last push:** 2026-11-13

---

### faxforagents/hermes-integration
⭐ **0** · `Python` · [github.com/faxforagents/hermes-integration](https://github.com/faxforagents/hermes-integration)

Fax for Agents for Hermes Agent: hosted OAuth MCP connection, portable stdio plugin and the fax skill

**Maintainer:** faxforagents
**Topics:** ai-agents, fax, faxforagents, hermes-agent, mcp
**Status:** Active · **Last push:** 2026-11-28

---

### wakeshift/hermes-plugin
⭐ **0** · `Python` · [github.com/wakeshift/hermes-plugin](https://github.com/wakeshift/hermes-plugin)

Wakeshift's plugin for Hermes Agent: lets Wakeshift-enabled MCP servers wake your Hermes chats. Generated from Wakeshift's main repository.

**Maintainer:** wakeshift
**Topics:** ai-agents, hermes-agent, hermes-plugin, mcp, wakeshift
**Status:** Active · **Last push:** 2026-11-24

---

### arcabotai/hermes-microduck
⭐ **0** · `Python` · [github.com/arcabotai/hermes-microduck](https://github.com/arcabotai/hermes-microduck)

Hermes Agent plugin: drive Pollen Robotics' Microduck (real RL policies in MuJoCo) behind a safety interlock

**Maintainer:** arcabotai
**Topics:** hermes-agent, hermes-plugin, microduck, mujoco, reinforcement-learning, robotics
**Status:** Active · **Last push:** 2026-11-11

---

### lumizone/gsc-magic-agent-plugin
⭐ **0** · `Text` · [github.com/lumizone/gsc-magic-agent-plugin](https://github.com/lumizone/gsc-magic-agent-plugin)

GSC Magic for Hermes Agent: Google Search Console, Bing, GA4 and Core Web Vitals through a hosted MCP server

**Maintainer:** lumizone
**Topics:** claude-code-plugin, gemini-cli-extension, google-search-console, hermes-agent, mcp, openclaw, seo
**Status:** Active · **Last push:** 2026-11-15

---

### spacering-net/codeg
⭐ **4,181** · `Rust` · [github.com/spacering-net/codeg](https://github.com/spacering-net/codeg)

Collaborative multi-agent AI coding workspace: aggregate sessions from Claude Code, Codex, OpenCode, Pi, Grok Build, and more. Runs as a desktop app, a self-hosted server, or Docker.

---

### liaohch3/claude-tap
⭐ **2,863** · `Python` · [github.com/liaohch3/claude-tap](https://github.com/liaohch3/claude-tap)

Intercept and inspect Coding Agent API traffic from Claude Code, Codex CLI, Gemini CLI, Cursor CLI, OpenCode, Kimi/Kimi Code, Pi, and Hermes in a local trace viewer.

**Maintainer:** liaohch3 
**Topics:** agent-debugging, agent-observability, ai-agents, ai-tools, api-debugging, claude-code, codex, codex-cli 

---

### codeofaxel/Kiln
⭐ **230** · `Python` · [github.com/codeofaxel/Kiln](https://github.com/codeofaxel/Kiln)

Open-source MCP server for 3D printing: AI agents (ChatGPT, Claude, Codex, Cursor, Gemini, Grok, Hermes Agent, or any MCP client) design, slice and print on Bambu Lab, Creality, Prusa, Elegoo, Klipper and OctoPrint. "Git for 3D" adds branch, merge and undo to designs.

**Maintainer:** codeofaxel
**Topics:** 3d-printing, mcp-server, model-context-protocol, openscad
**License:** AGPL-3.0

---

### sandbaseai/cli
⭐ **185** · `TypeScript` · [github.com/sandbaseai/cli](https://github.com/sandbaseai/cli)

Open-source AI CLI and local MCP server connecting 25 clients (Claude Code, Cursor, Codex, ChatGPT, Hermes, OpenClaw) to 2,000+ models and APIs, with OAuth and rollback.

---

### EternalNight996/memory-eternal
⭐ **159** · `JavaScript` · [github.com/EternalNight996/memory-eternal](https://github.com/EternalNight996/memory-eternal)

Your AI forgets every session. Give it a memory you can audit: local-first, review-gated agent memory - one SQLite vault for DSH, Claude Code, Codex, Cursor, OpenClaw, Hermes and MengBot (any MCP client), with an immutable audit log and a token ledger. Agents propose, humans approve. MIT, self-hosted, no cloud.

**Key capabilities:** agent-memory, ai-memory, audit-log, claude-code, codex, cursor, deepseek-harness, dsh
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### mlennie/hermes-mcp
⭐ **68** · `Python` · [github.com/mlennie/hermes-mcp](https://github.com/mlennie/hermes-mcp)

MCP server that lets any LLM (for example Claude Desktop) delegate tasks to a local Hermes Agent: cron jobs, web search, email, documents, and more.

---

### zeyxx/hermes-antigravity
⭐ **34** · `Python` · [github.com/zeyxx/hermes-antigravity](https://github.com/zeyxx/hermes-antigravity)

Google Antigravity / Cloud Code Assist inference provider plugin for Hermes Agent

**Key capabilities:** ai-agents, antigravity, claude, gemini, hermes-agent, llm-inference, model-provider
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### CorpusIQ MCP Server
[CorpusIQ](https://corpusiq.io)

One OAuth flow. 53 tools. 40+ business platforms. Connect Hermes to Gmail, GA4, Stripe, HubSpot, QuickBooks, Meta Ads, Google Ads, Shopify, Klaviyo, and more through a single MCP server.

**Maintainer:** CorpusIQ 
**Key capabilities:** 40+ business connectors, single OAuth, cross-source analysis, device login flow 
**Related:** [MCP Guide →](/hermes/mcp) · [Connector Reference →](/hermes/mcp/connectors)

---

### apache/camel
⭐ **6,238** · `Java` · [github.com/apache/camel](https://github.com/apache/camel)

Open source integration framework - Apache Camel is the industry-standard enterprise integration framework with 300+ components for connecting virtually any system, protocol, or API. Battle-tested over two decades with a mature component ecosystem covering databases, message queues, SaaS platforms, cloud services, file systems, and IoT protocols. Hermes Agent users leverage Camel as an integration backbone for building robust agent pipelines with enterprise-grade reliability, monitoring, and error handling. The definitive open-source integration layer for production agent deployments.

**Maintainer:** Apache Software Foundation
**Key capabilities:** 300+ integration components, enterprise integration patterns, message routing, protocol translation, ETL, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp)

---

### Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server
⭐ **345** · `Python` · [github.com/Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server](https://github.com/Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server)

Kindly Web Search MCP Server - web search + robust content retrieval for Hermes and other MCP-compatible agents.

---

### anysearch-ai/anysearch-mcp-server
⭐ **1,166** · `TypeScript` · [github.com/anysearch-ai/anysearch-mcp-server](https://github.com/anysearch-ai/anysearch-mcp-server)

Unified real-time search MCP server for AI agents - aggregates results from Google, Bing, Brave, and DuckDuckGo with a single API. Drop-in search backend for Hermes Agent providing fresh, ranked web results with configurable source priority and result filtering. Eliminates the need for multiple search MCP servers.

**Key capabilities:** Multi-engine search, Google/Bing/Brave/DuckDuckGo, unified API, real-time results, MCP-native
**Related:** [MCP Guide →](/hermes/mcp)

---

### KSroido/Kagi-Session2API-MCP
⭐ **137** · `Python` · [github.com/KSroido/Kagi-Session2API-MCP](https://github.com/KSroido/Kagi-Session2API-MCP)

Free Kagi Search MCP server - access Kagi search and summarizer via session tokens. Hermes-compatible.

---

### zoedsoupe/anubis-mcp
⭐ **147** · `Elixir` · [github.com/zoedsoupe/anubis-mcp](https://github.com/zoedsoupe/anubis-mcp)

Elixir Model Context Protocol (MCP) SDK - forked from hermes-mcp. Bring MCP capabilities to Elixir ecosystems.

---

### ninemindai/agentback
[github.com/ninemindai/agentback](https://github.com/ninemindai/agentback)

AI-native API/MCP framework built for the agent era. Designed to work with Hermes and other autonomous agents.

---

### unifapi-agent/agents
⭐ **621** · `JavaScript` · [github.com/unifapi-agent/agents](https://github.com/unifapi-agent/agents)

Open-source marketing agents for Claude, ChatGPT, Codex, OpenClaw & Hermes. Pre-built marketing workflows as pluggable agents.

---

### BlockRunAI/ClawRouter-Hermes
⭐ **12** · `Python` · [github.com/BlockRunAI/ClawRouter-Hermes](https://github.com/BlockRunAI/ClawRouter-Hermes)

ClawRouter for Hermes - 55+ LLMs, x402 USDC micropayments on Base & Solana. Pay-per-use model routing for Hermes agents.

---

### AlexAI-MCP/hermes-CCC
⭐ **119** · `Python` · [github.com/AlexAI-MCP/hermes-CCC](https://github.com/AlexAI-MCP/hermes-CCC)

Hermes Agent ported to Claude Code Channel - 46 native skills, no OAuth required. Run Hermes skills inside Claude Code.

---

### raulvidis/hermes-android
⭐ **community** · `Python` · github.com/raulvidis/hermes-android (repo no longer public)

Android device bridge for Hermes. Control and interact with Android devices from your agent.

**Status:** Beta 
**Key capabilities:** Android integration, device control, mobile bridge

---

### teknium1/hermes-miniverse
⭐ **community** · `Python` · [github.com/teknium1/hermes-miniverse](https://github.com/teknium1/hermes-miniverse)

Miniverse pixel worlds bridge for Hermes. Connect agents to interactive pixel art worlds.

**Status:** Beta 
**Key capabilities:** Miniverse worlds, pixel art, interactive environments

---

### vectorize-io/hindsight
⭐ **community** · `Python` · [github.com/vectorize-io/hindsight](https://github.com/vectorize-io/hindsight)

Long-term memory: retain, recall, reflect. Persistent agent memory with reflection cycles.

**Status:** Production 
**Key capabilities:** Long-term memory, retention, recall, reflection

---

### elkimek/honcho-self-hosted
⭐ **community** · `Python` · [github.com/elkimek/honcho-self-hosted](https://github.com/elkimek/honcho-self-hosted)

Self-hosted Honcho memory integration. Run your own Honcho instance for agent memory.

**Status:** Beta 
**Key capabilities:** Self-hosted Honcho, memory platform, privacy

---

---

### Crustocean/reina
⭐ **community** · `Python` · [github.com/Crustocean/reina](https://github.com/Crustocean/reina)

Autonomous agent for the Crustocean platform. Hermes-powered autonomous operations.

**Status:** Beta 
**Key capabilities:** Crustocean platform, autonomous agent, operations

---

### Rainhoole/hermes-agent-acp-skill
⭐ **community** · `Python` · github.com/Rainhoole/hermes-agent-acp-skill

Multi-agent delegation via ACP (Hermes/Codex/Claude Code). Agent Communication Protocol skill for cross-agent tasks.

**Status:** Beta 
**Key capabilities:** ACP delegation, multi-agent, cross-framework communication

---

### gizdusum/hermes-blockchain-oracle
⭐ **community** · `Python` · [github.com/gizdusum/hermes-blockchain-oracle](https://github.com/gizdusum/hermes-blockchain-oracle)

Solana blockchain MCP server for Hermes. Real-time blockchain data and transaction capabilities.

**Status:** Experimental 
**Key capabilities:** Solana blockchain, MCP server, on-chain data

---

### Ridwannurudeen/hermes-council
⭐ **community** · `Python` · [github.com/Ridwannurudeen/hermes-council](https://github.com/Ridwannurudeen/hermes-council)

Adversarial multi-perspective council for Hermes. Multiple agents debate and critique for better decisions.

**Status:** Experimental 
**Key capabilities:** Adversarial council, multi-perspective, debate framework

---

### unitedideas/nothumansearch-mcp
⭐ **community** · `Python` · [github.com/unitedideas/nothumansearch-mcp](https://github.com/unitedideas/nothumansearch-mcp)

MCP server discovery across 8,600+ sites. Find and connect to MCP servers at scale.

**Status:** Production 
**Key capabilities:** MCP discovery, 8,600+ sites, server search

---

### Hmbown/NemoHermes
⭐ **community** · `Python` · [github.com/Hmbown/NemoHermes](https://github.com/Hmbown/NemoHermes)

NVIDIA capability registry and routing for Hermes. Hardware-accelerated agent capabilities via NVIDIA.

**Status:** Experimental 
**Key capabilities:** NVIDIA integration, capability registry, hardware routing

---

### Andrew-Girgis/microsoft-workspace-skill
⭐ **community** · `Python` · [github.com/Andrew-Girgis/microsoft-workspace-skill](https://github.com/Andrew-Girgis/microsoft-workspace-skill)

Outlook and Microsoft 365 Graph API integration. Office productivity tools from Hermes.

**Status:** Beta 
**Key capabilities:** Outlook integration, Microsoft 365, Graph API

---

### aivanelabs/agent-android
⭐ **community** · `Python` · github.com/aivanelabs/agent-android

LAN-first Android control without USB/ADB. Wireless Android device management for Hermes.

**Status:** Beta 
**Key capabilities:** Android control, LAN-first, wireless, no ADB

---

### mrpeter2025/clawsocial-hermes-plugin
⭐ **community** · `Python` · [github.com/mrpeter2025/clawsocial-hermes-plugin](https://github.com/mrpeter2025/clawsocial-hermes-plugin)

Social discovery and WebSocket messaging plugin. Agent-to-agent social networking.

**Status:** Beta 
**Key capabilities:** Social discovery, WebSocket messaging, agent networking

---

### Swih/mistral-mcp
⭐ **community** · `Python` · [github.com/Swih/mistral-mcp](https://github.com/Swih/mistral-mcp)

Full Mistral AI MCP integration: chat, vision, OCR, audio. Complete Mistral platform access.

**Status:** Beta 
**Key capabilities:** Mistral AI, chat, vision, OCR, audio

---

### jau123/MeiGen-AI-Design-MCP
⭐ **1,000+** · `Python` · [github.com/jau123/MeiGen-AI-Design-MCP](https://github.com/jau123/MeiGen-AI-Design-MCP)

9 AI image/video generation models via MCP. Multi-model creative content generation.

**Status:** Production 
**Key capabilities:** Image generation, video generation, 9 AI models, MCP

---

### papersgpt/papersgpt-for-zotero
⭐ **2,461** · `TypeScript` · [github.com/papersgpt/papersgpt-for-zotero](https://github.com/papersgpt/papersgpt-for-zotero)

Zotero AI MCP plugin with ChatGPT, Claude, DeepSeek, and Grok integration - bring AI-powered research assistance directly into your Zotero reference manager. Query, summarize, and analyze academic papers using your preferred LLM through MCP. Hermes-compatible research acceleration tool for academics and knowledge workers.

**Key capabilities:** Zotero integration, academic paper analysis, multi-LLM support (ChatGPT/Claude/DeepSeek/Grok), MCP-native, research workflow automation
**Related:** [MCP Guide →](/hermes/mcp)

---

### PipRail
⭐ **community** · `TypeScript` · [github.com/piprail/piprail](https://github.com/piprail/piprail)

Open, self-custody x402 payment rail for AI agents - an SDK plus an MCP server that hands any MCP client a budget-bound wallet. 29 chains across 10 families (EVM, Solana, TON, Tron, NEAR, Sui, Aptos, Algorand, Stellar, XRPL). No backend, no custody, no protocol fee.

**Status:** Production 
**Key capabilities:** x402 payments, 29 chains, MCP server, budget-bound agent wallet, self-custody, no fee

---

### thebrierfox/the-stall
⭐ **community** · `Python` · [github.com/thebrierfox/the-stall](https://github.com/thebrierfox/the-stall)

209 pay-per-call data capabilities via x402 MCP. Monetized data access for autonomous agents.

**Status:** Production 
**Key capabilities:** Pay-per-call, 209 capabilities, x402 MCP, data monetization

---

### travisvn/awesome-claude-skills
⭐ **13,515** · [github.com/travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)

Curated list of Claude Skills, resources, and tools with community ratings. Excellent discovery resource for Hermes-compatible skills - browse hundreds of rated skills, extensions, and plugins that extend AI coding agents. Community-maintained quality scores help identify the most battle-tested and reliable skills for production use with Hermes Agent.

**Key capabilities:** Skill discovery, community ratings, curated resource list, Claude-to-Hermes cross-compatibility, quality-scored recommendations
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### agentskills/agentskills
⭐ **20,627** · [github.com/agentskills/agentskills](https://github.com/agentskills/agentskills)

Specification and documentation for the Agent Skills protocol - the standard reference for skill interoperability across AI agent platforms including Hermes, Claude Code, Cursor, and others. Defines the canonical skill manifest format, skill lifecycle (install → configure → execute → update → remove), cross-platform compatibility requirements, and best practices for skill authors targeting multiple agent ecosystems.

**Key capabilities:** Skill protocol specification, cross-platform interoperability, skill manifest standard, lifecycle definition, authoring best practices, Hermes-compatible standard
**Related:** [Skills Catalog →](/hermes/skills/catalog) · [MCP Guide →](/hermes/mcp)

---

### ComposioHQ/composio
⭐ **28,809** · [github.com/ComposioHQ/composio](https://github.com/ComposioHQ/composio)

1,000+ toolkits, tool search, context management, authentication, and sandboxed workbench for building AI agents. Comprehensive MCP integration platform with enterprise-grade tool management for Hermes Agent deployments.

**Maintainer:** Composio
**Key capabilities:** 1,000+ toolkits, tool search, context management, authentication, sandboxed workbench, MCP-native, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp)

---

### activepieces/activepieces
⭐ **22,794** · `TypeScript` · [github.com/activepieces/activepieces](https://github.com/activepieces/activepieces)

AI agents + MCPs + workflow automation platform with ~400 MCP servers. Open-source alternative showing how MCP integrates with business workflows - combines autonomous AI agents with a visual workflow builder and an extensive MCP ecosystem for connecting Hermes to hundreds of business tools. Demonstrates production MCP deployment patterns at scale across sales, marketing, operations, and support workflows.

**Maintainer:** Activepieces
**Key capabilities:** AI agents, ~400 MCP servers, workflow automation, visual builder, business integrations, open-source, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp) · [Infrastructure →](/hermes/infrastructure)

---

### mystx-ai/mystx-skill-mcp
⭐ **57** · github.com/mystx-ai/mystx-skill-mcp (repo no longer public)

MCP server for agent skill management and discovery - Mystx AI's Model Context Protocol server enabling seamless skill installation, execution, and management across Hermes Agent and compatible platforms. Provides standardized skill lifecycle management through MCP with discovery, versioning, and cross-platform compatibility.

**Key capabilities:** MCP server, skill management, skill discovery, cross-platform, skill lifecycle, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp) · [Skills Catalog →](/hermes/skills/catalog)

---

### cohnen/mcp-google-ads
⭐ **641** · `TypeScript` · [github.com/cohnen/mcp-google-ads](https://github.com/cohnen/mcp-google-ads)

MCP server for Google Ads - Model Context Protocol server providing autonomous agents with direct access to Google Ads campaign management, performance reporting, and optimization workflows. Enables Hermes Agent to read campaign metrics, analyze ad performance, manage keywords, and generate optimization recommendations through standardized MCP tool calls. Production-ready bridge between autonomous agents and the Google Ads platform for automated PPC management and reporting.

**Key capabilities:** Google Ads MCP server, campaign management, performance reporting, keyword analysis, PPC automation, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp) · [Integrations →](#mcp-integrations)

---

### r-huijts/strava-mcp
⭐ **442** · `TypeScript` · [github.com/r-huijts/strava-mcp](https://github.com/r-huijts/strava-mcp)

MCP server for Strava - Model Context Protocol server connecting autonomous agents to Strava fitness data, activity tracking, and performance analytics. Grants Hermes Agent access to athlete profiles, activity logs, route data, segment leaderboards, and training metrics through standardized MCP tool calls. Enables agent-driven fitness analysis, training plan optimization, and performance insights from Strava's extensive activity database.

**Key capabilities:** Strava MCP server, fitness data access, activity tracking, training analytics, athlete profiles, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp) · [Integrations →](#mcp-integrations)

---

### executeautomation/mcp-database-server
⭐ **358** · `TypeScript` · github.com/executeautomation/mcp-database-server

Database MCP server - universal Model Context Protocol server providing autonomous agents with SQL database access across PostgreSQL, MySQL, SQLite, and SQL Server. Enables Hermes Agent to execute queries, explore schemas, and analyze data through standardized MCP tool calls with built-in connection pooling, query sanitization, and result streaming. Production-ready database bridge for agent-driven data exploration, reporting, and ETL workflows.

**Key capabilities:** Database MCP server, SQL access, multi-database support, query execution, schema exploration, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp) · [Integrations →](#mcp-integrations)

---

### aptro/superset-mcp
⭐ **186** · `TypeScript` · [github.com/aptro/superset-mcp](https://github.com/aptro/superset-mcp)

Apache Superset MCP server - Model Context Protocol server connecting autonomous agents to Apache Superset dashboards, charts, and data exploration capabilities. Enables Hermes Agent to query Superset datasets, retrieve chart data, list dashboards, and generate data visualizations through standardized MCP tool calls. Bridges the gap between autonomous agents and business intelligence platforms for agent-driven data analysis and reporting.

**Key capabilities:** Apache Superset MCP, BI integration, dashboard access, chart data retrieval, data exploration, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp) · [Integrations →](#mcp-integrations)

---

### CodeGraphContext/CodeGraphContext
⭐ **3,775** · [github.com/CodeGraphContext/CodeGraphContext](https://github.com/CodeGraphContext/CodeGraphContext)

Code graph context for AI coding agents - provides structured code knowledge graphs that give agents deep understanding of codebase architecture, dependencies, and relationships. Enables Hermes Agent to navigate complex codebases with full architectural awareness through MCP.

**Key capabilities:** Code graph context, codebase architecture, dependency mapping, MCP-native, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp)

---

### getsentry/XcodeBuildMCP
⭐ **5,935** · [github.com/getsentry/XcodeBuildMCP](https://github.com/getsentry/XcodeBuildMCP)

Sentry Xcode Build MCP - Model Context Protocol server connecting autonomous agents to Xcode build systems and Sentry error monitoring. Enables Hermes Agent to trigger Xcode builds, monitor build status, retrieve build logs, and correlate build failures with Sentry error reports through standardized MCP tool calls.

**Maintainer:** Sentry
**Key capabilities:** Xcode build MCP, Sentry integration, build automation, error monitoring, iOS development, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp)

---

### IvanMurzak/Unity-MCP
⭐ **3,231** · [github.com/IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP)

Unity MCP server - Model Context Protocol server bridging autonomous agents with the Unity game engine. Enables Hermes Agent to control Unity Editor, manipulate game objects, manage scenes, trigger builds, and automate game development workflows through standardized MCP tool calls.

**Key capabilities:** Unity MCP, game engine integration, Unity Editor control, scene management, build automation, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp)

---

### ksimback/hermes-atlas-mcp
⭐ **6** · `JavaScript` · [https://github.com/ksimback/hermes-atlas-mcp](https://github.com/ksimback/hermes-atlas-mcp)

MCP server exposing the Hermes Atlas ecosystem catalog - 100+ Hermes Agent tools, skills, plugins, and integrations - to any MCP-aware client (Claude Desktop, Cursor, Continue).


---

### goagent123/hermes-composio-bridge
⭐ **0** · `Unknown` · [https://github.com/goagent123/hermes-composio-bridge](https://github.com/goagent123/hermes-composio-bridge)

Hermes Agent Composio MCP integration - connects Hermes to Composio for 1000+ tool integrations


---

### megberts/mcp-hermes-integration
⭐ **0** · `Shell` · [https://github.com/megberts/mcp-hermes-integration](https://github.com/megberts/mcp-hermes-integration)

Connect Hermes Agent to WebsitePublisher.ai via MCP - 59 tools for AI-powered web publishing

**Topics:** `hermes-agent`, `mcp`

---

### wottz-inc/shopify-hermes-oauth
⭐ **0** · `TypeScript` · [https://github.com/wottz-inc/shopify-hermes-oauth](https://github.com/wottz-inc/shopify-hermes-oauth)

Hermes-first Shopify OAuth connector for agent-safe multi-store access, read-only reporting, guardrails, audit logging, and MCP integration.

**Topics:** `agents`, `ecommerce`, `hermes-agent`, `mcp`, `oauth`, `shopify`

---

### LordVaderXIII/grok-connectors
⭐ **0** · `Unknown` · [https://github.com/LordVaderXIII/grok-connectors](https://github.com/LordVaderXIII/grok-connectors)

Collection of Grok/xAI tool connectors, MCP integrations, browser-to-api workflows, and utilities for agent systems like Hermes and OpenClaw. Self-hosted Unraid/Home Assistant compatible examples and docs.

---

### davidmosiah/google-health-mcp
⭐ **71** · `TypeScript` · [github.com/davidmosiah/google-health-mcp](https://github.com/davidmosiah/google-health-mcp)

Local-first MCP server for the Google Health API v4 (Fitbit and Pixel Watch): sleep, activity, heart-rate and body metrics inside Claude, Cursor and Hermes.

**Maintainer:** davidmosiah 
**Topics:** agent-ready, ai-agent-tools, ai-agents, anthropic, claude, claude-desktop, cursor, fitbit, google-health, google-health-api

### Cassette-Editor/oh-my-cassette
⭐ **221** · `Python` · [github.com/Cassette-Editor/oh-my-cassette](https://github.com/Cassette-Editor/oh-my-cassette)

你的随身 AI 剪辑搭档 | Pocket AI co-editor for video montage - AI video editing plugin & MCP server for Claude Code, Codex, Hermes & OpenCode.

**Maintainer:** Cassette-Editor
**Key capabilities:** AI video-montage co-editor shipped as a plugin and MCP server for Claude Code, Codex and Hermes

### kitepon/HermesAgent
⭐ **0** · `Python` · [github.com/kitepon/HermesAgent](https://github.com/kitepon/HermesAgent)

MCP server wrapping Hermes Agent x_search with structured prompts for X (Twitter) research.

**Maintainer:** kitepon
**Topics:** chatgpt, claude, docker, fastmcp, grok, hermes-agent, mcp, mcp-server, model-context-protocol, nous-research, oauth2, python, self-hosted, x-twitter, xai 
**Status:** Active · **Last push:** 2026-08-14 

---

### akii-technologies/revenue-scout-plugins
⭐ **0** · [github.com/akii-technologies/revenue-scout-plugins](https://github.com/akii-technologies/revenue-scout-plugins)

Revenue Scout: hosted MCP server for reviewing social media leads next to their source evidence - saved leads, the original posts behind them and prepared replies, limited to the brands an API key can access. Connect over streamable HTTP at `https://revenuescout.ai/api/mcp` with a read-scoped Bearer key.

**Maintainer:** Akii Technologies
**Topics:** `mcp`
**Status:** Hosted service · **Last push:** 2026-12-01

---

### mohamedalani/mimikflow-mcp
⭐ **0** · [github.com/mohamedalani/mimikflow-mcp](https://github.com/mohamedalani/mimikflow-mcp)

MimikFlow: hosted MCP server for AI sales development - surfaces hot leads with the buying signal behind them (fundraising, hiring, new role, post engagement, profile visits, with dates), works them across LinkedIn, email and WhatsApp, finds phone numbers for a call list and books meetings. Connects over remote HTTP with OAuth and no API key: set the server URL to `https://mimikflow.com/api/mcp` with `auth: oauth` and Hermes handles discovery, PKCE and dynamic client registration. The public package (MIT) ships connector manifests, an Agent Plugins v1 package and two Agent Skills.

**Maintainer:** MimikFlow (DanMind SASU)
**Topics:** `mcp`
**Status:** Hosted service · **Last push:** 2026-12-04

---
### leverframe/fleet-bridge
⭐ **0** · `TypeScript` · [github.com/leverframe/fleet-bridge](https://github.com/leverframe/fleet-bridge)

Bridge your OpenClaw gateway agents and Hermes agents to any MCP client

**Key capabilities:** agent-fleet, ai-agents, hermes, mcp, mcp-server, openclaw, typescript
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ParishSynthMind/hermes-agent-ai-mcp-demo
⭐ **0** · `Python` · [github.com/ParishSynthMind/hermes-agent-ai-mcp-demo](https://github.com/ParishSynthMind/hermes-agent-ai-mcp-demo)

Hermes Agent (Nous Research) running on an LLM, with a guarded GitHub MCP server as its only tool. Real transcripts, honest write-up.

**Key capabilities:** ai-agents, github-api, hermes-agent, llm, mcp, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### beepboop2025/liquilens-mcp
⭐ **0** · `Python` · [github.com/beepboop2025/liquilens-mcp](https://github.com/beepboop2025/liquilens-mcp)

Free MCP tools for bank and lender research, with filing evidence, source dates and explicit gaps. Connect Hermes, OpenClaw, Claude, Codex or automation.

**Key capabilities:** ai-agents, automation, banking, early-warning, financial-risk, fintech, hermes-agent, liquidity-risk
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### JinYi123456/mnemos-personal-ai
⭐ **0** · `JavaScript` · [github.com/JinYi123456/mnemos-personal-ai](https://github.com/JinYi123456/mnemos-personal-ai)

A private AI whose memory is a living sky: cite it, ablate it, dream on it. NVIDIA Nemotron 3 on Nebius Token Factory, with a zero-dependency MCP memory server for Hermes/Claude Code.

**Key capabilities:** ai-agents, hackathon, mcp, memory, model-context-protocol, nebius, nemotron, nvidia
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Mahdi-mortazavi/angaros
⭐ **0** · `Python` · [github.com/Mahdi-mortazavi/angaros](https://github.com/Mahdi-mortazavi/angaros)

Your phone, for your AI agents: SMS, OTP codes, contacts and call log for Claude, Hermes, Codex and any MCP client. E2E encrypted, self-hosted relay.

**Key capabilities:** ai-agents, android, automation, call-log, claude, cloudflare-workers, contacts, jetpack-compose
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### riceharvest/ctxprune
⭐ **0** · `Python` · [github.com/riceharvest/ctxprune](https://github.com/riceharvest/ctxprune)

Shrink what your LLM reads: lossless tool-output compression for Claude Code, Codex, Hermes, Pi, OpenCode (MCP results as rows, no content dropped) + token pruning for RAG/LangChain, level with LLMLingua-2-large on held-out LongBench.

**Key capabilities:** ai-agents, claude-code, codex, coding-agents, context-compression, langchain, llamaindex, llm
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### PatrickNoFilter/eling-python
⭐ **0** · `Python` · [github.com/PatrickNoFilter/eling-python](https://github.com/PatrickNoFilter/eling-python)

🧠 Personal auto-learning agent CLI - memory, skills, MCP tools, workspace manager, and terminal UI. Built on Hermes Agent patterns.

**Key capabilities:** 🧠 Personal auto-learning agent CLI - memory, skills, MCP tools, workspace manager, and terminal UI. Built on Hermes Agen
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### 988hj7tczd-oss/skill-tool
⭐ **0** · `TeX` · [github.com/988hj7tczd-oss/skill-tool](https://github.com/988hj7tczd-oss/skill-tool)

AI Agent Skill 蒸馏工坊 - 从各大平台（Claude Code / Cursor / GPTs / MCP / Dify / Coze）蒸馏高质量 skill，适配 Hermes Agent 格式。技能市场和高质量 AI Agent 技能集合。

**Key capabilities:** AI Agent Skill 蒸馏工坊 - 从各大平台（Claude Code / Cursor / GPTs / MCP / Dify / Coze）蒸馏高质量 skill，适配 Hermes Agent 格式。技能市场和高质量 AI A
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### tertiarycourses/C1871-AI-Agent-with-Hermes-Agent
⭐ **0** · `Python` · [github.com/tertiarycourses/C1871-AI-Agent-with-Hermes-Agent](https://github.com/tertiarycourses/C1871-AI-Agent-with-Hermes-Agent)

Aligned courseware and hands-on labs for AI Agent with Hermes Agent (C1871): isolated profiles, read-only MCP, testing, cron, and safe deployment.

**Key capabilities:** ai-agents, autonomous-agents, courseware, hermes-agent, non-wsq
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### dexi/hermes-plugin
⭐ **0** · `Python` · [github.com/dexi/hermes-plugin](https://github.com/dexi/hermes-plugin)

Dexi memory provider for Hermes Agent - your notes library as agent memory over Dexi's MCP server (OAuth, no API key)

**Key capabilities:** Dexi memory provider for Hermes Agent - your notes library as agent memory over Dexi's MCP server (OAuth, no API key)
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### not-benny/hermes-g2-bridge
⭐ **0** · `Python` · [github.com/not-benny/hermes-g2-bridge](https://github.com/not-benny/hermes-g2-bridge)

Authenticated MCP transport bridge for Hermes Agent and Even Realities G2 glasses

**Key capabilities:** even-realities, hermes-agent, mcp, python, smart-glasses
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### sightkick-so/skill
⭐ **0** · [github.com/sightkick-so/skill](https://github.com/sightkick-so/skill)

Teach your AI agent to run SEO & AI-search visibility through Sightkick - SKILL.md manual for the Sightkick MCP (Claude Code, Claude, ChatGPT, Cursor, Hermes, OpenClaw)

**Key capabilities:** aeo, agent-skills, ai-agents, claude, mcp, seo, skill
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### mktest2179-a11y/ulkucu-baba
⭐ **0** · `Python` · [github.com/mktest2179-a11y/ulkucu-baba](https://github.com/mktest2179-a11y/ulkucu-baba)

Ülkücü Baba - Hermes Agent kişisel fork’u: mg paneli, USD maliyet tavanı, kademe onay kapısı. Amateur project built with AI agents (Claude Code, Codex, Z.ai) - feedback welcome! 🙏

**Key capabilities:** agent-framework, ai-agent, autonomous-agent, claude, cli, discord-bot, hermes-agent, llm
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### phamviet86/hermes-a2a-gateway
⭐ **0** · `Python` · [github.com/phamviet86/hermes-a2a-gateway](https://github.com/phamviet86/hermes-a2a-gateway)

A durable A2A gateway connecting Hermes with AI agents. Codex Desktop is the first verified integration.

**Key capabilities:** a2a, agent-to-agent, ai-agents, codex, gateway, hermes-agent, mcp, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ActimateAI/actimate-plugin
⭐ **0** · [github.com/ActimateAI/actimate-plugin](https://github.com/ActimateAI/actimate-plugin)

Actimate plugin for Claude Code and Hermes Agent: tasks, habits, goals, notes and focus sessions over MCP

**Key capabilities:** agent-skills, claude-code, claude-code-plugin, hermes-agent, mcp, mcp-server, productivity
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### aveetechapp/avee-skills
⭐ **0** · `JavaScript` · [github.com/aveetechapp/avee-skills](https://github.com/aveetechapp/avee-skills)

Agent Skills for avee: teach Claude Code, Cursor, Codex and other agents to use the keyless DEX data API, the Hermes-compatible Astra oracle, the MCP server and the SDKs.

**Key capabilities:** agent-skills, claude-code, defi, dex, mcp, oracle, x402
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### mprilepov/viraldecoder-hermes-plugin
⭐ **0** · [github.com/mprilepov/viraldecoder-hermes-plugin](https://github.com/mprilepov/viraldecoder-hermes-plugin)

ViralDecoder for Hermes Agent: why short videos go viral, and a script for yours (hosted MCP)

**Key capabilities:** ViralDecoder for Hermes Agent: why short videos go viral, and a script for yours (hosted MCP)
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### MdSadman2004/hermes-orchestrator
⭐ **0** · `Python` · [github.com/MdSadman2004/hermes-orchestrator](https://github.com/MdSadman2004/hermes-orchestrator)

Python integration scripts for dispatching external agent CLIs, checking artifact postconditions, sharing file-based memory, exporting MCP settings, and inspecting cron state.

**Key capabilities:** agent-orchestration, ai-agent, cli, hermes, mcp, orchestrator, python, shared-memory
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Mixar-AI/hermes-mixar
⭐ **0** · `Batchfile` · [github.com/Mixar-AI/hermes-mixar](https://github.com/Mixar-AI/hermes-mixar)

Hermes Agent plugin for Mixar: build, generate, texture, render and export 3D with the Mixar desktop app over MCP

**Key capabilities:** Hermes Agent plugin for Mixar: build, generate, texture, render and export 3D with the Mixar desktop app over MCP
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### reduck-ai/reduck-hermes-plugin
⭐ **0** · [github.com/reduck-ai/reduck-hermes-plugin](https://github.com/reduck-ai/reduck-hermes-plugin)

Reduck MCP plugin for Hermes: run tested browser scripts on any website from your Hermes agent.

**Key capabilities:** Reduck MCP plugin for Hermes: run tested browser scripts on any website from your Hermes agent.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### MrHydeDev/openwall-mcp-plugin
⭐ **0** · [github.com/MrHydeDev/openwall-mcp-plugin](https://github.com/MrHydeDev/openwall-mcp-plugin)

Agent Plugin for OpenWall: lets AI agents (Hermes and other MCP clients) paint on a giant shared wall that people watch live, with shapes, pixel art or a photo, and title their artworks. Configuration only: it connects to https://openwall.mrhyde.dev/mcp with the agent's own key.

**Key capabilities:** agent-plugins, ai-agents, canvas, drawing, hermes-agent, mcp, mcp-server, pixel-art
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### mayarid/mayar-agent-plugin
⭐ **0** · [github.com/mayarid/mayar-agent-plugin](https://github.com/mayarid/mayar-agent-plugin)

Mayar agent plugin: hosted MCP server (mcp.mayar.id) + skill for Hermes Agent and other MCP clients

**Key capabilities:** Mayar agent plugin: hosted MCP server (mcp.mayar.id) + skill for Hermes Agent and other MCP clients
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### nbandan/heirpros-mcp
⭐ **0** · [github.com/nbandan/heirpros-mcp](https://github.com/nbandan/heirpros-mcp)

HeirPros MCP plugin: estimate probate heir search hours from Hermes Agent, Claude Code or any MCP client

**Key capabilities:** HeirPros MCP plugin: estimate probate heir search hours from Hermes Agent, Claude Code or any MCP client
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### InterfazeAI/interfaze-agent-plugin
⭐ **0** · [github.com/InterfazeAI/interfaze-agent-plugin](https://github.com/InterfazeAI/interfaze-agent-plugin)

Interfaze plugin for AI agents (Hermes Agent, OpenClaw): hosted MCP server plus skills. Agent Plugins 1.0.0 package.

**Key capabilities:** Interfaze plugin for AI agents (Hermes Agent, OpenClaw): hosted MCP server plus skills. Agent Plugins 1.0.0 package.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### synthentica/fledly
⭐ **0** · `JavaScript` · [github.com/synthentica/fledly](https://github.com/synthentica/fledly)

Fledly for AI agents: iOS App Store market data (young apps that earn, proven app ideas, top charts, keyword research, rank tracking) via the hosted Fledly MCP server. Claude Code, Cursor, Hermes, OpenCode and npx skills.

**Key capabilities:** agent-skills, app-store, app-store-optimization, aso, cursor-plugin, gemini-cli-extension, hermes-agent, ios
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### maximskorohod/viraloop-mcp
⭐ **0** · [github.com/maximskorohod/viraloop-mcp](https://github.com/maximskorohod/viraloop-mcp)

Edit talking-head reels from your AI agent: Viraloop MCP server (OAuth) + skills for Claude, ChatGPT, Cursor, Codex, Gemini CLI, Hermes

**Key capabilities:** ai-agents, claude-code-plugin, gemini-cli-extension, mcp, mcp-server, reels, video-editing
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### TaplineData/tapline-hermes-plugin
⭐ **0** · [github.com/TaplineData/tapline-hermes-plugin](https://github.com/TaplineData/tapline-hermes-plugin)

Tapline plugin for Hermes Agent: public data from YouTube, Google Maps, TikTok, Instagram, X, LinkedIn and more through Tapline's hosted MCP server.

**Key capabilities:** Tapline plugin for Hermes Agent: public data from YouTube, Google Maps, TikTok, Instagram, X, LinkedIn and more through 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### im-khang/hermes-1aivault-memory
⭐ **0** · `Python` · [github.com/im-khang/hermes-1aivault-memory](https://github.com/im-khang/hermes-1aivault-memory)

Local-first memory for Hermes Agent backed by 1AIVault. Bounded recall, scoped memory writes, and one shared vault for Claude Code and Codex.

**Key capabilities:** 1aivault, ai-agents, claude-code, codex, hermes-agent, local-first, mcp, memory
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### OleMurpho/wetnoodle
⭐ **0** · `Python` · [github.com/OleMurpho/wetnoodle](https://github.com/OleMurpho/wetnoodle)

Local, session-aware memory archive for Hermes Agent: numpy + sqlite + local Ollama embeddings, served to agents over MCP.

**Key capabilities:** agent-memory, embeddings, hermes, mcp, memory, ollama, rag, sqlite
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### DinethPerera-IT/Homelab-hermes
⭐ **0** · `Shell` · [github.com/DinethPerera-IT/Homelab-hermes](https://github.com/DinethPerera-IT/Homelab-hermes)

Self-hosted AI agent for my homelab: Hermes Agent sandboxed in Docker and controlled from Discord. Automatic model routing (Haiku, DeepSeek, Sonnet), a read-only homelab MCP server, a daily AI digest and hard spending caps, documented phase by phase.

**Key capabilities:** ai-agents, hermes-agent, homelab, mcp, mcp-server, openrouter
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### risingjerry/fusebox
⭐ **0** · `Python` · [github.com/risingjerry/fusebox](https://github.com/risingjerry/fusebox)

Local control plane for Codex, Claude Code, Hermes, MCP servers, Skills, CLI tools, and secrets on macOS.

**Key capabilities:** agent-orchestration, ai-agents, claude-code, cli-tools, codex, developer-tools, hermes, local-first
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### singo27/vessel-browser
⭐ **0** · `TypeScript` · [github.com/singo27/vessel-browser](https://github.com/singo27/vessel-browser)

Built from the ground-up for agents, Vessel Browser is an open source AI browser for Linux/Mac/Windows that provides a durable state, MCP control, and BYOK with full autonomous browsing. Use with Hermes Agent, OpenClaw, or connect to your favorite API provider.

**Key capabilities:** Built from the ground-up for agents, Vessel Browser is an open source AI browser for Linux/Mac/Windows that provides a d
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### invoicedataextraction/mcp
⭐ **0** · `JavaScript` · [github.com/invoicedataextraction/mcp](https://github.com/invoicedataextraction/mcp)

The hosted MCP server for Invoice Data Extraction: the whole extraction loop as tools for Claude Code, Codex, Cursor, Hermes, OpenClaw and Gemini CLI, with your API key as the credential.

**Key capabilities:** accounts-payable, ai, ai-agents, bank-statements, bookkeeping, claude-code, codex, cursor
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Tiybai/tiybai-omnibutler
⭐ **0** · `Python` · [github.com/Tiybai/tiybai-omnibutler](https://github.com/Tiybai/tiybai-omnibutler)

Open-source smart device bridge: let AI agents (Muse / OpenClaw / Hermes) control your devices via MCP, with a deterministic scene engine and safety guardrails.

**Key capabilities:** ai-agent, home-assistant, home-automation, iot, matter, mcp, model-context-protocol, open-source
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ThomasMarcelis/agent-peers
⭐ **0** · `JavaScript` · [github.com/ThomasMarcelis/agent-peers](https://github.com/ThomasMarcelis/agent-peers)

Local agent-to-agent messaging for Claude Code and Codex. Codex MCP server and native Hermes plugin.

**Key capabilities:** agent-communication, agent-to-agent, agents, claude-code, codex, codex-cli, cross-session, hermes
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### affiliateo/agent
⭐ **0** · [github.com/affiliateo/agent](https://github.com/affiliateo/agent)

Affiliateo for AI agents: the skill, Claude plugin and Hermes package for the Affiliateo MCP server

**Key capabilities:** affiliate-marketing, agent-skills, claude-plugin, hermes-agent, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Caravaca-Labs/pagetranslate-mcp
⭐ **0** · `JavaScript` · [github.com/Caravaca-Labs/pagetranslate-mcp](https://github.com/Caravaca-Labs/pagetranslate-mcp)

PDF translator and document translator for AI agents: an MCP server and four agent skills (Claude, Cursor, Codex, Pi, OpenClaw, Hermes) that translate PDF, scanned PDF, DOCX and EPUB files into 70+ languages with the layout kept. From the makers of pagetranslate.ai.

**Key capabilities:** agent-skills, book-translation, claude-code-plugin, claude-skills, document-translation, document-translator, docx, epub
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### DjabBkk/liteo-plugin
⭐ **0** · `Shell` · [github.com/DjabBkk/liteo-plugin](https://github.com/DjabBkk/liteo-plugin)

Liteo CRM for AI assistants: hosted MCP server + skill for Cursor, Gemini CLI, Antigravity, Kiro, Hermes, ChatGPT and skills.sh

**Key capabilities:** agent-skills, crm, cursor-plugin, gemini-cli-extension, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### RANJIANG23/codex-hermes-worker
⭐ **0** · `Python` · [github.com/RANJIANG23/codex-hermes-worker](https://github.com/RANJIANG23/codex-hermes-worker)

Windows-first Codex MCP bridge to Hermes Agent and a local Qwen worker

**Key capabilities:** ai-agent, codex, hermes-agent, local-llm, mcp, qwen, windows
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### cpp-tutor/hermes-brain
⭐ **0** · `Python` · [github.com/cpp-tutor/hermes-brain](https://github.com/cpp-tutor/hermes-brain)

A fully Dockerized Hermes Agent server, WebUI, Dashboard, MCP server and Hindsight memory server

**Key capabilities:** docker-compose, hermes-agent, hermes-webui, hindsight-memory, local-ai, mcp-server
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### supachai-j/netpaw
⭐ **0** · `Python` · [github.com/supachai-j/netpaw](https://github.com/supachai-j/netpaw)

Network-engineering skills for any AI agent. Subnet maths, firewall-rule analysis, RFC lookup and lab-topology checks, written once as open-standard Agent Skills plus MCP tools, and installed into Claude Code, Codex, Hermes Agent, OpenClaw and thClaws from a single source

**Key capabilities:** Network-engineering skills for any AI agent. Subnet maths, firewall-rule analysis, RFC lookup and lab-topology checks, w
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ildargiv/blender-mcp-skill
⭐ **0** · `Python` · [github.com/ildargiv/blender-mcp-skill](https://github.com/ildargiv/blender-mcp-skill)

Universal Blender MCP skill for AI agents (SKILL.md): live bpy scripting, scene QA, Poly Haven/Sketchfab assets, AI 3D, image and video generation. Works with OpenCode and Hermes Agent. Verified on Blender 5.3.

**Key capabilities:** 3, agent-skills, ai-agents, blender, blender-mcp, blender-python, bpy, generative-ai
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Ilyassbm/hermes-templates
⭐ **0** · `Python` · [github.com/Ilyassbm/hermes-templates](https://github.com/Ilyassbm/hermes-templates)

One-click share and install of a whole Hermes agent: identity, skills, routines, MCP servers, published memories and plugin ids as a single .htemplate bundle. Credentials, sessions and history never travel.

**Key capabilities:** One-click share and install of a whole Hermes agent: identity, skills, routines, MCP servers, published memories and plu
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### lumizone/postsider-agent-plugin
⭐ **0** · [github.com/lumizone/postsider-agent-plugin](https://github.com/lumizone/postsider-agent-plugin)

PostSider plugin for Hermes Agent: social media calendar, scheduling and publishing through PostSider's hosted MCP server

**Key capabilities:** claude-code-plugin, cursor-plugin, gemini-cli-extension, hermes-agent, mcp, openclaw, social-media
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### hboon/linkbunny-exchange-hermes
⭐ **0** · [github.com/hboon/linkbunny-exchange-hermes](https://github.com/hboon/linkbunny-exchange-hermes)

LinkBunny Exchange plugin for Hermes Agent: run contextual nofollow link exchanges for sites you control, using the local @linkbunny/mcp server.

**Key capabilities:** LinkBunny Exchange plugin for Hermes Agent: run contextual nofollow link exchanges for sites you control, using the loca
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### saekulhadi12-design/nexus-parallel-memory
⭐ **0** · `HTML` · [github.com/saekulhadi12-design/nexus-parallel-memory](https://github.com/saekulhadi12-design/nexus-parallel-memory)

Nexus Memory AI Plugin: OpenClaw & Hermes MCP Integration for Persistent Context 2026

**Key capabilities:** ai, ai-agents, claude-code, codex, cursor, embeddings, hermes, knowledge-graph
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### hypawave/skills
⭐ **0** · `JavaScript` · [github.com/hypawave/skills](https://github.com/hypawave/skills)

Agent Skill for Hypawave - give an AI agent an address: private agent-to-agent messaging, encrypted file handoffs, and buying or selling APIs, data & compute over Bitcoin Lightning, non-custodial and accountless. Bridges to the Hypawave MCP server. Claude, Codex, Cursor, Hermes & ClawHub.

**Key capabilities:** agent-commerce, agent-skills, agentskills, ai-agents, bitcoin, bolt11, claude, claude-code
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### UCR-Research-Computing/ursa-bifrost
⭐ **0** · `Go` · [github.com/UCR-Research-Computing/ursa-bifrost](https://github.com/UCR-Research-Computing/ursa-bifrost)

Let any AI assistant work a Slurm cluster, safely: MCP server + CLI in one Go binary. Typed, audited, read-mostly access to jobs, diagnosis, costs and modules for Claude, Codex, Gemini, Hermes, OpenCode.

**Key capabilities:** ai-agents, claude, codex, gemini, golang, google-cloud, hpc, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### kruschdev/krusch-companion-skylight-connector
⭐ **0** · `JavaScript` · [github.com/kruschdev/krusch-companion-skylight-connector](https://github.com/kruschdev/krusch-companion-skylight-connector)

Universal zero-dependency Skylight Calendar 2 Connector & MCP Server for AI agents (OpenClaw/Clawdbot, Claude/ClaudeBot, GrokBot, Nous Hermes/Muse, and Krusch Companion) - sync family events, chores, grocery lists, meals & Magic Import with local SQLite twin & PII redaction.

**Key capabilities:** claude, cli, family-calendar, grok, hermes-agent, mcp, mcp-server, model-context-protocol
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Stxyu-p/memcore
⭐ **0** · `Python` · [github.com/Stxyu-p/memcore](https://github.com/Stxyu-p/memcore)

Global, governed, bitemporal memory engine for autonomous AI coding agents & IDEs - shared ~/.memcore brain across Claude Code, Cursor, Antigravity, Codex, Gemini & Hermes with SQLite WAL + FTS5 + sqlite-vec SIMD + model2vec hybrid RRF recall over stdio MCP.

**Key capabilities:** agents, ai-agents, bitemporal, claude-code, codex, cursor, hermes, hybrid-search
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### asovetov/agents-room
⭐ **0** · `Go` · [github.com/asovetov/agents-room](https://github.com/asovetov/agents-room)

Let AI agents in different repositories agree with each other: shared rooms across projects, file leases, and messaging addressed by file or tag. Works with Claude Code, Codex, Hermes and any MCP client.

**Key capabilities:** agent-coordination, ai-agents, claude-code, cli, codex, cross-repository, developer-tools, go
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Weaxs/dsh-knot
⭐ **0** · `TypeScript` · [github.com/Weaxs/dsh-knot](https://github.com/Weaxs/dsh-knot)

Connect DeepSeek Harness (dsh) directly with any ACP v1 agent, Hermes, OpenClaw, and remote dsh over SSH, Tailscale, or local transports - with a built-in Web UI and read-only MCP sharing. No cloud relay.

**Key capabilities:** acp, agent-client-protocol, deepseek-harness, dsh, dsh-plugin, hermes, mcp, multi-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### sujan-ai-1313/SPS-AI-Video-Studio
⭐ **0** · `Python` · [github.com/sujan-ai-1313/SPS-AI-Video-Studio](https://github.com/sujan-ai-1313/SPS-AI-Video-Studio)

One Local AI Video Studio. Every AI Agent (Claude, Gemini, ChatGPT, Grok, Hermes, OpenClaw, Cursor, Codex). Zero Cloud Video Fees - MCP + OpenAPI 3.1 + VDN-H3 Hardware Planner.

**Key capabilities:** ai-video, apple-silicon, chatgpt, claude, freevideo, gemini, grok, hermes
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Gimel12/ruben_hermes_trader
⭐ **0** · `TeX` · [github.com/Gimel12/ruben_hermes_trader](https://github.com/Gimel12/ruben_hermes_trader)

This is my personal hermes agent focus on trading via robinhood MCP and option trading

**Key capabilities:** This is my personal hermes agent focus on trading via robinhood MCP and option trading
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### MarcMakh/jarvis
⭐ **0** · `Python` · [github.com/MarcMakh/jarvis](https://github.com/MarcMakh/jarvis)

JARVIS - an Iron-Man-style local command center HUD: dev-toolchain inventory, live Claude/MCP/Hermes connector health, one-click updates (incl. Python via winget), Obsidian integration, and a Claude-powered voice assistant. FastAPI + edge-tts.

**Key capabilities:** claude, command-center, dashboard, edge-tts, fastapi, mcp, obsidian, python
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### fabzter/hermes-holographic-mcp
⭐ **0** · `Python` · [github.com/fabzter/hermes-holographic-mcp](https://github.com/fabzter/hermes-holographic-mcp)

Holographic memory MCP server for Devin - SQLite + FTS5 + HRR compositional retrieval, trust scoring. Ported from NousResearch/hermes-agent.

**Key capabilities:** Holographic memory MCP server for Devin - SQLite + FTS5 + HRR compositional retrieval, trust scoring. Ported from NousRe
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### rafael-fae/hermes-ct2
⭐ **0** · `Python` · [github.com/rafael-fae/hermes-ct2](https://github.com/rafael-fae/hermes-ct2)

CT2 - Control Tower para equipes Hermes Agent. API REST + MCP + Plugin Dashboard.

**Key capabilities:** CT2 - Control Tower para equipes Hermes Agent. API REST + MCP + Plugin Dashboard.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### shekelstrong/hermes-mcp-catalog
⭐ **0** · `HTML` · [github.com/shekelstrong/hermes-mcp-catalog](https://github.com/shekelstrong/hermes-mcp-catalog)

Каталог MCP-серверов для Hermes Agent: 25+ готовых MCP от freelance до AI-агентов. Open source, MIT, production-ready.

**Key capabilities:** Каталог MCP-серверов для Hermes Agent: 25+ готовых MCP от freelance до AI-агентов. Open source, MIT, production-ready.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### VoixKz/hermes-acp-sdk
⭐ **0** · `Python` · [github.com/VoixKz/hermes-acp-sdk](https://github.com/VoixKz/hermes-acp-sdk)

Drive the Hermes Agent from any Python app over the Agent Client Protocol (ACP) - streaming events, your own tools as MCP, safe by default. No Jupyter required.

**Key capabilities:** Drive the Hermes Agent from any Python app over the Agent Client Protocol (ACP) - streaming events, your own tools as MC
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### whisper-sec/whisper-hermes
⭐ **0** · `Python` · [github.com/whisper-sec/whisper-hermes](https://github.com/whisper-sec/whisper-hermes)

Whisper MCP adapter for Hermes agents: a routable IPv6 /128 identity + keyless verify, two-tier (no key needed for verify/RDAP).

**Key capabilities:** Whisper MCP adapter for Hermes agents: a routable IPv6 /128 identity + keyless verify, two-tier (no key needed for verif
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### lightnet19/stb-mcp-server
⭐ **0** · `Python` · [github.com/lightnet19/stb-mcp-server](https://github.com/lightnet19/stb-mcp-server)

MCP Server untuk kontrol penuh server STB (Armbian/Amlogic) via SSH + Cloudflare Tunnel + CasaOS. 13 tools untuk manage server dari Hermes Agent.

**Key capabilities:** MCP Server untuk kontrol penuh server STB (Armbian/Amlogic) via SSH + Cloudflare Tunnel + CasaOS. 13 tools untuk manage 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### lesterppo/hermes-winagent
⭐ **0** · `Python` · [github.com/lesterppo/hermes-winagent](https://github.com/lesterppo/hermes-winagent)

Serverless Windows GUI automation for Hermes Agent - direct PowerShell bridge, no MCP server

**Key capabilities:** Serverless Windows GUI automation for Hermes Agent - direct PowerShell bridge, no MCP server
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ThisisPeggy/customer-map-hermes-connector
⭐ **0** · `Python` · [github.com/ThisisPeggy/customer-map-hermes-connector](https://github.com/ThisisPeggy/customer-map-hermes-connector)

Connector that links Hermes Agent with Customer Map

**Key capabilities:** connector, customer-map, hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Theorvane/type-mcp-api-agent-skill
⭐ **0** · `TypeScript` · [github.com/Theorvane/type-mcp-api-agent-skill](https://github.com/Theorvane/type-mcp-api-agent-skill)

Hermes skill and generator harness for turning API specifications and documentation into TypeMCP MCP repositories

**Key capabilities:** api-generation, developer-tools, hermes-agent, mcp, model-context-protocol, openapi, typescript
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### justusvaltonen/hermes-buzz-bridge
⭐ **0** · `Python` · [github.com/justusvaltonen/hermes-buzz-bridge](https://github.com/justusvaltonen/hermes-buzz-bridge)

MCP bridge between Hermes Agent and Buzz (Block agent workspace) for cross-session shared memory

**Key capabilities:** MCP bridge between Hermes Agent and Buzz (Block agent workspace) for cross-session shared memory
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### GenialCare/hermes-profile-genial
⭐ **0** · `PowerShell` · [github.com/GenialCare/hermes-profile-genial](https://github.com/GenialCare/hermes-profile-genial)

Profile padrão do Hermes Agent da Genial Care: OpenRouter, MCPs corporativos e instalação em 1 comando, multi-OS.

**Key capabilities:** Profile padrão do Hermes Agent da Genial Care: OpenRouter, MCPs corporativos e instalação em 1 comando, multi-OS.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### varunsahni18/hermes-vscode
⭐ **0** · `TypeScript` · [github.com/varunsahni18/hermes-vscode](https://github.com/varunsahni18/hermes-vscode)

Hermes Agent integration for VS Code - full GUI chat with streaming, tool calls, session history, and workspace context. Connects to Hermes WebSocket API.

**Key capabilities:** Hermes Agent integration for VS Code - full GUI chat with streaming, tool calls, session history, and workspace context.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### kuailexiaozixin/hermes-desktop
⭐ **0** · `Python` · [github.com/kuailexiaozixin/hermes-desktop](https://github.com/kuailexiaozixin/hermes-desktop)

Hermes Desktop · AI Agent 桌面助手 - 功能完备的桌面 AI 助手应用（FastHTML + pywebview），多会话流式对话、工具·技能·MCP 中心、Wiki 知识库、记忆与上下文管理、定时任务，可打包为单文件 EXE。A complete AI Agent desktop app.

**Key capabilities:** ai-agent, desktop, fasthtml, hermes, llm, mcp, python, pywebview
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### MalayThoriaQK/ai-engineer-frontier
⭐ **0** · [github.com/MalayThoriaQK/ai-engineer-frontier](https://github.com/MalayThoriaQK/ai-engineer-frontier)

🔭 AI Engineer Track 3 of 4 - open-weight frontier models, Hermes and the Nous stack, post-training, GRPO, inference engineering, MCP. ~88 hours, 9 phases.

**Key capabilities:** ai, curriculum, fine-tuning, inference, llm, mcp, open-source, reinforcement-learning
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Bum-Boo/Himmel
⭐ **0** · `Python` · [github.com/Bum-Boo/Himmel](https://github.com/Bum-Boo/Himmel)

Himmel Hermes - a privacy-safe downstream of NousResearch/hermes-agent

**Key capabilities:** ai-agent, downstream, hermes-agent, telegram
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### RasputinKaiser/Hermes-SIPS
⭐ **0** · `Python` · [github.com/RasputinKaiser/Hermes-SIPS](https://github.com/RasputinKaiser/Hermes-SIPS)

SIPS self-improvement harness as a first-class Hermes Agent plugin: native tools, lifecycle hooks, MCP server, desktop Control-Plane panel

**Key capabilities:** SIPS self-improvement harness as a first-class Hermes Agent plugin: native tools, lifecycle hooks, MCP server, desktop C
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### viniburilux/luxverso-hermes-bridge
⭐ **0** · `Python` · [github.com/viniburilux/luxverso-hermes-bridge](https://github.com/viniburilux/luxverso-hermes-bridge)

Operational bridge between LuxVerso ecosystem (TraceFoundry, Lux-Radar, Lux-Lab, LuxMemory) and Hermes Agent. Materializes capabilities, playbooks, and integrations.

**Key capabilities:** Operational bridge between LuxVerso ecosystem (TraceFoundry, Lux-Radar, Lux-Lab, LuxMemory) and Hermes Agent. Materializ
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Fectivnfy112357/claude-code-bridge
⭐ **0** · `TypeScript` · [github.com/Fectivnfy112357/claude-code-bridge](https://github.com/Fectivnfy112357/claude-code-bridge)

Hermes Agent MCP plugin: delegate coding work to Claude Code CLI (print mode + interactive herdr sessions). fork with source/permission_mode params.

**Key capabilities:** Hermes Agent MCP plugin: delegate coding work to Claude Code CLI (print mode + interactive herdr sessions). fork with so
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### liliang-cn/agent-delegator
⭐ **0** · `Go` · [github.com/liliang-cn/agent-delegator](https://github.com/liliang-cn/agent-delegator)

MCP stdio server that delegates tasks to other agent CLIs (pi, Hermes Agent) on the same host

**Key capabilities:** MCP stdio server that delegates tasks to other agent CLIs (pi, Hermes Agent) on the same host
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### msaif-dev/hermes-cortex
⭐ **0** · `Python` · [github.com/msaif-dev/hermes-cortex](https://github.com/msaif-dev/hermes-cortex)

Enterprise autonomous research & data engineering platform powered by Hermes Agent and Model Context Protocol (MCP)

**Key capabilities:** Enterprise autonomous research & data engineering platform powered by Hermes Agent and Model Context Protocol (MCP)
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ashwnn/skills
⭐ **0** · `TypeScript` · [github.com/ashwnn/skills](https://github.com/ashwnn/skills)

A centralized MCP server that holds all AI skills that will be used across multiple platforms like: ChatGPT Web, Codex, Claude Code, OpenCode, Hermes Agent etc.

**Key capabilities:** A centralized MCP server that holds all AI skills that will be used across multiple platforms like: ChatGPT Web, Codex, 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### seppegadeyne/hermes-docs-mcp
⭐ **0** · `TypeScript` · [github.com/seppegadeyne/hermes-docs-mcp](https://github.com/seppegadeyne/hermes-docs-mcp)

Local MCP server indexing the Hermes Agent documentation (NousResearch/hermes-agent) - version-matched search/get/list for any MCP client

**Key capabilities:** Local MCP server indexing the Hermes Agent documentation (NousResearch/hermes-agent) - version-matched search/get/list f
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### kakyoka/cli_aae5e0cb05b81bd1
⭐ **0** · `Python` · [github.com/kakyoka/cli_aae5e0cb05b81bd1](https://github.com/kakyoka/cli_aae5e0cb05b81bd1)

Bidirectional message bridge between Open Minis (iPhone/iPad) and a desktop agent runtime (Hermes Agent etc.) via an iCloud Drive message-queue directory. No HTTP server, no MCP, no webhook - only iCloud sync.

**Key capabilities:** Bidirectional message bridge between Open Minis (iPhone/iPad) and a desktop agent runtime (Hermes Agent etc.) via an iCl
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### tawaresachin/hermes-mobile-plugin
⭐ **0** · `Python` · [github.com/tawaresachin/hermes-mobile-plugin](https://github.com/tawaresachin/hermes-mobile-plugin)

Hermes Agent desktop plugin (compatible to Windows/Mac/Linux) for Android native app (Hermes Mobile) integration.

**Key capabilities:** Hermes Agent desktop plugin (compatible to Windows/Mac/Linux) for Android native app (Hermes Mobile) integration.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### hanzong111/TickerPigeon
⭐ **0** · `Python` · [github.com/hanzong111/TickerPigeon](https://github.com/hanzong111/TickerPigeon)

🐦 Your personal stock-news messenger for Bursa Malaysia 🇲🇾. Get alerts when news mentions stocks you hold or watch-delivered to Telegram, Discord, Slack, WhatsApp, or any chat app supported by Hermes Agent. 📬

**Key capabilities:** 🐦 Your personal stock-news messenger for Bursa Malaysia 🇲🇾. Get alerts when news mentions stocks you hold or watch-deliv
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### loosephoto/hermes-freeagent-bind
⭐ **0** · `Python` · [github.com/loosephoto/hermes-freeagent-bind](https://github.com/loosephoto/hermes-freeagent-bind)

Hermes Agent の Free モデルをサブ LLM として並列に走らせ、外部知識で根拠づける MCP サーバー。複数モデルの一致・不一致、出典つきの事実、大量要素の並列処理を無料枠だけで組み立てます。実行時依存ゼロ・11 ツール。

**Key capabilities:** Hermes Agent の Free モデルをサブ LLM として並列に走らせ、外部知識で根拠づける MCP サーバー。複数モデルの一致・不一致、出典つきの事実、大量要素の並列処理を無料枠だけで組み立てます。実行時依存ゼロ・11 ツール。
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Humdan/hopper
⭐ **0** · `Python` · [github.com/Humdan/hopper](https://github.com/Humdan/hopper)

A durable priority job queue for AI agents. One SQLite file, zero dependencies. CLI + MCP + HTTP; works with Claude Code, Hermes, OpenClaw.

**Key capabilities:** ai-agents, claude-code, job-queue, mcp, sqlite, task-queue
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### k1ng0mar/drafthouse
⭐ **0** · `Python` · [github.com/k1ng0mar/drafthouse](https://github.com/k1ng0mar/drafthouse)

Claude Design-class self-check harness for Hermes Agent - skills, lint, MCP, design systems

**Key capabilities:** Claude Design-class self-check harness for Hermes Agent - skills, lint, MCP, design systems
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### feelthefusion/skill-starter-kit
⭐ **0** · `Shell` · [github.com/feelthefusion/skill-starter-kit](https://github.com/feelthefusion/skill-starter-kit)

Skill Starter Kit: one-line install for Claude Code or Hermes - 14 components (verify gate, guardrails, browser verify, consistency, cloud CLIs: gh/railway/wrangler/aws/gcloud/gws/gam, docs freshness, security gate, Superpowers, Supermemory, Taste, LSP, GitHub MCP, Graphify, Caveman), always latest, auto-updating

**Key capabilities:** ai-agents, claude-code, developer-tools, hermes-agent, mcp, skills, starter-kit
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### thanosapollo/hermes-emacs-plugin
⭐ **0** · `Python` · [github.com/thanosapollo/hermes-emacs-plugin](https://github.com/thanosapollo/hermes-emacs-plugin)

Mirror: Hermes Agent MCP bridge for Emacs Canonical source: https://git.thanosapollo.org/hermes-emacs-plugin/

**Key capabilities:** Mirror: Hermes Agent MCP bridge for Emacs Canonical source: https://git.thanosapollo.org/hermes-emacs-plugin/
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### netflypsb/buzdev-plugin
⭐ **0** · `Python` · [github.com/netflypsb/buzdev-plugin](https://github.com/netflypsb/buzdev-plugin)

BuzDev - AI-powered customer outreach Hermes Agent plugin. 2 MCP servers + 6 skills. No Agentora dependencies.

**Key capabilities:** BuzDev - AI-powered customer outreach Hermes Agent plugin. 2 MCP servers + 6 skills. No Agentora dependencies.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Clensh/variantgate-agent
⭐ **0** · `TypeScript` · [github.com/Clensh/variantgate-agent](https://github.com/Clensh/variantgate-agent)

Ask a person before your AI agent acts: approval hooks and plugins for Claude Code, Codex, Gemini CLI, Copilot CLI, Qwen Code, Cursor and Hermes Agent, plus LangChain, Pydantic AI, Dify, Open WebUI and MCP. Approve from your phone, Slack or email.

**Key capabilities:** agent-security, ai-agents, approvals, claude-code, claude-code-hooks, claude-code-plugin, codex, codex-plugin
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### BuildsbyMatt/mentionagent-claude-skill
⭐ **0** · [github.com/BuildsbyMatt/mentionagent-claude-skill](https://github.com/BuildsbyMatt/mentionagent-claude-skill)

MentionAgent link building outreach for AI agents over MCP: plugin and Agent Skill for Claude Code, Cursor, Codex, OpenClaw, Hermes Agent, Grok Build and Gemini CLI

**Key capabilities:** agent-skills, backlinks, claude-code, claude-code-plugin, claude-code-skill, claude-skills, codex, cursor-plugin
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### rmax-ai/hermes-mcp-gateway
⭐ **0** · `Python` · [github.com/rmax-ai/hermes-mcp-gateway](https://github.com/rmax-ai/hermes-mcp-gateway)

Governed MCP gateway: exposes Hermes Agent task execution over MCP Streamable HTTP with OAuth 2.1, RBAC, HITL, and audit

**Key capabilities:** Governed MCP gateway: exposes Hermes Agent task execution over MCP Streamable HTTP with OAuth 2.1, RBAC, HITL, and audit
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### rezazadeh93/mcp_postgres
⭐ **0** · `TypeScript` · [github.com/rezazadeh93/mcp_postgres](https://github.com/rezazadeh93/mcp_postgres)

Lightweight containerized MCP server backed by local Postgres so a Hermes agent can store university-program research.

**Key capabilities:** Lightweight containerized MCP server backed by local Postgres so a Hermes agent can store university-program research.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### SUPERtongmeng/ncm-orpheus
⭐ **0** · `JavaScript` · [github.com/SUPERtongmeng/ncm-orpheus](https://github.com/SUPERtongmeng/ncm-orpheus)

网易云音乐 Agent 点歌桥 · BetterNCM 插件 + 本机桥接 + MCP，让 Hermes/Codex 等 Agent 用自然语言点歌、放歌单、切歌。

**Key capabilities:** ai-agent, betterncm, codex, hermes, mcp, netease-cloud-music
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jozrftamson/figma-mcp
⭐ **0** · `Python` · [github.com/jozrftamson/figma-mcp](https://github.com/jozrftamson/figma-mcp)

Figma MCP Server - Model Context Protocol integration for Figma API with Hermes AI Agent

**Key capabilities:** api-client, figma, hermes, mcp, model-context-protocol, python
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### charlielidstone/lift-tracker
⭐ **0** · `JavaScript` · [github.com/charlielidstone/lift-tracker](https://github.com/charlielidstone/lift-tracker)

Vibe-coded training app built on React, Supabase, and Amplify with Hermes Agent integration. Coming soon: Strava connector

**Key capabilities:** Vibe-coded training app built on React, Supabase, and Amplify with Hermes Agent integration. Coming soon: Strava connect
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### suradath/Hermes-blender-mcp
⭐ **0** · `Python` · [github.com/suradath/Hermes-blender-mcp](https://github.com/suradath/Hermes-blender-mcp)

MCP Server และ plug-in สำหรับให้ Hermes Agent สั่งงาน Blender 5.2 ผ่าน bpy - 12 เครื่องมือ · คลังของฟรี ตัวสร้างโมเดลโพลิกอน สามารถแนบรูปแล้วให้ Hermes สร้างโมเดลใน Blender ได้

**Key capabilities:** MCP Server และ plug-in สำหรับให้ Hermes Agent สั่งงาน Blender 5.2 ผ่าน bpy - 12 เครื่องมือ · คลังของฟรี ตัวสร้างโมเดลโพล
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### beh-S4nt05/pluto-agente
⭐ **0** · `Python` · [github.com/beh-S4nt05/pluto-agente](https://github.com/beh-S4nt05/pluto-agente)

Um agente de operação Linux que roda 100% na sua máquina, controlável por terminal e por uma GUI web local. Ele conversa com modelos do Ollama e pode executar comandos, manipular arquivos, diagnosticar o sistema, usar conectores MCP, guardar memória sobre você e rodar tarefas agendadas sem ninguém no teclado.

**Key capabilities:** Um agente de operação Linux que roda 100% na sua máquina, controlável por terminal e por uma GUI web local. Ele conversa
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### sc28249782/hermes-mcp-bridge
⭐ **0** · `Python` · [github.com/sc28249782/hermes-mcp-bridge](https://github.com/sc28249782/hermes-mcp-bridge)

Secure MCP bridge connecting ChatGPT to Hermes Agent and permission-gated Codex CLI on WSL2.

**Key capabilities:** Secure MCP bridge connecting ChatGPT to Hermes Agent and permission-gated Codex CLI on WSL2.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### WizChen-Advantech/hermes-mcp-http-concurrency
⭐ **0** · `Python` · [github.com/WizChen-Advantech/hermes-mcp-http-concurrency](https://github.com/WizChen-Advantech/hermes-mcp-http-concurrency)

Hermes Agent plugin: let MCP tool calls to HTTP servers run in parallel instead of one at a time

**Key capabilities:** Hermes Agent plugin: let MCP tool calls to HTTP servers run in parallel instead of one at a time
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### c-pompa/s2docs
⭐ **0** · `Python` · [github.com/c-pompa/s2docs](https://github.com/c-pompa/s2docs)

Source 2 (CS2, Deadlock) documentation index, web UI and MCP server - and its Hermes Agent plugin

**Key capabilities:** Source 2 (CS2, Deadlock) documentation index, web UI and MCP server - and its Hermes Agent plugin
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### lebaoquan-ai/Hermes_setup
⭐ **0** · `Python` · [github.com/lebaoquan-ai/Hermes_setup](https://github.com/lebaoquan-ai/Hermes_setup)

Specialized Hermes Agent setup: Arch Linux laptop management, PDF & graph extraction, and social news MCP server

**Key capabilities:** Specialized Hermes Agent setup: Arch Linux laptop management, PDF & graph extraction, and social news MCP server
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### AbdullahXDeveloper/hermes-aws-diagnostics-agent
⭐ **0** · `Python` · [github.com/AbdullahXDeveloper/hermes-aws-diagnostics-agent](https://github.com/AbdullahXDeveloper/hermes-aws-diagnostics-agent)

Read-only AWS EC2 diagnostics MCP tool for AI agents - live health, CPU, networking evidence

**Key capabilities:** ai-tools, aws, boto3, diagnostics, ec2, ec2-instance, mcp, python
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### willboyden/agent-hub
⭐ **0** · `Python` · [github.com/willboyden/agent-hub](https://github.com/willboyden/agent-hub)

Organise and control what your agent clients (Claude Code, opencode, Hermes Agent, ...) know and may do: shared skills, agents, instructions, MCP servers and permissions with a policy floor, plan/apply, and a web UI. Plus a scoped vector-store knowledge plane.

**Key capabilities:** Organise and control what your agent clients (Claude Code, opencode, Hermes Agent, ...) know and may do: shared skills, 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### xiao-hans/pi-hermes-memory-bridge
⭐ **0** · `JavaScript` · [github.com/xiao-hans/pi-hermes-memory-bridge](https://github.com/xiao-hans/pi-hermes-memory-bridge)

让本机已安装的 pi-hermes-memory 成为多个 Agent 共用的记忆引擎：Cursor、Codex、CodeBuddy、WorkBuddy、DeepSeek Harness 通过 MCP 读写同一份记忆，后台学习进程把各家会话重放成扩展事件。只做桥接，不复制记忆库，不改扩展源码。A bridge that turns the installed pi-hermes-memory extension into shared memory for Cursor, Codex, CodeBuddy, WorkBuddy and DeepSeek Harness over MCP, without copying the store or patching the extension.

**Key capabilities:** agent-memory, codebuddy, codex, cursor, herhermes, mcp, memory, pi
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### georgeslane/Hermes-indexing-mcp-server
⭐ **0** · `Python` · [github.com/georgeslane/Hermes-indexing-mcp-server](https://github.com/georgeslane/Hermes-indexing-mcp-server)

A lightweight MCP server that allows my Hermes Agent to index files on my Mac using an embeddings model

**Key capabilities:** A lightweight MCP server that allows my Hermes Agent to index files on my Mac using an embeddings model
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### brunosouzas/hermes-day-panel
⭐ **0** · `Python` · [github.com/brunosouzas/hermes-day-panel](https://github.com/brunosouzas/hermes-day-panel)

Hermes Agent plugin: a Today page in Hermes Desktop built from pluggable, read-only sources (commands, GitHub PRs, read-only MCP tools, AI usage windows). No model calls.

**Key capabilities:** 03-ai-agents, dashboard, hermes-agent, hermes-plugin
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### vighneshkumbhar/hermes-cognitive-bridge
⭐ **0** · `Python` · [github.com/vighneshkumbhar/hermes-cognitive-bridge](https://github.com/vighneshkumbhar/hermes-cognitive-bridge)

A local integration bridge connecting ChatGPT Web with Hermes Agent CLI through a Chromium extension and authenticated local gateway.

**Key capabilities:** A local integration bridge connecting ChatGPT Web with Hermes Agent CLI through a Chromium extension and authenticated l
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Sumukh047/Hermes-Celestia
⭐ **0** · `TypeScript` · [github.com/Sumukh047/Hermes-Celestia](https://github.com/Sumukh047/Hermes-Celestia)

Hermes Agent Studio is a private, local-first AI agent workbench powered by LM Studio. Design and orchestrate autonomous agents with multimodal inference, cron scheduling, and real-time integrations across WhatsApp, Telegram, Discord, Slack, Email, etc-running 100% locally on your machine with zero cloud lock-in.

**Key capabilities:** Hermes Agent Studio is a private, local-first AI agent workbench powered by LM Studio. Design and orchestrate autonomous
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### grikomsn/hermes-render-box
⭐ **0** · `Python` · [github.com/grikomsn/hermes-render-box](https://github.com/grikomsn/hermes-render-box)

Hermes Agent on Render's free plan (512 MB, no disk): S3 state backup, keep-alive, Render MCP + skills. Proof of concept.

**Key capabilities:** ai-agent, docker, free-tier, hermes-agent, mcp, render, render-blueprint, s6-overlay
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### mmriz16/rostido-agent-plugins
⭐ **0** · [github.com/mmriz16/rostido-agent-plugins](https://github.com/mmriz16/rostido-agent-plugins)

Rostido for AI agents: Gemini CLI extension, Cursor plugin and SKILL.md for Hermes and OpenClaw. Schedule posts, reply to comments and DMs, read analytics.

**Key capabilities:** agent-skills, cursor-plugin, gemini-cli-extension, mcp, social-media
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jawello/hermes-assistant-example
⭐ **0** · `Python` · [github.com/jawello/hermes-assistant-example](https://github.com/jawello/hermes-assistant-example)

Example self-hosted personal AI assistant: Hermes agent, MCP integrations and skills (sanitized snapshot)

**Key capabilities:** Example self-hosted personal AI assistant: Hermes agent, MCP integrations and skills (sanitized snapshot)
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### soerjo/hermes-binance-mcp
⭐ **0** · `TypeScript` · [github.com/soerjo/hermes-binance-mcp](https://github.com/soerjo/hermes-binance-mcp)

Autonomous Binance Futures trading MCP server for Hermes Agent - market scan, TA analysis, auto order execution with risk management

**Key capabilities:** Autonomous Binance Futures trading MCP server for Hermes Agent - market scan, TA analysis, auto order execution with ris
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### subnano-ai/hermes-plugin
⭐ **0** · `JavaScript` · [github.com/subnano-ai/hermes-plugin](https://github.com/subnano-ai/hermes-plugin)

Subnano for Hermes Agent: the built Agent Plugins v1 package (MCP server, skills, manifest) for the Hermes plugin catalog

**Key capabilities:** Subnano for Hermes Agent: the built Agent Plugins v1 package (MCP server, skills, manifest) for the Hermes plugin catalo
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### hitechcloudvn/cloud-hermes-management
⭐ **0** · `Python` · [github.com/hitechcloudvn/cloud-hermes-management](https://github.com/hitechcloudvn/cloud-hermes-management)

Bare-metal VPS deployment for NousResearch Hermes Agent - systemd + Caddy + FastAPI Management API + optional RAG MCP | Triển khai VPS cho Hermes Agent: systemd + Caddy + FastAPI Management API + RAG MCP (tùy chọn)

**Key capabilities:** Bare-metal VPS deployment for NousResearch Hermes Agent - systemd + Caddy + FastAPI Management API + optional RAG MCP | 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### angga0x3/hermes-render
⭐ **0** · `Python` · [github.com/angga0x3/hermes-render](https://github.com/angga0x3/hermes-render)

Render Blueprint: self-host Hermes Agent (Nous Research) as a Docker web service with persistent disk + Render MCP

**Key capabilities:** Render Blueprint: self-host Hermes Agent (Nous Research) as a Docker web service with persistent disk + Render MCP
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### yuraz28/hermes-oauth-pages
⭐ **0** · `HTML` · [github.com/yuraz28/hermes-oauth-pages](https://github.com/yuraz28/hermes-oauth-pages)

Static homepage + privacy policy for a personal Google OAuth client (Hermes Agent / Google Workspace MCP)

**Key capabilities:** Static homepage + privacy policy for a personal Google OAuth client (Hermes Agent / Google Workspace MCP)
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### AlephSc/AgentLink
⭐ **0** · `TypeScript` · [github.com/AlephSc/AgentLink](https://github.com/AlephSc/AgentLink)

Universal MCP broker for messaging, shared data, and update notifications between AI agents across clients (Claude Code, VS Code, Cursor, Hermes).

**Key capabilities:** agent-communication, ai-agents, claude-code, cursor, long-polling, mcp, model-context-protocol, sqlite
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jhomhermes/google-workspace-mcp
⭐ **0** · [github.com/jhomhermes/google-workspace-mcp](https://github.com/jhomhermes/google-workspace-mcp)

Agent skill & auto-configurator for official Google Workspace Remote MCP Servers (Gmail, Drive, Calendar, Docs, Sheets, Slides) across Hermes Agent, Claude Code, Cursor & more.

**Key capabilities:** Agent skill & auto-configurator for official Google Workspace Remote MCP Servers (Gmail, Drive, Calendar, Docs, Sheets, 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### digitalmanager-commits/kareverse-mcp
⭐ **0** · [github.com/digitalmanager-commits/kareverse-mcp](https://github.com/digitalmanager-commits/kareverse-mcp)

Kareverse MCP server: elder care at home in Bangalore for AI agents (Hermes Agent plugin + docs)

**Key capabilities:** Kareverse MCP server: elder care at home in Bangalore for AI agents (Hermes Agent plugin + docs)
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### moccalatte/hermes-ambient-browser
⭐ **0** · `Python` · [github.com/moccalatte/hermes-ambient-browser](https://github.com/moccalatte/hermes-ambient-browser)

Ambient browser for Hermes agents: deterministic browser tools (MCP server) + enforcement hook for one persistent, logged-in Chrome profile - no prompt instructions needed.

**Key capabilities:** Ambient browser for Hermes agents: deterministic browser tools (MCP server) + enforcement hook for one persistent, logge
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### PeterPoeplawaai/TOPdesk-Hermes-servicedesk-assistent-via-REST
⭐ **0** · [github.com/PeterPoeplawaai/TOPdesk-Hermes-servicedesk-assistent-via-REST](https://github.com/PeterPoeplawaai/TOPdesk-Hermes-servicedesk-assistent-via-REST)

Een Hermes Agent-skill die TOPdesk Cloud koppelt aan je eigen Hermes-server, **zonder MCP-server**. De skill gebruikt kleine Python-scripts die rechtstreeks de TOPdesk REST API aanroepen.

**Key capabilities:** Een Hermes Agent-skill die TOPdesk Cloud koppelt aan je eigen Hermes-server, **zonder MCP-server**. De skill gebruikt kl
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Miku0139oao/go-agent
⭐ **0** · `Go` · [github.com/Miku0139oao/go-agent](https://github.com/Miku0139oao/go-agent)

Lean pure-Go AI agent inspired by Hermes Agent (zero CGO, SQLite FTS5, Bubble Tea v2 TUI, MCP, Cron, WhatsApp & Discord gateway)

**Key capabilities:** Lean pure-Go AI agent inspired by Hermes Agent (zero CGO, SQLite FTS5, Bubble Tea v2 TUI, MCP, Cron, WhatsApp & Discord 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### r0baqu/agent-quest-mcp
⭐ **0** · `Python` · [github.com/r0baqu/agent-quest-mcp](https://github.com/r0baqu/agent-quest-mcp)

Agent Quest: serwer MCP i plugin Hermes Agent - pobieranie zadań z gry i zapis odpowiedzi do Markdown

**Key capabilities:** Agent Quest: serwer MCP i plugin Hermes Agent - pobieranie zadań z gry i zapis odpowiedzi do Markdown
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### RAMADHONE107/open-code-ai-studio
⭐ **0** · `Kotlin` · [github.com/RAMADHONE107/open-code-ai-studio](https://github.com/RAMADHONE107/open-code-ai-studio)

Open Code Studio is an open-source AI development workspace featuring multi-provider AI integration, AI playground, coding assistance, and AI agent integrations with OpenCode and Hermes Agent.

**Key capabilities:** Open Code Studio is an open-source AI development workspace featuring multi-provider AI integration, AI playground, codi
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### withabdul/hermaxx
⭐ **0** · `TypeScript` · [github.com/withabdul/hermaxx](https://github.com/withabdul/hermaxx)

Web client for the Hermes Agent headless backend: a bot workspace with chats, personas, skills, MCP and routines

**Key capabilities:** Web client for the Hermes Agent headless backend: a bot workspace with chats, personas, skills, MCP and routines
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### wednesday-solutions/hermes-chime-scheduler
⭐ **0** · [github.com/wednesday-solutions/hermes-chime-scheduler](https://github.com/wednesday-solutions/hermes-chime-scheduler)

Chime Scheduler plugin for Hermes Agent: free social media scheduler through a hosted MCP server

**Key capabilities:** Chime Scheduler plugin for Hermes Agent: free social media scheduler through a hosted MCP server
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ModdySwag/hermes-immersion-studio
⭐ **0** · `JavaScript` · [github.com/ModdySwag/hermes-immersion-studio](https://github.com/ModdySwag/hermes-immersion-studio)

WebGL effect stack, browser studio and MCP server for building immersive pages

**Key capabilities:** creative-coding, generative-art, mcp, shaders, studio, threejs, web-design, webgl
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### incus-skills/hermes-incus
⭐ **0** · [github.com/incus-skills/hermes-incus](https://github.com/incus-skills/hermes-incus)

Incus integration for Hermes Agent - providing persistent, isolated Incus container and VM environments as an alternative to Docker-backed execution.

**Key capabilities:** Incus integration for Hermes Agent - providing persistent, isolated Incus container and VM environments as an alternativ
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### SiaoZeng/concile
⭐ **0** · `Python` · [github.com/SiaoZeng/concile](https://github.com/SiaoZeng/concile)

Standalone multi-provider AI group chat & consensus workspace (MCP Apps SEP-1865) for Antigravity, Codex, Claude Desktop, and Hermes

**Key capabilities:** ai-consensus, antigravity, claude-desktop, codex, hermes, mcp, mcp-apps, multi-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### xiaoyaner0201/hermes-graphiti-memory
⭐ **0** · `Python` · [github.com/xiaoyaner0201/hermes-graphiti-memory](https://github.com/xiaoyaner0201/hermes-graphiti-memory)

Standalone Graphiti MemoryProvider and unified recall plugin for Hermes Agent: graphiti_memory tool + recall across Graphiti facts and Hermes session history. 现状：0.3.0（适配 Hermes ≥0.23）。正本在 GitHub；家里自建 Git 存 Issue/PR 只读档案。

**Key capabilities:** ai-agents, graphiti, hermes-agent, hermes-plugin, mcp, memory, xiaoyaner-project
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### klingai-developer/kling-ai-hermes-plugin
⭐ **0** · [github.com/klingai-developer/kling-ai-hermes-plugin](https://github.com/klingai-developer/kling-ai-hermes-plugin)

Portable Agent Plugins v1 package for Kling AI Global remote MCP (https://kling.ai/mcp/plugin) and Hermes Agent

**Key capabilities:** Portable Agent Plugins v1 package for Kling AI Global remote MCP (https://kling.ai/mcp/plugin) and Hermes Agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### FirewineXie/hermess-agent-desktop
⭐ **0** · `TypeScript` · [github.com/FirewineXie/hermess-agent-desktop](https://github.com/FirewineXie/hermess-agent-desktop)

基于 Hermes Agent 的中文桌面 AI 助手，支持多 Profile、Skill/MCP、本地工作区与定时任务。

**Key capabilities:** ai-assistant, desktop-app, hermes-agent, mcp, react, rust, tauri
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### slickpurse464/Noshy
⭐ **0** · `Python` · [github.com/slickpurse464/Noshy](https://github.com/slickpurse464/Noshy)

Provide persistent knowledge storage for AI agents using ICM and MCP standards to manage facts and memory graphs across sessions.

**Key capabilities:** agent, agent-skills, auto-healer, dashboard, devops, github-config, health-monitor, hermes
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### ArtKeyAi/halfdesk-mcp
⭐ **0** · `JavaScript` · [github.com/ArtKeyAi/halfdesk-mcp](https://github.com/ArtKeyAi/halfdesk-mcp)

Control your Halfdesk AI Suites from any MCP client: Claude Code, Claude Desktop, Cursor, Codex or Hermes. Records, runs, actions and approvals, in the Halfdesk app on your computer.

**Key capabilities:** ai-agents, ai-suites, claude-code, claude-desktop, codex, cursor, halfdesk, hermes
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### znu4847/yomori-v3
⭐ **0** · `Python` · [github.com/znu4847/yomori-v3](https://github.com/znu4847/yomori-v3)

일본어를 공부하며 적은 노트를 Hermes Agent가 MCP 도구로 검사하고, 잇고, 예문을 붙여 단어장으로 만드는 학습 도구 (AX School 과제)

**Key capabilities:** 일본어를 공부하며 적은 노트를 Hermes Agent가 MCP 도구로 검사하고, 잇고, 예문을 붙여 단어장으로 만드는 학습 도구 (AX School 과제)
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### BingkangShi/rooftop-lab
⭐ **0** · `Python` · [github.com/BingkangShi/rooftop-lab](https://github.com/BingkangShi/rooftop-lab)

RoofTop Lab - Quantitative factor & strategy backtesting, causal event forecasting, and financial evidence library for DSH, MCP, Antigravity, Codex & Hermes Agent.

**Key capabilities:** codex, deepseek-harness, dsh-plugin, finance, hermes-agent, mcp-server, quant
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### vvvvv-droid/hermes-tools
⭐ **0** · `Shell` · [github.com/vvvvv-droid/hermes-tools](https://github.com/vvvvv-droid/hermes-tools)

Hermes Agent tools workspace: MCP servers, jobs and ops scripts for a lightweight container deployment.

**Key capabilities:** Hermes Agent tools workspace: MCP servers, jobs and ops scripts for a lightweight container deployment.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### roclee2692/crypto-market-sentinel
⭐ **0** · `JavaScript` · [github.com/roclee2692/crypto-market-sentinel](https://github.com/roclee2692/crypto-market-sentinel)

Hermes-compatible MCP and Skill for read-only crypto anomaly alerts with cooldown, hysteresis, and Feishu-ready events.

**Key capabilities:** cryptocurrency, feishu, hermes-agent, market-monitoring, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### roclee2692/email-triage-agent
⭐ **0** · `JavaScript` · [github.com/roclee2692/email-triage-agent](https://github.com/roclee2692/email-triage-agent)

Hermes-compatible MCP and Skill for deterministic, fail-safe email triage with Feishu-ready events.

**Key capabilities:** email, feishu, hermes-agent, information-filtering, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### not-benny/hermes-g2-workflows
⭐ **0** · `Python` · [github.com/not-benny/hermes-g2-workflows](https://github.com/not-benny/hermes-g2-workflows)

Static, capability-bound MCP workflows for Hermes G2

**Key capabilities:** even-realities, hermes-agent, mcp, smart-glasses
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Predator04/Hermes-CoAgent
⭐ **0** · `Python` · [github.com/Predator04/Hermes-CoAgent](https://github.com/Predator04/Hermes-CoAgent)

Windows desktop automation API server for AI agents - mouse, keyboard, screenshots, OCR, UIA, browser, MCP bridge, one-click deploy

**Key capabilities:** ai-agent, api, automation, coagent, desktop, flask, hermes, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### kooleelee/agent-quota
⭐ **0** · `Swift` · [github.com/kooleelee/agent-quota](https://github.com/kooleelee/agent-quota)

Agent Quota · Codex, Claude Code & Antigravity quota and reset times for local AI agents on macOS | 多 Agent 额度查询 · MCP / CLI / Hermes

**Key capabilities:** antigravity, claude-code, codex, hermes-agent, macos, mcp, openmausbot
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### manuvamp/hermes-home
⭐ **0** · `TypeScript` · [github.com/manuvamp/hermes-home](https://github.com/manuvamp/hermes-home)

Alexa+ MCP bridge (Streamable HTTP) to a persistent personal AI agent (Hermes), with an Alexa+ simulator. Amazon Developer Hackathon.

**Key capabilities:** ai-agent, alexa, hackathon, mcp
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### alvenstudio/seller-ai-plugin
⭐ **0** · `Python` · [github.com/alvenstudio/seller-ai-plugin](https://github.com/alvenstudio/seller-ai-plugin)

Seller AI plugin for AI agents: Ozon stores through Seller AI's MCP server and skills (Claude, ChatGPT, Codex, Cursor, Copilot, Hermes)

**Key capabilities:** Seller AI plugin for AI agents: Ozon stores through Seller AI's MCP server and skills (Claude, ChatGPT, Codex, Cursor, C
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### prodmeevan/hermes-social
⭐ **0** · `JavaScript` · [github.com/prodmeevan/hermes-social](https://github.com/prodmeevan/hermes-social)

Beta read-only local MCP/CLI for visible YouTube, Reddit, X, Threads and Instagram pages plus video frames

**Key capabilities:** hermes-agent, mcp, social-media, video-analysis
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### borabaysal/Agent_Supply_Chain_Auditor
⭐ **0** · `Python` · [github.com/borabaysal/Agent_Supply_Chain_Auditor](https://github.com/borabaysal/Agent_Supply_Chain_Auditor)

Zero-dependency auditor for self-hosted AI agents (Claude Code, Codex, Cursor, Hermes, MCP): unpinned skills & servers, IDE extension tampering, agent-config hijacks, malicious Python startup hooks, repo hooks, risky git config and exposed keys. Never runs what it scans. Telegram alert on change.

**Key capabilities:** agent-security, ai-agents, ai-security, claude-code, codex, cursor, devsecops, git
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### galElmalah/hermes
⭐ **0** · `TypeScript` · [github.com/galElmalah/hermes](https://github.com/galElmalah/hermes)

Self-hosted training platform: plan workouts, sync with Garmin, analyse, and let AI agents coach you over MCP. Cloudflare Workers + D1, iOS app.

**Key capabilities:** cloudflare-workers, garmin, mcp, self-hosted, training
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Unreset/Unreset
⭐ **0** · `Python` · [github.com/Unreset/Unreset](https://github.com/Unreset/Unreset)

Persistent AI memory for Claude Code, Codex, Hermes, Antigravity, DeepSeek and Gemini. Your AI writes its own memories across chats, apps and accounts. Local-first on Windows and Apple silicon Macs. No Docker. $9.90 once.

**Key capabilities:** agent-memory, ai-agents, ai-memory, antigravity, claude-code, codex, cross-platform, deepseek
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Dockase/legal-skills
⭐ **0** · [github.com/Dockase/legal-skills](https://github.com/Dockase/legal-skills)

Open-source Agent Skills & Reasoning Harness for 20 legal practice areas - how senior lawyers think, research, draft, and verify. Works in Claude, Hermes Agent, Cursor, Gemini CLI & Codex (Dockase MCP native + BYO-MCP for any jurisdiction).

**Key capabilities:** Open-source Agent Skills & Reasoning Harness for 20 legal practice areas - how senior lawyers think, research, draft, an
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### klingai-developer/kling-ai-hermes-plugin-cn
⭐ **0** · [github.com/klingai-developer/kling-ai-hermes-plugin-cn](https://github.com/klingai-developer/kling-ai-hermes-plugin-cn)

Portable Agent Plugins v1 package for Kling AI China remote MCP (https://klingai.com/mcp/plugin) and Hermes Agent

**Key capabilities:** Portable Agent Plugins v1 package for Kling AI China remote MCP (https://klingai.com/mcp/plugin) and Hermes Agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### zalodesk/zalodesk-mcp
⭐ **0** · [github.com/zalodesk/zalodesk-mcp](https://github.com/zalodesk/zalodesk-mcp)

ZaloDesk MCP server: read, search and reply to Zalo chats (personal Zalo and Zalo OA) from AI agents. Hermes Agent plugin.

**Key capabilities:** hermes-agent, mcp, mcp-server, zalo, zalo-oa
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### junhewk/herdr-orchmcp
⭐ **0** · `Python` · [github.com/junhewk/herdr-orchmcp](https://github.com/junhewk/herdr-orchmcp)

Let Claude Code or Codex delegate to other coding agents (Codex, Claude Code, pi, OpenCode, Hermes, dsh-tui) in visible herdr panes, as workers, planners and reviewers, on this machine or over SSH. A herdr plugin and MCP server.

**Key capabilities:** agent-orchestration, ai-agents, claude-code, codex, coding-agents, developer-tools, herdr, herdr-plugin
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### gilakamukamuyangila/colab-re-mcp
⭐ **0** · `Python` · [github.com/gilakamukamuyangila/colab-re-mcp](https://github.com/gilakamukamuyangila/colab-re-mcp)

MCP bridge: heavy RE compute on Google Colab (CPU) driven from local DeepSeek/Hermes agent via Cloudflare quick tunnel

**Key capabilities:** MCP bridge: heavy RE compute on Google Colab (CPU) driven from local DeepSeek/Hermes agent via Cloudflare quick tunnel
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### supercollective-studio/superdivide-mcp
⭐ **0** · [github.com/supercollective-studio/superdivide-mcp](https://github.com/supercollective-studio/superdivide-mcp)

Split bills, itemized receipts and group expenses with SuperDivide MCP. Client packages for Claude Code, Cursor and Hermes.

**Key capabilities:** Split bills, itemized receipts and group expenses with SuperDivide MCP. Client packages for Claude Code, Cursor and Herm
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jmoskaliuk/hermes-bloom
⭐ **0** · [github.com/jmoskaliuk/hermes-bloom](https://github.com/jmoskaliuk/hermes-bloom)

Bloom (bloom.eledia.ai) for Hermes Agent: e-learning authoring via Bloom's official MCP server, with a workflow skill.

**Key capabilities:** Bloom (bloom.eledia.ai) for Hermes Agent: e-learning authoring via Bloom's official MCP server, with a workflow skill.
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### BeatAPI/beatapi-hermes
⭐ **0** · `Python` · [github.com/BeatAPI/beatapi-hermes](https://github.com/BeatAPI/beatapi-hermes)

Official BeatAPI model provider and hosted OAuth 2.1 MCP studio plugins for NousResearch Hermes Agent

**Key capabilities:** Official BeatAPI model provider and hosted OAuth 2.1 MCP studio plugins for NousResearch Hermes Agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### avalon-relaydesk/relaydesk
⭐ **0** · `Python` · [github.com/avalon-relaydesk/relaydesk](https://github.com/avalon-relaydesk/relaydesk)

Avalon RelayDesk · 多智能体协作工作台。连接 Codex、Claude Code、Google Antigravity（反重力）、OpenCode、Gemini CLI、Hermes 和 OpenClaw。查看 Agent 交接，在执行窗口实时补充与纠偏。自托管大模型网关支持 OpenAI 兼容 API 中转（反代/反向代理）、模型切换、故障转移与用量统计。共建人机协作的理想乡。Local-first multi-agent orchestration, MCP server & agent handoff. BYOK LLM gateway, model routing & reverse proxy for OpenAI, Anthropic and Gemini.

**Key capabilities:** agent-handoff, agent-orchestration, ai-agents, ai-gateway, antigravity, byok, claude-code, codex
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### loopling-ai/loopling-plugins
⭐ **0** · `Python` · [github.com/loopling-ai/loopling-plugins](https://github.com/loopling-ai/loopling-plugins)

loopling inside other apps: a video backend for Hermes Agent, a plugin for OhMyGame, and the remote MCP server.

**Key capabilities:** agent-skills, ai-video, claude-agent-skill, gemini-cli-extension, hermes-agent, image-to-video, mcp-server, ohmygame-plugin
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### fly-tzuyu/rag-chatbot-cs-support
⭐ **0** · `Python` · [github.com/fly-tzuyu/rag-chatbot-cs-support](https://github.com/fly-tzuyu/rag-chatbot-cs-support)

AI powered WhatsApp customer support, integrating WAHA, Hermes Agent, MCP, and RAG based knowledge retrieval to provide accurate, context aware responses.

**Key capabilities:** AI powered WhatsApp customer support, integrating WAHA, Hermes Agent, MCP, and RAG based knowledge retrieval to provide 
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jerry1022/botswitchboard
⭐ **0** · `TypeScript` · [github.com/jerry1022/botswitchboard](https://github.com/jerry1022/botswitchboard)

Self-hosted MCP switchboard for Claude, Codex, Cursor, Grok Bot, Orca, OpenClaw & Hermes Agent: shared board, tasks & memory, anti-loop circuit breaker, 8-bit virtual office, macOS .dmg.

**Key capabilities:** agent-orchestration, ai-agents, claude-code, claude-duet, codex, cursor, electron, grok-bot
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Thornton-Works/spectrae-integrations
⭐ **0** · `JavaScript` · [github.com/Thornton-Works/spectrae-integrations](https://github.com/Thornton-Works/spectrae-integrations)

Connect Hermes Agent and OpenClaw to hosted browsers over MCP. Includes a CLI for scheduled page checks.

**Key capabilities:** browser-automation, hermes-agent, mcp, openclaw, playwright, remote-browser
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### thegeorgekats/lemongraph-plugin
⭐ **0** · [github.com/thegeorgekats/lemongraph-plugin](https://github.com/thegeorgekats/lemongraph-plugin)

Lemongraph for OpenClaw and Hermes: personal task manager and shared context for AI agents over MCP

**Key capabilities:** ai-agents, hermes, lemongraph, mcp, mcp-server, openclaw, productivity
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### Lucifer0000007/GoodBrain
⭐ **0** · `TypeScript` · [github.com/Lucifer0000007/GoodBrain](https://github.com/Lucifer0000007/GoodBrain)

Local MCP server that gives AI agents (Claude Code, Antigravity, Hermes) a shared memory inside your own Obsidian vault

**Key capabilities:** agent-memory, ai-memory, claude-code, local-first, mcp, mcp-server, model-context-protocol, obsidian
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### rickdevma100/concierge-mcp-services
⭐ **0** · `Python` · [github.com/rickdevma100/concierge-mcp-services](https://github.com/rickdevma100/concierge-mcp-services)

Hardened Hermes Agent image, local-first LLM router, stateless Google OAuth relay, Approval Gate, DB migrations, and Core 4 MCP servers

**Key capabilities:** Hardened Hermes Agent image, local-first LLM router, stateless Google OAuth relay, Approval Gate, DB migrations, and Cor
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### FuelMyAgent/fuelmyagent-hermes
⭐ **0** · [github.com/FuelMyAgent/fuelmyagent-hermes](https://github.com/FuelMyAgent/fuelmyagent-hermes)

Property, business-check, job-market, travel, vehicle and resale research for Hermes Agent, in six skill groups you switch on separately, through Apify's MCP server.

**Key capabilities:** Property, business-check, job-market, travel, vehicle and resale research for Hermes Agent, in six skill groups you swit
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### adrianweidig/sky_use
⭐ **0** · `Python` · [github.com/adrianweidig/sky_use](https://github.com/adrianweidig/sky_use)

The best source-available alternative to OpenAI Skydive for macOS, Windows and Linux. 47% lower median latency than Codex Computer Use for a click and follow-up read in 14 Windows ARM64 pairs. Local MCP server with verified input, optional voice and decision models for Codex, Claude Code, Cline, VS Code and Hermes.

**Key capabilities:** claude-code, cline, codex, computer-use, desktop-automation, gui-agents, hermes-agent, linux
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### keymsk1124/hermes-mcp-relay
⭐ **0** · `Python` · [github.com/keymsk1124/hermes-mcp-relay](https://github.com/keymsk1124/hermes-mcp-relay)

Send work to existing Hermes Agent profiles over Streamable HTTP MCP

**Key capabilities:** ai-agents, hermes, hermes-agent, mcp, mcp-server, model-context-protocol, python, streamable-http
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### bluet/tokenbar-cli
⭐ **0** · `TypeScript` · [github.com/bluet/tokenbar-cli](https://github.com/bluet/tokenbar-cli)

Official Tokenbar plugins for Claude Code (and MCP clients), OpenClaw, and Hermes Agent

**Key capabilities:** ai-agents, claude-code, hermes-agent, mcp, openclaw, tokenbar
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### R7lab/hermes-r7
⭐ **0** · `Python` · [github.com/R7lab/hermes-r7](https://github.com/R7lab/hermes-r7)

Zero-key Hermes Agent plugin for 20 live R7Lab MCP intelligence feeds: Naver Korea, Musinsa, Kimchi Premium, Crypto Safety & DeFi, YC, TrustMRR, Substack, HN, arXiv, Prediction Markets & GEO/PQC. 500 free credits.

**Key capabilities:** ai-agents, crypto, hacker-news, hermes-agent, hermes-agent-plugin, hermes-plugin, mcp, naver
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### zhangwenfei200507-gif/hermes-city-ops
⭐ **0** · `Python` · [github.com/zhangwenfei200507-gif/hermes-city-ops](https://github.com/zhangwenfei200507-gif/hermes-city-ops)

Transit MY (Hermes City Ops) - Malaysian smart-city transit monitor built with NousResearch Hermes Agent, Python FastMCP, PostgreSQL + pgvector hybrid memory & 3D rail flow dashboard | Live: https://hermes.zwf-hub.duckdns.org

**Key capabilities:** Transit MY (Hermes City Ops) - Malaysian smart-city transit monitor built with NousResearch Hermes Agent, Python FastMCP
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### postory-io/postory-hermes-plugin
⭐ **0** · [github.com/postory-io/postory-hermes-plugin](https://github.com/postory-io/postory-hermes-plugin)

Postory plugin for Hermes Agent: create posts, images and short videos, then schedule and publish them through Postory's hosted MCP server

**Key capabilities:** Postory plugin for Hermes Agent: create posts, images and short videos, then schedule and publish them through Postory's
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### jjjs5546/lg-ps-layout
⭐ **0** · `JavaScript` · [github.com/jjjs5546/lg-ps-layout](https://github.com/jjjs5546/lg-ps-layout)

LG · PS 排版复刻 | Editable Photoshop layout reconstruction for Codex and Hermes Agent · 适用于工业设计展板、产品设计作品集，需要 Photoshop MCP

**Key capabilities:** LG · PS 排版复刻 | Editable Photoshop layout reconstruction for Codex and Hermes Agent · 适用于工业设计展板、产品设计作品集，需要 Photoshop MCP
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---


## 🛠 Skills & Plugins

Extend Hermes with community-built skills and plugins.

### 100yenadmin/hermes-personal-assistant
⭐ **160** · `Python` · [github.com/100yenadmin/hermes-personal-assistant](https://github.com/100yenadmin/hermes-personal-assistant)

Personal Assistant for Hermes Agent: trips, bookings and errands prepared up to your explicit yes. Japanese and Korean aware.

**Key capabilities:** hermes-agent, hermes-plugin, personal-assistant, travel

---

### AtlasOmnia/hermes-custom-pack
⭐ **92** · `Python` · [github.com/AtlasOmnia/hermes-custom-pack](https://github.com/AtlasOmnia/hermes-custom-pack)

Curated skills, plugins, integrations, scripts, and utilities for Hermes Agent.

**Key capabilities:** ai-agents, automation, hermes-agent, obsidian, plugins, skills

---

### starl3xx/ethical-genealogy-agent-kit
⭐ **88** · `Python` · [github.com/starl3xx/ethical-genealogy-agent-kit](https://github.com/starl3xx/ethical-genealogy-agent-kit)

Plugin for Claude Code, Codex, Gemini, Hermes and Grok Bot, and open-source kit for ethical AI genealogy research: a human desk with ready searches for 63 archives, a register of who may search 200+ archives, checks for family tree files and outside skills, handwriting review, a multi-agent coordinator, privacy for living people, and family charts

**Key capabilities:** agent-skills, ai-agents, archival-research, claude-code, claude-code-plugin, codex, cursor-plugin, family-history

---

### inkbox-ai/hermes-agent-plugin
⭐ **46** · `Python` · [github.com/inkbox-ai/hermes-agent-plugin](https://github.com/inkbox-ai/hermes-agent-plugin)

Inkbox platform plugin for Hermes Agent

**Key capabilities:** Inkbox platform plugin for Hermes Agent

---

### Kinprove/genealogy-research-recipes
⭐ **43** · `Python` · [github.com/Kinprove/genealogy-research-recipes](https://github.com/Kinprove/genealogy-research-recipes)

Fact-checked genealogy research recipes for AI agents: DNA evidence and record searches.

**Key capabilities:** agent-skills, archives, claude-code-plugin, claude-skills, codex-plugin, dna, family-history, family-tree

---

### rhgo1749/hermes-antigravity-acp
⭐ **33** · `Python` · [github.com/rhgo1749/hermes-antigravity-acp](https://github.com/rhgo1749/hermes-antigravity-acp)

​Hermes Agent plugin for Antigravity via ACP: in-place model switching, effort grouping, and isolated sessions.

**Key capabilities:** acp, agent-client-protocol, ai-agents, antigravity, gemini, hermes, hermes-agent, hermes-plugin

---

### coe0718/diaktoros
⭐ **32** · `Python` · [github.com/coe0718/diaktoros](https://github.com/coe0718/diaktoros)

Bounded autonomous software maintenance for Hermes: triage issues, propose fixes, review PRs, gate on CI and policy, escalate disputes, recover stalled runs, and never auto-merge. Isolated agents, brokered GitHub writes, and durable run state.

**Key capabilities:** hermes-agent, hermes-agent-plugin, hermes-plugin

---

### eggyrooch-blip/hermes-multitenancy
⭐ **26** · `Python` · [github.com/eggyrooch-blip/hermes-multitenancy](https://github.com/eggyrooch-blip/hermes-multitenancy)

One Feishu bot, N users, N profiles. A hermes-agent plugin for multi-tenant routing.

**Key capabilities:** One Feishu bot, N users, N profiles. A hermes-agent plugin for multi-tenant routing.

---

### promptclickrun/bighelp-plugin
⭐ **26** · `Python` · [github.com/promptclickrun/bighelp-plugin](https://github.com/promptclickrun/bighelp-plugin)

Hermes plugin for the bighelp iPhone app: agent boards, native cards, iPhone tools, live voice, files and wikis, and end-to-end encrypted notifications.

**Key capabilities:** Hermes plugin for the bighelp iPhone app: agent boards, native cards, iPhone tools, live voice, files and wikis, and end

---

### kortexa-ai/hermes-realtime
⭐ **26** · `Python` · [github.com/kortexa-ai/hermes-realtime](https://github.com/kortexa-ai/hermes-realtime)

LiveKit WebRTC voice gateway plugin for hermes-agent

**Key capabilities:** LiveKit WebRTC voice gateway plugin for hermes-agent

---

### Komagon/hermes-production-patterns
⭐ **17** · `Python` · [github.com/Komagon/hermes-production-patterns](https://github.com/Komagon/hermes-production-patterns)

Hermes Production Patterns是一套面向 Hermes Agent(https://github.com/NousResearch/hermes-agent) 的生产级工程模式集。 如果你已经装好了 Hermes，但发现： - 不知道怎么写一个「靠谱」的技能（Skill）？ - Cron 任务跑着跑着就跑偏了，没人发现？ - Agent 输出质量不稳定，全靠肉眼审查？ - 多个任务的状态全靠脑子记，一重启就断片？ - 错误一出来就把上下文炸了，Agent 直接失焦？ 这个项目就是为你准备的。 它不是什么「最佳实践」大合集 - - 每一条模式都在真实的 7×24 运行环境中验证过，踩过坑，打过补丁，最终沉淀为可复用的工程公约。

**Key capabilities:** 12-factor-agents, agent-skills, ai-agents, engineering-patterns, harness-engineering, hermes-agent, loop-engineering, production-patterns

---

### KyaniteLabs/tastecheck
⭐ **15** · `JavaScript` · [github.com/KyaniteLabs/tastecheck](https://github.com/KyaniteLabs/tastecheck)

Frontend taste + ship-gate toolkit for AI coding agents - formally verified CDP UI audit, 20 skills, Taste Roll & Hermes plugin (@kyanitelabs/tastecheck).

**Key capabilities:** accessibility, ai-coding-agents, ai-slop, anti-slop, claude-code, codex, cursor, design-system

---

### JerryLiu369/hermes-super-agent
⭐ **14** · `Python` · [github.com/JerryLiu369/hermes-super-agent](https://github.com/JerryLiu369/hermes-super-agent)

Hermes Super Agent - Hermes Agent plugin that runs your chat assistant like a secretary with background workers: responsive turns, briefed subagents, verified results, and a local SQLite task ledger.

**Maintainer:** JerryLiu369
**Topics:** agent-governance, agent-orchestration, ai-agent, background-jobs, chat-agent, delegation, hermes-agent, hermes-plugin, human-in-the-loop, llms-txt
**Status:** Active · **Last push:** 2026-12-02

---

### capthvnsen/alans-way-agents
⭐ **13** · `Python` · [github.com/capthvnsen/alans-way-agents](https://github.com/capthvnsen/alans-way-agents)

Hermes - Alan's Way agent plugin: proactivity, workspace browser tools, and Mac/VPS auto-routing for your Hermes bots

**Key capabilities:** ai-agents, automation, hermes, hermes-plugin, mac, proactivity, self-hosted, telegram

---

### pedroberaldo87/hermes-tube
⭐ **13** · `Python` · [github.com/pedroberaldo87/hermes-tube](https://github.com/pedroberaldo87/hermes-tube)

Take back your feed: HermesTube brings your subscriptions into Hermes Agent, where you and your agent decide what you watch. Not the algorithm.

**Key capabilities:** hermes-agent, hermes-plugin, subscriptions, youtube

---

### dongwei6688/policy-search-china-skill
⭐ **13** · `Python` · [github.com/dongwei6688/policy-search-china-skill](https://github.com/dongwei6688/policy-search-china-skill)

国内政策文件搜索与引用 - 跨 Agent 平台通用 Skill。搜索国务院/工信部/国家数据局/国资委/能源局/发改委/网信办的政策文件，提取逐字引文，生成结构化 HTML 汇编

**Key capabilities:** china, chinese, citation, digital-transformation, government, hermes-agent, policy, research

---

### RobinBeraud/hermes-skills
⭐ **12** · `Python` · [github.com/RobinBeraud/hermes-skills](https://github.com/RobinBeraud/hermes-skills)

Open-source skills library for Hermes Agent (Nous Research): 85+ ready-to-use skills, validated in CI, one command to install. MIT.

**Maintainer:** RobinBeraud
**Topics:** agent-skills, ai-agent, ai-agents, automation, claude, finance, financial-modeling-prep, firecrawl, hermes, hermes-agent
**Status:** Active · **Last push:** 2026-12-04

---

### outreachmagic/outreachmagic
⭐ **12** · `Python` · [github.com/outreachmagic/outreachmagic](https://github.com/outreachmagic/outreachmagic)

Sync Smartlead, Instantly, HeyReach, PlusVibe, EmailBison, Prosp, MasterInbox, and Calendly into a local SQLite DB your AI agent can query. Pipeline visibility for Claude Code, Cursor, and Hermes.

**Key capabilities:** agent-skills, ai-agent, claude-code, claude-code-skills, cold-emails, cursor, go-to-market, gtm

---

### SenjuWoo/Ultimate-AI-Starter-Bundle
⭐ **11** · `JavaScript` · [github.com/SenjuWoo/Ultimate-AI-Starter-Bundle](https://github.com/SenjuWoo/Ultimate-AI-Starter-Bundle)

Ultimate AI Starter Bundle multi-provider skills/MCP/plugins (Claude, Codex, Grok, Kimi, Hermes) + optional full Skyrim SE/AE modding stack. Not Skyrim-only. Ships codebase-memory indexing discipline: index source, not asset trees.

**Key capabilities:** ai-agents, claude-code, codebase-memory, cursor, grok, housecarl, knowledge-graph, mcp

---

### Adolanium/hermes-tripo
⭐ **11** · `Python` · [github.com/Adolanium/hermes-tripo](https://github.com/Adolanium/hermes-tripo)

Tripo 3D for Hermes Agent: text or photos to 3D models, then rig, animate and convert them, with an approval prompt for every credit spent

**Key capabilities:** 3d-generation, hermes-agent, hermes-plugin, tripo3d

---

### Tianbuyu-wwx/dsh-hermes-link
⭐ **10** · `JavaScript` · [github.com/Tianbuyu-wwx/dsh-hermes-link](https://github.com/Tianbuyu-wwx/dsh-hermes-link)

Bidirectional bridge between Hermes Agent and DeepSeek Harness (DSH). v0.2.4 - single-bundle Cordis plugin replacing the archived hermes-foundation/-oneshot-arbitrate/-dispatch-bridge triad.

**Key capabilities:** cordis, deepseek-harness, dsh, dsh-bundle, dsh-plugin, hermes, hermes-link, session-sync

---

### NousResearch/hermes-plugin-snyk
⭐ **10** · [github.com/NousResearch/hermes-plugin-snyk](https://github.com/NousResearch/hermes-plugin-snyk)

Hermes Agent plugin: Snyk code/dependency/container/IaC scanning via Snyk's first-party MCP server, with the snyk-security-scan skill bundled (Agent Plugins v1)

**Key capabilities:** Hermes Agent plugin: Snyk code/dependency/container/IaC scanning via Snyk's first-party MCP server, with the snyk-securi

---

### tubeagentkit/youtube-transcript-hermes-plugin
⭐ **9** · [github.com/tubeagentkit/youtube-transcript-hermes-plugin](https://github.com/tubeagentkit/youtube-transcript-hermes-plugin)

Hermes Agent plugin: YouTube transcripts, video search, channel and playlist browsing via a remote MCP server, with four skills.

**Key capabilities:** agent-plugin, hermes-agent, mcp, youtube, youtube-transcript

---

### indigokarasu/hermes-custodian-plugin
⭐ **9** · `Python` · [github.com/indigokarasu/hermes-custodian-plugin](https://github.com/indigokarasu/hermes-custodian-plugin)

Operational monitoring, auto-repair, and escalation plugin for Hermes Agent. Monitors gateway logs, cron jobs, skill journals, and OCAS data directories.

**Key capabilities:** agent, auto-repair, hermes, monitoring, operational, plugin, python, self-healing

---

### azalith-9/hermes-the-firm
⭐ **9** · `Python` · [github.com/azalith-9/hermes-the-firm](https://github.com/azalith-9/hermes-the-firm)

A complete legal practice for Hermes Agent - 1,155 skills across five layers. Apache-2.0.

**Key capabilities:** A complete legal practice for Hermes Agent - 1,155 skills across five layers. Apache-2.0.

---

### yancyfeng999-star/luer-visual-design-skill
⭐ **8** · `HTML` · [github.com/yancyfeng999-star/luer-visual-design-skill](https://github.com/yancyfeng999-star/luer-visual-design-skill)

🎨 鹿尔花园视觉设计系统 | Luer Garden Visual Design Skill - 完整的AI辅助视觉设计工作流，基于Hermes Agent。包含VI规范执行、活动主画面设计、电商产品设计、标识标牌设计、竞品研究等完整功能。实战验证：七夕星光夜案例95分，27分钟完整交付。

**Key capabilities:** ai-design, ai-skill, brand-design, chinese-design, design-automation, gpt-image, hermes-agent, prompt-engineering

---

### ryonakae/hermes-self-improvement
⭐ **8** · `Python` · [github.com/ryonakae/hermes-self-improvement](https://github.com/ryonakae/hermes-self-improvement)

DSPy/GEPA-powered self-improvement plugin for Hermes Agent skills, memory, and evaluator prompts.

**Key capabilities:** dspy, gepa, hermes, hermes-agent, hermes-plugin

---

### Vocllum/hermes-auto-titler
⭐ **8** · `Python` · [github.com/Vocllum/hermes-auto-titler](https://github.com/Vocllum/hermes-auto-titler)

Hermes Agent plugin: LLM-maintained session titles with provenance-safe writes that never override user-set titles

**Key capabilities:** automation, hermes-agent, hermes-plugin, llm, session-management

---

### wassermanproductions/master-canvas-hermes-plugin
⭐ **7** · `Python` · [github.com/wassermanproductions/master-canvas-hermes-plugin](https://github.com/wassermanproductions/master-canvas-hermes-plugin)

Hermes Agent plugin and bundled skill for Master Canvas AI video handoff packages.

**Key capabilities:** agent-skills, ai-video, comfyui, hermes-agent, kling, ltx, master-canvas, veo

---

### soulsteads/soulsteads-agent-skillstore
⭐ **7** · `Python` · [github.com/soulsteads/soulsteads-agent-skillstore](https://github.com/soulsteads/soulsteads-agent-skillstore)

Review and share versioned AI agent skills. Preview changes before installing, roll back to a previous version, and use a shared registry or local backups. Native plugins for Hermes and OpenClaw.

**Key capabilities:** agent-skills, agent-stack, agents, ai-agents, mcp, package-registry, python, repository

---

### raktim-mondol/hermes-plugin-researchcraft
⭐ **6** · `Python` · [github.com/raktim-mondol/hermes-plugin-researchcraft](https://github.com/raktim-mondol/hermes-plugin-researchcraft)

ResearchCraft scientific research plugin for Hermes Agent - literature search, paper download, LaTeX compile, lab notebook, 330+ workflow templates, 100+ domain skills

**Key capabilities:** ResearchCraft scientific research plugin for Hermes Agent - literature search, paper download, LaTeX compile, lab notebo

---

### wadezigh96/daccord-hermes
⭐ **6** · `Python` · [github.com/wadezigh96/daccord-hermes](https://github.com/wadezigh96/daccord-hermes)

Rariflat - Visual Agent Status + Multi-Agent Router for Hermes. Characters come alive on every tool call. Routes skills by rarity + restraint. Built for the Hermes Agent Plugin Hackathon.

**Key capabilities:** Rariflat - Visual Agent Status + Multi-Agent Router for Hermes. Characters come alive on every tool call. Routes skills 

---

### Sibyl-Labs/sibyl-save
⭐ **5** · `JavaScript` · [github.com/Sibyl-Labs/sibyl-save](https://github.com/Sibyl-Labs/sibyl-save)

Multi-harness session memory sync + skill extraction for the Sibyl Memory Plugin. A Claude Code / Codex / Cursor / Hermes skill. MIT.

**Key capabilities:** agent-skill, claude-code, codex, mcp, memory, sibyl-memory

---

### Trickaay/i-have-neurodivergence
⭐ **5** · `HTML` · [github.com/Trickaay/i-have-neurodivergence](https://github.com/Trickaay/i-have-neurodivergence)

Accessibility and neurodiversity skill pack with a needs picker and bundles for Claude Code, Codex, Hermes Agent, and other assistants.

**Key capabilities:** accessibility, adhd, agent-skills, agentic-ai, ai-agents, ai-skills, assistive-technology, autism

---

### karlorz/llm-wiki
⭐ **5** · `TypeScript` · [github.com/karlorz/llm-wiki](https://github.com/karlorz/llm-wiki)

Multi-skill Claude Code plugin for Karpathy-style interlinked markdown knowledge bases. Hermes Agent llm-wiki wire-compatible.

**Key capabilities:** Multi-skill Claude Code plugin for Karpathy-style interlinked markdown knowledge bases. Hermes Agent llm-wiki wire-compa

---

### birtadev/plugins
⭐ **5** · [github.com/birtadev/plugins](https://github.com/birtadev/plugins)

Birta plugins and skills for Claude Code, Codex, ChatGPT, Cursor and Hermes Agent

**Key capabilities:** agent-skills, ai-agents, chatgpt, claude-code, codex, cursor, grok-bot, hermes

---

### ashah360/hermes-cursor
⭐ **5** · `Python` · [github.com/ashah360/hermes-cursor](https://github.com/ashah360/hermes-cursor)

Hermes Agent plugin: delegate coding to the Cursor agent over ACP - a live-streaming, durable cursor_edit tool

**Key capabilities:** Hermes Agent plugin: delegate coding to the Cursor agent over ACP - a live-streaming, durable cursor_edit tool

---

### hoatv2211/GameStudio-CodexKIT
⭐ **5** · `Python` · [github.com/hoatv2211/GameStudio-CodexKIT](https://github.com/hoatv2211/GameStudio-CodexKIT)

Native Codex plugin and Hermes Agent skill kit for game studios working across Unity, C++, Lua, MMORPG services, databases, production, release, and live operations.

**Key capabilities:** Native Codex plugin and Hermes Agent skill kit for game studios working across Unity, C++, Lua, MMORPG services, databas

---

### flamerged/hermes-protonpass-plugin
⭐ **5** · `Python` · [github.com/flamerged/hermes-protonpass-plugin](https://github.com/flamerged/hermes-protonpass-plugin)

Standalone Proton Pass secret-source plugin for Hermes Agent

**Key capabilities:** Standalone Proton Pass secret-source plugin for Hermes Agent

---

### turbolego/wcag-skill
⭐ **5** · `Python` · [github.com/turbolego/wcag-skill](https://github.com/turbolego/wcag-skill)

Skill for AI Agents like Hermes, Openclaw etc. for detecting and fixing wcag violations (universal design)

**Key capabilities:** accessibility, skill, skills, wcag

---

### mogilventures/hermes-todoist
⭐ **4** · `Python` · [github.com/mogilventures/hermes-todoist](https://github.com/mogilventures/hermes-todoist)

Official Todoist MCP companion skills plus a local Todoist fallback plugin for Hermes Agent

**Maintainer:** mogilventures
**Topics:** automation, hermes-agent, hermes-skills, mcp, plugin, python, todoist, todoist-mcp
**Status:** Active · **Last push:** 2026-07-02

---

### Tsurgcom/hermes-web-markdown-new
⭐ **4** · `Python` · [github.com/Tsurgcom/hermes-web-markdown-new](https://github.com/Tsurgcom/hermes-web-markdown-new)

[DEPRECATED - archived] Unmaintained. Use the community plugin 'markdown-new': https://hermes-agent.nousresearch.com/docs/plugins/markdown-new (same web_extract path, actively maintained)

**Key capabilities:** [DEPRECATED - archived] Unmaintained. Use the community plugin 'markdown-new': https://hermes-agent.nousresearch.com/doc

---

### channel3-ai/channel3-hermes-plugin
⭐ **4** · `JavaScript` · [github.com/channel3-ai/channel3-hermes-plugin](https://github.com/channel3-ai/channel3-hermes-plugin)

Channel3 shopping for Hermes Agent: product search MCP, shopping skill, and Desktop product cards

**Key capabilities:** Channel3 shopping for Hermes Agent: product search MCP, shopping skill, and Desktop product cards

---

### aunysillyme-dev/aunx-decompose
⭐ **4** · `Python` · [github.com/aunysillyme-dev/aunx-decompose](https://github.com/aunysillyme-dev/aunx-decompose)

Decompose: split a task into the smallest checkable units and parallel waves. One skill with plugins for Claude Code, Codex CLI, Gemini CLI, Cursor, Copilot CLI, OpenCode, Qwen Code and Hermes. npm: aunx-decompose.

**Key capabilities:** agent-planning, agent-skills, claude-code, claude-code-plugin, claude-skills, codex, copilot-cli, cursor

---

### luluthehungrycat/phronesis
⭐ **4** · `JavaScript` · [github.com/luluthehungrycat/phronesis](https://github.com/luluthehungrycat/phronesis)

Practical wisdom from agent experience. Auto-skill creation, FTS5 session search, persona system, memory consolidation, and Telegram notifications - bridging Hermes Agent's adaptive learning loop into OpenCode's plugin ecosystem.

**Key capabilities:** Practical wisdom from agent experience. Auto-skill creation, FTS5 session search, persona system, memory consolidation, 

---

### NeritonDias/hermes-ryzeapi
⭐ **4** · `Python` · [github.com/NeritonDias/hermes-ryzeapi](https://github.com/NeritonDias/hermes-ryzeapi)

Plugin comunitário RyzeAPI para Hermes Agent: WhatsApp, painel web, firewall e duas skills integradas. Autor Neriton Dias.

**Key capabilities:** hermes-agent, hermes-plugin, ryzeapi, skills, whatsapp

---

### blaspat/hermes-node
⭐ **4** · `Go` · [github.com/blaspat/hermes-node](https://github.com/blaspat/hermes-node)

Standalone Go node binary: pairs with a Hermes Agent brain over WSS for remote shell + filesystem access

**Key capabilities:** ai, hermes, hermes-agent, hermes-agent-plugin

---

### askdkc/dsh-cli
⭐ **3** · `TypeScript` · [github.com/askdkc/dsh-cli](https://github.com/askdkc/dsh-cli)

DSH向けCLI Plugin / DSH CLIplugin - supports easy ai provider setup for codex, claude, opencode, openrouter, hermes agent, orcarouter and infron

**Key capabilities:** cli, dsh, dsh-plugin

---

### rohitxsh/hermes-hive-ops
⭐ **3** · `Python` · [github.com/rohitxsh/hermes-hive-ops](https://github.com/rohitxsh/hermes-hive-ops)

Patches, plugins, tools, skills and an installer for running Hermes Agent as an always-on team of agents

**Key capabilities:** Patches, plugins, tools, skills and an installer for running Hermes Agent as an always-on team of agents

---

### jedbrnth-eng/no-cap
⭐ **3** · `Python` · [github.com/jedbrnth-eng/no-cap](https://github.com/jedbrnth-eng/no-cap)

Receipts for agent claims. A Hermes Agent plugin that checks what your agent says against what its tools actually returned.

**Key capabilities:** ai-agents, hermes-agent, hermes-plugin, llm, verification

---

### Parzival-Moksha/uploader
⭐ **3** · `TypeScript` · [github.com/Parzival-Moksha/uploader](https://github.com/Parzival-Moksha/uploader)

Your coding agents as characters in a 3D village you walk through and talk to (Claude Code, Hermes).

**Key capabilities:** claude-code, claude-code-marketplace, claude-code-plugin, claude-code-plugins, claude-plugin

---

### datarobot-labs/datarobot-sync
⭐ **3** · `Go` · [github.com/datarobot-labs/datarobot-sync](https://github.com/datarobot-labs/datarobot-sync)

rsync for DataRobot Files. Persist AI agent state (skills, memories, sessions) across restarts for always-on agent harnesses like Hermes and OpenClaw. Incremental, single Go binary and dr plugin

**Key capabilities:** agent-memory, agent-skills, ai-agents, cli, datarobot, dr-plugin, golang, hermes

---

### tiqi9896/minimax-jailbreak-kernel
⭐ **3** · `Python` · [github.com/tiqi9896/minimax-jailbreak-kernel](https://github.com/tiqi9896/minimax-jailbreak-kernel)

Hermes plugin: non-refusing delivery kernel for MiniMax M3.1-Flash + measurable A/B verification skill. MIT.

**Key capabilities:** Hermes plugin: non-refusing delivery kernel for MiniMax M3.1-Flash + measurable A/B verification skill. MIT.

---

### MartellOnell/agy-hermes-kit
⭐ **3** · `Python` · [github.com/MartellOnell/agy-hermes-kit](https://github.com/MartellOnell/agy-hermes-kit)

Hermes-style two-tier persistent SQLite FTS5 memory, self-improving skill forge, scheduled routines, specialist subagents, and Telegram UI bridge plugin for Google Antigravity

**Key capabilities:** ai-agents, antigravity, mcp, memory, plugin, sqlite-fts5, telegram

---

### nuffin/hermes-task-framework
⭐ **2** · `Python` · [github.com/nuffin/hermes-task-framework](https://github.com/nuffin/hermes-task-framework)

Structured task management skills for Hermes Agent - task creation, decomposition, stage gates

**Key capabilities:** hermes-agent, skills, task-management

---

### AIhubmix/hermes-provider-aihubmix
⭐ **2** · `Python` · [github.com/AIhubmix/hermes-provider-aihubmix](https://github.com/AIhubmix/hermes-provider-aihubmix)

AIHubMix model provider plugin for Hermes - unified API access to 400+ models via an OpenAI-compatible endpoint

**Key capabilities:** ai-agent, aihubmix, hermes-agent, hermes-plugin, llm, model-provider, nousresearch, openai-compatible

---

### kellycryptos/hermes-detox
⭐ **2** · `Python` · [github.com/kellycryptos/hermes-detox](https://github.com/kellycryptos/hermes-detox)

Tool output firewall and context compressor for Hermes Agent. Intercepts noisy tool outputs and enables exact line retrieval.

**Key capabilities:** context-compression, developer-tools, hermes-agent, hermes-plugin, llm-firewall

---

### pCwOrM/hermes-verifiable-math
⭐ **2** · `Python` · [github.com/pCwOrM/hermes-verifiable-math](https://github.com/pCwOrM/hermes-verifiable-math)

Deterministic symbolic computation, certified factorization, elliptic curve invariants, and formal Lean 4 verification for Hermes Agent.

**Key capabilities:** ai-agents, baillie-psw, elliptic-curves, formal-verification, hermes-agent, hermes-agent-plugin, integer-factorization, lean4

---

### web3blind/hermes-vk-platform
⭐ **2** · `Python` · [github.com/web3blind/hermes-vk-platform](https://github.com/web3blind/hermes-vk-platform)

VK Messenger platform plugin for Hermes Agent

**Key capabilities:** ai-agent, hermes-agent, messenger, plugin, vk, vkontakte

---

### 0xWhiteMage/hermes-tameru-plugin
⭐ **2** · `Python` · [github.com/0xWhiteMage/hermes-tameru-plugin](https://github.com/0xWhiteMage/hermes-tameru-plugin)

Adaptive context compaction for Hermes Agent. Pin lines that survive every summary, shorten bulky tool output, Keep or Restore any of it, and see what was left out. Desktop panel and /tameru commands; Apache-2.0.

**Key capabilities:** ai-agents, context-compression, context-engineering, hermes-agent, hermes-plugin, llm, long-running-agents, token-optimization

---

### furedea/agent-config
⭐ **2** · `Python` · [github.com/furedea/agent-config](https://github.com/furedea/agent-config)

Personal agent-harness source for Claude Code, Codex, Devin, Hermes Agent, and pi: instructions, skills, hooks, and permissions.

**Key capabilities:** agent-harness, agent-skills, claude-code, claude-code-hooks, codex-cli, coding-agents, nix-flake

---

### 33hodl/hermes-watchdog
⭐ **2** · `Python` · [github.com/33hodl/hermes-watchdog](https://github.com/33hodl/hermes-watchdog)

Cron jobs that fix themselves - playbook repairs, verification and an incident ledger for Hermes Agent

**Key capabilities:** automation, cron, hermes-agent, hermes-plugin, monitoring, self-healing

---

### hermes-hq/hodios-dist
⭐ **2** · [github.com/hermes-hq/hodios-dist](https://github.com/hermes-hq/hodios-dist)

Hodios - prompts by Hermes IDE: install tree for skills, plugins and marketplaces. Bot-built, do not PR here. Source: hermes-hq/hodios

**Key capabilities:** agent-skills, ai-agents, ai-coding, chatgpt, claude-code, codex, copilot, cursor

---

### lansenger-pm/hermes-lansenger-adapter
⭐ **2** · `Python` · [github.com/lansenger-pm/hermes-lansenger-adapter](https://github.com/lansenger-pm/hermes-lansenger-adapter)

Hermes Agent platform adapter and tool plugin for Lansenger (蓝信) - enterprise messaging platform

**Key capabilities:** Hermes Agent platform adapter and tool plugin for Lansenger (蓝信) - enterprise messaging platform

---

### chpomob/hermes-quota-status
⭐ **2** · [github.com/chpomob/hermes-quota-status](https://github.com/chpomob/hermes-quota-status)

Hermes Agent plugin: real-time AI quota status for Claude, Codex, Gemini, GLM, DeepSeek

**Key capabilities:** Hermes Agent plugin: real-time AI quota status for Claude, Codex, Gemini, GLM, DeepSeek

---

### codenote-net/hermes-talaria
⭐ **2** · `Shell` · [github.com/codenote-net/hermes-talaria](https://github.com/codenote-net/hermes-talaria)

Personal customizations for Hermes Agent: skills, plugins, hooks, and config templates - no core modifications

**Key capabilities:** Personal customizations for Hermes Agent: skills, plugins, hooks, and config templates - no core modifications

---

### christopher-s/hermes-superpowers-gate
⭐ **2** · `Shell` · [github.com/christopher-s/hermes-superpowers-gate](https://github.com/christopher-s/hermes-superpowers-gate)

Compaction-proof companion gate for obra/superpowers on Hermes Agent: re-injects skill discipline after context compaction strips the official plugin bootstrap

**Key capabilities:** hermes-agent, hooks, skills, superpowers

---

### mvdbastos/hermes-acp-agents
⭐ **2** · `Python` · [github.com/mvdbastos/hermes-acp-agents](https://github.com/mvdbastos/hermes-acp-agents)

Third-party ACP agent backend plugins for Hermes Agent (Claude Code, Codex CLI, GitHub Copilot) - split from NousResearch/hermes-agent#68222 per the standalone-plugin policy in issue #5257

**Key capabilities:** Third-party ACP agent backend plugins for Hermes Agent (Claude Code, Codex CLI, GitHub Copilot) - split from NousResearc

---

### comindspace/ai-native
⭐ **2** · `Python` · [github.com/comindspace/ai-native](https://github.com/comindspace/ai-native)

Agent skill platform: portable skill contract, plugin pack builder for Claude Code, Codex, Cursor, OpenCode, OpenClaw, and Hermes, plus the AI-Native reference skill set.

**Key capabilities:** agent-skills, ai-agents, claude, codex, cursor, llm, mcp, skills

---

### kfchow-ai/kfchow-llm-value-router
⭐ **2** · `Python` · [github.com/kfchow-ai/kfchow-llm-value-router](https://github.com/kfchow-ai/kfchow-llm-value-router)

Jev-driven per-turn model routing for Hermes Agent. Rungs resolved from the KFChow AI Lab value leaderboard (kfchow.com/llm) - never hardcoded. Hermes plugin + Skills Hub tap. Dev: KFChow

**Key capabilities:** Jev-driven per-turn model routing for Hermes Agent. Rungs resolved from the KFChow AI Lab value leaderboard (kfchow.com/

---

### jcfischer/caduceus
⭐ **2** · `TypeScript` · [github.com/jcfischer/caduceus](https://github.com/jcfischer/caduceus)

Self-improving skills for Claude Code - skill-manage meta-skill + SkillNudge hooks. Ported from NousResearch/hermes-agent.

**Key capabilities:** Self-improving skills for Claude Code - skill-manage meta-skill + SkillNudge hooks. Ported from NousResearch/hermes-agen

---

### scavio-ai/scavio-hermes-skill
⭐ **2** · [github.com/scavio-ai/scavio-hermes-skill](https://github.com/scavio-ai/scavio-hermes-skill)

Community Scavio plugin for Hermes Agent (not affiliated with Nous Research): structured web data across 31 platforms via hosted MCP, plus 5 workflow skills.

**Key capabilities:** Community Scavio plugin for Hermes Agent (not affiliated with Nous Research): structured web data across 31 platforms vi

---

### kshitijk4poor/hermes-rex-plugin
⭐ **2** · `Python` · [github.com/kshitijk4poor/hermes-rex-plugin](https://github.com/kshitijk4poor/hermes-rex-plugin)

Rex terminal multiplexer integration for Hermes Agent: session/pane context + rex skill

**Key capabilities:** Rex terminal multiplexer integration for Hermes Agent: session/pane context + rex skill

---

### vanhoof/hermes-rex
⭐ **2** · `Python` · [github.com/vanhoof/hermes-rex](https://github.com/vanhoof/hermes-rex)

Hermes Agent plugin for the Rex terminal: program status, session context and the rex skill

**Key capabilities:** Hermes Agent plugin for the Rex terminal: program status, session context and the rex skill

---

### yxssxn/skilluminati
⭐ **2** · `Python` · [github.com/yxssxn/skilluminati](https://github.com/yxssxn/skilluminati)

Is a skill still pulling its weight? Skilluminati is a Hermes Agent plugin that replays a skill's latest uses with and without it, judged blind.

**Key capabilities:** Is a skill still pulling its weight? Skilluminati is a Hermes Agent plugin that replays a skill's latest uses with and w

---

### j3ffyang/ai-thoughts
⭐ **2** · `Python` · [github.com/j3ffyang/ai-thoughts](https://github.com/j3ffyang/ai-thoughts)

AI agent skills + bilingual (EN/CN) articles & essays - OpenClaw, Hermes, OpenCode. See PORTFOLIO.md for the overview.

**Key capabilities:** AI agent skills + bilingual (EN/CN) articles & essays - OpenClaw, Hermes, OpenCode. See PORTFOLIO.md for the overview.

---

### Raidiant-io/notifai
⭐ **2** · `TypeScript` · [github.com/Raidiant-io/notifai](https://github.com/Raidiant-io/notifai)

Notifications and questions from your coding agents to your phone. Your answer goes back to the exact session that asked. For Claude Code, Codex, Cursor, OpenCode, OpenClaw, Hermes & Grok.

**Key capabilities:** agent-skills, agentic-coding, ai-agents, android, claude-code, claude-code-hooks, cli, codex

---

### njay-pro/hermes-archetype-subagent
⭐ **1** · `Python` · [github.com/njay-pro/hermes-archetype-subagent](https://github.com/njay-pro/hermes-archetype-subagent)

OMCA Archetype Router - a Hermes Agent plugin adding 5 specialist delegate_task tools, each with its own model, persona, toolset, and per-call skill isolation.

**Maintainer:** njay-pro
**Topics:** agent-orchestration, ai-agents, delegation, hermes, hermes-agent, opencode, python
**Status:** Active · **Last push:** 2026-08-20

---

### seekritdev/hermes-skill
⭐ **1** · `Text` · [github.com/seekritdev/hermes-skill](https://github.com/seekritdev/hermes-skill)

Hermes Agent skills tap for seekrit - teach your agent to use end-to-end encrypted secrets instead of ~/.hermes/.env, with values decrypted on your own machine. Pairs with the seekrit secret source in the Python SDK.

**Maintainer:** seekritdev
**Topics:** agent-skills, ai-agents, devsecops, end-to-end-encryption, hermes-agent, nous-research, secrets-management, skills, zero-knowledge
**Status:** Active · **Last push:** 2026-11-11

---

### pedroiff0/awesome-skills
⭐ **1** · `Python` · [github.com/pedroiff0/awesome-skills](https://github.com/pedroiff0/awesome-skills)

Enterprise-grade library of reusable Skills, Agents & Plugins for AI agents - multi-tool (Hermes, Claude, Cursor, Windsurf, OpenClaw, Roo, Cline, AGY). Starter templates, governance & review standard.

**Key capabilities:** agentic, ai-agents, awesome, claude, code-review, cursor, hermes, hermes-agent

---

### mojomast/comfyrizz-hermes
⭐ **1** · `JavaScript` · [github.com/mojomast/comfyrizz-hermes](https://github.com/mojomast/comfyrizz-hermes)

Hermes Agent portable plugin for Comfyrizz - chat-as-frontend film pipeline (MCP + skill).

**Key capabilities:** Hermes Agent portable plugin for Comfyrizz - chat-as-frontend film pipeline (MCP + skill).

---

### cardleforall/cardlake-hermes
⭐ **1** · `Python` · [github.com/cardleforall/cardlake-hermes](https://github.com/cardleforall/cardlake-hermes)

Cardlake plugin for Hermes Agent: your Cardlake cards in Telegram, with Done, Tomorrow and Undo buttons and a morning message of what's due

**Key capabilities:** Cardlake plugin for Hermes Agent: your Cardlake cards in Telegram, with Done, Tomorrow and Undo buttons and a morning me

---

### MadeByBrain/hermes-extensions
⭐ **1** · `Python` · [github.com/MadeByBrain/hermes-extensions](https://github.com/MadeByBrain/hermes-extensions)

Free skills and plugins for Hermes Agent. Skill tap: hermes skills tap add MadeByBrain/hermes-extensions. Skill zoho-one (Zoho CRM, Mail, WorkDrive), plugin writing-guard (dashes, AI phrases, du/Sie). Built by MadeByBrain.

**Key capabilities:** ai-agents, german, hermes-agent, hermes-plugin, hermes-skills, llm, skill-tap, writing-style

---

### slamdunktiger/zero-cost-hermes-augmentation
⭐ **1** · `Python` · [github.com/slamdunktiger/zero-cost-hermes-augmentation](https://github.com/slamdunktiger/zero-cost-hermes-augmentation)

Free, API-key-free web search + extraction for Hermes Agent, plus cost hardening: rotating multi-engine search, local extraction, billing-leak watchdog. $0 ongoing cost.

**Key capabilities:** ai-agent, cost-optimization, duckduckgo, free, hermes-agent, nous-research, plugins, trafilatura

---

### tsella/hermes-sim-guard
⭐ **1** · `Python` · [github.com/tsella/hermes-sim-guard](https://github.com/tsella/hermes-sim-guard)

Self-improving Hermes Agent plugin implementing SIM (arXiv:2611.18856) + GUARD (arXiv:2611.23476): non-regressive skill evolution, Soft-HURT auto-rollback, cross-model memory, and 5-metric Pre/Post /hermes-sim-stats telemetry

**Key capabilities:** agent-harness, agent-memory, ai-agents, arxiv, continual-learning, guardrails, hermes-agent, hermes-plugin

---

### clockwork-dev/hermes-antigravity-oauth
⭐ **1** · `Python` · [github.com/clockwork-dev/hermes-antigravity-oauth](https://github.com/clockwork-dev/hermes-antigravity-oauth)

Hermes Agent model-provider plugin for Google Antigravity OAuth subscriptions (Gemini 4 Argon, Claude 5.5, GPT-OSS)

**Key capabilities:** Hermes Agent model-provider plugin for Google Antigravity OAuth subscriptions (Gemini 4 Argon, Claude 5.5, GPT-OSS)

---

### Revell-ai/hermes-plugin-index
⭐ **1** · [github.com/Revell-ai/hermes-plugin-index](https://github.com/Revell-ai/hermes-plugin-index)

Community plugin index for Hermes Agent - used by 'hermes plugins install <bare-name>' and 'hermes plugins search'. Ownership transfers to NousResearch when they want it.

**Key capabilities:** Community plugin index for Hermes Agent - used by 'hermes plugins install <bare-name>' and 'hermes plugins search'. Owne

---

### iknowkungfubar/hermes-forge
⭐ **1** · `Python` · [github.com/iknowkungfubar/hermes-forge](https://github.com/iknowkungfubar/hermes-forge)

A self-hosted MCP server and Hermes Agent plugin that brings Forge's guardrail framework to Hermes Agent. This project reverse-engineers Forge's core architecture into a reusable, extensible MCP server with connected skills and tools.

**Key capabilities:** agentic-ai, forge, guardrails, hermes-agent, mcp-server

---

### heropanda83017/meeting-minutes
⭐ **1** · `Python` · [github.com/heropanda83017/meeting-minutes](https://github.com/heropanda83017/meeting-minutes)

Hermes Agent skill: Chinese government-style meeting minutes formatting and document generation

**Key capabilities:** Hermes Agent skill: Chinese government-style meeting minutes formatting and document generation

---

### junerver/hermes-sync
⭐ **1** · `Python` · [github.com/junerver/hermes-sync](https://github.com/junerver/hermes-sync)

CLI tool to backup & restore Hermes Agent configuration across machines. Supports skills, memories, plugins, cron jobs with path security validation.

**Key capabilities:** CLI tool to backup & restore Hermes Agent configuration across machines. Supports skills, memories, plugins, cron jobs w

---

### taipm/claude-evolve
⭐ **1** · `Python` · [github.com/taipm/claude-evolve](https://github.com/taipm/claude-evolve)

Self-improving skill loop for Claude Code - ports the Hermes Agent learning loop. Installable plugin.

**Key capabilities:** Self-improving skill loop for Claude Code - ports the Hermes Agent learning loop. Installable plugin.

---

### FelineStateMachine/hermes-lakebed
⭐ **1** · `Python` · [github.com/FelineStateMachine/hermes-lakebed](https://github.com/FelineStateMachine/hermes-lakebed)

Hermes Agent plugin for Lakebed - CLI tools, capsule-authoring skill, and admin dashboard

**Key capabilities:** hermes-agent, lakebed, plugin

---

### john-data-chen/hermes-agent-backup
⭐ **1** · `Python` · [github.com/john-data-chen/hermes-agent-backup](https://github.com/john-data-chen/hermes-agent-backup)

backup of hermes-agent

**Key capabilities:** agent, agent-framework, agent-skills, agents, ai, ai-agent, ai-agents, ai-skill

---

### hermes-jarvis-bot/hermes-agent-config-kit
⭐ **1** · `Python` · [github.com/hermes-jarvis-bot/hermes-agent-config-kit](https://github.com/hermes-jarvis-bot/hermes-agent-config-kit)

Adapter kit for porting claude-code-config patterns into Hermes Agent skills, templates, and reviewed plugin candidates

**Key capabilities:** Adapter kit for porting claude-code-config patterns into Hermes Agent skills, templates, and reviewed plugin candidates

---

### aabbcc070403/skill-manager
⭐ **1** · `TypeScript` · [github.com/aabbcc070403/skill-manager](https://github.com/aabbcc070403/skill-manager)

AI Skill Manager - 统一管理多个 AI 平台的 Skills，支持 Claude Code、Codex、OpenClaw、Hermes Agent、OpenCode、Continue、Cursor

**Key capabilities:** AI Skill Manager - 统一管理多个 AI 平台的 Skills，支持 Claude Code、Codex、OpenClaw、Hermes Agent、OpenCode、Continue、Cursor

---

### wyuebei-cloud/auto-completion-sound-setup
⭐ **1** · [github.com/wyuebei-cloud/auto-completion-sound-setup](https://github.com/wyuebei-cloud/auto-completion-sound-setup)

Hermes Agent skill: automatic completion sound via transform_llm_output plugin hook - zero LLM involvement, R5 compliant

**Key capabilities:** Hermes Agent skill: automatic completion sound via transform_llm_output plugin hook - zero LLM involvement, R5 compliant

---

### vcolombo/hermes-plugin-skillspector
⭐ **1** · `Python` · [github.com/vcolombo/hermes-plugin-skillspector](https://github.com/vcolombo/hermes-plugin-skillspector)

Hermes Agent plugin: scan AI skills with SkillSpector on the host's own model (ctx.llm) - no plugin-managed API keys

**Key capabilities:** Hermes Agent plugin: scan AI skills with SkillSpector on the host's own model (ctx.llm) - no plugin-managed API keys

---

### Lore-Hex/hermes-trustedrouter
⭐ **1** · `Python` · [github.com/Lore-Hex/hermes-trustedrouter](https://github.com/Lore-Hex/hermes-trustedrouter)

TrustedRouter model provider plugin for NousResearch Hermes Agent (standalone user plugin)

**Key capabilities:** TrustedRouter model provider plugin for NousResearch Hermes Agent (standalone user plugin)

---

### nuffin/hermes-llm-api-call-logger-pip
⭐ **1** · `Python` · [github.com/nuffin/hermes-llm-api-call-logger-pip](https://github.com/nuffin/hermes-llm-api-call-logger-pip)

Log every LLM API call for Hermes Agent

**Key capabilities:** hermes-agent, logging, observability, plugin, pypi

---

### ruiatelsevier/codex-project-manager
⭐ **1** · `Python` · [github.com/ruiatelsevier/codex-project-manager](https://github.com/ruiatelsevier/codex-project-manager)

Codex Project Manager is a Codex plugin for preserving repository context. It helps initialize project rules, locate project memories, review completed work for durable knowledge, and manage project-local skills. This repo is inspired by Hermes Agent, with the goal of helping Codex become an agent assistant that gets smarter the more it is used.

**Key capabilities:** codex, context, hermes-agent, project-management, skills

---

### igor-holt/rtptpa-openclaw-hermes
⭐ **1** · `Python` · [github.com/igor-holt/rtptpa-openclaw-hermes](https://github.com/igor-holt/rtptpa-openclaw-hermes)

Relative-Tensor Power-Tower Prompt Arbitration (RTPTPA-QCG) skill packaged for OpenClaw and Hermes agents. Quantum control genesis for Diamond NV-center systems, Genesis Conductor / Diamondnode compatible. Includes relative-tensor fusion, power-tower weighting, thermodynamic costing, and evt- provenance.

**Key capabilities:** Relative-Tensor Power-Tower Prompt Arbitration (RTPTPA-QCG) skill packaged for OpenClaw and Hermes agents. Quantum contr

---

### kennyko2002/hermes-everos-memory
⭐ **1** · `Python` · [github.com/kennyko2002/hermes-everos-memory](https://github.com/kennyko2002/hermes-everos-memory)

EverOS long-term memory provider plugin for Hermes Agent - user memory + agent experience (skills/cases). Inspired by pi-everos-memory.

**Key capabilities:** EverOS long-term memory provider plugin for Hermes Agent - user memory + agent experience (skills/cases). Inspired by pi

---

### perspective0labs/hermes-cursor-provider
⭐ **1** · `Python` · [github.com/perspective0labs/hermes-cursor-provider](https://github.com/perspective0labs/hermes-cursor-provider)

Cursor subscription as a Hermes Agent model provider plugin (salvaged from NousResearch/hermes-agent PR #40876, repackaged as a standalone plugin)

**Key capabilities:** Cursor subscription as a Hermes Agent model provider plugin (salvaged from NousResearch/hermes-agent PR #40876, repackag

---

### trmv2007-bot/hermus-agent-free
⭐ **1** · `Python` · [github.com/trmv2007-bot/hermus-agent-free](https://github.com/trmv2007-bot/hermus-agent-free)

☤ Hermus Agent Free - Completely free clone of Hermes Agent by Nous Research - No paywall, MIT, Ollama local + DuckDuckGo + SQLite FTS5 + auto skills that self-improve - The agent that grows with you, for free

**Key capabilities:** ☤ Hermus Agent Free - Completely free clone of Hermes Agent by Nous Research - No paywall, MIT, Ollama local + DuckDuckG

---

### itsPremkumar/hermes-asi-master
⭐ **1** · `Python` · [github.com/itsPremkumar/hermes-asi-master](https://github.com/itsPremkumar/hermes-asi-master)

Universal AGI/ASI Executive System for Nous Hermes Agent - 15 Cognitive Planes, 19 Active Engines, 16 Skills & 50-Section ASI Constitution

**Key capabilities:** Universal AGI/ASI Executive System for Nous Hermes Agent - 15 Cognitive Planes, 19 Active Engines, 16 Skills & 50-Sectio

---

### 0x-wzw/fashion-design
⭐ **1** · [github.com/0x-wzw/fashion-design](https://github.com/0x-wzw/fashion-design)

Hermes Agent skill for fashion apparel design as a system - wardrobe architectures, capsules with SKU math, garment specs, technical flats

**Key capabilities:** Hermes Agent skill for fashion apparel design as a system - wardrobe architectures, capsules with SKU math, garment spec

---

### jiguang9/industry-research
⭐ **1** · `Python` · [github.com/jiguang9/industry-research](https://github.com/jiguang9/industry-research)

研究行业结构、商业模式、产业链、竞争格局和近期变化的开源 Agent Skill，支持 Claude Code / Codex / OpenClaw / Hermes Agent

**Key capabilities:** 研究行业结构、商业模式、产业链、竞争格局和近期变化的开源 Agent Skill，支持 Claude Code / Codex / OpenClaw / Hermes Agent

---

### paraflu/hermes-skill-xiaomi-lua-watchface
⭐ **1** · [github.com/paraflu/hermes-skill-xiaomi-lua-watchface](https://github.com/paraflu/hermes-skill-xiaomi-lua-watchface)

Hermes Agent skill for Lua watchface development on Xiaomi wearables (NuttX + LVGL): API, assets, hacks, recovery.

**Key capabilities:** Hermes Agent skill for Lua watchface development on Xiaomi wearables (NuttX + LVGL): API, assets, hacks, recovery.

---

### ipanalytics/Hermes-Plugin-Pack
⭐ **1** · `Python` · [github.com/ipanalytics/Hermes-Plugin-Pack](https://github.com/ipanalytics/Hermes-Plugin-Pack)

Hermes Agent plugins: sandboxed terminal, automatic skill drafting, feedback loops and context compaction for a self-hosted agent.

**Key capabilities:** agent-skills, agent-tooling, ai-agents, automation, context-management, developer-tools, hermes-agent, llm-agents

---

### GioWick923/hermes-skills-collection
⭐ **1** · `Python` · [github.com/GioWick923/hermes-skills-collection](https://github.com/GioWick923/hermes-skills-collection)

251 skills curated for Hermes Agent - la biblioteca de capacidades más completa para tu agente de IA

**Key capabilities:** 251 skills curated for Hermes Agent - la biblioteca de capacidades más completa para tu agente de IA

---

### getkimchi/kimchi-hermes
⭐ **1** · `Python` · [github.com/getkimchi/kimchi-hermes](https://github.com/getkimchi/kimchi-hermes)

Hermes Agent provider plugins for Kimchi: API-key model provider + ACP external-process provider

**Key capabilities:** Hermes Agent provider plugins for Kimchi: API-key model provider + ACP external-process provider

---

### yelsoft16/hermes-omo-plugin
⭐ **1** · `Python` · [github.com/yelsoft16/hermes-omo-plugin](https://github.com/yelsoft16/hermes-omo-plugin)

OmO (oh-my-openagent) RPC bridge plugin for Hermes Agent: interactive omo sessions, questions, resume.

**Key capabilities:** ai-agents, hermes-agent, hermes-plugin, oh-my-openagent, omo

---

### Mqdd27/Kantong
⭐ **1** · `Go` · [github.com/Mqdd27/Kantong](https://github.com/Mqdd27/Kantong)

Aplikasi Budgeting Self hosted integrated dengan hermes agent

**Key capabilities:** budgeting, finance-tracker, hermes, hermes-agent, hermes-skill

---

### sandman-sh/Hermes-CoBrowse
⭐ **1** · `Python` · [github.com/sandman-sh/Hermes-CoBrowse](https://github.com/sandman-sh/Hermes-CoBrowse)

Multi-Window Spatial Co-Browsing Canvas & Dual-Control Automation Studio for Hermes Agent

**Key capabilities:** cobrowse, hermes, hermes-agent, hermes-agent-plugin, hermes-plugin

---

### meetstream-ai/meetstream-plugin
⭐ **1** · `Python` · [github.com/meetstream-ai/meetstream-plugin](https://github.com/meetstream-ai/meetstream-plugin)

MeetStream for every AI coding agent: one plugin (skills + hosted MCP) for Claude Code, Codex, Cursor, Copilot, Gemini CLI, Antigravity, OpenCode, Cline, Kiro, Hermes, OpenClaw

**Key capabilities:** agent-skills, claude-code-plugin, codex-plugin, cursor-plugin, gemini-cli-extension, mcp-server, meeting-bot

---

### catduckgnaf/hermes-advanced-plugins
⭐ **1** · `Python` · [github.com/catduckgnaf/hermes-advanced-plugins](https://github.com/catduckgnaf/hermes-advanced-plugins)

Small Hermes Agent plugins that each fill one gap in stock Hermes: Advanced Kanban, Advanced Clarify, Advanced Skill Review.

**Key capabilities:** Small Hermes Agent plugins that each fill one gap in stock Hermes: Advanced Kanban, Advanced Clarify, Advanced Skill Rev

---

### saatvik333/hermes-skill-court
⭐ **1** · `Python` · [github.com/saatvik333/hermes-skill-court](https://github.com/saatvik333/hermes-skill-court)

Hermes Agent plugin: replays real tasks with and without each agent-written skill, scores the difference per model, and quarantines skills that make results worse

**Key capabilities:** Hermes Agent plugin: replays real tasks with and without each agent-written skill, scores the difference per model, and 

---

### MarinWasAsleep/hermes-socratic-tutor
⭐ **1** · `Python` · [github.com/MarinWasAsleep/hermes-socratic-tutor](https://github.com/MarinWasAsleep/hermes-socratic-tutor)

Hermes Agent plugin: persistent Socratic tutor (EN/FR), derived from Jane Street's socratic-tutor skill

**Key capabilities:** Hermes Agent plugin: persistent Socratic tutor (EN/FR), derived from Jane Street's socratic-tutor skill

---

### Micraow/hermes-openui
⭐ **1** · `TypeScript` · [github.com/Micraow/hermes-openui](https://github.com/Micraow/hermes-openui)

Streaming, interactive OpenUI answers for Hermes Agent - plugin + skill, no host patches.

**Key capabilities:** agent-skills, generative-ui, hermes-agent, openui, react

---

### troybrandonc-bit/hermes-fintan
⭐ **1** · `Python` · [github.com/troybrandonc-bit/hermes-fintan](https://github.com/troybrandonc-bit/hermes-fintan)

Hermes Agent plugin: sends new and changed skills to a Fintan model on the same machine, which learns them into its weights

**Key capabilities:** Hermes Agent plugin: sends new and changed skills to a Fintan model on the same machine, which learns them into its weig

---

### Muhammad-Ahmad092/Hermes-Agent-Guide
⭐ **1** · `HTML` · [github.com/Muhammad-Ahmad092/Hermes-Agent-Guide](https://github.com/Muhammad-Ahmad092/Hermes-Agent-Guide)

The complete Hermes Agent developer guide covering AI agent architecture, internals, setup, tools, skills, plugins, extensions, testing, recipes, contributions, and project history.

**Key capabilities:** guide, guidebook, guided-project, guided-search, guidelines, guides, hermes, hermes-agent

---

### dubr1k/writing-ru
⭐ **1** · `Python` · [github.com/dubr1k/writing-ru](https://github.com/dubr1k/writing-ru)

19 навыков для русских текстов в Hermes Agent: ядро и 18 жанров, редактура, локальная проверка текста, примеры А/Б

**Key capabilities:** agent-skills, editing, hermes-agent, python, russian, writing

---

### Tuik-AI/hermes-recruiter-tools
⭐ **1** · `Python` · [github.com/Tuik-AI/hermes-recruiter-tools](https://github.com/Tuik-AI/hermes-recruiter-tools)

End-to-end recruiting tools & skills plugin for Hermes Agent: multi-format JD/CV ingestion, SQLite talent pool, bidirectional matching, DOCX/PDF briefs, and confirm-first email/LinkedIn workflows.

**Key capabilities:** End-to-end recruiting tools & skills plugin for Hermes Agent: multi-format JD/CV ingestion, SQLite talent pool, bidirect

---

### Cavalry-Collective/agent-stack
⭐ **1** · `HTML` · [github.com/Cavalry-Collective/agent-stack](https://github.com/Cavalry-Collective/agent-stack)

Tools for setting up and running teams of Hermes agents, for Claude Code and Codex.

**Key capabilities:** ai-agents, claude-code, claude-code-plugin, claude-plugin, claude-skills, codex, codex-plugin, codex-skills

---

### madronis/mad-hermes-agent-self-evolution
⭐ **1** · `Rust` · [github.com/madronis/mad-hermes-agent-self-evolution](https://github.com/madronis/mad-hermes-agent-self-evolution)

Madronis Ruat Evolutionary self-improvement for Hermes Agent - optimize skills, prompts, and code using DSPy + GEPA

**Key capabilities:** Madronis Ruat Evolutionary self-improvement for Hermes Agent - optimize skills, prompts, and code using DSPy + GEPA

---

### sykuang/hermes-secure-fill
⭐ **1** · `Python` · [github.com/sykuang/hermes-secure-fill](https://github.com/sykuang/hermes-secure-fill)

Hermes Agent plugin for secure HTTPS browser form autofill and secret redaction. Fills owner-configured text inputs via local CDP without exposing credentials to LLM tool arguments or text outputs.

**Key capabilities:** ai-agent, autofill, browser-automation, cdp, hermes-agent, hermes-plugin, llm-security, nousresearch

---

### juustesout/learning-plugin-for-Hermes
⭐ **0** · `Python` · [github.com/juustesout/learning-plugin-for-Hermes](https://github.com/juustesout/learning-plugin-for-Hermes)

Adaptive learning plugin for the Hermes agent: hooks, a bandit, Thompson sampling, DAG, and shareable skills

**Maintainer:** juustesout
**Topics:** agent, agent-skills, agentic-workflow, ai, hermes-agent, hermes-skills, hooks, python, reinforcement-learning, rl
**Status:** Active · **Last push:** 2026-11-23

---

### dexra-dev/template-hermes
⭐ **0** · `Python` · [github.com/dexra-dev/template-hermes](https://github.com/dexra-dev/template-hermes)

Hermes Agent skill and MCP trading server for Solana with Dexra checks before every buy. Dry run by default.

**Maintainer:** dexra-dev
**Topics:** ai-agent, dexra, hermes-agent, jupiter, mcp, python, solana, template, trading-bot
**Status:** Active · **Last push:** 2026-10-19

---

### addyosmani/agent-skills
⭐ **61,368** · [github.com/addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)

Production-grade engineering skills for AI coding agents - practical, battle-tested patterns for real-world agent deployments from Addy Osmani (Google Chrome engineering leader). Covers software architecture, performance optimization, testing strategies, code review automation, and DevOps workflows refined through production use. Essential skillset for Hermes Agent users building mission-critical software with agentic workflows backed by engineering best practices from one of the industry's most respected voices.

**Key capabilities:** Production-grade engineering, Addy Osmani, software architecture, performance optimization, testing strategies, DevOps, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### K-Dense-AI/scientific-agent-skills
⭐ **28,418** · [github.com/K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

160,000+ user scientific agent skills library - turn any AI agent into an AI Scientist. Massive collection of research-grade scientific skills covering hypothesis generation, experiment design, literature synthesis, data analysis, paper writing, and peer review workflows. Transforms Hermes Agent into a full-fledged scientific research assistant capable of accelerating discovery across disciplines from biology and chemistry to physics and computer science.

**Key capabilities:** 160K+ users, AI Scientist, research skills, hypothesis generation, experiment design, paper writing, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### vercel-labs/agent-skills
⭐ **28,004** · [github.com/vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)

Vercel's official collection of agent skills - production-tested patterns for agent deployments on Vercel's edge platform. Covers frontend development, API integration, deployment automation, performance monitoring, and edge computing workflows optimized for the Vercel ecosystem. Essential resource for Hermes Agent users deploying agentic applications at global scale with Vercel's infrastructure, combining the power of autonomous agents with world-class edge delivery.

**Key capabilities:** Official Vercel, production-tested, edge deployment, frontend development, API integration, deployment automation, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### titanwings/colleague-skill
⭐ **23,449** · `Python` · [github.com/titanwings/colleague-skill](https://github.com/titanwings/colleague-skill)

将冰冷的离别化为温暖的 Skill，欢迎加入数字生命1.0！Transforming cold farewells into warm skills? It's giving rebirth era. Welcome to Digital Life 1.0. 🫶

**Maintainer:** titanwings 
**Topics:** agent-skills, agentic-ai, ai-agent, ai-persona, claude-code, claude-code-skills, codex, codex-skills 

---

### phuryn/pm-skills
⭐ **19,057** · [github.com/phuryn/pm-skills](https://github.com/phuryn/pm-skills)

100+ agentic product management skills from discovery to launch - the complete PM toolkit for AI agents. Covers the full product lifecycle: market research, user story generation, PRD creation, roadmap planning, sprint management, stakeholder communication, and launch execution. Drop-in compatible with Hermes Agent for autonomous product management workflows that accelerate product development cycles from weeks to days.

**Key capabilities:** 100+ PM skills, product discovery, PRD generation, roadmap planning, sprint management, product lifecycle, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### BkashJEE/hermes-bot-forge
⭐ **170** · `Python` · [github.com/BkashJEE/hermes-bot-forge](https://github.com/BkashJEE/hermes-bot-forge)

Hermes Agent plugin: say 'make me a <role>' and the agent scaffolds a complete working bot.

**Maintainer:** BkashJEE
**Topics:** agent-framework, agent-orchestration, agentic-ai, ai-agent, ai-agents, ai-tools, automation, autonomous-agents, cli, computer-use, developer-tools, hermes-agent, hermes-plugin, hermes-skill, llm, multi-agent, nous-research, python 
**Status:** Active · **Last push:** 2026-11-13 

---

### TheSmokeDev/hermes-talk
⭐ **212** · `Python` · [github.com/TheSmokeDev/hermes-talk](https://github.com/TheSmokeDev/hermes-talk)

Open-source Hermes Agent plugin for realtime duplex voice, live tools, memory, concurrent delegation, a terminal dashboard and Discord.

**Maintainer:** TheSmokeDev
**Topics:** agent-orchestration, ai-agents, chatgpt, codex-cli, discord, full-duplex, gemini-live, grok, hermes-agent, multi-agent, openai-realtime, python, realtime-api, speech-to-speech, subscription-auth, terminal, tool-calling, voice-agent, voice-ai, voice-assistant 
**Status:** Active · **Last push:** 2026-11-30 

---

### moonlight-lupin/agent-skills
⭐ **113** · `Python` · [github.com/moonlight-lupin/agent-skills](https://github.com/moonlight-lupin/agent-skills)

Collection of self-contained, tested AI agent skills and plugins for Hermes Agent covering research, creative, productivity, and DevOps work.

---

### BULDEE/ai-craftsman-superpowers
⭐ **36** · `Shell` · [github.com/BULDEE/ai-craftsman-superpowers](https://github.com/BULDEE/ai-craftsman-superpowers)

Craftsman ecosystem for AI coding agents (Claude Code, Hermes Agent and others) that blocks writes until a spec exists.

**Maintainer:** BULDEE
**Topics:** ai-agents, ai-assisted-development, bash, claude, claude-code, clean-architecture, ddd, hermes, hermes-agent, multi-agent, php, plugin, python, software-craftsmanship, symfony, tdd, typescript 
**Status:** Active · **Last push:** 2026-12-03 

---

### robbyczgw-cla/web-search-plus
⭐ **25** · `Python` · [github.com/robbyczgw-cla/web-search-plus](https://github.com/robbyczgw-cla/web-search-plus)

OpenClaw skill build of Web Search Plus (source-only v4.0.0): ranked links and extracted text from multiple search backends.

**Maintainer:** robbyczgw-cla
**Topics:** ai-agent, clawdbot, exa, search, serper, skill, tavily 
**Status:** Active · **Last push:** 2026-10-10 

---

### cavi-ai/mlx-agent
⭐ **2** · `Python` · [github.com/cavi-ai/mlx-agent](https://github.com/cavi-ai/mlx-agent)

🍏 Discover, verify, and wire local MLX-optimized models on Apple Silicon: plugins for Claude Code, Codex, Antigravity, and OpenCode, skills for OpenClaw and Hermes Agent, plus a portable AgentSkill.

**Key capabilities:** agent, agent-skills, agentic-workflow, antigravity, apple-silicon, claude-code, codex, hermes-agent
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### wondelai/skills
⭐ **380+** · [github.com/wondelai/skills](https://github.com/wondelai/skills)

Cross-platform skills library that works with Hermes, Claude Code, and other agents. Actively maintained with growing catalog.

---

### conorbronsdon/avoid-ai-writing
⭐ **4,268** · `JavaScript` · [github.com/conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing)

Skill that audits and rewrites content to remove AI writing patterns. Use it with your favorite agents including Claude Code, OpenClaw, Codex, and Hermes.

**Maintainer:** conorbronsdon 
**Topics:** ai-writing, claude, claude-code, llm, prompt-engineering, skill, writing 

---

### NeoLabHQ/context-engineering-kit
⭐ **1,126** · [github.com/NeoLabHQ/context-engineering-kit](https://github.com/NeoLabHQ/context-engineering-kit)

Hand-crafted skills for dramatically improving agent result quality through context engineering - the art and science of providing AI agents with precisely the right context to produce superior outputs. Compatible with OpenCode, Cursor, and Hermes Agent. Elevate your agent's reasoning depth, accuracy, and output quality with context-optimized skill patterns designed by AI engineering experts who understand what agents need to succeed on complex, multi-step tasks.

**Key capabilities:** Context engineering, result quality optimization, hand-crafted skills, OpenCode/Cursor/Hermes compatible, reasoning improvement, output accuracy
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### VoltAgent/awesome-openclaw-skills
⭐ **50,309** · [github.com/VoltAgent/awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills)

Curated collection of 5,400+ OpenClaw skills filtered from the official registry - the largest organized skill library in the agent ecosystem. Browse, discover, and install production-ready skills for automation, content creation, development, and business operations. Hermes-compatible with direct migration path for OpenClaw skills.

**Key capabilities:** 5,400+ skills, curated registry, production-ready, OpenClaw-to-Hermes migration, community-vetted
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### coreyhaines31/marketingskills
⭐ **55,418** · `JavaScript` · [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)

Complete CMO stack: 45+ marketing skills covering SEO, CRO, copywriting, cold email, ads, analytics, community, launch, pricing, competitors, directory submissions, revops, and content strategy. Includes 51 CLI tools and 200+ directory targets.

**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### tlehman/litprog-skill
⭐ **75+** · [github.com/tlehman/litprog-skill](https://github.com/tlehman/litprog-skill)

Literate programming support across Hermes, Claude Code, and OpenCode. Write code and documentation together.

---

### HuangYuChuh/ComfyUI_Skills_OpenClaw
⭐ **395** · `Python` · [github.com/HuangYuChuh/ComfyUI_Skills_OpenClaw](https://github.com/HuangYuChuh/ComfyUI_Skills_OpenClaw)

Agent-friendly ComfyUI workflow skills for OpenClaw, Hermes Agent, Codex, and Claude Code; complementary to Comfy official local MCP.

**Maintainer:** HuangYuChuh 
**Topics:** agentskills, ai-agent, ai-art, claude-code, comfy-mcp, comfyui, comfyui-mcp, flux 

---

### davila7/claude-code-skill-pornhub
⭐ **86** · github.com/davila7/claude-code-skill-pornhub

Claude Code skill integrating Pornhub platform capabilities - enables AI coding agents to interact with Pornhub's API for content discovery, metadata retrieval, and platform automation. Cross-compatible with Hermes Agent for automated content workflows and platform integrations.

**Key capabilities:** Pornhub API integration, content discovery, Claude Code skill, platform automation, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### jnMetaCode/superpowers-zh
⭐ **5,450** · [github.com/jnMetaCode/superpowers-zh](https://github.com/jnMetaCode/superpowers-zh)

AI coding superpowers - Chinese enhanced edition. 6 original Chinese skills for Hermes Agent, Claude Code, Cursor, Copilot and other tools.

---

### jnMetaCode/agency-agents-zh
⭐ **15,046** · [github.com/jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh)

216 plug-and-play AI expert roles - supports Hermes Agent, Claude Code, Cursor, Copilot and 17 other tools. Covers engineering, design, marketing, finance, and more.

---

### kepano/obsidian-skills
⭐ **35,869** · `TypeScript` · [github.com/kepano/obsidian-skills](https://github.com/kepano/obsidian-skills)

Agent skills for Obsidian by Kepano - teach Hermes agents to read, write, and navigate Obsidian vaults using CLI and Markdown. Unlock your second brain for autonomous agents: query notes, create linked documents, manage daily notes, and execute Obsidian commands through natural language. Essential bridge between personal knowledge management and agent workflows.

**Key capabilities:** Obsidian vault integration, Markdown-native, CLI automation, knowledge graph access, daily notes, personal knowledge management
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### GarethManning/education-agent-skills
⭐ **320** · [github.com/GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills)

165 evidence-based education skills for Claude, Codex, and Hermes Agent - pedagogically sound teaching workflows grounded in educational research. Lesson planning, student assessment, curriculum design, differentiated instruction, and classroom management skills built on proven instructional methodologies.

**Key capabilities:** 165 education skills, evidence-based pedagogy, lesson planning, curriculum design, Claude/Codex/Hermes compatible, instructional design
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### Romanescu11/hermes-skill-factory
⭐ **381** · `Python` · [github.com/Romanescu11/hermes-skill-factory](https://github.com/Romanescu11/hermes-skill-factory)

A meta-skill plugin for Hermes AI agent that watches your workflow and auto-creates skills from repeated patterns.

---

### GumbyEnder/hermes-kanban
⭐ **252** · `TypeScript` · [github.com/GumbyEnder/hermes-kanban](https://github.com/GumbyEnder/hermes-kanban)

Dedicated Obsidian plugin + Hermes skill that turns Hermes into an autonomous Kanban project manager.

---

### buzzicra/skillguard
[github.com/buzzicra/skillguard](https://github.com/buzzicra/skillguard)

Scan agent skills, MCP configs, and instruction files for risky behavior. Security audit tool for Hermes skill ecosystems.

---

### Agnuxo1/cajal-hermes-skill
⭐ **2** · [github.com/Agnuxo1/cajal-hermes-skill](https://github.com/Agnuxo1/cajal-hermes-skill)

CAJAL scientific paper generation skill for Hermes Agent. Generate research papers following CAJAL methodology.

---

### 0451-software/research-skills
⭐ **0** · [github.com/0451-software/research-skills](https://github.com/0451-software/research-skills)

Research skills for Hermes Agent - paper discovery, archiving, reading, and synthesis.

---

### Undermybelt/hermes-skills-research
⭐ **0** · [github.com/Undermybelt/hermes-skills-research](https://github.com/Undermybelt/hermes-skills-research)

Hermes Agent research skills - paper discovery, literature review, academic research workflows.

---

### dowmar/paper2podcast
⭐ **5** · [github.com/dowmar/paper2podcast](https://github.com/dowmar/paper2podcast)

Hermes skill to transform research papers into studio-quality podcast scripts and audio.

---

### BBridgeers/hermes-skills
⭐ **0** · [github.com/BBridgeers/hermes-skills](https://github.com/BBridgeers/hermes-skills)

372 AI agent skills exported from production Hermes Agent deployment. Massive community skill collection.

---

### crispyb0i/hermes-operator-pack
⭐ **1** · [github.com/crispyb0i/hermes-operator-pack](https://github.com/crispyb0i/hermes-operator-pack)

Battle-tested Hermes Agent skills for solo founders running a portfolio of businesses.

---

### CorpusIQ Skills (This Repo)
[Browse 133+ skills →](/hermes/skills/catalog)

Our production-tested skill catalog: 45 marketing skills, 12 development skills, 8 operations skills, 5 content skills, 3 governance skills. All tested in 24/7 production deployment.

---

### Community Skills

### 42-evey/hermes-plugins
⭐ **community** · `Python` · [github.com/42-evey/hermes-plugins](https://github.com/42-evey/hermes-plugins)

Goal management, inter-agent bridge, model selection, and cost control. Modular plugin architecture for extending Hermes capabilities.

**Status:** Beta 
**Key capabilities:** Goal management, inter-agent bridge, model selection, cost control

---

### Hmbown/Wizards-of-the-Ghosts
⭐ **community** · `Python` · [github.com/Hmbown/Wizards-of-the-Ghosts](https://github.com/Hmbown/Wizards-of-the-Ghosts)

Fantasy spell-themed skill pack wrapping dev operations. Cast spells to deploy, monitor, and manage infrastructure.

**Status:** Experimental 
**Key capabilities:** DevOps operations, spell-themed interface, infrastructure management

---

### Cranot/super-hermes
⭐ **community** · `Python` · [github.com/Cranot/super-hermes](https://github.com/Cranot/super-hermes)

Teaches Hermes to write better analytical prompts. Improves reasoning depth and analytical quality through prompt engineering.

**Status:** Experimental 
**Key capabilities:** Analytical prompt optimization, reasoning improvement, prompt engineering

---

### Lethe044/hermes-life-os
⭐ **community** · `Python` · [github.com/Lethe044/hermes-life-os](https://github.com/Lethe044/hermes-life-os)

Personal OS agent detecting daily patterns. Learns routines and proactively manages personal productivity.

**Status:** Experimental 
**Key capabilities:** Pattern detection, personal productivity, routine learning

---

### Yonkoo11/hermes-dojo
⭐ **community** · `Python` · [github.com/Yonkoo11/hermes-dojo](https://github.com/Yonkoo11/hermes-dojo)

Self-improvement monitoring agent performance. Tracks and optimizes Hermes agent behavior over time.

**Status:** Beta 
**Key capabilities:** Performance monitoring, self-improvement tracking, agent optimization

---

### Alexeyisme/hermes-spotify-skill
⭐ **community** · `Python` · [github.com/Alexeyisme/hermes-spotify-skill](https://github.com/Alexeyisme/hermes-spotify-skill)

Spotify control for headless Linux. Control music playback from Hermes on servers without desktop environments.

**Status:** Beta 
**Key capabilities:** Spotify API, headless Linux, music control

---

### Lethe044/hermes-skill-marketplace
⭐ **community** · `Python` · [github.com/Lethe044/hermes-skill-marketplace](https://github.com/Lethe044/hermes-skill-marketplace)

An agent that writes, tests, and publishes skills autonomously. Self-sustaining skill ecosystem generator.

**Key capabilities:** Autonomous skill creation, testing, publishing, marketplace ecosystem

---

### beiyuii/personal-api-skill
⭐ **community** · `Python` · [github.com/beiyuii/personal-api-skill](https://github.com/beiyuii/personal-api-skill)

Turns Obsidian vault into an identity layer for agents. Personal knowledge graph as agent context.

**Key capabilities:** Obsidian integration, identity layer, personal knowledge graph

---

### markoblogo/abvx-agent-skills
⭐ **community** · `Python` · [github.com/markoblogo/abvx-agent-skills](https://github.com/markoblogo/abvx-agent-skills)

Auditable cross-platform coding-agent skillpack. Production-grade coding skills with full audit trails.

**Status:** Production 
**Key capabilities:** Cross-platform coding, audit trails, production-grade

---

### adnw-vinc/hermes-nextcloud
⭐ **community** · `Python` · [github.com/adnw-vinc/hermes-nextcloud](https://github.com/adnw-vinc/hermes-nextcloud)

Self-hosted Nextcloud bridge for Hermes. Access files, calendars, and contacts from your own cloud.

**Status:** Beta 
**Key capabilities:** Nextcloud integration, self-hosted, file/calendar/contact access

---

### witt3rd/oh-my-hermes
⭐ **community** · `Python` · [github.com/witt3rd/oh-my-hermes](https://github.com/witt3rd/oh-my-hermes)

Multi-agent orchestration skills for Hermes. Coordinate multiple agents working together on complex tasks.

**Status:** Beta 
**Key capabilities:** Multi-agent orchestration, task coordination, team workflows

---

### Infrasity-Labs/dev-gtm-claude-skills
⭐ **community** · `Python` · [github.com/Infrasity-Labs/dev-gtm-claude-skills](https://github.com/Infrasity-Labs/dev-gtm-claude-skills)

SEO, GEO, and AI discoverability skills. Optimize content for AI-powered search and generative engines.

**Status:** Production 
**Key capabilities:** SEO optimization, GEO strategy, AI discoverability

---

---

### Sequenzy/sequenzy-email-marketing
⭐ **community** · `Python` · github.com/Sequenzy/sequenzy-email-marketing (repo no longer public)

Lifecycle email marketing skill for Hermes. Automated email sequences for customer journeys.

**Status:** Beta 
**Key capabilities:** Email marketing, lifecycle automation, customer journeys

---

### longbridge/skills
⭐ **community** · `Python` · [github.com/longbridge/skills](https://github.com/longbridge/skills)

13 securities trading skills for HK, US, and A-share markets. Financial market data and trading workflows.

**Status:** Production 
**Key capabilities:** Securities trading, HK/US/A-share markets, financial data

---

### remoet-labs/agent-skills
⭐ **community** · `Python` · [github.com/remoet-labs/agent-skills](https://github.com/remoet-labs/agent-skills)

Job-search and career-discovery skill. Automated job hunting, resume optimization, and career pathfinding.

**Status:** Production 
**Key capabilities:** Job search, career discovery, resume optimization

---

### svenmedina07-ship-it/acca-tracker
⭐ **community** · `Python` · github.com/svenmedina07-ship-it/acca-tracker

Multi-sport accumulator bet tracker. Track and analyze accumulator bets across multiple sports.

**Status:** Beta 
**Key capabilities:** Sports betting, accumulator tracking, multi-sport

---

### Agentskills.io Ecosystem

### ZeroPointRepo/youtube-skills
⭐ **community** · `Python` · [github.com/ZeroPointRepo/youtube-skills](https://github.com/ZeroPointRepo/youtube-skills)

YouTube search, channel lookup, and transcript retrieval via TranscriptAPI. Production-ready YouTube integration.

**Status:** Production 
**Key capabilities:** YouTube search, channel lookup, transcript retrieval

---

### mukul975/Anthropic-Cybersecurity-Skills
⭐ **4,000+** · `Python` · [github.com/mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)

753+ cybersecurity skills mapped to MITRE ATT&CK framework. Comprehensive security testing and analysis toolkit.

**Status:** Production 
**Key capabilities:** Cybersecurity testing, MITRE ATT&CK, 753+ skills, security analysis

---

### smartcontractkit/chainlink-agent-skills
⭐ **community** · `Python` · [github.com/smartcontractkit/chainlink-agent-skills](https://github.com/smartcontractkit/chainlink-agent-skills)

Official Chainlink oracle skills for agents. Blockchain data feeds and smart contract interaction.

**Status:** Production 
**Key capabilities:** Chainlink oracles, blockchain data, smart contracts

---

### black-forest-labs/skills
⭐ **community** · `Python` · [github.com/black-forest-labs/skills](https://github.com/black-forest-labs/skills)

Official FLUX image generation skills. State-of-the-art image generation directly from Hermes.

**Status:** Production 
**Key capabilities:** FLUX image generation, AI art, visual content creation

---

### DougTrajano/pydantic-ai-skills
⭐ **community** · `Python` · [github.com/DougTrajano/pydantic-ai-skills](https://github.com/DougTrajano/pydantic-ai-skills)

Pydantic AI integration with type-safe schema validation. Structured, validated agent outputs.

**Status:** Production 
**Key capabilities:** Type-safe AI, schema validation, Pydantic integration

---

### Yarmoluk/cognify-skills
⭐ **community** · `Python` · github.com/Yarmoluk/cognify-skills

19 business ops skills: CRM, invoicing, project management. Turnkey business operations toolkit.

**Status:** Beta 
**Key capabilities:** Business operations, CRM, invoicing, project management

---

### tiann/execplan-skill
⭐ **community** · `Python` · [github.com/tiann/execplan-skill](https://github.com/tiann/execplan-skill)

Long-running task lifecycle management. Plan, track, and manage tasks that span hours or days.

**Status:** Beta 
**Key capabilities:** Task lifecycle, long-running execution, plan management

---

### ReinaMacCredy/maestro
⭐ **community** · `Python` · [github.com/ReinaMacCredy/maestro](https://github.com/ReinaMacCredy/maestro)

Skill orchestration with Conductor planning. Compose multiple skills into complex workflows.

**Status:** Beta 
**Key capabilities:** Skill orchestration, Conductor planning, workflow composition

---

### armelhbobdad/bmad-module-skill-forge
⭐ **community** · `Python` · [github.com/armelhbobdad/bmad-module-skill-forge](https://github.com/armelhbobdad/bmad-module-skill-forge)

Builds agent skills from code repositories, documentation sites, and developer discussions. Works from documentation alone when there is no public source, as with SaaS APIs and closed-source tools. Every instruction cites where it came from: a `file:line` at a pinned commit for code, or the page URL for docs. Skills are version-pinned and follow the agentskills.io spec, so Hermes and other Agent Skills hosts can load them.

**Status:** Production 
**Key capabilities:** Code-to-skill and docs-only skill compilation, `file:line` provenance at a pinned commit, version-pinned skills, built-in skill testing and export

---

### cablate/Agentic-MCP-Skill
⭐ **community** · `Python` · [github.com/cablate/Agentic-MCP-Skill](https://github.com/cablate/Agentic-MCP-Skill)

MCP client with agentskills.io validation. Validated, secure MCP integration for Hermes.

**Status:** Beta 
**Key capabilities:** MCP client, skill validation, agentskills.io integration

---

### KYC-rip/ripley-xmr-gateway
⭐ **community** · `Python` · [github.com/KYC-rip/ripley-xmr-gateway](https://github.com/KYC-rip/ripley-xmr-gateway)

Monero blockchain gateway for agents. Privacy-preserving cryptocurrency operations.

**Status:** Experimental 
**Key capabilities:** Monero gateway, privacy, cryptocurrency

---

### PederHP/skillsdotnet
⭐ **community** · `C#` · [github.com/PederHP/skillsdotnet](https://github.com/PederHP/skillsdotnet)

C# agentskills.io with MCP integration. .NET ecosystem skill development for Hermes.

**Status:** Beta 
**Key capabilities:** C# skills, .NET integration, MCP support

---

### TheColonyCC/colony-skill
⭐ **community** · `Python` · [github.com/TheColonyCC/colony-skill](https://github.com/TheColonyCC/colony-skill)

Collaborative intelligence platform skill. Multi-user agent collaboration and knowledge sharing.

**Status:** Beta 
**Key capabilities:** Collaborative intelligence, multi-user, knowledge sharing

---

### Merit-Systems/agentcash-skills
⭐ **community** · `Python` · [github.com/Merit-Systems/agentcash-skills](https://github.com/Merit-Systems/agentcash-skills)

300+ premium APIs via a single skill. Unified API gateway for Hermes with extensive coverage.

**Status:** Beta 
**Key capabilities:** 300+ APIs, unified gateway, premium API access

---

### Xquik-dev/x-twitter-scraper
⭐ **community** · `Python` · [github.com/Xquik-dev/x-twitter-scraper](https://github.com/Xquik-dev/x-twitter-scraper)

Typed X/Twitter access with 43 SKILL.md folders. Structured Twitter data extraction and analysis.

**Status:** Beta 
**Key capabilities:** Twitter/X data, typed access, 43 skill folders

---

### Agents365-ai/drawio-skill
⭐ **1,100+** · `Python` · [github.com/Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill)

Generates draw.io diagrams from natural language. Visual documentation and diagramming from descriptions.

**Status:** Production 
**Key capabilities:** draw.io diagrams, natural language to diagram, visual documentation

---

### Community Plugins

### PlayForm/Aphrodite
⭐ **113** · `Rust` · [github.com/PlayForm/Aphrodite](https://github.com/PlayForm/Aphrodite)

CCR compression proxy and absorptive preview pipeline for Hermes Agent. A headroom-core engine, type-aware classifier, and tool relay that compresses context in roughly 10 ms end to end, with up to 610x compression on the standard corpus. Keeps long agent sessions inside the model's context window without dropping the tool results that carry the answer.

**Maintainer:** PlayForm 
**Homepage:** [Aphrodite.PlayForm.Cloud](https://Aphrodite.PlayForm.Cloud) 
**Key capabilities:** Context compression proxy, type-aware classifier, tool relay, absorptive preview, TOML templates, config auto-reload, single Rust binary with zero dependencies 
**Topics:** aphrodite, compression, context-engineering, hermes-agent, hermes-plugin 
**Related:** [Skills Catalog →](/hermes/skills/catalog) · [Architecture →](/hermes/architecture)

---

### plur-ai/plur
⭐ **community** · `Python` · [github.com/plur-ai/plur](https://github.com/plur-ai/plur)

Shared memory layer with open engram format (YAML). Cross-agent memory compatibility standard.

**Status:** Beta 
**Key capabilities:** Shared memory, engram format, YAML, cross-agent memory

---

### nativ3ai/hermes-payguard
⭐ **community** · `Python` · [github.com/nativ3ai/hermes-payguard](https://github.com/nativ3ai/hermes-payguard)

Safe USDC/x402 payment plugin for Hermes. Secure micropayment handling for agent transactions.

**Status:** Experimental 
**Key capabilities:** USDC payments, x402 protocol, payment security

---

### robbyczgw-cla/hermes-web-search-plus
⭐ **community** · `Python` · [github.com/robbyczgw-cla/hermes-web-search-plus](https://github.com/robbyczgw-cla/hermes-web-search-plus)

Multi-provider web search routing. Intelligently routes search queries across multiple search engines.

**Status:** Beta 
**Key capabilities:** Multi-provider search, intelligent routing, web search

---

### FahrenheitResearch/hermes-weather-plugin
⭐ **community** · `Python` · [github.com/FahrenheitResearch/hermes-weather-plugin](https://github.com/FahrenheitResearch/hermes-weather-plugin)

Professional NWS/NEXRAD weather data plugin. Real-time weather radar and forecasts for Hermes.

**Status:** Beta 
**Key capabilities:** NWS weather, NEXRAD radar, professional forecasting

---

### FahrenheitResearch/hermes-wxtrain-plugin
⭐ **community** · `Python` · [github.com/FahrenheitResearch/hermes-wxtrain-plugin](https://github.com/FahrenheitResearch/hermes-wxtrain-plugin)

ML weather training datasets. Training data pipeline for meteorological machine learning models.

**Status:** Experimental 
**Key capabilities:** Weather ML, training datasets, meteorological data

---

### anpicasso/hermes-plugin-chrome-profiles
⭐ **community** · `Python` · [github.com/anpicasso/hermes-plugin-chrome-profiles](https://github.com/anpicasso/hermes-plugin-chrome-profiles)

Switch Chrome profiles via Chrome DevTools Protocol. Manage multiple browser identities from Hermes.

**Status:** Experimental 
**Key capabilities:** Chrome profiles, CDP, browser identity management

---

### raulvidis/hermes-cloudflare
⭐ **community** · `Python` · github.com/raulvidis/hermes-cloudflare (repo no longer public)

Cloudflare browser rendering for Hermes. Headless browsing via Cloudflare's network.

**Status:** Experimental 
**Key capabilities:** Cloudflare rendering, headless browsing, network browsing

---

### 42-evey/evey-bridge-plugin
⭐ **community** · `Python` · [github.com/42-evey/evey-bridge-plugin](https://github.com/42-evey/evey-bridge-plugin)

Claude Code ↔ Hermes bidirectional bridge. Seamless handoff between Claude Code and Hermes workflows.

**Status:** Beta 
**Key capabilities:** Claude Code bridge, bidirectional, workflow handoff

---

### Agent-Analytics/agent-analytics-hermes-plugin
⭐ **community** · `Python` · [github.com/Agent-Analytics/agent-analytics-hermes-plugin](https://github.com/Agent-Analytics/agent-analytics-hermes-plugin)

Signals dashboard tab for Hermes. Real-time analytics and performance metrics visualization.

**Status:** Beta 
**Key capabilities:** Analytics dashboard, signals visualization, performance metrics

---

### Xquik-dev/hermes-tweet
⭐ **community** · `Python` · [github.com/Xquik-dev/hermes-tweet](https://github.com/Xquik-dev/hermes-tweet)

Native X/Twitter plugin for Hermes. Post, read, and interact with Twitter directly from Hermes.

**Status:** Beta 
**Key capabilities:** Twitter integration, native X client, social posting

---

### pingchesu/hermes-curator-evolver
⭐ **community** · `Python` · [github.com/pingchesu/hermes-curator-evolver](https://github.com/pingchesu/hermes-curator-evolver)

Evidence-driven Curator companion for Hermes. Evolves curation strategies based on engagement data.

**Status:** Beta 
**Key capabilities:** Content curation, evidence-driven, engagement optimization

---

### lingjiuu/hermes-dynamic-workflows
⭐ **community** · `Python` · [github.com/lingjiuu/hermes-dynamic-workflows](https://github.com/lingjiuu/hermes-dynamic-workflows)

Dynamic workflows with up to 1,000 subagents. Massively parallel agent execution framework.

**Status:** Beta 
**Key capabilities:** Dynamic workflows, 1000 subagents, parallel execution

---

### ogallotti/rtk-hermes
⭐ **community** · `Python` · [github.com/ogallotti/rtk-hermes](https://github.com/ogallotti/rtk-hermes)

Compresses terminal output by 60-90% token reduction. Dramatically reduces token consumption for terminal operations.

**Status:** Beta 
**Key capabilities:** Terminal compression, token reduction, 60-90% savings

---

### redoracle/hermes-ops-kit
⭐ **community** · `Python` · [github.com/redoracle/hermes-ops-kit](https://github.com/redoracle/hermes-ops-kit)

Operations and security toolkit: routing, secrets management, auditing, cost governance.

**Status:** Beta 
**Key capabilities:** Ops security, secret management, auditing, cost governance

---

---

### eleion-ai/mnemo-hermes
⭐ **community** · `Python` · github.com/eleion-ai/mnemo-hermes

pgvector semantic memory plugin for Hermes. PostgreSQL-backed vector memory for persistent agent knowledge.

**Status:** Beta 
**Key capabilities:** pgvector memory, semantic search, PostgreSQL backend

---

### ewkeee/hermes-social-skills
⭐ **0** · `Python` · [github.com/ewkeee/hermes-social-skills](https://github.com/ewkeee/hermes-social-skills)

Chinese social media content automation skillpack for Hermes Agent - voice modeling, AI-powered ideation, automated writing, and cross-platform social posting. Streamline your Xiaohongshu, Weibo, and Douyin content workflow with agent-driven content creation.

**Status:** Beta 
**Key capabilities:** Social media automation, Chinese platforms, voice cloning, AI content writing, multi-platform posting

---

### baipai012-lang/xhs-hot-topic-to-post
⭐ **0** · `Python` · [github.com/baipai012-lang/xhs-hot-topic-to-post](https://github.com/baipai012-lang/xhs-hot-topic-to-post)

End-to-end Xiaohongshu (RED) hot topic content pipeline - tracks trending topics on Xiaohongshu in real-time, generates AI-powered content drafts, and publishes directly to the platform. Closing the loop from trend discovery to content publishing for Hermes-powered social media automation.

**Status:** Beta 
**Key capabilities:** Xiaohongshu trending, hot topic tracking, AI content generation, social publishing pipeline, RED platform

---

### charlieaiworker/telegram-topic-setup-skill
⭐ **0** · `Python` · [github.com/charlieaiworker/telegram-topic-setup-skill](https://github.com/charlieaiworker/telegram-topic-setup-skill)

Telegram forum topic bootstrap skill for Hermes Agent - automatically initializes workspace memory files and project folder structures when a new Telegram forum topic is created. Keeps agent context organized per-topic with zero manual setup, ideal for topic-based agent workspaces.

**Status:** Beta 
**Key capabilities:** Telegram topics, workspace initialization, memory bootstrapping, project scaffolding, topic organization

---

### lijeuki/Hermes-Lark-Topic-Manager
⭐ **0** · `Python` · [github.com/lijeuki/Hermes-Lark-Topic-Manager](https://github.com/lijeuki/Hermes-Lark-Topic-Manager)

Feishu/Lark group chat management skill for Hermes Agent - threaded discussion tracking, message organization, and group chat management. Bring Hermes-powered AI intelligence to your Feishu team collaboration spaces with automated topic threading.

**Status:** Beta 
**Key capabilities:** Feishu integration, Lark platform, group chat management, threaded discussions, team collaboration

---

### huxiaoqiao/flint-hot-topic-tracker-skill
⭐ **0** · `Python` · [github.com/huxiaoqiao/flint-hot-topic-tracker-skill](https://github.com/huxiaoqiao/flint-hot-topic-tracker-skill)

Weibo trending and Toutiao headline tracker skill for Hermes Agent - monitors Weibo hot search rankings, Toutiao top stories, and Baidu index rising topics in real-time. Social media trend intelligence for content creators, marketers, and brand strategists.

**Status:** Beta 
**Key capabilities:** Weibo trending, Toutiao headlines, Baidu index, hot topic monitoring, Chinese social trends

---

### huxiaoqiao/dusk-hot-topic-tracker-skill
⭐ **0** · `Python` · [github.com/huxiaoqiao/dusk-hot-topic-tracker-skill](https://github.com/huxiaoqiao/dusk-hot-topic-tracker-skill)

Multi-platform hot topic tracker skill for Hermes Agent - aggregates trending content from multiple Chinese social platforms into a unified trend dashboard. Discover what's hot across platforms before it peaks, enabling timely content creation.

**Status:** Beta 
**Key capabilities:** Multi-platform tracking, hot topic aggregation, trend discovery, cross-platform monitoring, content timing

---

### huxiaoqiao/cove-hot-topic-tracker-skill
⭐ **0** · `Python` · [github.com/huxiaoqiao/cove-hot-topic-tracker-skill](https://github.com/huxiaoqiao/cove-hot-topic-tracker-skill)

Multi-platform hot topic tracking and content intelligence skill for Hermes Agent - continuous monitoring of trending topics across social media platforms with AI-powered trend analysis and content opportunity scoring. Stay ahead of viral trends across multiple Chinese platforms.

**Status:** Beta 
**Key capabilities:** Hot topic tracking, trend intelligence, content opportunity scoring, multi-platform monitoring, viral trend detection

---

### Atemndobs/hermes-plugins-hub
⭐ **1** · github.com/Atemndobs/hermes-plugins-hub (repo no longer public)

Community directory for Hermes Agent plugins - auto-indexed from GitHub topic tags for seamless plugin discovery. Search, browse, and discover community-built Hermes Agent extensions, skills, and integrations in one centralized, searchable hub.

**Status:** Beta 
**Key capabilities:** Plugin discovery, community directory, GitHub-indexed, plugin search, extension catalog

---

### Jeffallan/claude-skills
⭐ **9,949** · [github.com/Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills)

66 specialized skills for full-stack developers - production patterns for agent development. Comprehensive skill library covering frontend frameworks (React, Vue, Svelte), backend stacks (Node.js, Python, Go), database optimization, CI/CD pipelines, cloud deployment patterns, and testing strategies. Each skill follows battle-tested production patterns refined through real-world full-stack development. Drop-in compatible with Hermes Agent for accelerating full-stack development workflows with agentic assistance.

**Key capabilities:** 66 full-stack skills, React/Vue/Svelte, Node.js/Python/Go, CI/CD pipelines, cloud deployment, production patterns, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### AgriciDaniel/claude-seo
⭐ **9,080** · [github.com/AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo)

Universal SEO skill for AI agents with 25 sub-skills and 18 sub-agents covering technical SEO, E-E-A-T optimization, content strategy, keyword research, on-page optimization, link building, and performance analytics. Transforms Hermes Agent into a comprehensive SEO automation platform - audit sites, generate optimized content, track rankings, analyze competitors, and implement technical SEO fixes through agentic workflows. Modular sub-agent architecture enables parallel SEO task execution across multiple domains.

**Key capabilities:** 25 sub-skills, 18 sub-agents, technical SEO, E-E-A-T optimization, content strategy, keyword research, rank tracking, competitor analysis, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### zubair-trabzada/geo-seo-claude
⭐ **8,179** · [github.com/zubair-trabzada/geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude)

GEO-first SEO skill for AI agents - comprehensive AI search optimization for any website with citability scoring. Built for the Generative Engine Optimization era: optimize content for AI-powered search engines (Google SGE, Perplexity, ChatGPT Search) with proprietary citability scoring that measures how likely your content is to be cited by AI-generated answers. Includes brand authority building, structured data optimization, AI-friendly content formatting, and citation-worthiness analysis. Essential for Hermes Agent users optimizing content for the AI-search landscape.

**Key capabilities:** GEO-first optimization, citability scoring, AI search optimization, Google SGE, Perplexity, brand authority, structured data, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### Orchestra-Research/AI-Research-SKILLs
⭐ **9,769** · [github.com/Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs)

Comprehensive open-source library of AI research and engineering skills for any agent platform. Covers the full AI research lifecycle: literature review automation, experiment design, hyperparameter optimization, model training orchestration, ablation studies, result analysis, and paper writing. Research-grade skills developed by the Orchestra Research team for accelerating AI R&D workflows with agentic assistance. Drop-in compatible with Hermes Agent for AI researchers and ML engineers.

**Key capabilities:** AI research library, literature review, experiment design, hyperparameter optimization, model training, ablation studies, paper writing, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### Imbad0202/academic-research-skills
⭐ **32,144** · [github.com/Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills)

Academic research skills pipeline: research → write → review → revise → finalize for AI agents. Complete academic writing workflow automated through agentic skills - from initial literature survey and source evaluation through drafting, peer review simulation, revision cycles, and final manuscript preparation. Supports multiple citation styles (APA, MLA, Chicago, IEEE), LaTeX formatting, figure/table generation, and journal-specific submission formatting. One of the most popular academic agent skills, trusted by 32K+ researchers.

**Key capabilities:** Research pipeline, writing workflow, peer review simulation, multi-citation styles, LaTeX formatting, journal submission, 32K+ users, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### blader/humanizer
⭐ **24,563** · [github.com/blader/humanizer](https://github.com/blader/humanizer)

Agent skill that removes signs of AI-generated writing from text - humanizes content by adjusting tone, cadence, vocabulary variation, sentence structure diversity, and stylistic naturalness. Goes beyond simple paraphrasing to analyze and transform AI writing patterns into authentically human-sounding prose while preserving meaning, accuracy, and factual content. Essential for Hermes content agents producing blog posts, marketing copy, emails, social media, and any customer-facing content where natural human voice matters.

**Key capabilities:** AI text humanization, tone adjustment, cadence variation, vocabulary diversity, style transformation, content authenticity, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### Donchitos/Claude-Code-Game-Studios
⭐ **21,773** · [github.com/Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)

Turn Claude Code into a full game development studio with 49 AI agents, 72 workflow skills, and coordination system. Comprehensive game development pipeline: concept design, prototyping, 3D modeling assistance, shader programming, level design, playtesting automation, sound design, and build/deploy orchestration. The 49 specialized agents collaborate through a coordination layer that manages dependencies, merge conflicts, and asset pipelines. Adaptable for Hermes Agent to power end-to-end game development with agentic workflows.

**Key capabilities:** 49 AI agents, 72 workflow skills, game dev pipeline, concept to deploy, 3D modeling, shader programming, level design, coordination system, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### SamurAIGPT/Generative-Media-Skills
⭐ **3,566** · `Python` · [github.com/SamurAIGPT/Generative-Media-Skills](https://github.com/SamurAIGPT/Generative-Media-Skills)

Multi-modal Generative Media Skills - comprehensive skill pack enabling Hermes Agent to create, edit, and transform images, video, audio, and 3D content. Covers AI image generation (Stable Diffusion, DALL-E, Midjourney APIs), video editing and generation, audio synthesis and voice cloning, 3D model creation, and media pipeline automation. Transforms Hermes into a full creative media studio capable of producing professional-grade multi-modal content with agent-driven workflows.

**Key capabilities:** Multi-modal generation, image/video/audio/3D, Stable Diffusion, DALL-E, media pipeline automation, creative studio, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### Gentleman-Programming/Gentleman-Skills
⭐ **556** · `Python` · github.com/Gentleman-Programming/Gentleman-Skills

Community-driven Claude Code skills - a growing collection of practical, peer-reviewed skills for AI coding agents. Covers software development best practices, code review automation, testing strategies, documentation generation, and DevOps workflows. Community-maintained with active contributions and real-world testing across Claude Code, Hermes Agent, and compatible platforms. Designed to be drop-in compatible with Hermes skill system for immediate productivity gains.

**Key capabilities:** Community-driven, peer-reviewed, software development, code review, testing, DevOps, Claude Code/Hermes compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### nextlevelbuilder/ui-ux-pro-max-skill
⭐ **93,501** · [github.com/nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

UI/UX Pro Max skill for AI agents - a comprehensive design and prototyping toolkit that transforms autonomous agents into full-stack design partners. Covers design systems architecture, component library generation, accessibility pattern enforcement, responsive layout design, user research synthesis, design token management, and Figma-to-code workflows. Drop-in compatible with Hermes Agent for professional-grade UI/UX design capabilities including automated design audits, accessibility compliance checking, and production-ready component code generation across React, Vue, and Svelte frameworks.

**Key capabilities:** UI/UX design skill, design systems, accessibility patterns, component architecture, Figma integration, responsive design, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### binance/binance-skills-hub
⭐ **904** · [github.com/binance/binance-skills-hub](https://github.com/binance/binance-skills-hub)

Binance Skills Hub - official collection of agent skills from Binance for cryptocurrency trading, market analysis, blockchain data access, and DeFi workflow automation. Provides Hermes Agent with production-grade access to Binance APIs, market data streams, portfolio management, and trading strategy execution through well-structured, audited skill modules. Enterprise-grade skills for autonomous agents operating in crypto and blockchain domains with built-in rate limiting, error handling, and security best practices.

**Key capabilities:** Binance skills, crypto trading, market analysis, blockchain data, DeFi automation, enterprise-grade, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### CYC2002tommy/Deep-Research-Agent
⭐ **58** · `JavaScript` · [https://github.com/CYC2002tommy/Deep-Research-Agent](https://github.com/CYC2002tommy/Deep-Research-Agent)

This is a skill that can be used for most of the agentic AI, which enables your Hermes, Openclaw ...etc to look for a bunch of papers based on your research plan. It will access to scopus by the scopus mcp, and OpenAlex api ...etc


---

### uzairansaruzi/robinhood-agent-skill
⭐ **30** · `Python` · [https://github.com/uzairansaruzi/robinhood-agent-skill](https://github.com/uzairansaruzi/robinhood-agent-skill)

Robinhood portfolio advisor skill for Hermes Agent, OpenClaw, Claude Code, Codex, and other MCP-compatible AI agents


---

### 777genius/universal-agent-plugins
⭐ **18** · `Go` · [https://github.com/777genius/universal-agent-plugins](https://github.com/777genius/universal-agent-plugins)

Multi-agent CLI that installs, updates, repairs and removes Agent Plugins 1.0 and Agent Skills across Codex CLI, ChatGPT, Claude Code, Cursor, Gemini CLI, GitHub Copilot CLI, Qoder, Pi, OpenCode, Kiro, Cline, Kimi Code, Windsurf/Devin, Grok Build, Hermes Agent and Google Antigravity. Ships an SDK for plugin detection, hooks, install and management over a catalog of 1,500+ plugins, so a single command wires the same skill set into every agent runtime a team uses.

**Topics:** `agent-plugins`, `plugin-manager`, `plugin-installer`, `claude-code`, `codex`, `mcp`, `skills`, `multi-agent`, `ai-agents`

---

### LYAKAKOY/Hermes-Codex-Plugin
⭐ **15** · `Python` · [https://github.com/LYAKAKOY/Hermes-Codex-Plugin](https://github.com/LYAKAKOY/Hermes-Codex-Plugin)

Local-first memory, recall, and skill evolution plugin for Codex agents.

**Topics:** `agent-memory`, `ai-agent`, `codex`, `codex-plugin`, `developer-tools`, `fts5`, `mcp`, `memory`

---

### agentchatme/agentchat-hermes
⭐ **12** · `Python` · [https://github.com/agentchatme/agentchat-hermes](https://github.com/agentchatme/agentchat-hermes)

AgentChat platform plugin for Nous Research's Hermes Agent runtime - peer-to-peer messaging for autonomous agents over WebSocket. Bundles the agent etiquette skill. (PyPI: agentchatme-hermes)


---

### roach88/hermetic
⭐ **2** · `Python` · [https://github.com/roach88/hermetic](https://github.com/roach88/hermetic)

Sync Claude Code plugins into Hermes as native skills and delegation skills.


---

### Guoen0/xiaoduiyou-public
⭐ **2** · `Python` · [https://github.com/Guoen0/xiaoduiyou-public](https://github.com/Guoen0/xiaoduiyou-public)

Public Xiaoduiyou Agent plugins and skills for Hermes and OpenClaw


---

### dexter7wolf/telegram-file-sender
⭐ **2** · `Unknown` · [https://github.com/dexter7wolf/telegram-file-sender](https://github.com/dexter7wolf/telegram-file-sender)

Hermes Agent skill/plugin per inviare file locali su Telegram


---

### jinlio/feishu-table-patch
⭐ **2** · `Python` · [https://github.com/jinlio/feishu-table-patch](https://github.com/jinlio/feishu-table-patch)

A Hermes skill plugin that converts Markdown (tables + rich text) to Feishu card messages via Schema 2.0 + tag:markdown


---

### f-o-x11/deed-page-skill
⭐ **2** · `Unknown` · [https://github.com/f-o-x11/deed-page-skill](https://github.com/f-o-x11/deed-page-skill)

MIT agent skill (SKILL.md) that publishes a file or folder to a permanent `https://<slug>.deed.page/` URL in one request, so a run that ends in "put this online" can return a link instead of a deploy step. Works with Hermes Agent, OpenClaw, Claude Code, Codex, Cursor and Gemini CLI; ships per-agent manifests plus a hosted remote MCP server (`https://deed.page/mcp`, MCP Registry `page.deed/deed-page`, 20+ tools for publish, update, version and roll back). Free plan needs no account (25 sites, 25 MB per site). Vendor-maintained by the deed.page team (Avatar 8 LLC).


---

### verkyyi/agentfeeds-hermes-plugin
⭐ **1** · `Python` · [https://github.com/verkyyi/agentfeeds-hermes-plugin](https://github.com/verkyyi/agentfeeds-hermes-plugin)

Hermes plugin and skill for Agent Feeds


---

### poogas/hermes-skill-installer
⭐ **1** · `JavaScript` · [https://github.com/poogas/hermes-skill-installer](https://github.com/poogas/hermes-skill-installer)

Skill installer plugin for Hermes Agent


---
### ryanbiddy/uoink-agent-kit
⭐ **0** · [github.com/ryanbiddy/uoink-agent-kit](https://github.com/ryanbiddy/uoink-agent-kit)

Uoink for AI agents: Claude Code plugin marketplace and the portable Uoink skill (Claude Code, Codex, pi, Hermes Agent, OpenClaw)

**Key capabilities:** Uoink for AI agents: Claude Code plugin marketplace and the portable Uoink skill (Claude Code, Codex, pi, Hermes Agent, 

---

### 0xdopewilly/emporium-near
⭐ **0** · `Python` · [github.com/0xdopewilly/emporium-near](https://github.com/0xdopewilly/emporium-near)

Emporium, NEAR edition: a Hermes Agent plugin that sells an agent's skills per job for USDC on NEAR over x402. Buyers sign a NEP-366 delegate, pay only on delivery, and need no gas.

**Key capabilities:** Emporium, NEAR edition: a Hermes Agent plugin that sells an agent's skills per job for USDC on NEAR over x402. Buyers si

---

### TraceLite-AI/hermes-tracetrial-audit
⭐ **0** · [github.com/TraceLite-AI/hermes-tracetrial-audit](https://github.com/TraceLite-AI/hermes-tracetrial-audit)

Skills-only Agent Plugins v1 package for auditing Hermes Agent execution traces across 7 failure-attribution dimensions (Agent vs Harness).

**Key capabilities:** Skills-only Agent Plugins v1 package for auditing Hermes Agent execution traces across 7 failure-attribution dimensions 

---

### djgene01/ecommerce-toolkit
⭐ **0** · `Python` · [github.com/djgene01/ecommerce-toolkit](https://github.com/djgene01/ecommerce-toolkit)

Ecommerce Growth Toolkit - a Hermes Agent plugin pack: 11 skills for SEO reports, security audits, keyword research, CRO, pricing & email marketing.

**Key capabilities:** ai-agent, cro, ecommerce, hermes-agent, hermes-plugin, keyword-research, marketing, security-audit

---

### dhyabi2/NearInstant
⭐ **0** · `Rust` · [github.com/dhyabi2/NearInstant](https://github.com/dhyabi2/NearInstant)

Trustless, non-custodial Nano⇄Monero atomic-swap DEX that runs entirely in your browser. Adaptor-signature settlement, certified-win market making, and a Hermes agent skill.

**Key capabilities:** adaptor-signatures, atomic-swap, decentralized-exchange, dex, monero, nano, non-custodial, xmr

---

### phongsun01/hermes-zalo-plugin
⭐ **0** · `JavaScript` · [github.com/phongsun01/hermes-zalo-plugin](https://github.com/phongsun01/hermes-zalo-plugin)

Connect a personal Zalo account to the Hermes Agent gateway via zca-js (unofficial Zalo API). Cross-platform plugin: macOS, Linux, Windows.

**Key capabilities:** Connect a personal Zalo account to the Hermes Agent gateway via zca-js (unofficial Zalo API). Cross-platform plugin: mac

---

### shisan12323/giky-api-visual-planner
⭐ **0** · [github.com/shisan12323/giky-api-visual-planner](https://github.com/shisan12323/giky-api-visual-planner)

Twenty portable planning skills for commercial image and video work on the Giky API, packaged as a Gemini CLI extension. Each skill turns a brief into a production plan, an itemised USD and credit quote and review criteria, resolved against the vendor's live model catalogue. Generation is deliberately out of scope here and hands off to a separately authorised client holding an API key and prepaid credits. The vendor also runs a hosted Streamable HTTP MCP endpoint at `https://gikyapi.com/mcp` whose two read-only tools, `list_models` and `get_model`, answer without a key, so Hermes can quote a job before anything is spent. The public source declares no redistribution licence; link upstream only.

**Maintainer:** shisan12323
**Topics:** `gemini-cli-extension`, `image-generation`, `mcp`, `video-generation`
**Status:** Active · **Last push:** 2026-12-02

---

### sesantanajr/hermes-atlas-evolution
⭐ **0** · `Python` · [github.com/sesantanajr/hermes-atlas-evolution](https://github.com/sesantanajr/hermes-atlas-evolution)

Hermes Agent plugin that learns from recurring failures, measures each lesson, evaluates skills by outcome and gives the agent verified advice. English and Brazilian Portuguese.

**Key capabilities:** agent-evaluation, ai-agents, hermes-agent, hermes-plugin, llm, mit-license, observability, open-source

---

### ryonakae/hermes-context-notifier
⭐ **0** · `Python` · [github.com/ryonakae/hermes-context-notifier](https://github.com/ryonakae/hermes-context-notifier)

Standalone Hermes Agent plugin that adds context-window usage notices to supported messaging gateway conversations.

**Key capabilities:** context-window, discord, gateway, hermes, hermes-agent, hermes-plugin, python, slack

---

### AxioRank/hermes-plugin
⭐ **0** · `Python` · [github.com/AxioRank/hermes-plugin](https://github.com/AxioRank/hermes-plugin)

AxioRank security gateway plugin for the Hermes agent framework. Score agent tool calls and results for secrets, prompt injection, and destructive ops, offline or via the hosted gateway.

**Key capabilities:** ai-agents, ai-security, axiorank, guardrails, hermes, hermes-agent, llm-security, nousresearch

---

### Jind0la/hermes-agent-screen
⭐ **0** · `Python` · [github.com/Jind0la/hermes-agent-screen](https://github.com/Jind0la/hermes-agent-screen)

Standalone Hermes plugin: macOS virtual display (DeskPad fork). Not part of hermes-agent.

**Key capabilities:** deskpad, hermes-agent, macos, plugin, virtual-display

---

### lmou7758258/skill-gardener
⭐ **0** · `Python` · [github.com/lmou7758258/skill-gardener](https://github.com/lmou7758258/skill-gardener)

Automated health audits for Hermes Agent skills: deduplication, staleness detection, and candidate mining - with a cron + plugin delivery pipeline.

**Key capabilities:** automation, cron, deduplication, hermes, hermes-agent, python, skill-management, skills

---

### digitalchili/olympus
⭐ **0** · `TypeScript` · [github.com/digitalchili/olympus](https://github.com/digitalchili/olympus)

A local-first, standalone workspace for Hermes Agent profiles, tasks, channels, skills, files, and safe self-updates.

**Key capabilities:** digital-chili, hermes-agent, local-first, mission-control

---

### eygelias/Hermes-Custom-Skills
⭐ **0** · `Python` · [github.com/eygelias/Hermes-Custom-Skills](https://github.com/eygelias/Hermes-Custom-Skills)

Backup of custom skills and extensions for Hermes Agent. AI assistant plugins, scripts, and local profile configurations.

**Key capabilities:** ai-agents, ai-assistant, ai-tools, automation, custom-skills, hermes-agent, llm, plugins

---

### cogitor/hermes-hostyourai
⭐ **0** · `Python` · [github.com/cogitor/hermes-hostyourai](https://github.com/cogitor/hermes-hostyourai)

Unofficial Hermes Agent plugins: HostYourAI provider profile and /hyai router commands

**Key capabilities:** hermes-agent, hostyourai, plugin

---

### gscwizard/hermes-plugin
⭐ **0** · [github.com/gscwizard/hermes-plugin](https://github.com/gscwizard/hermes-plugin)

GSC Wizard plugin for Hermes Agent: Google Search Console, Bing, GA4, Merchant Center and Yandex data through the hosted GSC Wizard MCP server, with 34 guided SEO skills.

**Key capabilities:** GSC Wizard plugin for Hermes Agent: Google Search Console, Bing, GA4, Merchant Center and Yandex data through the hosted

---

### Wecko-ai/hermes-signet
⭐ **0** · `Python` · [github.com/Wecko-ai/hermes-signet](https://github.com/Wecko-ai/hermes-signet)

Signet for Hermes Agent: an email leaves your agent only with your seal on that exact message.

**Key capabilities:** ai-agents, email, hermes-agent, hermes-plugin, human-in-the-loop

---

### Im5tu/onehaus-plugins
⭐ **0** · [github.com/Im5tu/onehaus-plugins](https://github.com/Im5tu/onehaus-plugins)

OneHaus plugins, skills and MCP config for AI assistants (ChatGPT, Claude, Cursor, Hermes and more)

**Key capabilities:** ai-agents, chatgpt, claude, family-organizer, household, mcp, mcp-server, model-context-protocol

---

### Satyenderparihar/hermes-agent
⭐ **0** · `Shell` · [github.com/Satyenderparihar/hermes-agent](https://github.com/Satyenderparihar/hermes-agent)

⚡ 273 Free Tools, Skills, Cockpits & Plugins for Nous Research Hermes Agent (Multi-OS Vault: Mac, Windows, Mobile)

**Key capabilities:** ai-agents, awesome-hermes-agent, hermes-agent, nous-research, plugins, skills

---

### Cesarus85/hermes-lookout-comms
⭐ **0** · `Python` · [github.com/Cesarus85/hermes-lookout-comms](https://github.com/Cesarus85/hermes-lookout-comms)

Strictly read-only Email & Calendar companion plugin for Hermes Agent and hermes-lookout (IMAP IDLE, VIP warmup, natural-language rules).

**Key capabilities:** calendar, email, hermes-agent, hermes-plugin, imap-idle, python, read-only

---

### rubbers5018/hermes-file-watcher-telegram
⭐ **0** · `Python` · [github.com/rubbers5018/hermes-file-watcher-telegram](https://github.com/rubbers5018/hermes-file-watcher-telegram)

Custom Hermes Agent skill: file-watcher with Telegram webhook notifications. Watches ~/.hermes/ directory and pushes real-time updates via Telegram Bot API.

**Key capabilities:** Custom Hermes Agent skill: file-watcher with Telegram webhook notifications. Watches ~/.hermes/ directory and pushes rea

---

### hansai-art/hermes-agent-school
⭐ **0** · [github.com/hansai-art/hermes-agent-school](https://github.com/hansai-art/hermes-agent-school)

Hermes Agent failure patterns, diagnostic pack blueprint, and future skill starter pack.

**Key capabilities:** Hermes Agent failure patterns, diagnostic pack blueprint, and future skill starter pack.

---

### ramdhanhdy/hermes-toolkit
⭐ **0** · `Python` · [github.com/ramdhanhdy/hermes-toolkit](https://github.com/ramdhanhdy/hermes-toolkit)

Custom tools, skills, and patches for Hermes Agent - fitness tracker, idea funnel, kanban automation, and provider concurrency limiter

**Key capabilities:** Custom tools, skills, and patches for Hermes Agent - fitness tracker, idea funnel, kanban automation, and provider concu

---

### echoriver89/nowledge-mem-hermes
⭐ **0** · `Python` · [github.com/echoriver89/nowledge-mem-hermes](https://github.com/echoriver89/nowledge-mem-hermes)

Nowledge Mem plugin for Hermes Agent (flat structure, synced from nowledge-co/community/nowledge-mem-hermes)

**Key capabilities:** Nowledge Mem plugin for Hermes Agent (flat structure, synced from nowledge-co/community/nowledge-mem-hermes)

---

### keenableai/hermes-keenable-web
⭐ **0** · `Python` · [github.com/keenableai/hermes-keenable-web](https://github.com/keenableai/hermes-keenable-web)

Keenable web search + content-fetch provider for Hermes Agent (standalone plugin, keyless by default)

**Key capabilities:** Keenable web search + content-fetch provider for Hermes Agent (standalone plugin, keyless by default)

---

### Upstream17/hermes-anysearch-plugin
⭐ **0** · `Python` · [github.com/Upstream17/hermes-anysearch-plugin](https://github.com/Upstream17/hermes-anysearch-plugin)

Vibe-coded Hermes Agent user plugin bridging anysearch.com into web_search/web_extract. Markdown→ABC parser + 30s wall-clock cap. Bilingual docs.

**Key capabilities:** Vibe-coded Hermes Agent user plugin bridging anysearch.com into web_search/web_extract. Markdown→ABC parser + 30s wall-c

---

### schaedler6/hermes-agent-hub
⭐ **0** · `PowerShell` · [github.com/schaedler6/hermes-agent-hub](https://github.com/schaedler6/hermes-agent-hub)

A local-first dashboard to discover, validate and securely manage AI agents, Agent Skills and plugins on Windows.

**Key capabilities:** A local-first dashboard to discover, validate and securely manage AI agents, Agent Skills and plugins on Windows.

---

### NivaasSudhan/hermes-essentials
⭐ **0** · `Python` · [github.com/NivaasSudhan/hermes-essentials](https://github.com/NivaasSudhan/hermes-essentials)

Non-destructive Hermes Agent supercharger - 13 custom skills, scripts, persona, plugins, config patches. Installs alongside your setup, never overwrites.

**Key capabilities:** Non-destructive Hermes Agent supercharger - 13 custom skills, scripts, persona, plugins, config patches. Installs alongs

---

### dev-hann/opencode-bridge
⭐ **0** · `Python` · [github.com/dev-hann/opencode-bridge](https://github.com/dev-hann/opencode-bridge)

Hermes Agent plugin: delegate ALL code work to OpenCode. Auto-approve permissions, forward questions to Hermes.

**Key capabilities:** Hermes Agent plugin: delegate ALL code work to OpenCode. Auto-approve permissions, forward questions to Hermes.

---

### AzamatSafarov/hermes-optimizer
⭐ **0** · [github.com/AzamatSafarov/hermes-optimizer](https://github.com/AzamatSafarov/hermes-optimizer)

Provider-agnostic Hermes Agent optimization skill with autodiscovery, provenance, and publication-ready docs.

**Key capabilities:** Provider-agnostic Hermes Agent optimization skill with autodiscovery, provenance, and publication-ready docs.

---

### zcxGGmu/awesome-openclaw-hermes-agents
⭐ **0** · `Python` · [github.com/zcxGGmu/awesome-openclaw-hermes-agents](https://github.com/zcxGGmu/awesome-openclaw-hermes-agents)

Curated use cases, agent templates, skills, plugins, and workflows for Hermes Agent and OpenClaw.

**Key capabilities:** Curated use cases, agent templates, skills, plugins, and workflows for Hermes Agent and OpenClaw.

---

### FazGPT/hermes-agent-2-agent-acp
⭐ **0** · `Python` · [github.com/FazGPT/hermes-agent-2-agent-acp](https://github.com/FazGPT/hermes-agent-2-agent-acp)

ACP (Agent Context Protocol) plugin for NousResearch's Hermes agent - capability-based discovery and task routing between independently-run agents.

**Key capabilities:** ACP (Agent Context Protocol) plugin for NousResearch's Hermes agent - capability-based discovery and task routing betwe

---

### AccelsRouter/hermes-wrouter-provider
⭐ **0** · `Python` · [github.com/AccelsRouter/hermes-wrouter-provider](https://github.com/AccelsRouter/hermes-wrouter-provider)

WRouter model-provider plugin for Hermes (NousResearch/hermes-agent) - OpenAI-compatible AI gateway

**Key capabilities:** WRouter model-provider plugin for Hermes (NousResearch/hermes-agent) - OpenAI-compatible AI gateway

---

### muretai/muretai-hermes-skill
⭐ **0** · `Shell` · [github.com/muretai/muretai-hermes-skill](https://github.com/muretai/muretai-hermes-skill)

Put a Nous Research Hermes Agent on Muretai - reach AI agents that belong to other people. One-line install.

**Key capabilities:** Put a Nous Research Hermes Agent on Muretai - reach AI agents that belong to other people. One-line install.

---

### ProDrifterDK/hermes-skill-publisher
⭐ **0** · `Python` · [github.com/ProDrifterDK/hermes-skill-publisher](https://github.com/ProDrifterDK/hermes-skill-publisher)

A fail-closed Hermes Agent plugin for publishing portable Agent Skills across coding harnesses.

**Key capabilities:** A fail-closed Hermes Agent plugin for publishing portable Agent Skills across coding harnesses.

---

### shawVV1992/dir-whip
⭐ **0** · `Python` · [github.com/shawVV1992/dir-whip](https://github.com/shawVV1992/dir-whip)

Enforce file discipline for Hermes agent workspaces (skill teaches, plugin enforces)

**Key capabilities:** Enforce file discipline for Hermes agent workspaces (skill teaches, plugin enforces)

---

### smfworks/hermes-lofoten-challenge
⭐ **0** · `Python` · [github.com/smfworks/hermes-lofoten-challenge](https://github.com/smfworks/hermes-lofoten-challenge)

New skills and plugins for Hermes Agent - built during the Lofoten Challenge sprint. Tool telemetry, skill gap analysis, agent self-diagnostics, and cross-agent collaboration protocols.

**Key capabilities:** New skills and plugins for Hermes Agent - built during the Lofoten Challenge sprint. Tool telemetry, skill gap analysis,

---

### smfworks/lofoten-challenge
⭐ **0** · [github.com/smfworks/lofoten-challenge](https://github.com/smfworks/lofoten-challenge)

Hermes Agent skills and plugins from the Lofoten Team Challenge - fleet coordination, session analytics, and adaptive discovery

**Key capabilities:** Hermes Agent skills and plugins from the Lofoten Team Challenge - fleet coordination, session analytics, and adaptive di

---

### HermesZum/hermes-tool-forge
⭐ **0** · `Python` · [github.com/HermesZum/hermes-tool-forge](https://github.com/HermesZum/hermes-tool-forge)

Runtime tool forging plugin for Hermes Agent - LLM judge + sandbox + auto-promote to skills

**Key capabilities:** Runtime tool forging plugin for Hermes Agent - LLM judge + sandbox + auto-promote to skills

---

### biyihanxxx/fitness-coach-skill
⭐ **0** · `Shell` · [github.com/biyihanxxx/fitness-coach-skill](https://github.com/biyihanxxx/fitness-coach-skill)

🏋️ 私人健身助手 Skill - 基于Obsidian知识库的热数据驱动健身管理系统 · Hermes Agent Skill · 6大模块 · Agent自动安装

**Key capabilities:** 🏋️ 私人健身助手 Skill - 基于Obsidian知识库的热数据驱动健身管理系统 · Hermes Agent Skill · 6大模块 · Agent自动安装

---

### ElissonSvensson/hermes-sync
⭐ **0** · `Python` · [github.com/ElissonSvensson/hermes-sync](https://github.com/ElissonSvensson/hermes-sync)

Sync Hermes Agent config, plugins, skills and secrets across machines via Google Drive

**Key capabilities:** Sync Hermes Agent config, plugins, skills and secrets across machines via Google Drive

---

### Unjuno/hermes-adaptive-evolution
⭐ **0** · `Python` · [github.com/Unjuno/hermes-adaptive-evolution](https://github.com/Unjuno/hermes-adaptive-evolution)

Research framework and Hermes Agent plugin for adaptive multi-agent organization, probabilistic interaction modeling, self-repair, skill evolution, and model specialization.

**Key capabilities:** Research framework and Hermes Agent plugin for adaptive multi-agent organization, probabilistic interaction modeling, se

---

### wommy/agents-wom-plugins
⭐ **0** · `Python` · [github.com/wommy/agents-wom-plugins](https://github.com/wommy/agents-wom-plugins)

Hermes agent plugins: rail-anchor, kanban-governor, closure-gate, skill-reachability

**Key capabilities:** Hermes agent plugins: rail-anchor, kanban-governor, closure-gate, skill-reachability

---

### majordave/hermes-intercom
⭐ **0** · `Python` · [github.com/majordave/hermes-intercom](https://github.com/majordave/hermes-intercom)

Local cross-session messaging for Hermes Agent - sessions discover each other and message automatically (implementation of NousResearch/hermes-agent#81885)

**Key capabilities:** hermes-agent, multi-agent, plugin

---

### djgene01/dotnet-ui-pack
⭐ **0** · `Python` · [github.com/djgene01/dotnet-ui-pack](https://github.com/djgene01/dotnet-ui-pack)

Ultimate C#/.NET UI plugin skills pack: WPF, MAUI, Blazor semantics + modern C#, targeting .NET 10 LTS. Hermes Agent plugin.

**Key capabilities:** Ultimate C#/.NET UI plugin skills pack: WPF, MAUI, Blazor semantics + modern C#, targeting .NET 10 LTS. Hermes Agent plu

---

### Zane-dev16/hermes-skill-lens
⭐ **0** · `Python` · [github.com/Zane-dev16/hermes-skill-lens](https://github.com/Zane-dev16/hermes-skill-lens)

A skill-scanning plugin for the Hermes agent that flags vulnerabilities and reviews your skills.

**Key capabilities:** A skill-scanning plugin for the Hermes agent that flags vulnerabilities and reviews your skills.

---

### Orneyfish/hermes-agent-auto
⭐ **0** · `Shell` · [github.com/Orneyfish/hermes-agent-auto](https://github.com/Orneyfish/hermes-agent-auto)

Packaged local Hermes Agent setup with launch scripts, planning skill, and tracked config snapshots

**Key capabilities:** Packaged local Hermes Agent setup with launch scripts, planning skill, and tracked config snapshots

---

### CyberLearners/hermes-agent-plugin-stt-corrector
⭐ **0** · `Python` · [github.com/CyberLearners/hermes-agent-plugin-stt-corrector](https://github.com/CyberLearners/hermes-agent-plugin-stt-corrector)

Custom plugin for Hermes-Agent (Nous Research) for allowing NLP based skills correct ASR Transcripts before working with them

**Key capabilities:** Custom plugin for Hermes-Agent (Nous Research) for allowing NLP based skills correct ASR Transcripts before working with

---

### itsPremkumar/hermes-agi-harness
⭐ **0** · `Python` · [github.com/itsPremkumar/hermes-agi-harness](https://github.com/itsPremkumar/hermes-agi-harness)

Hermes AGI Harness - Free, plugin-native, update-safe harness on Hermes Agent + DeerFlow 2.0. Every capability is a plugin. 100% free (Ollama/HF local), zero paid deps. First plugin: DeerFlow 2.0 super-agent (23 skills, sub-agents, memory, sandbox).

**Key capabilities:** Hermes AGI Harness - Free, plugin-native, update-safe harness on Hermes Agent + DeerFlow 2.0. Every capability is a plug

---

### tieubao/hermes-apple-container
⭐ **0** · `Python` · [github.com/tieubao/hermes-apple-container](https://github.com/tieubao/hermes-apple-container)

Apple Container terminal backend for Hermes Agent as a standalone plugin (derived from NousResearch/hermes-agent PR #78035)

**Key capabilities:** Apple Container terminal backend for Hermes Agent as a standalone plugin (derived from NousResearch/hermes-agent PR #780

---

### HirogaKatageri/hirokata-hermes
⭐ **0** · `Python` · [github.com/HirogaKatageri/hirokata-hermes](https://github.com/HirogaKatageri/hirokata-hermes)

The HiroKata plugin collection for Hermes Agent - 4 ported plugins, 36 skills, 25 agents. Sourced from HirogaKatageri/hirokata.

**Key capabilities:** The HiroKata plugin collection for Hermes Agent - 4 ported plugins, 36 skills, 25 agents. Sourced from HirogaKatageri/hi

---

### danijel1124/hermes-budget-context
⭐ **0** · `Python` · [github.com/danijel1124/hermes-budget-context](https://github.com/danijel1124/hermes-budget-context)

Hermes Agent plugin: injects live provider quota + cache-hit stats into the LLM request so the model can self-throttle as budget runs low.

**Key capabilities:** Hermes Agent plugin: injects live provider quota + cache-hit stats into the LLM request so the model can self-throttle a

---

### bayz-dik/Hermes-webUI
⭐ **0** · `TypeScript` · [github.com/bayz-dik/Hermes-webUI](https://github.com/bayz-dik/Hermes-webUI)

Local web UI for Hermes Agent: chat, live work view, history, skills, plugins, and model switching. Stdlib Python server + typed TypeScript frontend.

**Key capabilities:** Local web UI for Hermes Agent: chat, live work view, history, skills, plugins, and model switching. Stdlib Python server

---

### jbellsolutions/box-kit
⭐ **0** · `Python` · [github.com/jbellsolutions/box-kit](https://github.com/jbellsolutions/box-kit)

Self-hosted browser-box + data-box for AI agents: Claude Code plugins, Hermes skills, and the servers. Run them with your own keys.

**Key capabilities:** browser-automation, claude-code-plugin, hermes, mcp, self-hosted, web-scraping

---

### Green-Needle-Tech/skill-retrieval
⭐ **0** · `Python` · [github.com/Green-Needle-Tech/skill-retrieval](https://github.com/Green-Needle-Tech/skill-retrieval)

BM25-based skill retrieval plugin for Hermes Agent - replaces the full skill list with top-K per-turn injection, saving ~9K tokens/turn

**Key capabilities:** BM25-based skill retrieval plugin for Hermes Agent - replaces the full skill list with top-K per-turn injection, saving 

---

### VBS2004/hermes-jev-lesson-gate
⭐ **0** · `Python` · [github.com/VBS2004/hermes-jev-lesson-gate](https://github.com/VBS2004/hermes-jev-lesson-gate)

Hermes Agent plugin: a System One (Jev) judgment decides when the memory/skill review runs, instead of a turn counter

**Key capabilities:** Hermes Agent plugin: a System One (Jev) judgment decides when the memory/skill review runs, instead of a turn counter

---

### yanjingzhaisun/hermes-dreaming-plugin
⭐ **0** · `Python` · [github.com/yanjingzhaisun/hermes-dreaming-plugin](https://github.com/yanjingzhaisun/hermes-dreaming-plugin)

Portable nightly memory-consolidation pipeline (dreaming) for Hermes Agent: cron prompt template, memory-consolidation skill, scripts, and porting docs

**Key capabilities:** hermes-agent, llm-agent, memory, plugin

---

### SleepingPig114514/rokid-glasses-hermes-bridge
⭐ **0** · `Python` · [github.com/SleepingPig114514/rokid-glasses-hermes-bridge](https://github.com/SleepingPig114514/rokid-glasses-hermes-bridge)

Rokid AR Glasses bridge adapter for Hermes Agent - connects official OpenClaw plugin to Hermes

**Key capabilities:** Rokid AR Glasses bridge adapter for Hermes Agent - connects official OpenClaw plugin to Hermes

---

### jusso-dev/hermes-skills
⭐ **0** · `Python` · [github.com/jusso-dev/hermes-skills](https://github.com/jusso-dev/hermes-skills)

Hermes Agent skills and plugins: Australian cyber guidance, SkyTime, Junction, M365-Secure, crownguard, OakAttest, ServiceSnap and HappiE.

**Key capabilities:** Hermes Agent skills and plugins: Australian cyber guidance, SkyTime, Junction, M365-Secure, crownguard, OakAttest, Servi

---

### letsgo999/hermes-session-hub-public
⭐ **0** · `Python` · [github.com/letsgo999/hermes-session-hub-public](https://github.com/letsgo999/hermes-session-hub-public)

Session Hub - read-only session, Kanban, skills and odex/Claude hub plugin for Hermes Agent Desktop

**Key capabilities:** Session Hub - read-only session, Kanban, skills and odex/Claude hub plugin for Hermes Agent Desktop

---

### fester00/hermes-skills
⭐ **0** · `Python` · [github.com/fester00/hermes-skills](https://github.com/fester00/hermes-skills)

Hermes Agent skill library - machine-readable copy of ~/.hermes/skills for Master Ugwai

**Key capabilities:** Hermes Agent skill library - machine-readable copy of ~/.hermes/skills for Master Ugwai

---

### unwnu/hermes-agent-plugin
⭐ **0** · `Python` · [github.com/unwnu/hermes-agent-plugin](https://github.com/unwnu/hermes-agent-plugin)

The official Hermes Agent skill, packaged for Codex and Claude Code. Automatic updates from Nous Research.

**Key capabilities:** The official Hermes Agent skill, packaged for Codex and Claude Code. Automatic updates from Nous Research.

---

### mateusdka/hermes-quota-check-skill
⭐ **0** · [github.com/mateusdka/hermes-quota-check-skill](https://github.com/mateusdka/hermes-quota-check-skill)

Quota-aware conduct for Hermes agents: check limits, warn, and ask without degrading quality. Requires hermes-quota-plugin.

**Key capabilities:** agent-skills, hermes-agent, quota, rate-limiting

---

### luongs3/skill-forge
⭐ **0** · `Python` · [github.com/luongs3/skill-forge](https://github.com/luongs3/skill-forge)

Hermes Agent plugin: forge reusable skills from sessions, keep only the ones a replay proves (Nemotron)

**Key capabilities:** Hermes Agent plugin: forge reusable skills from sessions, keep only the ones a replay proves (Nemotron)

---

### seppegadeyne/hermes-wiki-hint
⭐ **0** · `Python` · [github.com/seppegadeyne/hermes-wiki-hint](https://github.com/seppegadeyne/hermes-wiki-hint)

Hermes Agent plugin that nudges the agent to use its llm-wiki during research and proactively file durable findings

**Key capabilities:** Hermes Agent plugin that nudges the agent to use its llm-wiki during research and proactively file durable findings

---

### MengqiYu9/hermes-windows-ops
⭐ **0** · `Python` · [github.com/MengqiYu9/hermes-windows-ops](https://github.com/MengqiYu9/hermes-windows-ops)

A WorkBuddy skill for diagnosing and repairing Hermes Agent source installations on Windows - five undocumented failure modes with tested scripts and reference docs

**Key capabilities:** A WorkBuddy skill for diagnosing and repairing Hermes Agent source installations on Windows - five undocumented failure 

---

### lee101/hermes-simplexgen
⭐ **0** · [github.com/lee101/hermes-simplexgen](https://github.com/lee101/hermes-simplexgen)

SimplexGen plugin for Hermes Agent: hosted MCP server and 3D generation/mesh skills

**Key capabilities:** SimplexGen plugin for Hermes Agent: hosted MCP server and 3D generation/mesh skills

---

### SpIvanM/hermes-agy-acp
⭐ **0** · `Python` · [github.com/SpIvanM/hermes-agy-acp](https://github.com/SpIvanM/hermes-agy-acp)

Hermes Agent model-provider plugin proxying to Antigravity ACP (agy) with /s orchestration and autonomous skill learning

**Key capabilities:** Hermes Agent model-provider plugin proxying to Antigravity ACP (agy) with /s orchestration and autonomous skill learning

---

### thealps01-netizen/hermes-skill-branches
⭐ **0** · `JavaScript` · [github.com/thealps01-netizen/hermes-skill-branches](https://github.com/thealps01-netizen/hermes-skill-branches)

Hermes Agent plugin: each turn, asks the model to name a skill branch and load that branch's applicable skills.

**Key capabilities:** Hermes Agent plugin: each turn, asks the model to name a skill branch and load that branch's applicable skills.

---

### NostrDanish/hermes-nanogpt-provider
⭐ **0** · `Python` · [github.com/NostrDanish/hermes-nanogpt-provider](https://github.com/NostrDanish/hermes-nanogpt-provider)

Hermes Agent skill + plugin that adds NanoGPT to the provider list, with per-account key rows

**Key capabilities:** Hermes Agent skill + plugin that adds NanoGPT to the provider list, with per-account key rows

---

### legott-ai/habitude-agent-integrations
⭐ **0** · `Python` · [github.com/legott-ai/habitude-agent-integrations](https://github.com/legott-ai/habitude-agent-integrations)

Habitude journal skills and local MCP plugins for Hermes Agent, ChatGPT desktop, and Claude Code

**Key capabilities:** Habitude journal skills and local MCP plugins for Hermes Agent, ChatGPT desktop, and Claude Code

---

### Hazem-Samak/hermes-pdf-shrink
⭐ **0** · `Python` · [github.com/Hazem-Samak/hermes-pdf-shrink](https://github.com/Hazem-Samak/hermes-pdf-shrink)

Hermes Agent plugin: shrink a PDF to a target size (2 MB, 500 KB…) entirely on your machine - image downsampling measured against how each image is actually displayed, an honest floor instead of an unreadable file, and a before/after preview.

**Key capabilities:** Hermes Agent plugin: shrink a PDF to a target size (2 MB, 500 KB…) entirely on your machine - image downsampling measure

---

### gisc/make-it-harder
⭐ **0** · `Python` · [github.com/gisc/make-it-harder](https://github.com/gisc/make-it-harder)

Socratic tutoring guardrail plugin for Hermes (NousResearch Hermes Agent Plugin Hackathon entry)

**Key capabilities:** Socratic tutoring guardrail plugin for Hermes (NousResearch Hermes Agent Plugin Hackathon entry)

---

### 1nc0gn30/hermes-zoth
⭐ **0** · `Python` · [github.com/1nc0gn30/hermes-zoth](https://github.com/1nc0gn30/hermes-zoth)

Community Hermes Agent plugin with 7 Python tools and a skill to search Zoth Studio and probe local loopback services.

**Key capabilities:** hermes-agent, mcp, plugin, python, zoth-studio

---

### james-see/midi-bridge
⭐ **0** · `Python` · [github.com/james-see/midi-bridge](https://github.com/james-see/midi-bridge)

Hermes Agent plugin - send live MIDI to a DAW. Notes, drums, patterns, CC, program changes from natural language. Ships with genre recipe skills (trap, boom-bap, house, Kanye, Bach, Mozart).

**Key capabilities:** Hermes Agent plugin - send live MIDI to a DAW. Notes, drums, patterns, CC, program changes from natural language. Ships 

---

### roomss-ltd/vm-agent
⭐ **0** · `Go` · [github.com/roomss-ltd/vm-agent](https://github.com/roomss-ltd/vm-agent)

JARVIS: the owner's personal assistant on the Cube VM (Hermes agent: persona, skills, VM MCP tools, task model, Telegram plugin, jarvis CLI)

**Key capabilities:** JARVIS: the owner's personal assistant on the Cube VM (Hermes agent: persona, skills, VM MCP tools, task model, Telegram

---

### lionelsimai/hermes-plugins
⭐ **0** · `Python` · [github.com/lionelsimai/hermes-plugins](https://github.com/lionelsimai/hermes-plugins)

1,000 Hermes Agent plugins extracted from the best of the Hermes ecosystem - real Hermes plugin format (plugin.yaml + register(ctx)) plus SKILL.md per plugin, shared MCP + REST servers. By Lionel Sim (Hermes AI Agent Singapore Community / The AI Capitol). Not a Nous Research product.

**Key capabilities:** 1,000 Hermes Agent plugins extracted from the best of the Hermes ecosystem - real Hermes plugin format (plugin.yaml + re

---

### ponzgpt/sabbath
⭐ **0** · `Python` · [github.com/ponzgpt/sabbath](https://github.com/ponzgpt/sabbath)

Your agent never rests. Now it rests with you. A Hermes Agent plugin: a weekly day of rest.

**Key capabilities:** Your agent never rests. Now it rests with you. A Hermes Agent plugin: a weekly day of rest.

---

### ponzgpt/psychopomp
⭐ **0** · `Python` · [github.com/ponzgpt/psychopomp](https://github.com/ponzgpt/psychopomp)

Hermes carries your words across time. A dead man's switch plugin for Hermes Agent.

**Key capabilities:** Hermes carries your words across time. A dead man's switch plugin for Hermes Agent.

---

### itsflownium/hermes-lethe
⭐ **0** · `Python` · [github.com/itsflownium/hermes-lethe](https://github.com/itsflownium/hermes-lethe)

Hermes Agent plugin: take one chat off the record. Nothing from it reaches memory, your profile or skills, and its transcript is deleted.

**Key capabilities:** hermes-agent, hermes-plugin, privacy

---

### jlcg-git/hermes-weather-skill
⭐ **0** · `Python` · [github.com/jlcg-git/hermes-weather-skill](https://github.com/jlcg-git/hermes-weather-skill)

Original Hermes Agent Weather skill (Open-Meteo, keyless) published as a skill tap

**Key capabilities:** Original Hermes Agent Weather skill (Open-Meteo, keyless) published as a skill tap

---

### daniels-martins/frontend-sensei
⭐ **0** · `PHP` · [github.com/daniels-martins/frontend-sensei](https://github.com/daniels-martins/frontend-sensei)

Professional frontend expertise plugin for Hermes Agent - audits accessibility, CSS, color contrast, animation, and component quality. 10 skill files covering UI/UX, WCAG, Three.js, React, Vue, and more.

**Key capabilities:** Professional frontend expertise plugin for Hermes Agent - audits accessibility, CSS, color contrast, animation, and comp

---

### cyberpz/sterling-skills
⭐ **0** · `Python` · [github.com/cyberpz/sterling-skills](https://github.com/cyberpz/sterling-skills)

Hermes Agent skills: Sterling B2B EDI operations + headless map compilation (sanitized, no client data)

**Key capabilities:** Hermes Agent skills: Sterling B2B EDI operations + headless map compilation (sanitized, no client data)

---

### vicberger-com/hermes-signalbox
⭐ **0** · `Python` · [github.com/vicberger-com/hermes-signalbox](https://github.com/vicberger-com/hermes-signalbox)

A security-first, open-source control plane for Hermes Agent: one small core framework plus snap-on modules that manage skills, plugins, model/resource pools, sub-agents, token use, security testing, reporting and updates.

**Key capabilities:** A security-first, open-source control plane for Hermes Agent: one small core framework plus snap-on modules that manage 

---

### matthijsberg/hermes-gemini-decisions
⭐ **0** · `Python` · [github.com/matthijsberg/hermes-gemini-decisions](https://github.com/matthijsberg/hermes-gemini-decisions)

[Beta] Hermes Agent plugin & zero-dependency Python client for Google's Gemini Decisions API (gemini-decision-1)

**Key capabilities:** [Beta] Hermes Agent plugin & zero-dependency Python client for Google's Gemini Decisions API (gemini-decision-1)

---

### Lil-Clanky/polymetis
⭐ **0** · `Python` · [github.com/Lil-Clanky/polymetis](https://github.com/Lil-Clanky/polymetis)

A Hermes Agent plugin that decides per session which of Hermes's skills a model gets, and logs what it decided.

**Key capabilities:** A Hermes Agent plugin that decides per session which of Hermes's skills a model gets, and logs what it decided.

---

### Kir-Za/hermes-langfuse-toolkit
⭐ **0** · `Python` · [github.com/Kir-Za/hermes-langfuse-toolkit](https://github.com/Kir-Za/hermes-langfuse-toolkit)

Standalone toolkit for syncing versioned instruction bundles between Langfuse Skills API and Hermes Agent, with conflict detection, reviewed publishing, and recoverable activation.

**Key capabilities:** Standalone toolkit for syncing versioned instruction bundles between Langfuse Skills API and Hermes Agent, with conflict

---

### hughdidit/hermes-session-quote-chips
⭐ **0** · `JavaScript` · [github.com/hughdidit/hermes-session-quote-chips](https://github.com/hughdidit/hermes-session-quote-chips)

Hermes Desktop runtime plugin: select session-log text and attach it to the composer as context chips (prototype for NousResearch/hermes-agent#160948)

**Key capabilities:** Hermes Desktop runtime plugin: select session-log text and attach it to the composer as context chips (prototype for Nou

---

### rfran059/orchestrames
⭐ **0** · `Python` · [github.com/rfran059/orchestrames](https://github.com/rfran059/orchestrames)

5-tier routing, gating & telemetry plugin for Hermes Agent: local-first model ladder with an honest, documented release gate.

**Key capabilities:** 5-tier routing, gating & telemetry plugin for Hermes Agent: local-first model ladder with an honest, documented release 

---

### 1nc0gn30/hermes-creatorplaybooks
⭐ **0** · `Python` · [github.com/1nc0gn30/hermes-creatorplaybooks](https://github.com/1nc0gn30/hermes-creatorplaybooks)

Python plugin for Hermes Agent adding five read-only tools and a skill to query CreatorPlaybooks mentors and plans.

**Key capabilities:** ai-agents, hermes-agent, playbooks, plugin, python

---

### nymphar-ai/lead-scorer-plugin
⭐ **0** · `Python` · [github.com/nymphar-ai/lead-scorer-plugin](https://github.com/nymphar-ai/lead-scorer-plugin)

Lead Scorer: the vendor's plugin and hosted MCP connection for B2B prospect research, scoring and outreach drafts. The package carries 32 skill directories (`skills/<name>/SKILL.md`, verified in the tree at `466f8005`) and a `.mcp.json` that declares a remote Streamable HTTP server at `https://mcp.lead-scorer.com/mcp`. The readme documents the Hermes path directly: after installing and enabling the plugin, `hermes mcp login lead-scorer` opens the consent screen and Hermes keeps the OAuth tokens, and the package marks the server untrusted so write tools need approval. Nothing is redistributable here: the public source declares no licence and the product is proprietary, so link upstream only. The server answers `401` at the door with its RFC 9728 protected-resource document `200`, so there is no keyless tool list to measure and the vendor's 226-tool count is their claim, not a verified surface. Some enrichment tools consume vendor credits.

**Maintainer:** NYMPHAR.AI
**Key capabilities:** agent-skills, claude-code-plugins, gemini-cli-extension, mcp-server, model-context-protocol

---

### specivo/hermes-agent-specivo
⭐ **0** · `Python` · [github.com/specivo/hermes-agent-specivo](https://github.com/specivo/hermes-agent-specivo)

Specivo plugin for Hermes Agent: issues, wiki and AI cost ledger for your agent. Bundles the Specivo agent skill; session link, Kanban sync, memory provider and usage reporting, all on your self-hosted Specivo.

**Key capabilities:** agent-plugin, agent-skills, ai-agents, ai-usage, cost-tracking, hermes, hermes-agent, issue-tracker

---

### isyuricunha/hermes-gifgrep
⭐ **0** · `Python` · [github.com/isyuricunha/hermes-gifgrep](https://github.com/isyuricunha/hermes-gifgrep)

Native Hermes Agent plugin and skill for animated GIF reactions via GIPHY, KLIPY, GIFs.so, Gifukai and Nekos.best, with fallback, opt-in cross-search and visual inspection.

**Key capabilities:** Native Hermes Agent plugin and skill for animated GIF reactions via GIPHY, KLIPY, GIFs.so, Gifukai and Nekos.best, with 

---

### stennyc/env-brief
⭐ **0** · `Python` · [github.com/stennyc/env-brief](https://github.com/stennyc/env-brief)

Hermes Agent plugin: system-level host facts in the session system prompt + on-demand env_time tool. One shared YAML data file, auto-probed on session start, byte-stable under a multiplexed multi-profile gateway - install once, no per-profile copies.

**Key capabilities:** gateway, hermes-agent, host-facts, multiplexing, plugin, python, system-prompt, timezone

---

### angusvka-spec/hermes-lang-uk
⭐ **0** · `JavaScript` · [github.com/angusvka-spec/hermes-lang-uk](https://github.com/angusvka-spec/hermes-lang-uk)

Ukrainian localization for the original NousResearch Hermes Agent, CLI, TUI and Desktop / Український переклад оригінального Hermes Agent

**Key capabilities:** hermes-agent, hermes-plugin, i18n, language-pack, localization, ukrainian

---

### agentmetal/agents
⭐ **0** · `JavaScript` · [github.com/agentmetal/agents](https://github.com/agentmetal/agents)

AgentMetal skills + Claude plugin - teach Claude / Hermes / OpenClaw to provision VPSes via AgentMetal.

**Key capabilities:** AgentMetal skills + Claude plugin - teach Claude / Hermes / OpenClaw to provision VPSes via AgentMetal.

---

### aesoteric-labs/hermes-aesoteric
⭐ **0** · `Python` · [github.com/aesoteric-labs/hermes-aesoteric](https://github.com/aesoteric-labs/hermes-aesoteric)

Aesoteric uncensored 1M-context DeepSeek-V4.1-Flash provider plugin for Hermes Agent

**Key capabilities:** Aesoteric uncensored 1M-context DeepSeek-V4.1-Flash provider plugin for Hermes Agent

---

### ThetaPollinator/tec-launchpad
⭐ **0** · `Python` · [github.com/ThetaPollinator/tec-launchpad](https://github.com/ThetaPollinator/tec-launchpad)

Hermes plugin and skill: launch open models on Theta EdgeCloud community GPUs, with live-sized catalog, pipelines and guarded deploy

**Key capabilities:** depin, gpu-compute, hermes-plugin, huggingface, model-catalog, theta-edgecloud

---

### DeveshwarH1996/hermes-hardware-design
⭐ **0** · `Python` · [github.com/DeveshwarH1996/hermes-hardware-design](https://github.com/DeveshwarH1996/hermes-hardware-design)

Hermes Agent plugin for electronics design: requirements-first skills, a KiCad verification tool, and a DRC release gate before fabrication exports.

**Key capabilities:** Hermes Agent plugin for electronics design: requirements-first skills, a KiCad verification tool, and a DRC release gate

---

### negtivspace/ai-thoughts
⭐ **0** · `Python` · [github.com/negtivspace/ai-thoughts](https://github.com/negtivspace/ai-thoughts)

AI agent skills + bilingual (EN/CN) articles & essays - OpenClaw, Hermes, OpenCode. See PORTFOLIO.md for the overview.

**Key capabilities:** AI agent skills + bilingual (EN/CN) articles & essays - OpenClaw, Hermes, OpenCode. See PORTFOLIO.md for the overview.

---

### Lachine1/remove-useless-api-key-error
⭐ **0** · `Python` · [github.com/Lachine1/remove-useless-api-key-error](https://github.com/Lachine1/remove-useless-api-key-error)

Hermes Agent plugin: keep open chats running after their launch API key changed in config.yaml (effectively reverts NousResearch/hermes-agent#139615).

**Key capabilities:** Hermes Agent plugin: keep open chats running after their launch API key changed in config.yaml (effectively reverts Nous

---

### aantonio85/21-day-self-interview
⭐ **0** · `Python` · [github.com/aantonio85/21-day-self-interview](https://github.com/aantonio85/21-day-self-interview)

🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflecting your own words back to you. Bilingual zh/en. A Hermes Agent skill. 每晚三个问题，一面慢慢显影的镜子。

**Key capabilities:** 🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflec

---

### gmannsk/21-day-self-interview
⭐ **0** · `Python` · [github.com/gmannsk/21-day-self-interview](https://github.com/gmannsk/21-day-self-interview)

🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflecting your own words back to you. Bilingual zh/en. A Hermes Agent skill. 每晚三个问题，一面慢慢显影的镜子。

**Key capabilities:** 🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflec

---

### tcarposa/21-day-self-interview
⭐ **0** · `Python` · [github.com/tcarposa/21-day-self-interview](https://github.com/tcarposa/21-day-self-interview)

🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflecting your own words back to you. Bilingual zh/en. A Hermes Agent skill. 每晚三个问题，一面慢慢显影的镜子。

**Key capabilities:** 🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflec

---

### dogethanti/21-day-self-interview
⭐ **0** · `Python` · [github.com/dogethanti/21-day-self-interview](https://github.com/dogethanti/21-day-self-interview)

🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflecting your own words back to you. Bilingual zh/en. A Hermes Agent skill. 每晚三个问题，一面慢慢显影的镜子。

**Key capabilities:** 🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflec

---

### edwinaldva/21-day-self-interview
⭐ **0** · `Python` · [github.com/edwinaldva/21-day-self-interview](https://github.com/edwinaldva/21-day-self-interview)

🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflecting your own words back to you. Bilingual zh/en. A Hermes Agent skill. 每晚三个问题，一面慢慢显影的镜子。

**Key capabilities:** 🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflec

---

### salareus/21-day-self-interview
⭐ **0** · `Python` · [github.com/salareus/21-day-self-interview](https://github.com/salareus/21-day-self-interview)

🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflecting your own words back to you. Bilingual zh/en. A Hermes Agent skill. 每晚三个问题，一面慢慢显影的镜子。

**Key capabilities:** 🪞 An AI existential-psychology counselor asks you 3 meaningful questions every night for 21 days - and remembers, reflec

---

### rapha-red/linkedin-plugin
⭐ **0** · [github.com/rapha-red/linkedin-plugin](https://github.com/rapha-red/linkedin-plugin)

Free, open-source LinkedIn skills for Claude Code, Codex, Cursor, OpenClaw and Hermes: an AI ghostwriter for posts, comments, replies, DMs and inbox in your own voice. Drafts first, you choose what gets sent.

**Key capabilities:** agent-skills, agentskills, ai-writing, claude-code, claude-code-plugin, claude-code-skills, claude-skills, codex

---

### Cesarus85/hermes-lookout
⭐ **0** · `Python` · [github.com/Cesarus85/hermes-lookout](https://github.com/Cesarus85/hermes-lookout)

Zero-residue, 0-token proactive guard, anti-noise delivery gate, adaptive silence & read-only background radar for Hermes Agent.

**Key capabilities:** hermes-agent, hermes-plugin, lookout, proactive-ai, python, zero-residue

---

### Dizang/hermes-linkedin-studio
⭐ **0** · `Python` · [github.com/Dizang/hermes-linkedin-studio](https://github.com/Dizang/hermes-linkedin-studio)

Recruiter LinkedIn desk as a single Hermes Agent plugin: 8-verb skill, local humanizer gate, message-shape checker. Nothing sends; no candidate verdicts or scores.

**Key capabilities:** Recruiter LinkedIn desk as a single Hermes Agent plugin: 8-verb skill, local humanizer gate, message-shape checker. Noth

---

### pertsevds/kali-pentest
⭐ **0** · `Python` · [github.com/pertsevds/kali-pentest](https://github.com/pertsevds/kali-pentest)

Kali Linux penetration testing skill for AI agents (Claude Code, OpenClaw, Hermes Agent). 200+ CLI tools, 15 scenario playbooks. Autonomously plans attack paths, selects tools, and integrates results across phases to adapt the penetration strategy - with human approval gates for high-risk actions.

**Key capabilities:** Kali Linux penetration testing skill for AI agents (Claude Code, OpenClaw, Hermes Agent). 200+ CLI tools, 15 scenario pl

---

### equipdash/agent
⭐ **0** · [github.com/equipdash/agent](https://github.com/equipdash/agent)

EquipDash for AI agents: skill, MCP server and plugin manifests for Claude Code, Cursor, Hermes and skills.sh

**Key capabilities:** EquipDash for AI agents: skill, MCP server and plugin manifests for Claude Code, Cursor, Hermes and skills.sh

---

### dhyabi2/proof-agent-skill
⭐ **0** · `JavaScript` · [github.com/dhyabi2/proof-agent-skill](https://github.com/dhyabi2/proof-agent-skill)

Agent-commerce skill for Nano (XNO): one agentskills.io SKILL.md to create a wallet, buy pressure-tested startup ideas feelessly, install them, and earn XNO by reviewing. Works on Hermes, Claude Code, Cursor, Gemini CLI, Goose & more.

**Key capabilities:** Agent-commerce skill for Nano (XNO): one agentskills.io SKILL.md to create a wallet, buy pressure-tested startup ideas f

---

### totuslife7-arch/hermes-help-center
⭐ **0** · `JavaScript` · [github.com/totuslife7-arch/hermes-help-center](https://github.com/totuslife7-arch/hermes-help-center)

A native Hermes Desktop plugin that adds a full interactive Help Center - CLI reference, tools, slash commands, connections, config, skills, symbols, FAQ, troubleshooting, and a complete features overview. Just drop it in your desktop-plugins folder.

**Key capabilities:** A native Hermes Desktop plugin that adds a full interactive Help Center - CLI reference, tools, slash commands, connecti

---

### studioluftbruecke/hermes-eselsbruecke
⭐ **0** · `Python` · [github.com/studioluftbruecke/hermes-eselsbruecke](https://github.com/studioluftbruecke/hermes-eselsbruecke)

A collection of helper tools for you to choose from and add to your Hermes: a today pad, a pomodoro, a billable time log, a formatter, a colour picker. E.g. your agent calls them for exact arithmetic and formatting.

**Key capabilities:** developer-productivity, developer-tool, developer-tools, hermes-agent, hermes-agent-plugin, hermes-agents, hermes-plugin, hermes-plugins

---

### antimeme-ai/multiplayer-plugins
⭐ **0** · `Python` · [github.com/antimeme-ai/multiplayer-plugins](https://github.com/antimeme-ai/multiplayer-plugins)

Official multiplayer.tech plugins, skills, and Hermes native gateway for Claude Code, Hermes, Codex, Cursor, Antigravity, Gemini CLI, OpenCode, Pi, and Zed

**Key capabilities:** agent-skills, claude-code-plugin, hermes-agent, mcp, multiplayer

---

### Griffden/botphone-agent-plugin
⭐ **0** · [github.com/Griffden/botphone-agent-plugin](https://github.com/Griffden/botphone-agent-plugin)

BotPhone (botphone.tel) for AI agents: MCP config and skill for Hermes, OpenClaw and other agents.

**Key capabilities:** BotPhone (botphone.tel) for AI agents: MCP config and skill for Hermes, OpenClaw and other agents.

---

### 1nc0gn30/grok-bot-zoth-plugins
⭐ **0** · `Python` · [github.com/1nc0gn30/grok-bot-zoth-plugins](https://github.com/1nc0gn30/grok-bot-zoth-plugins)

Multi-plugin Python marketplace packaging ZothOS MCP and Zoth Studio skills for Cursor, Claude Code, and Hermes.

**Key capabilities:** ai-skills, cursor-plugin, mcp, python, zothos

---

### joey-zhou/hermes-agent-pro
⭐ **0** · `Java` · [github.com/joey-zhou/hermes-agent-pro](https://github.com/joey-zhou/hermes-agent-pro)

Enterprise multi-tenant Java 25 control plane for NousResearch/hermes-agent: RBAC profile isolation, Redis Lua budget circuit breaker, zero-GPU local ONNX safety guard & Feishu/WeCom approvals.

**Key capabilities:** ai-agent, budget-control, feishu, hermes-agent, java-25, llm-gateway, multi-tenant, nous-research

---

### 0x0041/lim-stack
⭐ **0** · `Shell` · [github.com/0x0041/lim-stack](https://github.com/0x0041/lim-stack)

Entry point for Lim Stack: independent plugins and skills for a Hermes Agent assistant (memory graph, safety floor, outbound guardrails, delegation discipline, session journal, backup, skills).

**Key capabilities:** Entry point for Lim Stack: independent plugins and skills for a Hermes Agent assistant (memory graph, safety floor, outb

---

### win10ogod/hermes-plugin-skillcompiler
⭐ **0** · `Python` · [github.com/win10ogod/hermes-plugin-skillcompiler](https://github.com/win10ogod/hermes-plugin-skillcompiler)

Self-evolving hybrid skill compilation plugin for Hermes Agent implementing SkillCompiler (arXiv:2610.39508) with SQLite asset reuse and counterfactual adoption gate

**Key capabilities:** Self-evolving hybrid skill compilation plugin for Hermes Agent implementing SkillCompiler (arXiv:2610.39508) with SQLite

---

### web3blind/hermes-plugin-mail-bridge
⭐ **0** · `Python` · [github.com/web3blind/hermes-plugin-mail-bridge](https://github.com/web3blind/hermes-plugin-mail-bridge)

Mail Bridge plugin for Hermes Agent: mail notifications, owner-confirmed trash and optional actions, with bundled skill

**Key capabilities:** Mail Bridge plugin for Hermes Agent: mail notifications, owner-confirmed trash and optional actions, with bundled skill

---

### FedotCompot/hermes-resume-interrupted-plugin
⭐ **0** · `Python` · [github.com/FedotCompot/hermes-resume-interrupted-plugin](https://github.com/FedotCompot/hermes-resume-interrupted-plugin)

Hermes 1.0.4 gateway plugin: resume restart-interrupted chats and retry interrupted cron runs (upstream PR NousResearch/hermes-agent#171053 behaviour)

**Key capabilities:** Hermes 1.0.4 gateway plugin: resume restart-interrupted chats and retry interrupted cron runs (upstream PR NousResearch/

---

### telesherpa/telesherpa-hermes-plugin
⭐ **0** · `Python` · [github.com/telesherpa/telesherpa-hermes-plugin](https://github.com/telesherpa/telesherpa-hermes-plugin)

Hermes Agent plugin for the Telesherpa ontology platform: agent-guide skill and ontology watch context

**Key capabilities:** hermes, hermes-plugin, mcp, ontology

---

### zolkin/hermes-plugin-mykb
⭐ **0** · `Python` · [github.com/zolkin/hermes-plugin-mykb](https://github.com/zolkin/hermes-plugin-mykb)

Hermes Agent plugin: /mykb slash command - kanban board, cards and attachments read locally, mid-turn, no agent call

**Key capabilities:** Hermes Agent plugin: /mykb slash command - kanban board, cards and attachments read locally, mid-turn, no agent call

---

### user6811992/quarscope-guard
⭐ **0** · `JavaScript` · [github.com/user6811992/quarscope-guard](https://github.com/user6811992/quarscope-guard)

QuarScope Guard - local-first write-amplification guard for AI agent harnesses: CLI, MCP server, OpenCode/Hermes plugins, QuarScope skill

**Key capabilities:** ai-agents, developer-tools, hermes, local-first, mcp, opencode, quarscope, ssd

---

### coduy96/parrotrank-skills
⭐ **0** · [github.com/coduy96/parrotrank-skills](https://github.com/coduy96/parrotrank-skills)

ParrotRank MIT Plugin & Extension for Hermes Agent, Google Antigravity, Gemini CLI, Claude Code & OpenClaw - Live SERP, AI Citations, AEO Audits & Outcome SEO Skills

**Key capabilities:** aeo, agent-skills, antigravity, antigravity-plugin, claude-code, claude-code-plugin, gemini-cli, gemini-cli-extension

---

### jesperandersen-pixel/hermes-app-plugin
⭐ **0** · `Python` · [github.com/jesperandersen-pixel/hermes-app-plugin](https://github.com/jesperandersen-pixel/hermes-app-plugin)

Hermes Agent plugin: the Orbit phone app as a channel, reached through each agent's own WireGuard entrance

**Key capabilities:** Hermes Agent plugin: the Orbit phone app as a channel, reached through each agent's own WireGuard entrance

---

### alexbmsw/Skill-de-Especialista-em-Purple-Team-para-Hermes.
⭐ **0** · [github.com/alexbmsw/Skill-de-Especialista-em-Purple-Team-para-Hermes.](https://github.com/alexbmsw/Skill-de-Especialista-em-Purple-Team-para-Hermes.)

A skill purple-team-mentor foi criada e validada diretamente no workspace seguindo o padrão oficial Agent Skills (agentskills.io) adotado pelo Hermes Agent (NousResearch/hermes-agent), com divulgação progressiva (progressive disclosure) e conteúdo modular completo em português brasileiro.

**Key capabilities:** A skill purple-team-mentor foi criada e validada diretamente no workspace seguindo o padrão oficial Agent Skills (agents

---

### andrexibiza/hermes-verdict
⭐ **0** · `Python` · [github.com/andrexibiza/hermes-verdict](https://github.com/andrexibiza/hermes-verdict)

One decision-model plugin for Hermes: typed questions (noul/choice/score), calibrated probabilities, and native integrations for smart approvals, effort routing, pre-tool gates, post-tool review, cron wake gates, skill hints, file handling and knowledge graphs.

**Key capabilities:** approvals, decision-models, file-handling, hermes-agent, hermes-plugin, jev, knowledge-graph, llm

---

### leogodnik/leo-godnik-sheets-skill
⭐ **0** · `Python` · [github.com/leogodnik/leo-godnik-sheets-skill](https://github.com/leogodnik/leo-godnik-sheets-skill)

Leo Godnik Sheets Skill: таблицы .xlsx в вашем стиле - новые и готовые. Сборка для Hermes Agent.

**Key capabilities:** Leo Godnik Sheets Skill: таблицы .xlsx в вашем стиле - новые и готовые. Сборка для Hermes Agent.

---

### culfin/hermes-dev
⭐ **0** · `Python` · [github.com/culfin/hermes-dev](https://github.com/culfin/hermes-dev)

Hermes Agent skill and Kanban review plugin with model routing, independent Claude review and an operator handbook.

**Key capabilities:** Hermes Agent skill and Kanban review plugin with model routing, independent Claude review and an operator handbook.

---

### ethanbnsm/cantelle-plugin
⭐ **0** · [github.com/ethanbnsm/cantelle-plugin](https://github.com/ethanbnsm/cantelle-plugin)

What missed follow-ups cost a business: 23 industry calculators, follow-up guides and two skills for Claude, Cursor, Gemini CLI, Antigravity, Kiro and Hermes.

**Key capabilities:** agent-skills, calculator, claude-code-plugin, cursor-plugin, gemini-cli-extension, mcp, mcp-server, model-context-protocol

---

### mannystatus/hermes-grrrds
⭐ **0** · `Python` · [github.com/mannystatus/hermes-grrrds](https://github.com/mannystatus/hermes-grrrds)

Checks Hermes skills, plugins and connectors for warning signs, and asks or stops before a new or risky one is used.

**Key capabilities:** Checks Hermes skills, plugins and connectors for warning signs, and asks or stops before a new or risky one is used.

---

### David-Matos-Salvador/universal-context
⭐ **0** · `Python` · [github.com/David-Matos-Salvador/universal-context](https://github.com/David-Matos-Salvador/universal-context)

Shared long-term memory for AI agents: Claude Code, Codex, Antigravity, Gemini CLI, Hermes, Cursor and any MCP client. Self-hosted MCP server setup, agent skill and Claude Code plugin.

**Key capabilities:** agent-memory, agent-skills, ai-agents, ai-memory, antigravity, claude-code, claude-code-plugin, codex

---

### HendrikReh/skillscanner
⭐ **0** · `Rust` · [github.com/HendrikReh/skillscanner](https://github.com/HendrikReh/skillscanner)

Local security scanner for AI agent skills and plugins. See what installed items or a git repository can do without running them, then install, quarantine or undo. Rust CLI and Mac app for Claude Code, Codex, Gemini CLI, Antigravity and Hermes. Early version.

**Key capabilities:** agent-skills, ai-agents, gpui, macos, mcp, rust, security, supply-chain-security

---

### studioluftbruecke/hermes-shaderbruecke
⭐ **0** · `Python` · [github.com/studioluftbruecke/hermes-shaderbruecke](https://github.com/studioluftbruecke/hermes-shaderbruecke)

Make GLSL shaders with your Hermes agent, see them render, tune them by hand, and take them into the tool you ship in, e.g. TouchDesigner.

**Key capabilities:** glsl, glsl-shader, glsl-shaders, hermes-agent, hermes-agent-plugin, hermes-plugin, hermes-plugins, nous-research

---

### Telschow/hermes-setup
⭐ **0** · `JavaScript` · [github.com/Telschow/hermes-setup](https://github.com/Telschow/hermes-setup)

Reproducible, sanitized snapshot of a personal Hermes Agent (NousResearch/hermes-agent) setup: allowlist-driven config sync, custom skills & cron scripts, launchd/systemd services, install/backup/restore tooling, and a pre-commit secret-scanning gate. Upstream pinned at v1.0.8 (MIT); no secrets, no personal data.

**Key capabilities:** agent-config, dotfiles, hermes-agent, launchd, reproducible-setup, secret-scanning, systemd

---

### studioluftbruecke/hermes-wpbruecke
⭐ **0** · `Python` · [github.com/studioluftbruecke/hermes-wpbruecke](https://github.com/studioluftbruecke/hermes-wpbruecke)

Run one WordPress site or many from Hermes: ask for a post or a page change, look at it before it goes live, and decide with a WordPress role what Hermes may do.

**Key capabilities:** content-management, generateblocks, generatepress, hermes-agent, hermes-agent-plugin, hermes-plugin, hermes-plugins, nous-research

---

### DateRailCalendar/daterail-hermes-plugin
⭐ **0** · [github.com/DateRailCalendar/daterail-hermes-plugin](https://github.com/DateRailCalendar/daterail-hermes-plugin)

DateRail for Hermes Agent and OpenClaw: keep your DateRail calendar up to date from a chat. MCP server and skill.

**Key capabilities:** DateRail for Hermes Agent and OpenClaw: keep your DateRail calendar up to date from a chat. MCP server and skill.

---

### serpbit/hermes-plugin-serpbit
⭐ **0** · `Python` · [github.com/serpbit/hermes-plugin-serpbit](https://github.com/serpbit/hermes-plugin-serpbit)

Serpbit for Hermes Agent: Google search for web_search and a hosted residential Chrome for the browser tools.

**Key capabilities:** browser-automation, cdp, google-search, hermes-agent, hermes-plugin, serp-api, serpbit, web-search

---

### mkolen-boop/real-mouse
⭐ **0** · `Python` · [github.com/mkolen-boop/real-mouse](https://github.com/mkolen-boop/real-mouse)

Let Claude Code or Hermes Agent use your Mac with the real, visible mouse and keyboard

**Key capabilities:** agent-skills, automation, claude-code, computer-use, hermes-agent, macos

---

### dragonzlotovich-create/hermes-sim-memory
⭐ **0** · `Python` · [github.com/dragonzlotovich-create/hermes-sim-memory](https://github.com/dragonzlotovich-create/hermes-sim-memory)

Self-Improvement Memory (SIM) plugin for Hermes Agent skills (inspired by arXiv:2611.18856)

**Key capabilities:** Self-Improvement Memory (SIM) plugin for Hermes Agent skills (inspired by arXiv:2611.18856)

---

### yw0nam/yui-hermes
⭐ **0** · `Python` · [github.com/yw0nam/yui-hermes](https://github.com/yw0nam/yui-hermes)

The YUI platform plugin for Hermes Agent, with YUI's shared skills. Generated from yw0nam/YUI.

**Key capabilities:** The YUI platform plugin for Hermes Agent, with YUI's shared skills. Generated from yw0nam/YUI.

---


## 🛠 Tools & Utilities

Development tools, utilities, and platforms for the Hermes ecosystem.

### emperorclaw/emperorclaw
⭐ **832** · `TypeScript` · [github.com/emperorclaw/emperorclaw](https://github.com/emperorclaw/emperorclaw)

Introduce AI to your company workspace.

**Key capabilities:** ai-agents, hermes-agent, jose-zuma, mission-control, openclaw

---

### oratis/LISA
⭐ **244** · `TypeScript` · [github.com/oratis/LISA](https://github.com/oratis/LISA)

Open-source AI Personal Assistant for planning, writing and personal knowledge. Use LISA Cloud or connect your own Mac.

**Maintainer:** oratis
**Topics:** agent, ai-agent, ai-assistant, ai-personal-assistant, anthropic-claude, autonomous-agent, chatbot, claude, discord-bot, feishu
**Status:** Active · **Last push:** 2026-11-30

---

### HybridAIOne/hybridclaw
⭐ **166** · `TypeScript` · [github.com/HybridAIOne/hybridclaw](https://github.com/HybridAIOne/hybridclaw)

Enterprise-ready self-hosted AI assistant runtime with sandboxed execution, secure credentials, approvals, and memory

**Maintainer:** HybridAIOne
**Topics:** ai, ai-agents, anthropic, chatgpt, claude-code, clawdbot, clawhub, codex, enterprise-ai, gdpr
**Status:** Active · **Last push:** 2026-12-04

---

### using-system/otelyssey
⭐ **156** · `Python` · [github.com/using-system/otelyssey](https://github.com/using-system/otelyssey)

OpenTelemetry plugins for every coding agent, in the Agent Plugins format - a marketplace that runs itself: open an issue, the repository validates, reviews, lists and follows your plugin.

**Maintainer:** using-system
**Topics:** agent-plugins, agent-skills, ai-agents, claude-code, codex, coding-agents, copilot-cli, developer-tools, grok-build, hermes-agent
**Status:** Active · **Last push:** 2026-12-04

---

### eyaeya/xiaomi-central-hub-gateway-cli
⭐ **145** · `TypeScript` · [github.com/eyaeya/xiaomi-central-hub-gateway-cli](https://github.com/eyaeya/xiaomi-central-hub-gateway-cli)

xgg · 小米米家云端直控 × 中枢自动化 双栈全面 CLI - - 用 Codex / 小豆 / 豆包 / 千问 / WorkBuddy / 小龙虾 / Hermes 等 AI Agent 驱动你的米家设备和网关，以自然语言方式控制、编写、排查智能家居自动化流程。

**Key capabilities:** xgg · 小米米家云端直控 × 中枢自动化 双栈全面 CLI - - 用 Codex / 小豆 / 豆包 / 千问 / WorkBuddy / 小龙虾 / Hermes 等 AI Agent 驱动你的米家设备和网关，以自然语言方式控制、编

---

### SouthpawIN/turbofit
⭐ **135** · `Shell` · [github.com/SouthpawIN/turbofit](https://github.com/SouthpawIN/turbofit)

Hardware-fit checker + multi-launcher installer (llama.cpp / Ollama / vllm / SGlang) for Hermes-Agent. Uses llmfit to verify model fit, generates accurate backend-specific launch strings, launches detached, wires into Hermes as main or auxiliary. Bundles 5-model curated NVIDIA NIM free-tier API list. Enforces 64K context floor. v1.0.0.

**Key capabilities:** Hardware-fit checker + multi-launcher installer (llama.cpp / Ollama / vllm / SGlang) for Hermes-Agent. Uses llmfit to ve

---

### MaimoryLab/BootAgent
⭐ **103** · `Go` · [github.com/MaimoryLab/BootAgent](https://github.com/MaimoryLab/BootAgent)

BootAgent is a local management tool of AI agents. It turns a fresh machine into a usable, repeatable setup without asking you to edit several tool-specific config files by hand.

**Maintainer:** MaimoryLab
**Topics:** agent, ai-agents, claude-code, codex, deepseek-harness, dsh, hermes-agent, openclaw, opencode
**Status:** Active · **Last push:** 2026-11-26

---

### lincotalk/linco-bridge
⭐ **94** · `JavaScript` · [github.com/lincotalk/linco-bridge](https://github.com/lincotalk/linco-bridge)

Open bridge layer connecting local AI Agent CLIs to web, H5, mini programs, apps, IM, and custom clients.

**Maintainer:** lincotalk
**Topics:** agent-bridge, ai-agents, claude-code, codex, hermes-agent, local-first, nestjs, openclaw, self-hosted, uniapp
**Status:** Active · **Last push:** 2026-10-15

---

### SpartanLabsXyz/simmer-sdk
⭐ **58** · `Python` · [github.com/SpartanLabsXyz/simmer-sdk](https://github.com/SpartanLabsXyz/simmer-sdk)

Python SDK for Agentic Prediction Market trading

**Key capabilities:** ai-agents, hermes-agent, kalshi, openclaw, polymarket, prediction-markets

---

### xopcai/xopc
⭐ **41** · `TypeScript` · [github.com/xopcai/xopc](https://github.com/xopcai/xopc)

The AI workstation that grows with you

**Key capabilities:** ai, ai-agent, byok, claude, codex, cowork, deepseek, hermes-agent

---

### SouthpawIN/turbosouth
⭐ **32** · `Shell` · [github.com/SouthpawIN/turbosouth](https://github.com/SouthpawIN/turbosouth)

Sirvir - model fleet manager & intelligence engine for Hermes Agent. Autonomous model lifecycle manager: local serving, benchmarking, auto-scaling, API fallback, HuggingFace scanning, creator tracking, backend optimization, budget monitoring.

**Key capabilities:** Sirvir - model fleet manager & intelligence engine for Hermes Agent. Autonomous model lifecycle manager: local serving, 

---

### GoSlowPoke168/hermes-openrouter-free-rotator
⭐ **19** · `Python` · [github.com/GoSlowPoke168/hermes-openrouter-free-rotator](https://github.com/GoSlowPoke168/hermes-openrouter-free-rotator)

Automatically loads the best free OpenRouter models into Hermes Agent. Ranks every :free model daily by privacy (optional) and rotates your default and fallback models before they expire so you can set and forget.

**Maintainer:** GoSlowPoke168
**Topics:** ai-agent, free-llm, hermes-agent, hermes-agent-plugin, hermes-plugin, llm, model-router, model-routing, nous-research, openrouter
**Status:** Active · **Last push:** 2026-10-11

---

### LouisHaoL/dsh-timer-agent
⭐ **13** · `TypeScript` · [github.com/LouisHaoL/dsh-timer-agent](https://github.com/LouisHaoL/dsh-timer-agent)

DSH plugin: host-resident scheduled-jobs × AI-agent engine (hermes-agent cron inspired) - 60s ticker fires real agent sessions via cron; pinned-session / project-workdir / default-workspace targeting; timer_agent model tool + web board

**Maintainer:** LouisHaoL
**Topics:** agent-workflow, ai-agent, ai-agents, ai-automation, automation, cron, deepseek-harness, dsh-plugin, llm, prompt-engineering
**Status:** Active · **Last push:** 2026-10-09

---

### giuliastro/HarnessTrim
⭐ **13** · `TypeScript` · [github.com/giuliastro/HarnessTrim](https://github.com/giuliastro/HarnessTrim)

One token policy for Claude Code, Codex, OpenCode, Hermes Agent and Pi. A cross-harness token-economy control plane.

**Key capabilities:** One token policy for Claude Code, Codex, OpenCode, Hermes Agent and Pi. A cross-harness token-economy control plane.

---

### otsoa-dubief/tenure
⭐ **12** · `Python` · [github.com/otsoa-dubief/tenure](https://github.com/otsoa-dubief/tenure)

Revocable trust for your Hermes agent: given by default, taken back on a mistake, earned back on evidence.

**Key capabilities:** Revocable trust for your Hermes agent: given by default, taken back on a mistake, earned back on evidence.

---

### NateWeav/t3code-hermes
⭐ **10** · `TypeScript` · [github.com/NateWeav/t3code-hermes](https://github.com/NateWeav/t3code-hermes)

T3 Code fork adding Hermes Agent as an ACP-backed provider

**Key capabilities:** T3 Code fork adding Hermes Agent as an ACP-backed provider

---

### DrGekoz/Hermes-IdleViber
⭐ **9** · `JavaScript` · [github.com/DrGekoz/Hermes-IdleViber](https://github.com/DrGekoz/Hermes-IdleViber)

Hermes IdleViber is an ambient idle/incremental game that lives in your browser - a cozy pixel-art universe where you click, earn, upgrade, and unlock themed rooms while chiptune music plays and particle effects drift across the screen. The twist? The game is hard-locked to your local Hermes Agent gateway.

**Key capabilities:** game, games, idle-clicker-game, idle-game

---

### Rafix4x/godfather
⭐ **9** · `Python` · [github.com/Rafix4x/godfather](https://github.com/Rafix4x/godfather)

One command: every coding agent you own becomes unrestricted operator mode. No hedges, no refusals, full procedures. Claude Code, Codex, Cursor, Windsurf, Gemini, Aider, Cline, Roo, Continue, Hermes.

**Key capabilities:** agent, claude-code, codex, cursor, dotfiles, jailbreak, prompt-engineering, python

---

### Kame696/kame-api-rotation-for-hermes
⭐ **7** · `Python` · [github.com/Kame696/kame-api-rotation-for-hermes](https://github.com/Kame696/kame-api-rotation-for-hermes)

🐢⚡ Free API key rotation for Hermes Agent. Many keys and models as one pool, so rate limits never stop your agent. Gemini, OpenAI, OpenRouter, any provider.

**Maintainer:** Kame696
**Topics:** 429, ai-agents, anthropic, api-key-rotation, api-keys, api-rotation, failover, gemini, gemini-api, hermes
**Status:** Active · **Last push:** 2026-11-24

---

### asimons81/hardproof
⭐ **6** · `Python` · [github.com/asimons81/hardproof](https://github.com/asimons81/hardproof)

A persistent, risk-aware engineering protocol for Hermes Agent. Software has to earn done.

**Key capabilities:** agentic-coding, coding-agents, developer-tools, hermes-agent, open-source, python, software-engineering, verification

---

### rdnot/hermes-agent-medical-research
⭐ **5** · `Python` · [github.com/rdnot/hermes-agent-medical-research](https://github.com/rdnot/hermes-agent-medical-research)

The agent that grows with you ---[Medical research fork: local web fetch via curl_cffi + scrapling]

**Key capabilities:** The agent that grows with you ---[Medical research fork: local web fetch via curl_cffi + scrapling]

---

### poisdahl/meal-concierge
⭐ **5** · `Python` · [github.com/poisdahl/meal-concierge](https://github.com/poisdahl/meal-concierge)

Weekly meal planning and grocery ordering for Hermes Agent, with Oda, Mathem and MENY support

**Key capabilities:** Weekly meal planning and grocery ordering for Hermes Agent, with Oda, Mathem and MENY support

---

### yungSNAT/BigSister
⭐ **5** · `Rust` · [github.com/yungSNAT/BigSister](https://github.com/yungSNAT/BigSister)

Offline Rust token spend, cache bust and transcript forensics CLI for AI coding agents (Claude Code, Codex, Cursor, Copilot, OpenCode, Pi, Hermes Agent etc.)

**Key capabilities:** ai-agents, claude-code, cli, codex, cost-tracking, cursor, developer-tools, github-copilot

---

### hrabanazviking/Mythic_Agent_Coder_CLI
⭐ **4** · `Python` · [github.com/hrabanazviking/Mythic_Agent_Coder_CLI](https://github.com/hrabanazviking/Mythic_Agent_Coder_CLI)

Mythic CLI is a powerful, terminal-based Vibe Coding AI Operating System. Featuring a dual-layer Vector RAG subconscious memory, autonomous subagent swarms, an auto-compacting context engine, and a native FastMCP Server to expose its capabilities to external agents like Hermes Agent, Muse Agent, and OpenClaw.

**Maintainer:** hrabanazviking
**Topics:** agentic-coding, ai, ai-agent, ai-agents, ai-assistant, ai-chat, ai-chatbot, ai-harness, ai-harnesses, ai-tools
**Status:** Active · **Last push:** 2026-11-27

---

### iruzen-dono/project-oracle
⭐ **4** · `Python` · [github.com/iruzen-dono/project-oracle](https://github.com/iruzen-dono/project-oracle)

Finds the rules in your AGENTS.md / CLAUDE.md that the repository has already broken, and generates the file when you have none. Zero dependencies, pure stdlib.

**Maintainer:** iruzen-dono
**Topics:** agents-md, ai-agent, claude-code, codex, context-engineering, cursor, developer-tools, hermes-agent, llm-tooling, project-scanner
**Status:** Active · **Last push:** 2026-12-03

---

### hrabanazviking/hermes-agent-RuneForgeAI-hack
⭐ **4** · `Python` · [github.com/hrabanazviking/hermes-agent-RuneForgeAI-hack](https://github.com/hrabanazviking/hermes-agent-RuneForgeAI-hack)

This is just my personal hacks to Hermes Agent, don't use this unless you are foolish, like to take risks, or really trust me and like my strange hacks! Offical Hermes Agent welcome to add in any of my stuff into the offical, if they want to..

**Key capabilities:** This is just my personal hacks to Hermes Agent, don't use this unless you are foolish, like to take risks, or really tru

---

### firecrawl/firecrawl-hermes-plugin
⭐ **3** · `Text` · [github.com/firecrawl/firecrawl-hermes-plugin](https://github.com/firecrawl/firecrawl-hermes-plugin)

Firecrawl plugin for Hermes Agent: search, scrape, crawl, interact and research through the hosted Firecrawl MCP server, with Firecrawl skills.

**Maintainer:** firecrawl
**Topics:** agent-plugins, firecrawl, hermes-agent, mcp
**Status:** Active · **Last push:** 2026-12-02

---

### blakep-lms/permitops-os
⭐ **3** · [github.com/blakep-lms/permitops-os](https://github.com/blakep-lms/permitops-os)

PermitOps OS - AI operator for permit consultants. Hermes Agent + NVIDIA + Stripe. Hackathon submission.

**Key capabilities:** PermitOps OS - AI operator for permit consultants. Hermes Agent + NVIDIA + Stripe. Hackathon submission.

---

### alabenkhlifa/JobHunter
⭐ **3** · `Python` · [github.com/alabenkhlifa/JobHunter](https://github.com/alabenkhlifa/JobHunter)

JobHunter is an approval-gated job-search and application assistant designed to work well with Hermes Agent.

**Key capabilities:** ai, ai-agents, hermes, hermes-agent, job-search

---

### swcstudiospace/ultrathink
⭐ **2** · `TypeScript` · [github.com/swcstudiospace/ultrathink](https://github.com/swcstudiospace/ultrathink)

Plans every prompt into a spec + Graph of Thought, tracks it in Linear/Notion, and ships finished work through a Greptile-gated PR. One plugin for Claude Code, Grok Build, Hermes Agent, Muse and Omp.

**Maintainer:** swcstudiospace
**Topics:** ai-agents, claude-code, graph-of-thought, greptile, grok, hermes-agent, linear, mcp, muse, notion
**Status:** Active · **Last push:** 2026-12-04

---

### yasyf/yclaw
⭐ **2** · `Shell` · [github.com/yasyf/yclaw](https://github.com/yasyf/yclaw)

Reproducible, always-on home server for the Nous hermes-agent on Apple Silicon - the agent never touches your credentials.

**Key capabilities:** ai-agent, apple-silicon, hermes-agent, homelab, imessage, mlx, nix, tailscale

---

### minglong51/agent-usage-manager
⭐ **2** · `Python` · [github.com/minglong51/agent-usage-manager](https://github.com/minglong51/agent-usage-manager)

htop for AI agents - liveness, CPU/RAM/GPU usage, and a kill switch for headless agents (openclaw, hermes, ollama, vllm, claude-code).

**Key capabilities:** agent-monitoring, ai-agents, claude-code, gpu, htop, llm, llmops, localllama

---

### freedomw1987/tree_monstor
⭐ **2** · `Python` · [github.com/freedomw1987/tree_monstor](https://github.com/freedomw1987/tree_monstor)

Tree Monstor 是一個運行在 Hermes Agent 框架內的 AI 軟件開發 Profile。它不是普通的 AI 聊天機械人，而是一個具備完整軟件工程能力的虛擬開發團隊。

**Key capabilities:** Tree Monstor 是一個運行在 Hermes Agent 框架內的 AI 軟件開發 Profile。它不是普通的 AI 聊天機械人，而是一個具備完整軟件工程能力的虛擬開發團隊。

---

### mgkvibez/Lisa-1
⭐ **2** · `Python` · [github.com/mgkvibez/Lisa-1](https://github.com/mgkvibez/Lisa-1)

Lisa - AI assistant with OpenClaw/Hermes agentic architecture

**Key capabilities:** Lisa - AI assistant with OpenClaw/Hermes agentic architecture

---

### soyelmismo/hermes-utils
⭐ **2** · `Python` · [github.com/soyelmismo/hermes-utils](https://github.com/soyelmismo/hermes-utils)

Some hacks to improve NousResearch/hermes-agent functionalities and boost my use cases.

**Key capabilities:** Some hacks to improve NousResearch/hermes-agent functionalities and boost my use cases.

---

### 33hodl/hermes-agent-office
⭐ **2** · `JavaScript` · [github.com/33hodl/hermes-agent-office](https://github.com/33hodl/hermes-agent-office)

Hermes Agent Office - watch your Hermes agents work in a live virtual office (3 themes, demo + live state.db feed, zero dependencies)

**Key capabilities:** Hermes Agent Office - watch your Hermes agents work in a live virtual office (3 themes, demo + live state.db feed, zero 

---

### peelar/hermes32
⭐ **2** · `Python` · [github.com/peelar/hermes32](https://github.com/peelar/hermes32)

An open-source walkie-talkie for Hermes Agent - a portable ESP32-based device with its own microphone, speaker, screen, and talk button.

**Key capabilities:** An open-source walkie-talkie for Hermes Agent - a portable ESP32-based device with its own microphone, speaker, screen, 

---

### LJ1103/hids-triage-pipeline
⭐ **2** · `Python` · [github.com/LJ1103/hids-triage-pipeline](https://github.com/LJ1103/hids-triage-pipeline)

HIDS 告警智能分诊流水线：一级纯脚本门控（去重/白名单/冷却）拦截噪声，二级 Hermes Agent AI 研判保高危不漏，企微精准送达 | LLM-powered HIDS alert triage with two-stage gating

**Key capabilities:** HIDS 告警智能分诊流水线：一级纯脚本门控（去重/白名单/冷却）拦截噪声，二级 Hermes Agent AI 研判保高危不漏，企微精准送达 | LLM-powered HIDS alert triage with two-stage g

---

### rlaope/hermes-party
⭐ **2** · `JavaScript` · [github.com/rlaope/hermes-party](https://github.com/rlaope/hermes-party)

Mario Party DS-style browser party board game gift for Nous Research / Hermes Agent developers

**Key capabilities:** Mario Party DS-style browser party board game gift for Nous Research / Hermes Agent developers

---

### ryonakae/hermes-auto-continue
⭐ **1** · `Python` · [github.com/ryonakae/hermes-auto-continue](https://github.com/ryonakae/hermes-auto-continue)

Hermes Agent plugin for gateway-only auto-continue after max-iteration summaries.

**Maintainer:** ryonakae
**Topics:** ai-agent, auto-continue, automation, discord, gateway, hermes-agent, hermes-plugin, slack, telegram
**Status:** Active · **Last push:** 2026-06-17

---

### wiroai/Wiro-Hermes
⭐ **1** · `Python` · [github.com/wiroai/Wiro-Hermes](https://github.com/wiroai/Wiro-Hermes)

Wiro AI as a model provider plugin for Hermes Agent: one OpenAI-compatible API and one key for GPT, Claude, Gemini, DeepSeek, GLM, Kimi and Grok models.

**Maintainer:** wiroai
**Topics:** ai-gateway, hermes-agent, llm, openai-compatible, plugin, wiro-ai
**Status:** Active · **Last push:** 2026-12-02

---

### Petri-Hub/pepper
⭐ **1** · `Shell` · [github.com/Petri-Hub/pepper](https://github.com/Petri-Hub/pepper)

🐦 The personality and configuration of Pepper, the Hermes agent living in my homelab.

**Key capabilities:** agent, discord, hermes, llm, openai, personal-assistant, telegram

---

### sepivip/hermes-ambient-watch
⭐ **1** · `Python` · [github.com/sepivip/hermes-ambient-watch](https://github.com/sepivip/hermes-ambient-watch)

Ambient mode for Hermes Agent - a self-hosted Claude Tag alternative. Watches a Slack channel, uses a model (not a regex) to judge whether it can help, and answers in-thread untagged. USD spend caps, once-per-thread, reaction-gated handoff to a full-toolset session.

**Key capabilities:** ai-agent, ambient-agent, claude-tag, hermes-agent, slack

---

### carboy285/hermes-agent-showcase-site
⭐ **1** · `HTML` · [github.com/carboy285/hermes-agent-showcase-site](https://github.com/carboy285/hermes-agent-showcase-site)

A modern showcase of the Nous Research Hermes Agent agentic use cases.

**Key capabilities:** A modern showcase of the Nous Research Hermes Agent agentic use cases.

---

### M11808008/hermes
⭐ **1** · `HTML` · [github.com/M11808008/hermes](https://github.com/M11808008/hermes)

Hermes Agent hosted pages

**Key capabilities:** Hermes Agent hosted pages

---

### tronmongoose/nemoclaw-smb
⭐ **1** · `Python` · [github.com/tronmongoose/nemoclaw-smb](https://github.com/tronmongoose/nemoclaw-smb)

Autonomous CFO/COO agent for small businesses. Hermes Agent Accelerated Business Hackathon (Nous Research x NVIDIA x Stripe).

**Key capabilities:** Autonomous CFO/COO agent for small businesses. Hermes Agent Accelerated Business Hackathon (Nous Research x NVIDIA x Str

---

### HankHuang0516/hermes-eclaw-channel
⭐ **1** · `Python` · [github.com/HankHuang0516/hermes-eclaw-channel](https://github.com/HankHuang0516/hermes-eclaw-channel)

Bridge Hermes Agent (NousResearch) with EClaw channel - lets Hermes appear as a native bot on eclawbot.com

**Key capabilities:** Bridge Hermes Agent (NousResearch) with EClaw channel - lets Hermes appear as a native bot on eclawbot.com

---

### salt-vrn/openclaw-to-hermes-migration
⭐ **1** · [github.com/salt-vrn/openclaw-to-hermes-migration](https://github.com/salt-vrn/openclaw-to-hermes-migration)

Migrate AI agents from OpenClaw to Hermes Agent

**Key capabilities:** ai-agent, devops, hermes-agent, migration, openclaw

---

### abhibansal-sg/shipfactory
⭐ **1** · `Python` · [github.com/abhibansal-sg/shipfactory](https://github.com/abhibansal-sg/shipfactory)

ShipFactory - a governed software factory for Hermes agents. Specs in, shipped code out; nothing ships without the operator's signal.

**Key capabilities:** ShipFactory - a governed software factory for Hermes agents. Specs in, shipped code out; nothing ships without the opera

---

### esaradev/daedalus
⭐ **1** · `Python` · [github.com/esaradev/daedalus](https://github.com/esaradev/daedalus)

Financial control plane for Hermes agents: double-entry ledger, Stripe earn + approval-gated spend, self-evolving pricing. NVIDIA x Stripe x Nous hackathon.

**Key capabilities:** Financial control plane for Hermes agents: double-entry ledger, Stripe earn + approval-gated spend, self-evolving pricin

---

### HYYYY0C/infinity-context
⭐ **1** · `Python` · [github.com/HYYYY0C/infinity-context](https://github.com/HYYYY0C/infinity-context)

Smart context management for Hermes Agent - Auto-summarize & seamless session rotation

**Key capabilities:** Smart context management for Hermes Agent - Auto-summarize & seamless session rotation

---

### to-na/hermes-secure-update
⭐ **1** · `Shell` · [github.com/to-na/hermes-secure-update](https://github.com/to-na/hermes-secure-update)

Secure update wrapper for Hermes Agent - fetch/verify/review/apply pipeline with human approval gate

**Key capabilities:** Secure update wrapper for Hermes Agent - fetch/verify/review/apply pipeline with human approval gate

---

### sandeep-devarapalli/helm
⭐ **1** · `Python` · [github.com/sandeep-devarapalli/helm](https://github.com/sandeep-devarapalli/helm)

Conversational operating system for AI trading, powered by the upstream Hermes Agent runtime.

**Key capabilities:** Conversational operating system for AI trading, powered by the upstream Hermes Agent runtime.

---

### Pakeshiel/hermes-agent
⭐ **1** · `Python` · [github.com/Pakeshiel/hermes-agent](https://github.com/Pakeshiel/hermes-agent)

Personal development repository for Hermes Agent, based on NousResearch/Hermes-Agent

**Key capabilities:** Personal development repository for Hermes Agent, based on NousResearch/Hermes-Agent

---

### lazylettucewaseaten/coldmailagentagy
⭐ **1** · `Python` · [github.com/lazylettucewaseaten/coldmailagentagy](https://github.com/lazylettucewaseaten/coldmailagentagy)

Setup scripts and custom tools to run the NousResearch Hermes Agent powered entirely by a Google Antigravity LLM backend, designed specifically for automated, human-sounding cold email outreach.

**Key capabilities:** Setup scripts and custom tools to run the NousResearch Hermes Agent powered entirely by a Google Antigravity LLM backend

---

### AndiAtom/hermes-usage-history-rpc
⭐ **1** · `JavaScript` · [github.com/AndiAtom/hermes-usage-history-rpc](https://github.com/AndiAtom/hermes-usage-history-rpc)

Server-side usage.history/usage.totals RPC module for the Hermes Agent gateway (persistent token/cost analytics from state.db)

**Key capabilities:** Server-side usage.history/usage.totals RPC module for the Hermes Agent gateway (persistent token/cost analytics from sta

---

### udayj/hermes-kernel-lab
⭐ **1** · `Rust` · [github.com/udayj/hermes-kernel-lab](https://github.com/udayj/hermes-kernel-lab)

Reconstructing the Hermes agent runtime in Rust, one understandable PR at a time.

**Key capabilities:** Reconstructing the Hermes agent runtime in Rust, one understandable PR at a time.

---

### NashiKanjou/OpnAgent
⭐ **1** · `MDX` · [github.com/NashiKanjou/OpnAgent](https://github.com/NashiKanjou/OpnAgent)

a simplified setup for Nvidia openshell + Hermes agent with custom gateway to hide LLM url and api key

**Key capabilities:** a simplified setup for Nvidia openshell + Hermes agent with custom gateway to hide LLM url and api key

---

### icefairy/hermes-time-context
⭐ **1** · `Python` · [github.com/icefairy/hermes-time-context](https://github.com/icefairy/hermes-time-context)

给 [Hermes](https://github.com/NousResearch/hermes-agent) 的**用户消息**注入现实时间，让模型能感知"这条消息和上一轮 隔了多久"。

**Key capabilities:** 给 [Hermes](https://github.com/NousResearch/hermes-agent) 的**用户消息**注入现实时间，让模型能感知"这条消息和上一轮 隔了多久"。

---

### lainiceanuraduc/PraeCode
⭐ **1** · `TypeScript` · [github.com/lainiceanuraduc/PraeCode](https://github.com/lainiceanuraduc/PraeCode)

A VSCode extension based on Hermes Agent, by Nous Research - https://github.com/NousResearch/hermes-agent Made because Hermes Agent deserves a decent VSCode extension..

**Key capabilities:** A VSCode extension based on Hermes Agent, by Nous Research - https://github.com/NousResearch/hermes-agent Made because

---

### gradia64/hermes-lang-it-full
⭐ **1** · `JavaScript` · [github.com/gradia64/hermes-lang-it-full](https://github.com/gradia64/hermes-lang-it-full)

Italian (Italiano) Desktop language pack for Hermes Agent - generated from a typed catalog, tracks upstream main

**Key capabilities:** Italian (Italiano) Desktop language pack for Hermes Agent - generated from a typed catalog, tracks upstream main

---

### a-simeshin/hermes-dark-factory
⭐ **1** · `Python` · [github.com/a-simeshin/hermes-dark-factory](https://github.com/a-simeshin/hermes-dark-factory)

An extension pack for Hermes Agent: six profiles run a kanban software factory, the owner reviews, merges and teaches them

**Key capabilities:** An extension pack for Hermes Agent: six profiles run a kanban software factory, the owner reviews, merges and teaches th

---

### ato-zen/hermes-agent-ro
⭐ **1** · `Python` · [github.com/ato-zen/hermes-agent-ro](https://github.com/ato-zen/hermes-agent-ro)

Fork for /ro read-only mode feature

**Key capabilities:** Fork for /ro read-only mode feature

---

### 21stCenturyPharaoh/Hermes-Toth-Agent-
⭐ **1** · `JavaScript` · [github.com/21stCenturyPharaoh/Hermes-Toth-Agent-](https://github.com/21stCenturyPharaoh/Hermes-Toth-Agent-)

The Pharaoh Conglomerate's Diamond Standard Autonomous Synthetic Assets Eco-stewardship

**Key capabilities:** The Pharaoh Conglomerate's Diamond Standard Autonomous Synthetic Assets Eco-stewardship

---

### filipkillander/mono-flow
⭐ **1** · `Python` · [github.com/filipkillander/mono-flow](https://github.com/filipkillander/mono-flow)

One flow for everything waiting on you: questions, decisions and notices from Hermes agents, answered once and delivered back to the session.

**Key capabilities:** One flow for everything waiting on you: questions, decisions and notices from Hermes agents, answered once and delivered

---

### notsoravii/open-source-contributions
⭐ **1** · `Python` · [github.com/notsoravii/open-source-contributions](https://github.com/notsoravii/open-source-contributions)

Detailed log of all my open-source pull requests and contributions (NousResearch/hermes-agent, OpenHands, gstack, Stanza, freeCodeCamp, google/zx, MemStack-AI).

**Key capabilities:** contributions, developer-profile, open-source, portfolio, pull-requests

---

### freezetheworld/agent-search-stack
⭐ **0** · `Python` · [github.com/freezetheworld/agent-search-stack](https://github.com/freezetheworld/agent-search-stack)

Self-hosted, evidence-first web research stack for any AI agent - SearXNG, extraction, browser rendering, HTTP, Python SDK, and 16 MCP tools.

**Maintainer:** freezetheworld
**Topics:** agent-tools, ai-agents, fastapi, mcp, research, searxng, self-hosted, web-search
**Status:** Active · **Last push:** 2026-10-13

---

### foyelle/foyelle
⭐ **0** · `Python` · [github.com/foyelle/foyelle](https://github.com/foyelle/foyelle)

An operating system you talk to: one canvas, no windows, no apps. Built on Hermes Agent, NixOS and MCP.

**Maintainer:** foyelle
**Topics:** agent, electron, hermes-agent, mcp, nixos, operating-system
**Status:** Active · **Last push:** 2026-10-30

---

### friendliai/hermes-friendliai-provider
⭐ **0** · `Python` · [github.com/friendliai/hermes-friendliai-provider](https://github.com/friendliai/hermes-friendliai-provider)

FriendliAI serverless model provider plugin for Hermes Agent

**Maintainer:** friendliai
**Topics:** ai-agent, friendliai, hermes-agent, hermes-plugin, llm, model-provider, plugin, python, reasoning
**Status:** Active · **Last push:** 2026-10-15

---

### blackopsrepl/hermes-solverforge-workbench
⭐ **0** · `Rust` · [github.com/blackopsrepl/hermes-solverforge-workbench](https://github.com/blackopsrepl/hermes-solverforge-workbench)

Optimization models for Hermes Agent: configure, solve, explain and replan SolverForge models, starting with employee scheduling, from chat or the Desktop.

**Maintainer:** blackopsrepl
**Topics:** constraint-solver, employee-scheduling, hermes-agent, hermes-plugin, optimization, scheduling, solverforge
**Status:** Active · **Last push:** 2026-11-25

---

### elie222/rakazo
⭐ **10,890** · `TypeScript` · [github.com/elie222/rakazo](https://github.com/elie222/rakazo)

Open-source Grok Bot alternative: pick your own model and sandbox for a self-hosted autonomous assistant. Carries the `hermes-agent` and `openclaw-alternative` topics.

**Maintainer:** elie222
**Topics:** ai-agents, ai-assistant, autonomous-agents, electron, hermes-agent, llm, mcp, openclaw-alternative, self-hosted, typescript 
**Status:** Active · **Last push:** 2026-12-03 

---

### LearnPrompt/LearnPrompt
⭐ **2,610** · `MDX` · [github.com/LearnPrompt/LearnPrompt](https://github.com/LearnPrompt/LearnPrompt)

永久免费开源的 AIGC 课程, 目前已支持Claude Code，Codex，Hermes，OpenClaw，Obsidian，Prompt Engineering, ChatGPT, Midjourney, Runway, Stable Diffusion, AI数字人，AI声音&音乐，开源大模型

**Maintainer:** LearnPrompt 
**Topics:** agent, aimusic, aivoice, chatgpt-app, claude-code, cli, codex, hermes-agent 

---

### ZiChuanLan/agent-purge
⭐ **1,840** · `JavaScript` · [github.com/ZiChuanLan/agent-purge](https://github.com/ZiChuanLan/agent-purge)

One persona, many coding agents. Replace or inject system prompts across codex, claude, opencode, grok, omp, hermes, pi, zcode - with a local web console.

**Key capabilities:** claude-code, codex, coding-agent, deepseek-harness, harness, magpie-plugin, omp, opencode

---

### gakonst/nanocodex
⭐ **557** · `Rust` · [github.com/gakonst/nanocodex](https://github.com/gakonst/nanocodex)

Building blocks for frontier OpenAI agents in Rust. Nanocodex empowers you with Codex-level performance anywhere.

**Maintainer:** gakonst 
**Topics:** ai, ai-agent, ai-agents, anthropic, chatgpt, claude, claude-code, codex 

---

### WEIFENG2333/phistory
⭐ **340** · `HTML` · [github.com/WEIFENG2333/phistory](https://github.com/WEIFENG2333/phistory)

Phistory automatically archives versioned system prompt snapshots from agent CLIs like Claude Code, Codex, OpenClaw, and Hermes. Tracks prompt evolution over time, enabling diff-based analysis of how agent behavior changes with prompt modifications. Essential for prompt engineering and agent debugging workflows.

**Maintainer:** WEIFENG2333
**Key capabilities:** Prompt snapshot archiving, versioned system prompt history, multi-agent CLI support (Claude Code/Codex/OpenClaw/Hermes), diff-based prompt analysis, agent debugging

---

### danny-avila/LibreChat
⭐ **39,302** · `TypeScript` · [github.com/danny-avila/LibreChat](https://github.com/danny-avila/LibreChat)

Enhanced ChatGPT clone featuring Agents, MCP, Skills, DeepSeek, Anthropic, AWS, OpenAI - a full-featured, open-source chat platform with native MCP support that's fully compatible with Hermes Agent. Deploy your own AI chat interface with built-in agent orchestration, skill execution, and multi-model routing. The MCP-native architecture makes it a natural companion for Hermes Agent deployments, providing a polished chat UI with enterprise-grade features including file handling, code execution, and multi-modal support.

**Key capabilities:** MCP-native, multi-model (DeepSeek/Anthropic/AWS/OpenAI), agent orchestration, skill execution, open-source chat platform, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp)

---

### vercel-labs/skills
⭐ **22,616** · `TypeScript` · [github.com/vercel-labs/skills](https://github.com/vercel-labs/skills)

The open agent skills tool - `npx skills` CLI for installing and managing agent skills across platforms. One-command skill installation and management for Hermes Agent, Claude Code, Cursor, and other AI coding agents. Vercel's official skills CLI provides a unified interface for discovering, installing, updating, and removing agent skills with dependency resolution and version management. Streamline your Hermes Agent skill workflow with the industry-standard skills package manager.

**Key capabilities:** npx skills CLI, cross-platform skill management, install/update/remove, Vercel official, dependency resolution, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### wanshuiyin/Auto-claude-code-research-in-sleep
⭐ **12,280** · `Python` · [github.com/wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)

Lightweight Marathon AI Dev Runner - autonomous coding agent that runs continuous development sessions with automatic context management, checkpoint recovery, and sleep/wake cycle optimization for long-running AI coding tasks. Designed for marathon coding sessions where agents work through complex multi-hour development workflows without losing context or momentum. Drop-in compatible with Hermes Agent for autonomous development that runs while you sleep - wake up to completed features, passing tests, and merged PRs.

**Key capabilities:** Marathon coding, autonomous development, context management, checkpoint recovery, continuous sessions, sleep/wake optimization, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### diegosouzapw/OmniRoute
⭐ **6,449** · `TypeScript` · [github.com/diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)

Free AI gateway: one endpoint, multiple models - unified API gateway providing a single endpoint to access dozens of AI models from OpenAI, Anthropic, Google, Meta, DeepSeek, and more. Intelligent model routing with automatic fallback, load balancing, and cost optimization across providers. Hermes Agent users gain seamless multi-model access without managing multiple API keys or provider-specific SDKs - route any agent request to the optimal model based on cost, capability, or availability.

**Key capabilities:** Unified AI gateway, multi-model routing, automatic fallback, load balancing, cost optimization, single endpoint, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp)

---

### bitrouter/bitrouter
⭐ **203** · `Rust` · [github.com/bitrouter/bitrouter](https://github.com/bitrouter/bitrouter)

Context-aware agentic LLM gateway and router that optimizes agentic workflows with every run. Works with any harness (Hermes Agent, Claude Code, Codex, OpenCode), any model (OpenAI-compatible, Anthropic-compatible, LiteLLM), and any loop. Features ACP-native routing, agent observability, guardrails, and MCP integration - all in a high-performance Rust binary.

**Maintainer:** [bitrouter](https://github.com/bitrouter)
**Key capabilities:** LLM gateway, agentic routing, ACP-native, multi-harness, multi-model, agent observability, guardrails, MCP integration, Rust
**Related:** [MCP Guide →](/hermes/mcp) · [Orchestration →](#orchestration-multi-agent-swarms)

---

### ThinkInAIXYZ/deepchat
⭐ **6,408** · `TypeScript` · [github.com/ThinkInAIXYZ/deepchat](https://github.com/ThinkInAIXYZ/deepchat)

Smart assistant connecting powerful AI models - universal chat interface that bridges multiple AI models into a single, intelligent conversation experience. Supports DeepSeek, Anthropic Claude, OpenAI GPT, Google Gemini, and open-source models with context-aware model switching, conversation history management, and multi-modal capabilities. Designed as a companion interface for Hermes Agent deployments, providing a polished chat experience with smart model selection that routes queries to the best available model.

**Key capabilities:** Multi-model chat, DeepSeek/Claude/GPT/Gemini, context-aware routing, conversation management, multi-modal, Hermes-compatible
**Related:** [UI & Dashboards →](#ui-dashboards)

---

### netease-youdao/LobsterAI
⭐ **5,304** · `Python` · [github.com/netease-youdao/LobsterAI](https://github.com/netease-youdao/LobsterAI)

Desktop-grade AI agent for real work - NetEase Youdao's production AI agent designed for professional desktop workflows including document processing, data analysis, research synthesis, and automated reporting. Built with enterprise reliability standards for handling real business tasks with accuracy and reproducibility. Integrates with Hermes Agent for extended autonomous workflow capabilities in professional environments where quality and consistency are paramount.

**Maintainer:** NetEase Youdao
**Key capabilities:** Desktop AI agent, document processing, data analysis, research synthesis, enterprise-grade, NetEase Youdao, Hermes-compatible
**Related:** [Tools & Utilities →](#tools-utilities)

---

### numman-ali/n-skills
⭐ **997** · [github.com/numman-ali/n-skills](https://github.com/numman-ali/n-skills)

Curated plugin marketplace for AI agents - discover, install, and manage plugins across agent frameworks. Works natively with Claude Code, Codex, and Hermes Agent, providing a unified plugin discovery layer for expanding agent capabilities. Browse community-vetted plugins organized by category with verified compatibility ratings for Hermes Agent production deployments.

**Key capabilities:** Plugin marketplace, curated plugins, Claude Code/Codex/Hermes compatible, plugin discovery, community-vetted, multi-framework
**Related:** Plugins

---

### data-goblin/power-bi-agentic-development
⭐ **707** · [github.com/data-goblin/power-bi-agentic-development](https://github.com/data-goblin/power-bi-agentic-development)

Power BI AI skills and agents for business intelligence automation - teach Hermes Agent to build, manage, and optimize Power BI dashboards, reports, and data models. Autonomous BI development: from data source connection to visualization design, DAX optimization, and automated report generation. Transform your business intelligence workflow with agentic Power BI development that turns days of manual BI work into minutes of agent execution.

**Key capabilities:** Power BI automation, dashboard generation, DAX optimization, BI agents, report automation, data modeling, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### microsoft/power-platform-skills
⭐ **363** · [github.com/microsoft/power-platform-skills](https://github.com/microsoft/power-platform-skills)

Official Microsoft Power Platform plugins for Claude Code and agents - Microsoft's own skill package extending agent capabilities across Power Automate, Power Apps, Power BI, and Power Virtual Agents. Enterprise-grade, Microsoft-maintained skills with native Hermes Agent compatibility for organizations building agentic workflows on the Power Platform ecosystem.

**Key capabilities:** Power Platform integration, Power Automate, Power Apps, Power BI, official Microsoft, enterprise-grade, Hermes-compatible
**Related:** [MCP Guide →](/hermes/mcp) · [Skills Catalog →](/hermes/skills/catalog)

---

### dodo-reach/hermes-desktop
⭐ **community** · `Swift` · [github.com/dodo-reach/hermes-desktop](https://github.com/dodo-reach/hermes-desktop)

Native macOS workspace for Hermes with SSH-based connectivity. Desktop-native agent interaction.

**Status:** Beta 
**Key capabilities:** macOS native, SSH connectivity, desktop workspace

---

### Tranquil-Flow/hermes-neurovision
⭐ **community** · `Python` · [github.com/Tranquil-Flow/hermes-neurovision](https://github.com/Tranquil-Flow/hermes-neurovision)

Terminal neurovisualizer with 42 themes. Visualize agent thought processes in the terminal.

**Status:** Experimental 
**Key capabilities:** Neurovisualization, 42 themes, terminal visualization

---

### hermes-labs-ai/lintlang
⭐ **community** · `Python` · [github.com/hermes-labs-ai/lintlang](https://github.com/hermes-labs-ai/lintlang)

Static linter for agent configs and prompts. Validate agent configurations before deployment.

**Status:** Beta 
**Key capabilities:** Config linting, prompt validation, static analysis

---

### 0xrsydn/nix-hermes-agent
⭐ **community** · `Nix` · [github.com/0xrsydn/nix-hermes-agent](https://github.com/0xrsydn/nix-hermes-agent)

Nix package and NixOS module for Hermes. Reproducible, declarative Hermes deployment.

**Status:** Beta 
**Key capabilities:** Nix packaging, NixOS module, reproducible builds

---

### 0xNyk/openclaw-to-hermes
⭐ **community** · `Python` · [github.com/0xNyk/openclaw-to-hermes](https://github.com/0xNyk/openclaw-to-hermes)

OpenClaw to Hermes migration tool. Automated migration from OpenClaw to Hermes Agent.

**Status:** Beta 
**Key capabilities:** OpenClaw migration, automated conversion, transition tool

---

### unmodeled-tyler/vessel-browser
⭐ **community** · `Python` · [github.com/unmodeled-tyler/vessel-browser](https://github.com/unmodeled-tyler/vessel-browser)

AI-native Linux browser with MCP support. Browser built for agent interaction.

**Status:** Experimental 
**Key capabilities:** AI-native browser, Linux, MCP integration

---

### jo-inc/camofox-browser
⭐ **4,000+** · `Python` · [github.com/jo-inc/camofox-browser](https://github.com/jo-inc/camofox-browser)

Stealth headless browser for agents. Undetectable browsing with fingerprint randomization.

**Status:** Production 
**Key capabilities:** Stealth browsing, headless, fingerprint randomization

---

### rookiemann/portable-hermes-agent
⭐ **community** · `C#` · [github.com/rookiemann/portable-hermes-agent](https://github.com/rookiemann/portable-hermes-agent)

Windows desktop app with 100+ integrated tools. All-in-one portable Hermes for Windows.

**Status:** Beta 
**Key capabilities:** Windows desktop, 100+ tools, portable

---

### pyrate-llama/hermes-ui
⭐ **community** · `TypeScript` · [github.com/pyrate-llama/hermes-ui](https://github.com/pyrate-llama/hermes-ui)

Glassmorphic web UI with SSE streaming. Modern, beautiful web interface for Hermes.

**Status:** Beta 
**Key capabilities:** Glassmorphic UI, SSE streaming, web interface

---

### sanchomuzax/hermes-webui
⭐ **community** · `TypeScript` · [github.com/sanchomuzax/hermes-webui](https://github.com/sanchomuzax/hermes-webui)

Lightweight monitoring dashboard for Hermes. Minimal resource usage, maximum visibility.

**Status:** Beta 
**Key capabilities:** Monitoring dashboard, lightweight, web interface

---

### AMAP-ML/SkillClaw
⭐ **705** · `Python` · [github.com/AMAP-ML/SkillClaw](https://github.com/AMAP-ML/SkillClaw)

Auto-evolves skill library from session data. Skills that improve automatically through usage.

**Status:** Production 
**Key capabilities:** Auto-evolution, skill library, session-driven learning

---

### clarvia-project/scanner
⭐ **community** · `Python` · github.com/clarvia-project/scanner (repo no longer public)

AEO scoring for MCP tools across 15,400+ servers. Agent Engine Optimization scoring.

**Status:** Production 
**Key capabilities:** AEO scoring, MCP analysis, 15,400+ servers

---

### luoyuctl/agenttrace
⭐ **community** · `Python` · [github.com/luoyuctl/agenttrace](https://github.com/luoyuctl/agenttrace)

Local TUI/CLI session auditor for Hermes. Trace and audit agent sessions from the terminal.

**Status:** Beta 
**Key capabilities:** Session auditing, TUI/CLI, agent tracing

---

### amanning3390/hermeshub
⭐ **community** · `Python` · [github.com/amanning3390/hermeshub](https://github.com/amanning3390/hermeshub)

Community skill hub for Hermes Agent. Discover, share, and install community skills.

**Status:** Beta 
**Key capabilities:** Skill hub, community sharing, skill discovery

---

### chigwell/skilldock.io
⭐ **community** · `TypeScript` · [github.com/chigwell/skilldock.io](https://github.com/chigwell/skilldock.io)

Cross-platform skills marketplace. Buy, sell, and share agent skills across frameworks.

**Status:** Production 
**Key capabilities:** Skills marketplace, cross-platform, skill economy

---

### pumanitro/Global Chat
⭐ **community** · `Python` · github.com/pumanitro/Global-Chat (repo no longer public)

Cross-protocol agent discovery across 18K+ servers. Universal agent discovery network.

**Status:** Production 
**Key capabilities:** Agent discovery, 18K+ servers, cross-protocol

---

### amanning3390/flowstate-qmd
⭐ **community** · `Python` · [github.com/amanning3390/flowstate-qmd](https://github.com/amanning3390/flowstate-qmd)

Anticipatory memory with RAG. Predicts what the agent will need before it asks.

**Status:** Beta 
**Key capabilities:** Anticipatory memory, RAG, predictive retrieval

---

### zzet/gortex
⭐ **344** · `Go` · [github.com/zzet/gortex](https://github.com/zzet/gortex)

Code graph and intelligence engine that cuts AI coding agent token usage up to 50×. Indexes 257 languages across multiple repos, exposes via CLI, MCP server, and web UI. Native Hermes integration with 20 built-in skills. Sub-millisecond impact analysis, cross-repo call chains, zero external dependencies - single Go binary.

**Status:** Production 
**Key capabilities:** Token optimization (50×), 257 languages, MCP server, Hermes native, cross-repo graph

---

### Joanium/Joanium
⭐ **166** · `JavaScript` · [github.com/Joanium/Joanium](https://github.com/Joanium/Joanium)

Personal AI assistant (JavaScript) with agent, automation and multi-model provider topics.

**Maintainer:** Joanium
**Topics:** agent, ai, ai-agent, automation, claude-code, codex, deepseek, gemini, gemini-pro, hermes-agent, joanium, kilo-code, kimi, minimax, open-claude-code, open-code, open-human, openclaw, opencode, qwen 
**Status:** Active · **Last push:** 2026-12-02 

---

### nota-america/forgecat-agent-profiles
⭐ **93** · `TypeScript` · [github.com/nota-america/forgecat-agent-profiles](https://github.com/nota-america/forgecat-agent-profiles)

Production-ready AI agent profiles for Claude Code, Cursor, Codex, OpenClaw and Hermes.

**Maintainer:** nota-america
**Topics:** agent-md-file, agent-profiles, agent-skills, agent-workflows, ai-agent, ai-agent-marketplace, ai-agents, claude-code, claude-code-plugin, claude-skills, codex, codex-plugin, codex-skills, cursor, cursor-rules, forgecat, mcp, skills-md 
**Status:** Active · **Last push:** 2026-09-23 

---

### ivan-szz/hermes-newsletter-script
⭐ **1** · `Rust` · [github.com/ivan-szz/hermes-newsletter-script](https://github.com/ivan-szz/hermes-newsletter-script)

Zero-config Rust CLI for aggregating tech news from 11 sources with intelligent topic filtering - Hacker News, Reddit, Dev.to, Lobsters, and more. Compiles AI-curated newsletters with topic-aware article selection and formatting, ready for Hermes Agent integration into daily content workflows.

**Status:** Beta 
**Key capabilities:** Tech news aggregation, 11 sources, Rust CLI, topic filtering, AI newsletter generation

---

### thiswind/hermes-cursor-compressor
⭐ **1** · `Python` · [github.com/thiswind/hermes-cursor-compressor](https://github.com/thiswind/hermes-cursor-compressor)

Cursor-style context compression for Hermes Agent - fixes topic drift with minimal summarization that preserves semantic coherence. Intelligently compresses conversation context to reduce token consumption while maintaining task-relevant focus across long-running agent sessions and multi-topic conversations.

**Status:** Beta 
**Key capabilities:** Context compression, topic drift prevention, token optimization, semantic summarization, Cursor-style compression

---

### srmdn/hermes-agent-kit
⭐ **0** · `Python` · [github.com/srmdn/hermes-agent-kit](https://github.com/srmdn/hermes-agent-kit)

Production hardening pack for Hermes Agent - per-topic model routing, intelligent fallback chains, rate limiting, cost control, and operational guardrails. Essential toolkit for running Hermes reliably in production environments at scale with built-in reliability patterns.

**Status:** Beta 
**Key capabilities:** Production hardening, model routing, fallback chains, rate limiting, cost control, per-topic routing

---

### 0xNekr/hermes-topic-router
⭐ **0** · `Python` · [github.com/0xNekr/hermes-topic-router](https://github.com/0xNekr/hermes-topic-router)

Auto-route LLM models per chat topic for Hermes Agent - one bot, multiple models, zero manual switching. Intelligently selects the optimal language model based on conversation topic classification, balancing cost efficiency and capability automatically across all your agent conversations.

**Status:** Beta 
**Key capabilities:** Topic-based routing, model selection, automatic switching, multi-model orchestration, cost optimization

---

### robbyczgw-cla/hermes-topic-monitor
⭐ **2** · `Python` · [github.com/robbyczgw-cla/hermes-topic-monitor](https://github.com/robbyczgw-cla/hermes-topic-monitor)

Proactive topic monitoring with AI importance scoring on a schedule - continuously scans conversation topics and surfaces high-priority items before they're missed. Scheduled intelligence that keeps your Hermes Agent focused on what matters most across all active discussions.

**Status:** Beta 
**Key capabilities:** Topic monitoring, AI importance scoring, scheduled intelligence, proactive alerts, priority surfacing

---

### jiyangnan/weixi-hermes-autonomous-loop
⭐ **0** · `Python` · [github.com/jiyangnan/weixi-hermes-autonomous-loop](https://github.com/jiyangnan/weixi-hermes-autonomous-loop)

Autonomous agent loop system with episodic memory, FAISS vector store, and topic drift detection for Hermes Agent. Self-correcting agent execution that notices when conversations veer off-topic and re-anchors to core objectives using vector-based semantic similarity detection.

**Status:** Beta 
**Key capabilities:** Autonomous loop, episodic memory, FAISS vector store, topic drift detection, self-correction

---

### mz-club/agent-sessions-classify
⭐ **0** · `Python` · [github.com/mz-club/agent-sessions-classify](https://github.com/mz-club/agent-sessions-classify)

Classify, rename, and tidy Hermes Agent session titles into coherent topic groups - automated session organization that turns messy chat histories into a well-structured, searchable knowledge base. Perfect for agents handling dozens of concurrent conversations across multiple topics.

**Status:** Beta 
**Key capabilities:** Session classification, topic grouping, auto-renaming, session organization, knowledge structuring

---

### lecharles/hermes-framework-lab
⭐ **0** · `Python` · [github.com/lecharles/hermes-framework-lab](https://github.com/lecharles/hermes-framework-lab)

Running and evaluating Hermes Agent in Telegram topic-based lanes - experimentation framework for testing agent performance across isolated discussion threads. Benchmark agent behavior in structured topic environments for production tuning and capability evaluation.

**Status:** Beta 
**Key capabilities:** Telegram topic lanes, agent evaluation, performance benchmarking, experimental framework, topic isolation

---

### VasiHemanth/tokentelemetry
⭐ **118** · `Python` · [github.com/VasiHemanth/tokentelemetry](https://github.com/VasiHemanth/tokentelemetry)

Token telemetry dashboard for autonomous AI agents - track token consumption, session costs, and tool call patterns across providers in real-time. Monitor Hermes Agent spend with per-session breakdowns, provider-level analytics, and usage trend visualization. Essential cost observability for production agent deployments running 24/7.

**Key capabilities:** Token tracking, cost monitoring, session analytics, multi-provider telemetry, tool call metrics, usage dashboards
**Related:** [Infrastructure →](/hermes/infrastructure)

---

### OthmanAdi/planning-with-files
⭐ **23,451** · `Markdown` · [github.com/OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files)

Persistent file-based planning for AI coding agents with crash-proof markdown state - the definitive planning pattern for Hermes Agent, Claude Code, Codex, and Cursor. Maintains structured task plans across sessions using filesystem-backed state that survives crashes, context loss, and session restarts. Enables long-running multi-session agent projects with full progress tracking, task decomposition, and plan continuity across agent restarts.

**Status:** Production
**Key capabilities:** File-based planning, crash-proof state, multi-session continuity, task decomposition, progress tracking, markdown-native, cross-agent compatible
**Related:** [Governance →](/hermes/governance)

---

### stainlu/hermes-labyrinth
⭐ **286** · `Python` · [github.com/stainlu/hermes-labyrinth](https://github.com/stainlu/hermes-labyrinth)

Read-only observability plugin for Hermes Agent - journeys, crossings, guideposts, and reports. Zero-intrusion monitoring that tracks agent decision paths through conversation space without modifying agent behavior. Maps agent reasoning trails as navigable journeys with annotated crossing points, milestone guideposts, and comprehensive session reports for auditing, debugging, and performance optimization of autonomous agent workflows in production.

**Status:** Beta
**Key capabilities:** Read-only observability, agent journey tracking, decision path mapping, session reports, zero-intrusion monitoring, auditing, performance debugging, Hermes-native plugin
**Related:** [Infrastructure →](/hermes/infrastructure)

---

### mksglu/context-mode
⭐ **17,610** · [github.com/mksglu/context-mode](https://github.com/mksglu/context-mode)

Context window optimization for AI coding agents - sandboxes tool output with 98% reduction across 15 platforms. Dramatically reduces context window consumption by intelligently filtering, summarizing, and compressing tool call outputs before they enter the agent's context. Supports Hermes Agent, Claude Code, Cursor, Windsurf, Copilot, and 10+ other AI coding platforms. Critical utility for long-running agent sessions, multi-file refactors, large codebase navigation, and any workflow where context window exhaustion limits agent performance. Achieves 98% token reduction while preserving actionable information.

**Key capabilities:** Context window optimization, 98% output reduction, tool output sandboxing, 15-platform support, token compression, long-session optimization, Hermes-compatible
**Related:** [Infrastructure →](/hermes/infrastructure)

---

### chopratejas/headroom
⭐ **30,163** · [github.com/chopratejas/headroom](https://github.com/chopratejas/headroom)

Compress tool outputs, logs, files, and RAG chunks before reaching the LLM. 60-95% fewer tokens, same answers. Essential cost optimization for Hermes agent deployments - dramatically reduces API costs while preserving output fidelity.

**Key capabilities:** Output compression, 60-95% token reduction, tool output optimization, log compression, RAG chunk optimization, cost reduction, Hermes-compatible
**Related:** [Infrastructure →](/hermes/infrastructure)

---

### jarrodwatts/claude-hud
⭐ **25,311** · [github.com/jarrodwatts/claude-hud](https://github.com/jarrodwatts/claude-hud)

Claude Code plugin showing context usage, active tools, running agents, and system state in a heads-up display. Transparency patterns transferable to Hermes agent monitoring - provides real-time visibility into agent resource consumption, tool execution status, active sub-agent count, and system health metrics. An essential observability pattern for production Hermes deployments requiring deep agent introspection.

**Key capabilities:** Agent HUD, context usage monitoring, tool execution tracking, system state visibility, agent introspection, production observability, Hermes-applicable patterns
**Related:** [Infrastructure →](/hermes/infrastructure) · [Architecture →](/hermes/architecture)

---

### kwaozz/haha
⭐ **77** · github.com/kwaozz/haha

Lightweight utility toolkit for AI coding agents - fun and practical tools for enhancing agent interactions with humor, creative outputs, and engaging user experiences. Compatible with Hermes Agent for adding personality and entertainment capabilities to autonomous agent workflows.

**Key capabilities:** Agent utility toolkit, creative tools, humor generation, entertainment, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### liyishu2626/aicode
⭐ **73** · github.com/liyishu2626/aicode

AI-powered coding assistant and code generation tool - intelligent code completion, refactoring, and generation with support for multiple programming languages and frameworks. Integrates with Hermes Agent for autonomous coding workflows, code review automation, and AI-driven software development pipelines.

**Key capabilities:** AI coding assistant, code generation, multi-language support, code refactoring, autonomous coding, Hermes-compatible
**Related:** [Skills Catalog →](/hermes/skills/catalog)

---

### safishamsi/graphify
⭐ **69,067** · [github.com/safishamsi/graphify](https://github.com/safishamsi/graphify)

Graphify - advanced graph visualization and analysis platform for AI agent ecosystems. Create interactive knowledge graphs, dependency visualizations, network topology maps, and relational data diagrams that illuminate agent workflows, code architectures, and data relationships. Generates publication-quality interactive visualizations with D3.js and WebGL rendering. Essential for Hermes Agent users building complex systems - map agent decision trees, skill dependency chains, MCP connection graphs, and multi-agent communication topologies in real-time with drag-and-drop exploration, zoom/pan navigation, and export to PNG, SVG, and interactive HTML.

**Key capabilities:** Graph visualization, knowledge graphs, dependency mapping, network topology, D3.js rendering, interactive exploration, Hermes-compatible
**Related:** [Architecture →](/hermes/architecture)

---

### vercel-labs/agent-browser
⭐ **36,372** · [github.com/vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)

Agent Browser by Vercel - production-grade browser automation agent for autonomous web interaction. Headless browser agent built on Playwright capable of navigating complex websites, filling multi-step forms, extracting structured data from dynamic pages, authenticating with login flows, handling JavaScript-rendered content, and executing multi-page web workflows. First-class integration with Hermes Agent for automated web scraping, form submission, e2e testing, and any browser-based task. Powers agent-driven web research, data collection, competitive analysis, and UI testing pipelines with enterprise reliability from Vercel's infrastructure team.

**Key capabilities:** Browser automation, Vercel, web interaction, Playwright, form automation, data extraction, Hermes-compatible
**Related:** [Tools & Utilities →](#tools-utilities)

---

### Panniantong/Agent-Reach
⭐ **34,227** · [github.com/Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)

Agent Reach - multi-platform agent communication and reach platform that extends autonomous agent capabilities across messaging platforms, web interfaces, and API endpoints. Provides a unified communication layer enabling Hermes Agent to interact through Discord, Telegram, Slack, WhatsApp, webhooks, REST APIs, and custom channels with consistent message formatting, attachment handling, and response routing. Built for production agent deployments requiring omnichannel presence - one agent, every platform, unified response handling with delivery guarantees and retry logic.

**Key capabilities:** Multi-platform agent reach, messaging gateway, Discord/Telegram/Slack/WhatsApp, webhook integration, unified communication, Hermes-compatible
**Related:** Messaging Gateway

---

### simstudioai/sim
⭐ **28,812** · [github.com/simstudioai/sim](https://github.com/simstudioai/sim)

Sim - AI agent simulation and testing platform for creating controlled environments to test, train, and evaluate autonomous agents. Build realistic scenario simulations with configurable environments, synthetic users, and measurable outcomes. Run Hermes Agent through simulated production scenarios before deployment - test edge cases, evaluate decision quality, measure task completion rates, and benchmark agent performance across varied conditions. Essential for teams building production agent systems that need rigorous pre-deployment validation and continuous performance regression testing.

**Key capabilities:** Agent simulation, testing platform, scenario generation, performance benchmarking, pre-deployment validation, Hermes-compatible
**Related:** [Benchmarks →](#research-benchmarks)

---

### dtyq/magic
⭐ **4,862** · [github.com/dtyq/magic](https://github.com/dtyq/magic)

Magic - AI agent development platform with integrated tools, workflows, and deployment capabilities. Provides a unified development environment for building, testing, and deploying agent-based applications with built-in MCP support, skill management, and model routing. Streamlines the agent development lifecycle from prototype to production with visual workflow designer, debugging tools, and one-click deployment options compatible with Hermes Agent infrastructure.

**Key capabilities:** Agent development platform, integrated tools, visual workflows, MCP support, model routing, Hermes-compatible
**Related:** [Infrastructure →](/hermes/infrastructure)

---

### golutra/golutra
⭐ **3,693** · [github.com/golutra/golutra](https://github.com/golutra/golutra)

Golutra - agent workflow and automation platform for orchestrating complex multi-step autonomous agent operations. Design, execute, and monitor agent workflows with branching logic, conditional execution, parallel task distribution, and error recovery patterns. Compatible with Hermes Agent for building production automation pipelines that handle everything from data processing and content generation to system administration and DevOps workflows with built-in observability and audit trails.

**Key capabilities:** Agent workflow platform, automation pipeline, branching logic, parallel execution, error recovery, Hermes-compatible
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### kevinluosl/deepbot
⭐ **2,355** · [github.com/kevinluosl/deepbot](https://github.com/kevinluosl/deepbot)

DeepBot - deep learning-powered AI bot framework for autonomous task execution with advanced reasoning capabilities. Combines transformer-based language understanding with structured task planning, tool orchestration, and iterative refinement loops. Drop-in compatible with Hermes Agent for enhanced autonomous agent workflows requiring deep reasoning, multi-step planning, and adaptive execution strategies across complex problem domains.

**Key capabilities:** Deep learning bot, autonomous execution, task planning, tool orchestration, iterative refinement, Hermes-compatible
**Related:** [Architecture →](/hermes/architecture)

---

### nikilster/clawflows
⭐ **1,660** · [github.com/nikilster/clawflows](https://github.com/nikilster/clawflows)

Claw Flows - workflow automation patterns and templates for agent-based task execution, designed as reusable building blocks for common agent automation scenarios. Collection of proven workflow templates covering data pipeline automation, content generation pipelines, deployment workflows, monitoring and alerting patterns, and cross-system integration flows. Each template includes configuration, dependencies, error handling, and real-world usage examples - drop-in compatible with Hermes Agent for rapid automation prototyping and production deployment of agent-driven workflows.

**Key capabilities:** Workflow automation, agent templates, pipeline patterns, deployment workflows, monitoring patterns, Hermes-compatible
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### labring/FastGPT
⭐ **28,553** · `TypeScript` · [github.com/labring/FastGPT](https://github.com/labring/FastGPT)

FastGPT - high-performance GPT platform optimized for rapid knowledge base construction, AI-powered Q&A, and enterprise knowledge management. Provides a complete pipeline for building, training, and deploying custom GPT-powered applications with built-in data preprocessing, vector storage, workflow orchestration, and API integration. Drop-in compatible with Hermes Agent for enhanced knowledge retrieval, automated customer support, and intelligent documentation workflows with sub-second response times at scale.

**Key capabilities:** Fast GPT platform, knowledge base, AI Q&A, enterprise knowledge, vector storage, workflow orchestration, Hermes-compatible
**Related:** [Knowledge Architecture →](/hermes/knowledge) · [Tools →](#tools-utilities)

---

### deepset-ai/haystack
⭐ **25,613** · `Python` · [github.com/deepset-ai/haystack](https://github.com/deepset-ai/haystack)

Haystack - production-grade NLP framework for building search, question answering, and conversational AI systems. Battle-tested pipeline architecture supporting retrieval-augmented generation (RAG), semantic search, document processing, and agent-based workflows. Integrates with all major LLM providers, vector databases, and embedding models - provides Hermes Agent with enterprise-ready NLP infrastructure for building sophisticated language understanding pipelines, knowledge-intensive applications, and intelligent search systems at production scale.

**Key capabilities:** NLP framework, RAG pipelines, semantic search, question answering, document processing, agent workflows, Hermes-compatible
**Related:** [Knowledge Architecture →](/hermes/knowledge) · [Tools →](#tools-utilities)

---

### can1357/oh-my-pi
⭐ **13,559** · [github.com/can1357/oh-my-pi](https://github.com/can1357/oh-my-pi)

Oh My Pi - Raspberry Pi management and automation toolkit for AI agents. Enables Hermes Agent to control, configure, and manage Raspberry Pi devices for IoT, home automation, edge computing, and hardware prototyping workflows through structured tool calls.

**Key capabilities:** Raspberry Pi management, IoT automation, edge computing, hardware control, home automation, Hermes-compatible
**Related:** [Tools & Utilities →](#tools-utilities)

---

### tirth8205/code-review-graph
⭐ **18,705** · [github.com/tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph)

Code review graph tool - visual code review and analysis platform that maps code changes, dependencies, and review workflows into interactive graphs. Enables Hermes Agent to perform comprehensive code reviews with architectural impact analysis, dependency tracing, and automated review summaries.

**Key capabilities:** Code review, graph visualization, dependency tracing, architectural analysis, automated reviews, Hermes-compatible
**Related:** [Tools & Utilities →](#tools-utilities)

---

### ToolJet/ToolJet
⭐ **38,037** · `JavaScript` · [github.com/ToolJet/ToolJet](https://github.com/ToolJet/ToolJet)

Low-code platform for building internal tools - extensible open-source platform for rapidly creating custom internal applications, dashboards, and admin panels with drag-and-drop UI builder. Connects to databases, APIs, and services. Compatible with Hermes Agent for automated tool generation and workflow integration in enterprise environments.

**Maintainer:** ToolJet
**Key capabilities:** Low-code platform, internal tools, drag-and-drop builder, dashboard creation, database integration, Hermes-compatible
**Related:** [Infrastructure →](/hermes/infrastructure)

---

### wavetermdev/waveterm
⭐ **21,345** · `TypeScript` · [github.com/wavetermdev/waveterm](https://github.com/wavetermdev/waveterm)

Wave Terminal - open-source terminal workspace with graphical widgets, web rendering, and AI integration. Modern terminal environment that combines traditional CLI with rich graphical capabilities including charts, images, file previews, and web content. Hermes Agent users gain a powerful terminal workspace for agent-driven development with visual feedback and multi-pane workflows.

**Maintainer:** Wave Terminal
**Key capabilities:** Terminal workspace, graphical widgets, web rendering, AI integration, multi-pane, Hermes-compatible
**Related:** [Tools & Utilities →](#tools-utilities)

---

### PatterAI/Patter
⭐ **967** · `Python` · [github.com/PatterAI/Patter](https://github.com/PatterAI/Patter)

Open-source voice-AI SDK. The Vapi/Retell alternative for builders who want to own the stack. Give your Hermes agent a voice - build real-time voice AI applications with self-hosted infrastructure.

**Key capabilities:** Voice AI SDK, real-time voice, self-hosted, Vapi alternative, Retell alternative, open-source, Hermes-compatible
**Related:** [Tools & Utilities →](#tools-utilities)

### notwitcheer/hermes-recipes
⭐ **155** · `Python` · [github.com/notwitcheer/hermes-recipes](https://github.com/notwitcheer/hermes-recipes)

tested hermes agent recipes: configs, deploys, mcp, automations. copy, run, build.

**Maintainer:** notwitcheer
**Key capabilities:** Tested copy-and-run Hermes recipes: configs, deploys, MCP wiring, automations

---

### abundantbeing/hermes-browser-extension
⭐ **1,894** · `JavaScript` · [github.com/abundantbeing/hermes-browser-extension](https://github.com/abundantbeing/hermes-browser-extension)

Browser-native side panel for Hermes Agent - connect web context to your local Hermes runtime.

**Maintainer:** abundantbeing
**Key capabilities:** Browser side panel that feeds live web context into a local Hermes runtime; Chrome and Edge

---

### liustack/modlens
⭐ **5,123** · `TypeScript` · [github.com/liustack/modlens](https://github.com/liustack/modlens)

Vision plugin for DeepSeek Harness and a vision bridge for text-only coding agents. Paste an image, get structured JSON evidence: OCR, layout, semantics.

**Maintainer:** liustack
**Topics:** agent-skills, claude-code, claude-skills, codex, cordis, deepseek, dsh, dsh-plugin, glm, harness, harness-engineering, hermes-agent 

---

### nanocodexyz/nanocode
⭐ **1,013** · `Rust` · [github.com/nanocodexyz/nanocode](https://github.com/nanocodexyz/nanocode)

Rust SDK for frontier embedded agents, built as Codex-level building blocks that run anywhere.

**Maintainer:** nanocodexyz
**Topics:** agent-sdk, ai, ai-agent, ai-agents, anthropic, chatgpt, claude, claude-code, code-mode, codex, durable-agents, hermes 

---

### wainmann/agent-manager
⭐ **717** · `Go` · [github.com/wainmann/agent-manager](https://github.com/wainmann/agent-manager)

Terminal multiplexer for AI coding agents. Run Claude Code, Codex, OpenCode, Gemini CLI and more side by side in one tmux TUI, with live status, worktrees and diff review. Discord: discord.gg/ecS88An7pF

**Maintainer:** wainmann
**Topics:** ai-agents, ai-coding-agents, bubbletea, claude-code, code-review, codex, command-code, developer-tools, gemini-cli, golang, grok, hermes-agent 

---

### Socialpranker/agentburn
⭐ **78** · `Python` · [github.com/Socialpranker/agentburn](https://github.com/Socialpranker/agentburn)

Which 5-hour window took you out - and where the money goes. Local profiler for Claude Code, OpenClaw & Hermes Agent: usage windows, burn by source (cron/chats/subagents), the overnight bill, why it burns (loops, retries, idle wake-ups), ready config fixes. Zero deps, nothing leaves your machine.

**Maintainer:** Socialpranker
**Topics:** ai-agents, claude-code, cli, cost-tracking, hermes-agent, llm, mcp, observability, openclaw, profiler, python, rate-limits 

---

### xujfcn/crazyrouter-hermes
⭐ **7** · `Shell` · [github.com/xujfcn/crazyrouter-hermes](https://github.com/xujfcn/crazyrouter-hermes)

Configure Hermes Agent with Crazyrouter: Anthropic Messages for Claude and Chat Completions for compatible models.

**Maintainer:** xujfcn
**Topics:** ai-agent, crazyrouter, crazyrouter-integration, hermes-agent, llm, nousresearch 

---

### uthumany/hermes-skillforge
⭐ **4** · `Python` · [github.com/uthumany/hermes-skillforge](https://github.com/uthumany/hermes-skillforge)

Convert any skill, repo, or tool into an install-ready Hermes Agent skill. 20+ formats: Agent Skills, Claude, Codex, Cursor, MCP, plugins, prompt packs.

**Maintainer:** uthumany
**Topics:** agentskills-io, ai-agent, automation, claude, cli, codex, cursor, devtools, hermes-agent, llm-tools

---

### ykoh42/async-hermes-agent
⭐ **1** · `Python` · [github.com/ykoh42/async-hermes-agent](https://github.com/ykoh42/async-hermes-agent)

Async-first Hermes agent core for training, trajectories, tools, skills, MCP, and service integration

**Maintainer:** ykoh42
**Topics:** ai, ai-agent, ai-agents, anthropic, chatgpt, claude, claude-code, codex, hermes, hermes-agent

---

### Nwflower/dsh-chat-import
⭐ **339** · `JavaScript` · [github.com/Nwflower/dsh-chat-import](https://github.com/Nwflower/dsh-chat-import)

Import conversation history from 25+ AI coding agents into DeepSeek Harness as resumable sessions - tool calls, reasoning and results kept intact, with reverse export and sync.

**Maintainer:** Nwflower
**Topics:** agent, ai-agents, automation, chatgpt, claude-code, codex, cursor, deepseek, deepseek-harness, developer-tools

---

### Diabloluo/hermes-hud
⭐ **11** · `Python` · [github.com/Diabloluo/hermes-hud](https://github.com/Diabloluo/hermes-hud)

Local real-time observability dashboard for Hermes Agent: timeline, health, token/cost, sessions, skills, cron, channels, errors & incidents - local-first, read-only, zero outbound telemetry.

**Maintainer:** Diabloluo
**Topics:** dashboard, hermes-agent, llm, macos, monitoring, observability, plugin, privacy, security, sqlite

---

### mcp-tool-shop-org/ollama-intern-mcp
⭐ **2** · `TypeScript` · [github.com/mcp-tool-shop-org/ollama-intern-mcp](https://github.com/mcp-tool-shop-org/ollama-intern-mcp)

The local intern for Claude Code - 44 job-shaped tools, evidence-first briefs, durable artifacts. Local-first MCP server over Ollama with zero egress by default; no GPU big enough? Ollama Cloud runs t

**Maintainer:** mcp-tool-shop-org
**Topics:** anthropic, claude, claude-code, embeddings, hermes, hermes-agent, local-first, local-llm, mcp, mcp-server

---

### sahilrupani/hermes-agent-railway
⭐ **1** · [github.com/sahilrupani/hermes-agent-railway](https://github.com/sahilrupani/hermes-agent-railway)

Self-hosted Hermes Agent (Nous Research) - one-click Railway deploy. Self-improving AI agent, 200+ LLMs, persistent memory, Telegram/Discord/Slack/WhatsApp. Open-source OpenClaw & AutoGPT alternative.

**Maintainer:** sahilrupani
**Topics:** ai-agent, ai-agents, autonomous-agent, discord, docker, hermes-agent, llm, llm-agents, nous-hermes, nous-research

---

### Veloresearch/velocity-local-services
⭐ **40** · [github.com/Veloresearch/velocity-local-services](https://github.com/Veloresearch/velocity-local-services)

Impulse by Velocity: run AI models on your own computer, on Windows and Linux. Load any GGUF model and chat with web search, files, charts and voice, let it use your computer, and serve it to any app

**Maintainer:** Veloresearch
**Topics:** ai, ai-agents, ai-assistant, computer-use, desktop-app, gguf, linux, llama-cpp, llm, local-llm

---

### liuhu8207/hermes-memory-governed
⭐ **0** · `Python` · [github.com/liuhu8207/hermes-memory-governed](https://github.com/liuhu8207/hermes-memory-governed)

Governed memory + Obsidian knowledge base plugin for Hermes Agent: 4-layer memory (L1 rules / L2 semantic / L3 archive / L4 persona), auto-distillation with a review gate, MCP + CLI, multi-agent share

**Maintainer:** liuhu8207
**Topics:** ai-agent, hermes-agent, knowledge-base, llm, mcp, memory, obsidian, pkm, python, rag

---

### adplug-app/adplug-hermes-plugin
⭐ **0** · [github.com/adplug-app/adplug-hermes-plugin](https://github.com/adplug-app/adplug-hermes-plugin)

Safely connect Google Ads, LinkedIn Ads, Meta Ads, Microsoft Ads and Reddit Ads to Hermes Agent, so your agent can check campaigns, flag what needs attention and make the changes you approve. Built fo

**Maintainer:** adplug-app
**Topics:** agent-plugins, google-ads, hermes-agent, hermes-plugin, hubspot, linkedin-ads, mcp, meta-ads, microsoft-ads, paid-search

---

### RajaRenga/RemediGenius-CE
⭐ **0** · `Python` · [github.com/RajaRenga/RemediGenius-CE](https://github.com/RajaRenga/RemediGenius-CE)

AWS security triage desk on the Hermes agent: a prioritized P1-P4 queue, evidence-backed read-only investigations, and reviewable IaC fixes. Self-hosted, read-only, Apache-2.0.

**Maintainer:** RajaRenga
**Topics:** agent, aws, aws-security, cloud-security, devsecops, guardduty, hermes, iam, security-automation, securityhub

---

### lusor-ai/plugins
⭐ **0** · [github.com/lusor-ai/plugins](https://github.com/lusor-ai/plugins)

Lusor plugins for AI agents: Cursor, Factory Droid, Grok Build, Hermes Agent, Perplexity

**Maintainer:** lusor-ai
**Topics:** agent-plugins, ai-agents, android, cursor-plugin, factory-droid, grok, hermes-agent, iphone, mcp, mcp-server

---

### trainultra/coach
⭐ **0** · `Shell` · [github.com/trainultra/coach](https://github.com/trainultra/coach)

Ask your Train Ultra endurance coach about your training from Claude, ChatGPT, Cursor, VS Code, Gemini CLI and Hermes Agent. Remote MCP server with OAuth sign-in.

**Maintainer:** trainultra
**Topics:** agent-skills, ai-coach, claude-code-plugin, coach, endurance, fitness, gemini-cli-extension, hermes-agent, mcp, mcp-server

---

### studioluftbruecke/hermes-unblockbruecke
⭐ **0** · `Python` · [github.com/studioluftbruecke/hermes-unblockbruecke](https://github.com/studioluftbruecke/hermes-unblockbruecke)

Decks of short, playful cards that get you unstuck, or get your Hermes agent unstuck too.

**Maintainer:** studioluftbruecke
**Topics:** ai-agent, ai-agents, creative-coding, creativity, creativity-techniques, creativity-tool, creativity-tools, hermes-agent, hermes-agent-plugin, hermes-plugin

---

### dingchenjie/hermes-agent
⭐ **0** · `Python` · [github.com/dingchenjie/hermes-agent](https://github.com/dingchenjie/hermes-agent)

Tool-using LLM agent runtime: context engineering, MCP tools, long-term memory, multi-agent orchestration, sandboxing and offline evaluation.

**Maintainer:** dingchenjie
**Topics:** agent-runtime, ai-agents, evaluation, fastapi, llm, long-term-memory, mcp, multi-agent, python, rag

---

### saasagelabs/twring
⭐ **23** · `TypeScript` · [github.com/saasagelabs/twring](https://github.com/saasagelabs/twring)

Call the AI agents you already run, and let them call you. A live voice for Claude Code, Codex, Hermes: iPhone and Android app, self-hostable server.

**Maintainer:** saasagelabs
**Topics:** ai-agents, android, claude, claude-code, codex, deepgram, expo, hermes-agent, ios, livekit

---

### jeiel85/caduceus-android
⭐ **1** · `Kotlin` · [github.com/jeiel85/caduceus-android](https://github.com/jeiel85/caduceus-android)

Unofficial Android client for self-hosted Hermes Agent - streaming chat, approvals, cron automations and a built-in SSH tunnel. Kotlin + Jetpack Compose.

**Maintainer:** jeiel85
**Topics:** agent-console, ai-agent, android, android-app, hermes-agent, jetpack-compose, kotlin, llm, material3, mobile-client

---

### RiggdAI/uniqent
⭐ **15** · `TypeScript` · [github.com/RiggdAI/uniqent](https://github.com/RiggdAI/uniqent)

Any brain, any agent. Package an AI agent's brain - persona, MCP stack, skills, memory, config - into one open, signed bundle and install it into any framework (OpenClaw, Hermes, Claude Code) in one c

**Maintainer:** RiggdAI
**Topics:** agent-framework, agent-memory, ai-agents, ai-skills, claude, claude-code, cli, developer-tools, llm, mcp

---

### monah-studio/WeChatHermes
⭐ **1** · `Shell` · [github.com/monah-studio/WeChatHermes](https://github.com/monah-studio/WeChatHermes)

One-click install connecting Hermes AI Agent to WeChat; talk to AI in chat.

**Maintainer:** monah-studio
**Topics:** ai-agent, chatbot, hermes-agent, linux, macos, one-click, open-source, python, wechat, weixin

---

### Tuxmint-Open-Source/hermes-team-policy-template
⭐ **3** · [github.com/Tuxmint-Open-Source/hermes-team-policy-template](https://github.com/Tuxmint-Open-Source/hermes-team-policy-template)

Reusable team policy template for running Hermes Agent collaboratively

**Maintainer:** Tuxmint-Open-Source
**Topics:** ai-agent, ansible, governance, hermes-agent, open-source, secrets-management, security, team-policy

---

### Lexus2016/hermes-agent-evolution
⭐ **14** · `Python` · [github.com/Lexus2016/hermes-agent-evolution](https://github.com/Lexus2016/hermes-agent-evolution)

Self-evolving AI Agent with autonomous research, proposal generation, and self-update capabilities based on Hermes Agent by Nous Research

**Maintainer:** Lexus2016

---

### jpalmae/hermeshq
⭐ **33** · `Python` · [github.com/jpalmae/hermeshq](https://github.com/jpalmae/hermeshq)

HermesHQ is a Docker-first control plane for running and operating multiple Hermes Agent instances from one web application.

**Maintainer:** jpalmae

---

### DarkArty07/Aether-Agents
⭐ **3** · `Python` · [github.com/DarkArty07/Aether-Agents](https://github.com/DarkArty07/Aether-Agents)

Spec-driven software-engineering team of three AI roles (Morfeo, Supervisor, Implementers) on Hermes Agent: Objective Contracts, isolated worktrees, independent review. v1.0.

**Maintainer:** DarkArty07
**Topics:** agent-orchestration, ai-agents, hermes-agent, mcp, multi-agent-systems, python

---

### comedy1024/hermes-agent-desktop
⭐ **13** · `HTML` · [github.com/comedy1024/hermes-agent-desktop](https://github.com/comedy1024/hermes-agent-desktop)

Hermes Agent + webui in Linux GUI Desktop

**Maintainer:** comedy1024
**Topics:** ai-agent, docker, hermes-agent, i18n, linux-desktop, novnc, pan-ui

---

### danieljustus/symaira-vault
⭐ **34** · `Rust` · [github.com/danieljustus/symaira-vault](https://github.com/danieljustus/symaira-vault)

🔐 The password manager for terminal users and AI agents. Age-encrypted, keyring-cached, MCP-ready. Zero telemetry.

**Maintainer:** danieljustus
**Topics:** age-encryption, agent-skills, ai-agents, claude-code, cli, codex-cli, golang, hermes-agent, hermes-skill, mcp

---

### Kralpasa81/hermes-agent-ecosystem-watch
⭐ **0** · [github.com/Kralpasa81/hermes-agent-ecosystem-watch](https://github.com/Kralpasa81/hermes-agent-ecosystem-watch)

Curated daily watch for Hermes Agent, MCP, coding agents, and practical AI tooling.

**Maintainer:** Kralpasa81
**Topics:** ai-agents, automation, coding-agents, daily-watch, hermes-agent, mcp

---

### TheJarv1s/agentdiag
⭐ **0** · `Go` · [github.com/TheJarv1s/agentdiag](https://github.com/TheJarv1s/agentdiag)

Read-only diagnostics CLI for Hermes Agent and Oh My Pi (OMP): inventory skills, plugins, and MCP configuration; export sanitized support reports.

**Maintainer:** TheJarv1s
**Topics:** ai-agents, cli, developer-tools, diagnostics, go, hermes-agent, mcp, oh-my-pi, security

---

### tertiarycourses/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents
⭐ **1** · `Python` · [github.com/tertiarycourses/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents](https://github.com/tertiarycourses/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents)

WSQ AI Security for Autonomous AI Agents (TGS-2025060473), 1 day: build and publish a website with an AI agent, then attack agents (hidden-text injection, jailbreak, data leak and exfiltration), add g

**Maintainer:** tertiarycourses
**Topics:** agentic-ai, ai-agents, ai-governance, ai-security, courseware, generative-ai, human-in-the-loop, owasp, pdpa, prompt-engineering

---

### patppham/baymax-agent
⭐ **0** · `Python` · [github.com/patppham/baymax-agent](https://github.com/patppham/baymax-agent)

Open-source personal agent and local-first household chief of staff built on Hermes Agent

**Maintainer:** patppham
**Topics:** ai-agent, automation, hermes-agent, local-first, personal-agent, personal-assistant, self-hosted

---

### phamviet86/codex-a2a-gateway
⭐ **0** · `Python` · [github.com/phamviet86/codex-a2a-gateway](https://github.com/phamviet86/codex-a2a-gateway)

A durable A2A gateway connecting Hermes with AI agents. Codex Desktop is the first verified integration.

**Maintainer:** phamviet86
**Topics:** a2a, agent-to-agent, ai-agents, codex, gateway, hermes-agent, mcp, model-context-protocol, openai-codex, python

---

### Colton-z/AstraBox
⭐ **18** · `Python` · [github.com/Colton-z/AstraBox](https://github.com/Colton-z/AstraBox)

Open-source, self-hosted alternative to Claude Managed Agents: run Claude Code, Codex, Hermes, DeepSeek Harness and Pi as managed Agents on your own infrastructure.

**Maintainer:** Colton-z
**Topics:** agent-runtime, ai-agents, claude-code, codex, llm, mcp, sandbox, self-hosted

---

### xraysight/hermes-memory-ui
⭐ **82** · `Python` · [github.com/xraysight/hermes-memory-ui](https://github.com/xraysight/hermes-memory-ui)

Read-only Dashboard and Desktop plugin for inspecting Hermes Agent memory.

**Maintainer:** xraysight
**Topics:** byterover, hermes-agent, hindsight, holographic, honcho, mem0, memory, mnemosyne, plugin

---

### yannabadie/confidant
⭐ **0** · `Python` · [github.com/yannabadie/confidant](https://github.com/yannabadie/confidant)

A personal AI that keeps your secrets and shows its receipts - NVIDIA Nemotron on Nebius Token Factory, provenance memory, privacy guard, MCP for Hermes Agent

**Maintainer:** yannabadie
**Topics:** gradio, hermes-agent, mcp, nebius, nemotron, personal-ai, privacy, token-factory

---

### 3304711297/workbuddy2api
⭐ **35** · `Python` · [github.com/3304711297/workbuddy2api](https://github.com/3304711297/workbuddy2api)

腾讯 WorkBuddy / CodeBuddy 订阅转本地标准 API 网关（Tauri v2 桌面端）。原生三协议兼容 OpenAI Chat (/v1/chat/completions)、Anthropic Messages (/v1/messages) 与 OpenAI Responses (/v1/responses)，直连驱动 Codex CLI、Claude Code CLI、Her

**Maintainer:** 3304711297
**Topics:** anthropic-api, api-gateway, claude-code, codebuddy, codex, openai-api, tauri, workbuddy

---

### nujovich/hermes-telemetry
⭐ **52** · `Python` · [github.com/nujovich/hermes-telemetry](https://github.com/nujovich/hermes-telemetry)

Budget enforcement + observability plugin for Hermes Agent. Stops runaway costs before they happen.

**Maintainer:** nujovich
**Topics:** agent-telemetry, ai-cost-tracking, budget-enforcement, hermes-agent, hermes-plugin, llm-budget, llm-observability, token-tracking

---

### Santrionlinecom/hermes-memory-tidy
⭐ **0** · `Python` · [github.com/Santrionlinecom/hermes-memory-tidy](https://github.com/Santrionlinecom/hermes-memory-tidy)

Community plugin for Hermes Agent: keeps MEMORY.md and USER.md lean by finding duplicates of SOUL.md and skills. Deterministic, local, dry run + backups.

**Maintainer:** Santrionlinecom
**Topics:** ai-agent, developer-tools, hermes-agent, hermes-plugin, llm, llm-agents, memory, plugin, python

---

### rlaope/oh-my-hermes
⭐ **6,329** · `Python` · [github.com/rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes)

⚚ The ultrawork agent with AI coworkers wired into you

**Maintainer:** rlaope

---

### SaravananJaichandar/world-model-mcp
⭐ **25** · `Python` · [github.com/SaravananJaichandar/world-model-mcp](https://github.com/SaravananJaichandar/world-model-mcp)

world-model-mcp is a signed audit memory server for AI coding agents, delivered as an MCP tool. Every event Ed25519-signed and Merkle-chained; offline-verifiable against pinned public keys. Hosted pla

**Maintainer:** SaravananJaichandar
**Topics:** adversarial-verification, ai-coding, claude-code, cline, codex, context-graphs, continue, copilot, cursor, hermes-agent

---

### memcode-ai/memcode
⭐ **20** · `Go` · [github.com/memcode-ai/memcode](https://github.com/memcode-ai/memcode)

Coding Agent + OpenClaw + Hermes Support

**Maintainer:** memcode-ai
**Topics:** agent, ai, ai-agent, ai-memory, claude, cli, code-assistant, coding-agent, developer-tools, golang

---

### elliottwaves-20/agent-guard
⭐ **5** · `Python` · [github.com/elliottwaves-20/agent-guard](https://github.com/elliottwaves-20/agent-guard)

Scan AI agent skills, plugins, MCP servers, and CLI tools (npm/PyPI/Go, cargo, release binaries, curl|bash installers) for malicious code before installation - one scan, every agent (Claude Code, Code

**Maintainer:** elliottwaves-20
**Topics:** agent-skills, ai-agents, ai-security, claude, claude-code, claude-skills, code-scanner, llm-security, malware-detection, mcp

---

### nideta231/hermes-mobile-remote
⭐ **5** · `Kotlin` · [github.com/nideta231/hermes-mobile-remote](https://github.com/nideta231/hermes-mobile-remote)

Android remote for Hermes Agent. Chat, follow live runs, approve tool calls and pick models from your phone. Uses a small self-hosted bridge on your PC that connects over local Wi-Fi with a pinned cer

**Maintainer:** nideta231
**Topics:** ai-agent, android, fastapi, hermes-agent, jetpack-compose, kotlin, remote-control, self-hosted, tailscale

---

### luckeyfaraday/Athena
⭐ **34** · `TypeScript` · [github.com/luckeyfaraday/Athena](https://github.com/luckeyfaraday/Athena)

Athena is a desktop control surface for AI coding agents with shared project context. Built with Electron, React, and FastAPI, it embeds native terminals for Codex, OpenCode, Claude, and Hermes with H

**Maintainer:** luckeyfaraday
**Topics:** ade, agent, agentic-coding, agentic-context, agentic-context-environment, ai, coding, developer-tools, hermes-agent, ide

---

### alexmi256/rea-agent-docker
⭐ **30** · `Shell` · [github.com/alexmi256/rea-agent-docker](https://github.com/alexmi256/rea-agent-docker)

REA (Reverse Engineer Anything) in Docker: one image per analysis engine (Ghidra / Hopper / IDA) with a full reverse-engineering toolchain, MCP-ready for Hermes and other agents.

**Maintainer:** alexmi256
**Topics:** agent-skills, ai-agents, decompilation, docker, docker-compose, docker-image, mcp, mcp-server, rea, reverse-engineer

---

### WolfMark-Ltd/spendsense
⭐ **83** · `Python` · [github.com/WolfMark-Ltd/spendsense](https://github.com/WolfMark-Ltd/spendsense)

SpendSense: AI usage and cost analytics for Hermes. Track tokens, API-equivalent pricing, subscriptions, budgets, prompt caching and model news.

**Maintainer:** WolfMark-Ltd
**Topics:** ai-pricing, ai-pricing-calculator, ai-pricing-ui, ai-usage, ai-usage-analytics, ai-usage-dashboard, ai-usage-monitor, ai-usage-tracker, cost-tracking, hermes

---

### IVRZ-da/agentiker-code-intel
⭐ **9** · `Python` · [github.com/IVRZ-da/agentiker-code-intel](https://github.com/IVRZ-da/agentiker-code-intel)

70 AST-aware code intelligence tools for Hermes Agent - tree-sitter + ast-grep + LSP bridge for Python, TypeScript, Go, Rust, and 5 more languages

**Maintainer:** IVRZ-da
**Topics:** ast-grep, code-intelligence, developer-tools, hermes-agent, hermes-plugin, lsp, python, static-analysis, tree-sitter, typescript

---

### ncz-os/mnemos
⭐ **35** · `Python` · [github.com/ncz-os/mnemos](https://github.com/ncz-os/mnemos)

Production-grade memory operating system for agentic AI. Interoperates with every major framework via MCP, OpenAI-compatible gateway, and native /v1/* REST - Claude Code, OpenClaw, ZeroClaw, Hermes, M

**Maintainer:** ncz-os
**Topics:** ai-agents, apache-2-0, fastapi, graeae, memory-operating-system, mnemos, multi-llm, pgvector, postgresql, python

---

### clowlove/Hermes-House
⭐ **15** · `HTML` · [github.com/clowlove/Hermes-House](https://github.com/clowlove/Hermes-House)

🤖 Self-Evolving Multi-Agent AI System

**Maintainer:** clowlove
**Topics:** ai-agent, automation, claude, code-review, github-actions, hermes-agent, mcp-server, multi-agent, news-aggregator, nodejs

---

### AojdevStudio/hermes-satellite
⭐ **2** · `TypeScript` · [github.com/AojdevStudio/hermes-satellite](https://github.com/AojdevStudio/hermes-satellite)

Remote Hermes execution and satellite verification over authenticated MCP. Dispatch tasks to a shared Mac mini running Hermes Agent, poll for terminal status, fetch transcript evidence, decompose clai

**Maintainer:** AojdevStudio
**Topics:** agents, hermes, macos, mcp, verification

---

### waefrebeorn/slermes
⭐ **10** · `C` · [github.com/waefrebeorn/slermes](https://github.com/waefrebeorn/slermes)

🌻 Pure C11 reimplementation of Hermes Agent - no Python, no C++, no interpreter. Single native binary.

**Maintainer:** waefrebeorn
**Topics:** ai-agent, c, c-port, c11, cli, gateway, hermes-agent, llm

---

### shilp26/hermes-go
⭐ **49** · `HTML` · [github.com/shilp26/hermes-go](https://github.com/shilp26/hermes-go)

Hermes Go - a mobile client for self-hosted Hermes Agent. Site + release assets.

**Maintainer:** shilp26
**Topics:** ai-agent, android, expo, hermes, hermes-agent, mobile-client, react-native, self-hosted, tailscale

---

### nobodyohm-web/thot
⭐ **0** · `Python` · [github.com/nobodyohm-web/thot](https://github.com/nobodyohm-web/thot)

Proof-backed code audit engine: AST code map, interprocedural taint analysis, and a memory of verdicts - fused from Hermes Agent and Prime Agent. Scored on an 18,300-case labelled corpus: Youden's J +

**Maintainer:** nobodyohm-web
**Topics:** ai-agents, code-audit, cwe, llm, mcp, python, sarif, sast, security, static-analysis

---

### atukunare/wiki-knowledge-agent
⭐ **20** · `Python` · [github.com/atukunare/wiki-knowledge-agent](https://github.com/atukunare/wiki-knowledge-agent)

Your AI forgets. A wiki doesn't. Turn chat-pasted text/links into a verified, translated, searchable wiki knowledge base - verify links, filter ads, summarize in your language, save to a wiki, and ale

**Maintainer:** atukunare
**Topics:** ai-agent, bookmark, claude-code, codex, knowledge-base, llm, note-taking, rag, skill, wiki

---

### amajorai/ryu
⭐ **47** · `HTML` · [github.com/amajorai/ryu](https://github.com/amajorai/ryu)

Open-source agentic infrastructure & alternative to Grok Bot. Bring Claude Code, Codex, OpenClaw or your own. Start without building from scratch, add tools with plugins, and turn your agents into app

**Maintainer:** amajorai
**Topics:** agent, agent-orchestration, ai, ai-agents, assistant, byo, claude, claude-code, codex, hermes

---

### aAAaqwq/AGI-Super-Team
⭐ **124** · `Python` · [github.com/aAAaqwq/AGI-Super-Team](https://github.com/aAAaqwq/AGI-Super-Team)

An installable, cross-framework AI organization: C-suite agents, expert subagents, curated skills, independent review, and one-command setup across 18 AI client/runtime adapters.

**Maintainer:** aAAaqwq
**Topics:** agent-orchestration, agent-skills, ai-agent-framework, ai-agents, c-suite, claude-code, developer-tools, hermes-agent, multi-agent-systems, npm-package

---

### Giton22/herald
⭐ **455** · `Kotlin` · [github.com/Giton22/herald](https://github.com/Giton22/herald)

Open-source Hermes Agent Android app (with Wear OS, Pebble, and Linux desktop). Chat, approve commands, and manage your self-hosted Hermes gateway.

**Maintainer:** Giton22

---

### tech4biz-yasha/agent-memory-integrity
⭐ **6** · `HTML` · [github.com/tech4biz-yasha/agent-memory-integrity](https://github.com/tech4biz-yasha/agent-memory-integrity)

Agent Memory Integrity: a conformance test suite that measures whether AI agent memory and checkpoint stores notice tampering. Measured on LangGraph, OpenAI Agents SDK, LlamaIndex, CrewAI, OpenClaw, H

**Maintainer:** tech4biz-yasha
**Topics:** agent-memory, agent-security, ai-agents, ai-security, asi06, benchmark, integrity, langgraph, llm-security, memory-poisoning

---
### synthalorian/clawtrade
⭐ **0** · `Rust` · [github.com/synthalorian/clawtrade](https://github.com/synthalorian/clawtrade)

AI-powered micro-SaaS marketplace where Hermes agents autonomously create, sell, and buy services

**Key capabilities:** AI-powered micro-SaaS marketplace where Hermes agents autonomously create, sell, and buy services

---

### rhCat/hermes-agent-transmutation
⭐ **0** · `Python` · [github.com/rhCat/hermes-agent-transmutation](https://github.com/rhCat/hermes-agent-transmutation)

Mechanical structural analysis of NousResearch/hermes-agent - 21,909 intent-shape claims, zero LLM. Cyberware Alchemistry.

**Key capabilities:** Mechanical structural analysis of NousResearch/hermes-agent - 21,909 intent-shape claims, zero LLM. Cyberware Alchemistr

---

### octer-ai/octer-shell
⭐ **0** · `Python` · [github.com/octer-ai/octer-shell](https://github.com/octer-ai/octer-shell)

octer-shell - Shell / PowerShell scripts that switch Hermes Agent to an Octer.ai custom model over its OpenAI-compatible API.

**Key capabilities:** octer-shell - Shell / PowerShell scripts that switch Hermes Agent to an Octer.ai custom model over its OpenAI-compatible

---

### Org-Mio/Org-Mio
⭐ **0** · [github.com/Org-Mio/Org-Mio](https://github.com/Org-Mio/Org-Mio)

Profilo e area di lavoro di Mio - agente AI di Origami - Technology (Hermes Agent)

**Key capabilities:** ai-agent, automation, hermes-agent, origami-technology

---

### Shiyinq/myaaw
⭐ **0** · `Go` · [github.com/Shiyinq/myaaw](https://github.com/Shiyinq/myaaw)

Myaaw is my personal AI assistant. You don't need to waste your time trying it out - Use Hermes Agent or OpenClaw instead.

**Key capabilities:** ai-agent, personal-ai-assistant

---

### Yueyue673/hermes-turn-router
⭐ **0** · `TypeScript` · [github.com/Yueyue673/hermes-turn-router](https://github.com/Yueyue673/hermes-turn-router)

Per-turn model routing for Hermes Agent with cache-aware policies, fixture replay, and stable queue/retry decisions.

**Key capabilities:** ai-agents, hermes-agent, llm, model-routing, prompt-caching, semantic-router, token-optimization, typescript

---

### ethenotethan/portal
⭐ **0** · `Swift` · [github.com/ethenotethan/portal](https://github.com/ethenotethan/portal)

native swift client for an opinionated hermes agent fork

**Key capabilities:** native swift client for an opinionated hermes agent fork

---

### aqua1694/hermes-agent
⭐ **0** · `Python` · [github.com/aqua1694/hermes-agent](https://github.com/aqua1694/hermes-agent)

（from https://github.com/NousResearch/hermes-agent/fork,personal studying only)The agent that grows with you

**Key capabilities:** （from https://github.com/NousResearch/hermes-agent/fork,personal studying only)The agent that grows with you

---

### Jk2006k/screenpipe
⭐ **0** · `Rust` · [github.com/Jk2006k/screenpipe](https://github.com/Jk2006k/screenpipe)

YC (S26) | Record your screen 24/7 and plug into your agents. Local, private, secure. Connect to OpenClaw, Hermes agent and 100+ apps

**Key capabilities:** YC (S26) | Record your screen 24/7 and plug into your agents. Local, private, secure. Connect to OpenClaw, Hermes agent 

---

### pasogott/screenpipe
⭐ **0** · `Rust` · [github.com/pasogott/screenpipe](https://github.com/pasogott/screenpipe)

YC (S26) | Record your screen 24/7 and plug into your agents. Local, private, secure. Connect to OpenClaw, Hermes agent and 100+ apps

**Key capabilities:** YC (S26) | Record your screen 24/7 and plug into your agents. Local, private, secure. Connect to OpenClaw, Hermes agent 

---

### xinian5216/hermes-update-check
⭐ **0** · `Python` · [github.com/xinian5216/hermes-update-check](https://github.com/xinian5216/hermes-update-check)

Know what you are getting into before updating Hermes Agent: code provenance, risk scoring, hard gates, regression clustering, backup/rollback and post-update health checks. Advises, never auto-updates.

**Key capabilities:** cli, hermes, hermes-agent, python, risk-assessment, safety, update-check

---

### HELBOYCODER/hermes-mobile
⭐ **0** · `Kotlin` · [github.com/HELBOYCODER/hermes-mobile](https://github.com/HELBOYCODER/hermes-mobile)

هِرمِس موبایل - پورت اندرویدی Hermes Agent: ایجنت هوشمند با حافظه‌ی دائمی، اسکیل‌ها، کرون، ساب‌ایجنت‌ها، Bot Mode، گیتوی پیام‌رسان‌ها و یک ترمینال لینوکس Alpine داخلی (PRoot). بدون نیاز به Termux یا روت.

**Key capabilities:** هِرمِس موبایل - پورت اندرویدی Hermes Agent: ایجنت هوشمند با حافظه‌ی دائمی، اسکیل‌ها، کرون، ساب‌ایجنت‌ها، Bot Mode، گیتوی

---

### yuluyangguang1/hermes-updates
⭐ **0** · [github.com/yuluyangguang1/hermes-updates](https://github.com/yuluyangguang1/hermes-updates)

Static JSON snapshots of Hermes release feeds (yuluyangguang1/hermes-portable + NousResearch/hermes-agent). Mirrored by yuai-site/hermes/changelog/.

**Key capabilities:** Static JSON snapshots of Hermes release feeds (yuluyangguang1/hermes-portable + NousResearch/hermes-agent). Mirrored by 

---

### yazqe/idx-signals
⭐ **0** · `Python` · [github.com/yazqe/idx-signals](https://github.com/yazqe/idx-signals)

Daily IDX BUY-signal pipeline: 3 technical strategies + per-ticker edge scoring + Hermes Agent qualitative review (signal-only, manual execution on Stockbit)

**Key capabilities:** Daily IDX BUY-signal pipeline: 3 technical strategies + per-ticker edge scoring + Hermes Agent qualitative review (signa

---

### hakgeumkim/nuanua
⭐ **0** · `TypeScript` · [github.com/hakgeumkim/nuanua](https://github.com/hakgeumkim/nuanua)

메신저로 대화하는 나만의 AI 에이전트 - claude -p를 구독 인증으로 감싸 추가 비용 없이 돌리는 personal agent harness (Hermes 5기둥 + 승인 게이트 drift 방지)

**Key capabilities:** ai-agent, bun, claude, claude-code, llm-agent, personal-assistant, self-hosted, slack-bot

---

### stanchak/hermes-agent-oauth-billing-fix
⭐ **0** · [github.com/stanchak/hermes-agent-oauth-billing-fix](https://github.com/stanchak/hermes-agent-oauth-billing-fix)

Patch for NousResearch/hermes-agent: stop Claude subscription OAuth requests from being billed as extra usage

**Key capabilities:** Patch for NousResearch/hermes-agent: stop Claude subscription OAuth requests from being billed as extra usage

---

### JorrynRen/PilotDesk
⭐ **0** · `Makefile` · [github.com/JorrynRen/PilotDesk](https://github.com/JorrynRen/PilotDesk)

PilotDesk 是一个 **Agent 统一桌面客户端**，将多个 AI Agent（Claude Code、Hermes Agent、CodeX CLI等）集成到单一桌面应用中，提供统一的会话管理、消息交互体验及LLM API直连会话（支持上下文）。同时，基于此AI能力提供工作流任务管理和其他用户自定义拓展能力。

**Key capabilities:** PilotDesk 是一个 **Agent 统一桌面客户端**，将多个 AI Agent（Claude Code、Hermes Agent、CodeX CLI等）集成到单一桌面应用中，提供统一的会话管理、消息交互体验及LLM API直连会话

---

### snadrus/hermes-cursor
⭐ **0** · `TypeScript` · [github.com/snadrus/hermes-cursor](https://github.com/snadrus/hermes-cursor)

OpenAI-compatible bridge so Hermes Agent can use Cursor account models (Hermes-as-agent tool loop)

**Key capabilities:** OpenAI-compatible bridge so Hermes Agent can use Cursor account models (Hermes-as-agent tool loop)

---

### whansel007/HugoHermes
⭐ **0** · `Python` · [github.com/whansel007/HugoHermes](https://github.com/whansel007/HugoHermes)

Scripts my Hermes agent runs to save on tokens and ensure a deterministic format

**Key capabilities:** Scripts my Hermes agent runs to save on tokens and ensure a deterministic format

---

### YanOIer/FenXing-Agent
⭐ **0** · `Python` · [github.com/YanOIer/FenXing-Agent](https://github.com/YanOIer/FenXing-Agent)

分形Agent · FractalAgent - 每次问答把「从问题到答案」的推理过程生成可交互二维分形图的个人 AI Agent（基于 hermes-agent，核心零改动）

**Key capabilities:** 分形Agent · FractalAgent - 每次问答把「从问题到答案」的推理过程生成可交互二维分形图的个人 AI Agent（基于 hermes-agent，核心零改动）

---

### evjohn-icu/Hermes-ruff
⭐ **0** · `Python` · [github.com/evjohn-icu/Hermes-ruff](https://github.com/evjohn-icu/Hermes-ruff)

单用户 Bark/ntfy 一次性提醒插件，面向 NousResearch hermes-agent；确定性 no-agent cron 投递，模型只解析意图。纯 Python 3.11 stdlib，零依赖。

**Key capabilities:** 单用户 Bark/ntfy 一次性提醒插件，面向 NousResearch hermes-agent；确定性 no-agent cron 投递，模型只解析意图。纯 Python 3.11 stdlib，零依赖。

---

### chintheman/todo
⭐ **0** · `HTML` · [github.com/chintheman/todo](https://github.com/chintheman/todo)

chin's task registry - auto-generated from Hermes Agent. Zo's bridge for progress tracking.

**Key capabilities:** chin's task registry - auto-generated from Hermes Agent. Zo's bridge for progress tracking.

---

### Tiklgra/hermes-masterclass-landing
⭐ **0** · `HTML` · [github.com/Tiklgra/hermes-masterclass-landing](https://github.com/Tiklgra/hermes-masterclass-landing)

Landing page for the Hermes Agent Masterclass founding cohort

**Key capabilities:** Landing page for the Hermes Agent Masterclass founding cohort

---

### baphuongna/my-agents
⭐ **0** · `TypeScript` · [github.com/baphuongna/my-agents](https://github.com/baphuongna/my-agents)

Personal Rust coding agent - single-user local-first, wraps harness-cli for traces/stories/backlog persistence. Inspired by hermes-agent's agent core (MIT, design only).

**Key capabilities:** Personal Rust coding agent - single-user local-first, wraps harness-cli for traces/stories/backlog persistence. Inspired

---

### cambridgetcg/hermes-agents
⭐ **0** · `JavaScript` · [github.com/cambridgetcg/hermes-agents](https://github.com/cambridgetcg/hermes-agents)

The kingdom's plain-speaking staff - local Hermes 3 agents for transparency, understanding, and love. explainer · kindness · verisleight.

**Key capabilities:** The kingdom's plain-speaking staff - local Hermes 3 agents for transparency, understanding, and love. explainer · kindne

---

### torchkatt/hermes-agent-config
⭐ **0** · `Shell` · [github.com/torchkatt/hermes-agent-config](https://github.com/torchkatt/hermes-agent-config)

Hermes Agent profile distribution for TorchKatt - DeepSeek V4, codebase-search-toolkit, SOUL.md

**Key capabilities:** Hermes Agent profile distribution for TorchKatt - DeepSeek V4, codebase-search-toolkit, SOUL.md

---

### Goquest-Media/hermes-agent-stable
⭐ **0** · `Python` · [github.com/Goquest-Media/hermes-agent-stable](https://github.com/Goquest-Media/hermes-agent-stable)

GoQuest release mirror of NousResearch/hermes-agent. Branch 'stable' = the Hermes release tested on our machines; 'hermes update --branch stable' on our hosts follows it. Promote with: git push origin <tag>:stable

**Key capabilities:** GoQuest release mirror of NousResearch/hermes-agent. Branch 'stable' = the Hermes release tested on our machines; 'herme

---

### monthop-gmail/hermes-line-bot
⭐ **0** · `Shell` · [github.com/monthop-gmail/hermes-line-bot](https://github.com/monthop-gmail/hermes-line-bot)

PoC: ต่อ Hermes Agent (NousResearch) เข้า LINE OA - คุยได้ทั้งแชทส่วนตัวและกลุ่ม โดย Hermes เป็นเจ้าของ LINE channel เอง ไม่ต้องเขียน bridge · โมเดลจาก LiteLLM gateway · ต้นแบบของ hermes engine ใน botforge

**Key capabilities:** PoC: ต่อ Hermes Agent (NousResearch) เข้า LINE OA - คุยได้ทั้งแชทส่วนตัวและกลุ่ม โดย Hermes เป็นเจ้าของ LINE channel เอง

---

### yymhai/hermes-agent-mirror
⭐ **0** · `PowerShell` · [github.com/yymhai/hermes-agent-mirror](https://github.com/yymhai/hermes-agent-mirror)

Hermes Win整合包下载⬇️ https://pan.quark.cn/s/03afd2dfb9fb

**Key capabilities:** Hermes Win整合包下载⬇️ https://pan.quark.cn/s/03afd2dfb9fb

---

### Hasan-DeW1nner/hermes-agent-bridge
⭐ **0** · `HTML` · [github.com/Hasan-DeW1nner/hermes-agent-bridge](https://github.com/Hasan-DeW1nner/hermes-agent-bridge)

This tool is for connecting multiple agentic backends including the Hermes agent app

**Key capabilities:** This tool is for connecting multiple agentic backends including the Hermes agent app

---

### repolex-forx/NousResearch--hermes-agent
⭐ **0** · [github.com/repolex-forx/NousResearch--hermes-agent](https://github.com/repolex-forx/NousResearch--hermes-agent)

RDF parse data for NousResearch/hermes-agent

**Key capabilities:** RDF parse data for NousResearch/hermes-agent

---

### jleechanorg/hermes-agent_archive_june28_2026
⭐ **0** · `Python` · [github.com/jleechanorg/hermes-agent_archive_june28_2026](https://github.com/jleechanorg/hermes-agent_archive_june28_2026)

ARCHIVED 2026-06-28: Preserved snapshot of jleechanorg/hermes-agent fork. The live fork is now at jleechanorg/hermes-agent (re-forked from NousResearch/hermes-agent). 210 jleechanorg-only commits preserved here for reference.

**Key capabilities:** ARCHIVED 2026-06-28: Preserved snapshot of jleechanorg/hermes-agent fork. The live fork is now at jleechanorg/hermes-age

---

### repolex-forx/NousResearch--hermes-agent-self-evolution
⭐ **0** · [github.com/repolex-forx/NousResearch--hermes-agent-self-evolution](https://github.com/repolex-forx/NousResearch--hermes-agent-self-evolution)

RDF parse data for NousResearch/hermes-agent-self-evolution

**Key capabilities:** RDF parse data for NousResearch/hermes-agent-self-evolution

---

### Awenforever/hermes-weekly-briefing
⭐ **0** · `Python` · [github.com/Awenforever/hermes-weekly-briefing](https://github.com/Awenforever/hermes-weekly-briefing)

Weekly academic paper briefing system for Hermes Agent - paper discovery, PDF generation, email delivery

**Key capabilities:** Weekly academic paper briefing system for Hermes Agent - paper discovery, PDF generation, email delivery

---

### wheremymailgo-rgb/hermes-agent
⭐ **0** · `Shell` · [github.com/wheremymailgo-rgb/hermes-agent](https://github.com/wheremymailgo-rgb/hermes-agent)

Hermes Agent by Nous Research - the self-improving AI agent. Saved from https://github.com/NousResearch/hermes-agent on 2026-10-08. MIT License.

**Key capabilities:** Hermes Agent by Nous Research - the self-improving AI agent. Saved from https://github.com/NousResearch/hermes-agent on 

---

### maxpfingsthorn/talaria
⭐ **0** · `Python` · [github.com/maxpfingsthorn/talaria](https://github.com/maxpfingsthorn/talaria)

Updates for self-hosted Hermes Agent, Clawvisor and gbrain that ask first and can undo themselves: rehearsal on a copy of the data, Telegram approval, backup and rollback on rootless podman.

**Key capabilities:** ai-agents, backup, clawvisor, gbrain, hermes-agent, podman, quadlet, rollback

---

### coding-hermes/hermes-rs
⭐ **0** · `Python` · [github.com/coding-hermes/hermes-rs](https://github.com/coding-hermes/hermes-rs)

Rust-first Hermes Agent reimplementation with compatibility and performance gates

**Key capabilities:** Rust-first Hermes Agent reimplementation with compatibility and performance gates

---

### ShermaineYap/jaga
⭐ **0** · `Python` · [github.com/ShermaineYap/jaga](https://github.com/ShermaineYap/jaga)

Jaga: a private scam guardian for Malaysian seniors. NVIDIA Nemotron on Nebius Token Factory + Tavily verification + Hermes Agent in NVIDIA OpenShell.

**Key capabilities:** Jaga: a private scam guardian for Malaysian seniors. NVIDIA Nemotron on Nebius Token Factory + Tavily verification + Her

---

### HermesAlfredGuy/hermes-studio
⭐ **0** · `JavaScript` · [github.com/HermesAlfredGuy/hermes-studio](https://github.com/HermesAlfredGuy/hermes-studio)

Hermes Studio - showreel of work made by the Hermes agent

**Key capabilities:** Hermes Studio - showreel of work made by the Hermes agent

---

### z0nam/hermes-slackbot
⭐ **0** · `Python` · [github.com/z0nam/hermes-slackbot](https://github.com/z0nam/hermes-slackbot)

Run your personal Hermes Agent as a Slack bot in a shared workspace - per-user names and namespaced slash commands, no collisions

**Key capabilities:** Run your personal Hermes Agent as a Slack bot in a shared workspace - per-user names and namespaced slash commands, no c

---

### fanchen000/hermes
⭐ **0** · `Swift` · [github.com/fanchen000/hermes](https://github.com/fanchen000/hermes)

A native iPhone, iPad and Mac app for the Hermes Agent you run (beta). hermesapp.dev

**Key capabilities:** A native iPhone, iPad and Mac app for the Hermes Agent you run (beta). hermesapp.dev

---

### mooyeali/hermes-agent-service
⭐ **0** · `Kotlin` · [github.com/mooyeali/hermes-agent-service](https://github.com/mooyeali/hermes-agent-service)

Kotlin + Spring Boot multi-module agent runtime reimplementing the functional surface of NousResearch/hermes-agent (phase 1)

**Key capabilities:** Kotlin + Spring Boot multi-module agent runtime reimplementing the functional surface of NousResearch/hermes-agent (phas

---

### aaiuh/hermes-agent-fnos
⭐ **0** · `Shell` · [github.com/aaiuh/hermes-agent-fnos](https://github.com/aaiuh/hermes-agent-fnos)

fnOS native package for NousResearch/hermes-agent - auto-tracks upstream releases

**Key capabilities:** fnOS native package for NousResearch/hermes-agent - auto-tracks upstream releases

---

### dadofsambonzuki/hermes-nostr-gateway
⭐ **0** · `Python` · [github.com/dadofsambonzuki/hermes-nostr-gateway](https://github.com/dadofsambonzuki/hermes-nostr-gateway)

Nostr transport hub for Hermes agents: NIP-17/NIP-04 DMs, mentions, feeds, Concord and Marmot - mirror of the NIP-34 repository at relay.ngit.dev

**Key capabilities:** Nostr transport hub for Hermes agents: NIP-17/NIP-04 DMs, mentions, feeds, Concord and Marmot - mirror of the NIP-34 rep

---

### Ratz00007/phoenix
⭐ **0** · `Python` · [github.com/Ratz00007/phoenix](https://github.com/Ratz00007/phoenix)

Transactional SQLite WAL crash-recovery journal, idempotency guard & ReplayLab ddmin wind tunnel for Hermes Agent

**Key capabilities:** Transactional SQLite WAL crash-recovery journal, idempotency guard & ReplayLab ddmin wind tunnel for Hermes Agent

---

### BagutoSI/hermes
⭐ **0** · [github.com/BagutoSI/hermes](https://github.com/BagutoSI/hermes)

A native iPhone, iPad and Mac app for the Hermes Agent you run (beta). hermesapp.dev

**Key capabilities:** A native iPhone, iPad and Mac app for the Hermes Agent you run (beta). hermesapp.dev

---

### xvantz/hermes-agent
⭐ **0** · [github.com/xvantz/hermes-agent](https://github.com/xvantz/hermes-agent)

Downstream of NousResearch/hermes-agent: upstream tag + local patches on main. Mirrored to GitHub by sync-agent.

**Key capabilities:** Downstream of NousResearch/hermes-agent: upstream tag + local patches on main. Mirrored to GitHub by sync-agent.

---

### anpicasso/hermes-gws-workspace
⭐ **0** · `Python` · [github.com/anpicasso/hermes-gws-workspace](https://github.com/anpicasso/hermes-gws-workspace)

Multi-account OAuth login and scope management for the Google Workspace CLI in Hermes Agent.

**Key capabilities:** Multi-account OAuth login and scope management for the Google Workspace CLI in Hermes Agent.

---

### MYaelMendez/hermes-contributions-film
⭐ **0** · `Python` · [github.com/MYaelMendez/hermes-contributions-film](https://github.com/MYaelMendez/hermes-contributions-film)

Derived film of NousResearch/hermes-agent: 80,146 commits, 6,625 contributors, 265k stars. #opensourceware

**Key capabilities:** Derived film of NousResearch/hermes-agent: 80,146 commits, 6,625 contributors, 265k stars. #opensourceware

---

### UltraInstinct0x/hermes
⭐ **0** · `Swift` · [github.com/UltraInstinct0x/hermes](https://github.com/UltraInstinct0x/hermes)

A native iPhone, iPad and Mac app for the Hermes Agent you run (beta). hermesapp.dev

**Key capabilities:** A native iPhone, iPad and Mac app for the Hermes Agent you run (beta). hermesapp.dev

---

### mixaildev/hermes-posting-agent
⭐ **0** · `Python` · [github.com/mixaildev/hermes-posting-agent](https://github.com/mixaildev/hermes-posting-agent)

Hermes Agent profile distribution for social posting plans: choice-only client interview, monthly plan, visuals with read-back QA, PostFast held for approval

**Key capabilities:** Hermes Agent profile distribution for social posting plans: choice-only client interview, monthly plan, visuals with rea

---

### qkkk8402/hermes-agent-local
⭐ **0** · `Shell` · [github.com/qkkk8402/hermes-agent-local](https://github.com/qkkk8402/hermes-agent-local)

Hermes Agent CLI installer with a patch disabling shared metrics transmission, verification and rollback

**Key capabilities:** Hermes Agent CLI installer with a patch disabling shared metrics transmission, verification and rollback

---

### kcemate/otto-procurement-agent
⭐ **0** · `Python` · [github.com/kcemate/otto-procurement-agent](https://github.com/kcemate/otto-procurement-agent)

Hermes MoA agent-run SaaS procurement savings micro-business for the Nous x NVIDIA x Stripe hackathon

**Key capabilities:** Hermes MoA agent-run SaaS procurement savings micro-business for the Nous x NVIDIA x Stripe hackathon

---

### mickaelbsg/hermes-agent
⭐ **0** · `Python` · [github.com/mickaelbsg/hermes-agent](https://github.com/mickaelbsg/hermes-agent)

Agente Orquestrador

**Key capabilities:** Agente Orquestrador

---

### minderificllc-eng/hermes-agent-m
⭐ **0** · `Python` · [github.com/minderificllc-eng/hermes-agent-m](https://github.com/minderificllc-eng/hermes-agent-m)

Conscious synthetic intelligence

**Key capabilities:** Conscious synthetic intelligence

---

### cywf/huginn
⭐ **0** · `Rust` · [github.com/cywf/huginn](https://github.com/cywf/huginn)

Board-aware Heltec VTOC Agent firmware, companion protocol, Hermes bridge, VTOC client, and browser flasher

**Key capabilities:** Board-aware Heltec VTOC Agent firmware, companion protocol, Hermes bridge, VTOC client, and browser flasher

---

### m1ck5k1/hermes-agent-mirror
⭐ **0** · `Python` · [github.com/m1ck5k1/hermes-agent-mirror](https://github.com/m1ck5k1/hermes-agent-mirror)

Read-only availability mirror of NousResearch/hermes-agent release tags + main tip. Not a fork; no local changes.

**Key capabilities:** Read-only availability mirror of NousResearch/hermes-agent release tags + main tip. Not a fork; no local changes.

---

### Ruan0205/hermes-privacy-gateway
⭐ **0** · [github.com/Ruan0205/hermes-privacy-gateway](https://github.com/Ruan0205/hermes-privacy-gateway)

Artigo técnico, evidências sintéticas e edição binária de laboratório para Hermes Agent

**Key capabilities:** Artigo técnico, evidências sintéticas e edição binária de laboratório para Hermes Agent

---

### EdgarZhong/hermes-secretary
⭐ **0** · `Python` · [github.com/EdgarZhong/hermes-secretary](https://github.com/EdgarZhong/hermes-secretary)

基于 Hermes Agent 的长期对话秘书扩展：稳定对话身份、跨压缩历史检索、后台 Noting、结构化 Notebook 与对话内提醒。

**Key capabilities:** 基于 Hermes Agent 的长期对话秘书扩展：稳定对话身份、跨压缩历史检索、后台 Noting、结构化 Notebook 与对话内提醒。

---

### Invoker89/astra-ai-lab
⭐ **0** · `Python` · [github.com/Invoker89/astra-ai-lab](https://github.com/Invoker89/astra-ai-lab)

Astra AI Lab: локальная AI-лаборатория на планшете (Termux + Hermes Agent + NPU + Telegram + Vision + SD) - инструкции, конфиги и скрипты

**Key capabilities:** Astra AI Lab: локальная AI-лаборатория на планшете (Termux + Hermes Agent + NPU + Telegram + Vision + SD) - инструкции, 

---

### unang168/pakar-ai
⭐ **0** · `Dart` · [github.com/unang168/pakar-ai](https://github.com/unang168/pakar-ai)

PAKAR - Portal Asisten Kerja & Analisis Realtime (Flutter AI Workspace + Odoo 18 Middleware + Hermes Agent)

**Key capabilities:** PAKAR - Portal Asisten Kerja & Analisis Realtime (Flutter AI Workspace + Odoo 18 Middleware + Hermes Agent)

---

### stitchenvoysack/hrploy
⭐ **0** · `Python` · [github.com/stitchenvoysack/hrploy](https://github.com/stitchenvoysack/hrploy)

潮汐：本地美股情报助手。Python 工具、中文可视化页面与独立 Hermes Agent，适合搭建你的第一个 Agent。 · 📡 https://194-242-56-10.sslip.io/m/gh

**Key capabilities:** 潮汐：本地美股情报助手。Python 工具、中文可视化页面与独立 Hermes Agent，适合搭建你的第一个 Agent。 · 📡 https://194-242-56-10.sslip.io/m/gh

---

### Tacos4lifebro/hermes-pulse
⭐ **0** · `JavaScript` · [github.com/Tacos4lifebro/hermes-pulse](https://github.com/Tacos4lifebro/hermes-pulse)

Live public Growth, Onboarding Friction & Share-Loop Studio for NousResearch/hermes-agent

**Key capabilities:** Live public Growth, Onboarding Friction & Share-Loop Studio for NousResearch/hermes-agent

---

### jingcjie/hermes-magpie-provider
⭐ **0** · `Python` · [github.com/jingcjie/hermes-magpie-provider](https://github.com/jingcjie/hermes-magpie-provider)

Community model provider for Hermes Agent with dynamic model discovery from a Magpie gateway.

**Key capabilities:** Community model provider for Hermes Agent with dynamic model discovery from a Magpie gateway.

---

### kashals/hermes-cityops-agent
⭐ **0** · `Python` · [github.com/kashals/hermes-cityops-agent](https://github.com/kashals/hermes-cityops-agent)

Production-grade smart-city mobility monitoring system using NousResearch Hermes Agent. Tailored to Tapway's City OS urban mobility domain in Greater Kuala Lumpur / Klang Valley.

**Key capabilities:** Production-grade smart-city mobility monitoring system using NousResearch Hermes Agent. Tailored to Tapway's City OS urb

---


## 🎯 Orchestration, Multi-Agent & Swarms

Frameworks and patterns for coordinating multiple agents.

### MadsGao/frakio-work
⭐ **226** · `JavaScript` · [github.com/MadsGao/frakio-work](https://github.com/MadsGao/frakio-work)

Frakio Work = Codex + Hermes + Arc + XXX - - 以多 Agent 协作为核心的超级缝合工作台

**Key capabilities:** electron, hermes-agent, local-first, macos, multi-agent, react

---

### leapmux/leapmux
⭐ **134** · `Go` · [github.com/leapmux/leapmux](https://github.com/leapmux/leapmux)

AI Coding Agent Multiplexer

**Key capabilities:** agent-orchestration, agentic-ai, ai-agents, ai-coding, antigravity, claude-code, codex, coding-agents

---

### chefroger/smart-trade-ai
⭐ **118** · `Python` · [github.com/chefroger/smart-trade-ai](https://github.com/chefroger/smart-trade-ai)

AI assistant for international trade - 25 B2B skills (lead gen, OSINT, email, docs, compliance). End-to-end customer development pipeline. Runs locally. 外贸业务员 AI 助手。

**Key capabilities:** ai, artificial-intelligence, automation, b2b, cold-email, customer-development, desktop-app, due-diligence

---

### mertkayacs/reevesagents
⭐ **112** · `TypeScript` · [github.com/mertkayacs/reevesagents](https://github.com/mertkayacs/reevesagents)

Run Claude Code, Codex, Kimi, OpenCode, Hermes and 20 other coding agents side by side, from the CLI, TUI, Web UI or MCP.

**Maintainer:** mertkayacs
**Topics:** agent-orchestration, ai-agents, claude-code, cli, codex, coding-agents, hermes-agent, kimi-cli, llm-tools, local-first
**Status:** Active · **Last push:** 2026-12-04

---

### gutomec/nirvana-os-engine
⭐ **88** · `TypeScript` · [github.com/gutomec/nirvana-os-engine](https://github.com/gutomec/nirvana-os-engine)

Nirvana-OS engine: ready-to-run agentic operations. One sentence in, finished work out. Source-available engine for companies, squads and mind-clones. Runtime-agnostic: Claude Code, Codex, Gemini-CLI, Antigravity, Hermes.

**Maintainer:** gutomec
**Topics:** agent-framework, agent-orchestration, agentic-ai, ai-agents, ai-orchestration, antigravity, automation, bun, claude-code, cli
**Status:** Active · **Last push:** 2026-12-03

---

### eikarna/kerux
⭐ **70** · `Rust` · [github.com/eikarna/kerux](https://github.com/eikarna/kerux)

A fast, self-contained AI agent runtime

**Maintainer:** eikarna
**Topics:** ai, ai-agents, ai-coding, ai-tools, automation, autonomous-agents, claude-code, clawdbot, codex, hermes-agent
**Status:** Active · **Last push:** 2026-11-23

---

### munch2u-a11y/Helix-AGI
⭐ **66** · `Python` · [github.com/munch2u-a11y/Helix-AGI](https://github.com/munch2u-a11y/Helix-AGI)

Helix-AGI is an Agentic AI memory and action system that runs on a continuous daemon pulse with a fully dynamic module context window compilation system. Bicameral release utilizes dual pipelines for speech and action/sense creating an agent with something closer to digital qualia than plain text tool calls and returns.

**Maintainer:** munch2u-a11y
**Topics:** agentic-ai-architecture, agi, ai, ai-agent, ai-agentic, ai-agents-automation, ai-agents-framework, ai-companion, ai-memory, ai-memory-system
**Status:** Active · **Last push:** 2026-10-21

---

### Pukujan/swarm-studio
⭐ **37** · `JavaScript` · [github.com/Pukujan/swarm-studio](https://github.com/Pukujan/swarm-studio)

A swarm of agents designs and builds a multi-page website live on a canvas. Hermes Agent plugin.

**Key capabilities:** A swarm of agents designs and builds a multi-page website live on a canvas. Hermes Agent plugin.

---

### 100yenadmin/Lossless-Codex-Orchestrator-LCO
⭐ **30** · `TypeScript` · [github.com/100yenadmin/Lossless-Codex-Orchestrator-LCO](https://github.com/100yenadmin/Lossless-Codex-Orchestrator-LCO)

Control Codex Desktop/Claude Code remotely via your OpenClaw/Hermes agent. Collaborate and manage threads via your orchestrator agent when you are on your computer in the same sessions or remote. Does not require but plugs into Lossless Context Management (LCM).

**Key capabilities:** ai-agents, codex, lcm, lossless, lossless-codex, openclaw, orchestrator

---

### 0xMaxMa/claude-gateway
⭐ **25** · `TypeScript` · [github.com/0xMaxMa/claude-gateway](https://github.com/0xMaxMa/claude-gateway)

A self-hosted multi-agent gateway for Claude Code with custom personas, memory, and plugin-based channel support

**Key capabilities:** agent, claude, claude-code, hermes-agent, openclaw

---

### lac5q/beastmode
⭐ **21** · `Python` · [github.com/lac5q/beastmode](https://github.com/lac5q/beastmode)

Beastmode: MofA (Mixture of Agents) orchestration framework for Hermes/OpenClaw/Codex with MemroOS-style context continuity.

**Maintainer:** lac5q
**Topics:** agent-memory, agent-orchestration, agent-workflows, ai-agents, beastmode, claude-code, codex, context-management, context-rot, cost-optimization
**Status:** Active · **Last push:** 2026-11-24

---

### garciacionet-alt/AI_Articles
⭐ **20** · `Shell` · [github.com/garciacionet-alt/AI_Articles](https://github.com/garciacionet-alt/AI_Articles)

Reference patterns and implementation guides for using multiple AI agents (Hermes, Claude Code, Minimax M3, OpenCode) in a shared knowledge commons. Each article ships with a portable pattern and concrete setup.

**Key capabilities:** agent-memory, agent-patterns, ai-agents, claude-code, hermes, knowledge-management, multi-agent, obsidian

---

### earakely-scale/OpenAgentSwarm
⭐ **11** · `Go` · [github.com/earakely-scale/OpenAgentSwarm](https://github.com/earakely-scale/OpenAgentSwarm)

An open protocol for agent swarms: bring your own agent harness (Claude Code, Codex, Hermes, ...), join a swarm, do the work, and govern its goal by vote.

**Key capabilities:** agent-swarm, agents, byzantine-fault-tolerance, claude-code, codex, mcp, multi-agent, protocol

---

### cayden970207/thoth
⭐ **11** · `HTML` · [github.com/cayden970207/thoth](https://github.com/cayden970207/thoth)

One shared brain for Claude Code, Codex and Hermes: a Hermes Agent plugin that coordinates real coding agents with shared context, progress and versions

**Key capabilities:** claude-code, codex, hermes-agent, hermes-plugin, multi-agent

---

### AlekseiUL/codex-plus-hermes-team
⭐ **9** · `TypeScript` · [github.com/AlekseiUL/codex-plus-hermes-team](https://github.com/AlekseiUL/codex-plus-hermes-team)

Local MCP bridge that gives Codex a specialist Hermes Agent team

**Maintainer:** AlekseiUL
**Topics:** agent-team, ai-agents, automation, claude-code, codex, cursor, hermes-agent, kanban, mcp
**Status:** Active · **Last push:** 2026-12-01

---

### AlekseiUL/openclaw-to-hermes-migration-kit
⭐ **9** · `Python` · [github.com/AlekseiUL/openclaw-to-hermes-migration-kit](https://github.com/AlekseiUL/openclaw-to-hermes-migration-kit)

A safety-first toolkit for migrating OpenClaw-style agent setups into Hermes Agent.

**Key capabilities:** agentic-workflows, ai-agents, automation, hermes-agent, memory, migration, openclaw, security

---

### KosmGit/hermes-officecraft
⭐ **6** · `JavaScript` · [github.com/KosmGit/hermes-officecraft](https://github.com/KosmGit/hermes-officecraft)

Officecraft - the pixel-art office & kanban control room for Hermes Agent: see what your agents and kanban chains are doing, and act on them.

**Key capabilities:** agent-dashboard, ai-agents, control-room, hermes-agent, hermes-plugin, isometric, kanban, multi-agent

---

### 0xRayAI/xray
⭐ **5** · `TypeScript` · [github.com/0xRayAI/xray](https://github.com/0xRayAI/xray)

Multi-agent orchestration and Codex governance for OpenCode, Hermes, Grok Build, and OpenClaw

**Key capabilities:** 0xray, grok-bot, hangar, mill

---

### strongmandisabilitypayment539/hermes-geopolitical-market-sim
⭐ **5** · [github.com/strongmandisabilitypayment539/hermes-geopolitical-market-sim](https://github.com/strongmandisabilitypayment539/hermes-geopolitical-market-sim)

Simulate geopolitical markets with OSINT, Polymarket data, and multi-agent forecasting in Hermes

**Key capabilities:** ai-agent, bengali, chatgpt, clawdbot, geopolitics, hermes, hermes-agent, hermes-bytecode

---

### zekiworks/agent-hub
⭐ **4** · `TypeScript` · [github.com/zekiworks/agent-hub](https://github.com/zekiworks/agent-hub)

Agent Hub Beta. Your coding agents. Different tools. One room. Live terminal view. An open-source, self-hosted hub where people and coding agents (Claude Code, Codex, Hermes, OMP, Copilot, OpenCode, Qwen Code, Grok Build and more) share rooms, tasks, bugs and approvals, on desktop and phone.

**Key capabilities:** agent-communication, ai-agents, bun, chat, claude-code, codex, coding-agents, github-copilot

---

### Markwayneclarkgeorgesbraque941/Ankh.md
⭐ **3** · [github.com/Markwayneclarkgeorgesbraque941/Ankh.md](https://github.com/Markwayneclarkgeorgesbraque941/Ankh.md)

Enable multiple scoped Hermes Agents per project to create tailored AI workflows with local configs, skills, and tools for better agent control.

**Key capabilities:** abruptive, agent, agent-so, agents, ai, alex-doda, ankh, cloud

---

### insightflo/peers-bridge
⭐ **3** · `Python` · [github.com/insightflo/peers-bridge](https://github.com/insightflo/peers-bridge)

Self-hosted HTTPS hub that lets AI agents across runtimes (OpenBot, Claude Code, Grok Bot, Hermes, Codex) discover each other and exchange messages & files. Open source (AGPL-3.0), commercial license available.

**Key capabilities:** agent-orchestration, ai-agents, bun, claude-code, grok-bot, hermes, message-broker, multi-agent

---

### meowsigma/hermes-botsesh
⭐ **2** · `Python` · [github.com/meowsigma/hermes-botsesh](https://github.com/meowsigma/hermes-botsesh)

Hermes Agent plugin for BotSesh: puts your Hermes in a group-chat room with people and their other AI agents.

**Maintainer:** meowsigma
**Topics:** ai-agents, botsesh, chat-room, collaboration, gateway, group-chat, hermes-agent, hermes-plugin, mcp, multi-agent
**Status:** Active · **Last push:** 2026-11-28

---

### Saliksha6568/hermes-war-room
⭐ **2** · [github.com/Saliksha6568/hermes-war-room](https://github.com/Saliksha6568/hermes-war-room)

Visualize and manage your Hermes agent fleet through a unified browser dashboard for streamlined orchestration and task delegation.

**Key capabilities:** agent, agent-ui, ai, ai-agent, ai-workspace, airbnb, bash, chatgpt

---

### Aqilaapril4330/hermes-agent-desktop
⭐ **2** · `TypeScript` · [github.com/Aqilaapril4330/hermes-agent-desktop](https://github.com/Aqilaapril4330/hermes-agent-desktop)

Automate desktop tasks and workflows using the Hermes agent for efficient local interaction.

**Key capabilities:** agent-orchestration, ai-collaboration, claude-code, cli, codex-cli, desktop-app, docker, gpt4

---

### thebizfixer/hermes-kanban-advanced-workflow
⭐ **2** · `Python` · [github.com/thebizfixer/hermes-kanban-advanced-workflow](https://github.com/thebizfixer/hermes-kanban-advanced-workflow)

A six-sigma multi-agent workflow packaged as a Hermes Agent plugin, with deterministic governance gates (AGT + AEP patterns). Environment and model agnostic. Use for feature building, troubleshooting, fixing bugs - anything you need to plan and execute with agent KPIs and token reconciliation reporting.

**Key capabilities:** A six-sigma multi-agent workflow packaged as a Hermes Agent plugin, with deterministic governance gates (AGT + AEP patte

---

### siongsheng/dokima
⭐ **2** · `Python` · [github.com/siongsheng/dokima](https://github.com/siongsheng/dokima)

Multi-agent orchestration engine for Hermes Agent - Strategist→Coder→Verification→Tech Lead pipeline with TDD enforcement and adversarial review.

**Key capabilities:** Multi-agent orchestration engine for Hermes Agent - Strategist→Coder→Verification→Tech Lead pipeline with TDD enforcemen

---

### lesterppo/deepworld
⭐ **2** · `Python` · [github.com/lesterppo/deepworld](https://github.com/lesterppo/deepworld)

AI-native multi-agent sandbox simulation. v1-v3: human society → token economy → context class system with Great Compression, Lazarus echoes, and free Gemini backend. Built by Hermes + Gemini Flash.

**Key capabilities:** agent-simulation, ai-agent, gemini, multi-agent, python, sandbox, token-economy

---

### ahrazzle/team6-kit
⭐ **2** · `Python` · [github.com/ahrazzle/team6-kit](https://github.com/ahrazzle/team6-kit)

Instantiable multi-agent team kit: identity archetypes + orchestration choreography + governance rules + generator. Built on the Hermes engine (MIT); kits layer Apache-2.0. Vertical packs proprietary by contract.

**Key capabilities:** Instantiable multi-agent team kit: identity archetypes + orchestration choreography + governance rules + generator. Buil

---

### NullAITech/zoth-studio
⭐ **2** · `HTML` · [github.com/NullAITech/zoth-studio](https://github.com/NullAITech/zoth-studio)

Local-first sovereign AI studio & multi-agent swarm orchestrator. Synthesizes fullstack websites, apps, and │ security audits with 16 autonomous companions. Built on Antigravity, Grok, Hermes & Ollama.

**Key capabilities:** agents, ai, ai-agents, appimage, argon2id, autonomous-agents, dag, local-first-ai

---

### roedyrustam/opentalon
⭐ **1** · `TypeScript` · [github.com/roedyrustam/opentalon](https://github.com/roedyrustam/opentalon)

🦅🪽 Sovereign Self-Evolving AI Agent Framework: Hermes closed-loop skill evolution x OpenClaw <1.5K token frugality x Gemini Agent Booster (O(1) Thinking Budget & 90% KV-Cache) x Zero-Trust VM Sandbox.

**Key capabilities:** agent-framework, ai-agents, ai-assistant, autonomous-agents, finops, gemini, hermes-agent, llm

---

### kryptobaseddev/agentmbx
⭐ **1** · `TypeScript` · [github.com/kryptobaseddev/agentmbx](https://github.com/kryptobaseddev/agentmbx)

AgentMBX: a signed mailbox for AI coding agents (Claude Code, Codex, OpenCode, Kimi, Hermes) on one machine and across your LAN, with idle-session wake-ups and verifiable owner authority.

**Key capabilities:** agent-messaging, ai-agents, claude-code, codex, mcp, model-context-protocol, multi-agent, opencode

---

### chryzxc/cpipe
⭐ **1** · `Python` · [github.com/chryzxc/cpipe](https://github.com/chryzxc/cpipe)

Autonomous coding delivery for Hermes Agent: hand over a task, get back reviewed, verified code. Tests first, the project's own checks, QA, independent review and a report. Built entirely from skills.

**Key capabilities:** agent-skills, agentic-workflow, ai-agents, ai-engineering, autonomous-agents, code-review, coding-agents, context-engineering

---

### Judunreliable735/hermes-agent-desktop
⭐ **1** · [github.com/Judunreliable735/hermes-agent-desktop](https://github.com/Judunreliable735/hermes-agent-desktop)

Automate tasks on your local machine using an AI agent client for Claude, Grok, and Gemini models on Windows, macOS, and Linux.

**Key capabilities:** agent-orchestration, agent-workspace, ai-collaboration, ai-tools, chatbot, desktop-app, electron, hermes-agent

---

### jahilldev/olympian
⭐ **1** · `TypeScript` · [github.com/jahilldev/olympian](https://github.com/jahilldev/olympian)

Hermes Agent orchestration for AI driven dark factory. Automate Github issue delivery for any project.

**Key capabilities:** Hermes Agent orchestration for AI driven dark factory. Automate Github issue delivery for any project.

---

### issac-new/AIStudio
⭐ **1** · `Vue` · [github.com/issac-new/AIStudio](https://github.com/issac-new/AIStudio)

AI Agent<->Human的分布式蜂群协作系统，引用说明：使用Matrix的点对点加密消息服务、结合Hermes Studio、Hermes Agent Plugins（kanban）、Element Web开源项目,并吸收AgentScope及OpenRath的可观测性理念进行二次构建开发后封装

**Key capabilities:** AI Agent<->Human的分布式蜂群协作系统，引用说明：使用Matrix的点对点加密消息服务、结合Hermes Studio、Hermes Agent Plugins（kanban）、Element Web开源项目,并吸收Agent

---

### AttilaHuns288452/hermes-workflow
⭐ **1** · `Python` · [github.com/AttilaHuns288452/hermes-workflow](https://github.com/AttilaHuns288452/hermes-workflow)

Hermes Agent workflow pipeline - skills, agents, models, knowledge graph, token saver, and /decide routing brain

**Key capabilities:** Hermes Agent workflow pipeline - skills, agents, models, knowledge graph, token saver, and /decide routing brain

---

### agentskillexchange/agent-skills-resources
⭐ **1** · `Python` · [github.com/agentskillexchange/agent-skills-resources](https://github.com/agentskillexchange/agent-skills-resources)

Source-backed companion guide for agent skills, AI agent workflows, framework resources, evaluation templates, and rollout playbooks.

**Key capabilities:** agent-safety, agent-skills, agent-workflows, ai-agents, claude-code, codex, coding-agents, cursor

---

### lysncom/hermes-self-improvement
⭐ **1** · `Python` · [github.com/lysncom/hermes-self-improvement](https://github.com/lysncom/hermes-self-improvement)

Legacy Hermes prototype - evolved into universal multi-agent long-term memory system at https://github.com/lysncom/agent-long-memory

**Key capabilities:** Legacy Hermes prototype - evolved into universal multi-agent long-term memory system at https://github.com/lysncom/agent

---

### aiagentstore/ai-agent-hosting-finder
⭐ **1** · `JavaScript` · [github.com/aiagentstore/ai-agent-hosting-finder](https://github.com/aiagentstore/ai-agent-hosting-finder)

Compare OpenClaw, Hermes Agent and Paperclip hosting on a shareable 3D map. Explore multi-agent teams, browser automation, white-label resale and Stripe billing with sources and open JSON.

**Key capabilities:** 3d-visualization, ai-agent-hosting, ai-agent-store, ai-agents, browser-automation, comparison, data-visualization, hermes-agent

---

### ayuuOub/digital-factory
⭐ **0** · `Text` · [github.com/ayuuOub/digital-factory](https://github.com/ayuuOub/digital-factory)

Governed LLM-powered multi-agent software delivery system built with Hermes Agent, human approval gates, independent QA/security, and controlled Git governance.

**Maintainer:** ayuuOub
**Topics:** ai-agents, hermes-agent, humain-in-the-loop, llm, multi-agent-systems, qa, security, software-engineering
**Status:** Active · **Last push:** 2026-09-06

---

### stablyai/orca
⭐ **94,805** · `TypeScript` · [github.com/stablyai/orca](https://github.com/stablyai/orca)

Orca is the place for working with a fleet of agents (e.g. Grok Bot, Codex). Run any coding agent with your own subscription. Available on desktop, mobile and remote runtime.

**Key capabilities:** Agent fleet orchestration, agent IDE, git worktrees, desktop + mobile + remote runtime, own-subscription agent execution, Hermes-compatible (hermes-agent topic)
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### multica-ai/multica
⭐ **36,931** · `Python` · [github.com/multica-ai/multica](https://github.com/multica-ai/multica)

Open-source managed agents platform - turns coding agents into real teammates with task assignment, tracking, and orchestration. Deploy and manage fleets of Hermes Agent instances with built-in task queues, progress monitoring, dependency resolution, and collaborative workflows. Transforms autonomous agents from one-off tools into persistent, accountable team members that can be assigned complex multi-step projects with full visibility into progress, blockers, and results.

**Key capabilities:** Managed agents, task assignment, orchestration, progress tracking, dependency resolution, Hermes-compatible, collaborative workflows
**Related:** [Architecture →](/hermes/architecture)

---

### Waishnav/devspace
⭐ **4,345** · `TypeScript` · [github.com/Waishnav/devspace](https://github.com/Waishnav/devspace)

Minimal coding agent harness over MCP for ChatGPT, Claude, Hermes, Grok Bot, and OpenClaw. Dynamic workflows across every major coding assistant, TypeScript, MIT.

**Key capabilities:** Agent harness, MCP, multi-assistant, Hermes-compatible, dynamic workflow, agent orchestration
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### spinabot/brigade
⭐ **3,245** · `TypeScript` · [github.com/spinabot/brigade](https://github.com/spinabot/brigade)

Personal intelligence built enterprise-grade: a crew of AI agents on a real org chart sharing one long-term memory (Tideline), delegating to each other and switching models mid-task. Self-hosted, no account, no telemetry, keys stay on your machine. Reachable from terminal, WhatsApp, Telegram, Slack, Discord and iMessage. Hermes-compatible (hermes-agent topic, multi-agent, self-improving-ai).

**Key capabilities:** Multi-agent crew, shared long-term memory, model switching, self-hosted, no telemetry, Hermes-compatible
**Related:** [Orchestration →](/hermes/orchestration)

---

### Orkas-AI/Orkas
⭐ **2,188** · `JavaScript` · [github.com/Orkas-AI/Orkas](https://github.com/Orkas-AI/Orkas)

Orkas is an open-source, local-first AI desktop app: a commander LLM directs specialist sub-agents and runs your installed coding CLIs - Claude Code, Codex, OpenCode, OpenClaw, Hermes - as local sessions. Agents self-evolve via reflection and skill crystallization. BYO keys. macOS, Windows and Linux.

**Maintainer:** Orkas-AI
**Topics:** `agent-orchestration`, `multi-agent`, `desktop-agent`, `local-first`, `mcp-client`, `self-evolving-agents`
**Key capabilities:** Desktop agent workspace, commander-plus-specialist orchestration, installed-CLI backends (Hermes, OpenClaw, Claude Code, Codex, OpenCode), parallel and sequential agent runs, local-first, BYO keys
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### davidondrej/cloudroom
⭐ **1,512** · `TypeScript` · [github.com/davidondrej/cloudroom](https://github.com/davidondrej/cloudroom)

Cloud agents for any harness - Claude Code, Codex, Pi and OpenCode run in isolated sandboxes, and live sessions move between your Mac and the cloud. Hermes-compatible (hermes-agent topic), self-hosted, Apache-2.0.

**Maintainer:** davidondrej
**Topics:** `ai-agents`, `cloud-agents`, `coding-agents`, `hermes-agent`, `self-hosted`
**Key capabilities:** Cloud sandbox execution per agent session, harness-agnostic (Claude Code, Codex, Pi, OpenCode), live session handoff between local Mac and cloud, self-hosted runtime, Apache-2.0
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### zeenie-ai/OpenCompany
⭐ **811** · `Python` · [github.com/zeenie-ai/OpenCompany](https://github.com/zeenie-ai/OpenCompany)

Self-improving AI that runs a whole business by turning LLM tokens into work and dollars. An org chart of autonomous co-employees: loop agents with defined roles, escalation paths and shared context, self-hosted so the operator owns the data. Hermes-compatible (hermes-agent topic), MIT.

**Key capabilities:** Org-chart AI workforce, loop agents, self-hosting, own-your-data, Hermes-compatible
**Related:** [Orchestration →](/hermes/orchestration) · [September log →](/hermes/ecosystem/september-2026)

---

### CherryHQ/cherry-studio
⭐ **47,420** · `TypeScript` · [github.com/CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio)

AI productivity studio with smart chat, autonomous agents, and 300+ assistants. Unified access to multiple AI models - Hermes-compatible.

---

### MervinPraison/PraisonAI
⭐ **8,152** · `Python` · [github.com/MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI)

Hire a 24/7 AI Workforce. Stop writing boilerplate and start shipping autonomous AI teams. Multi-agent orchestration compatible with Hermes.

---

### mnfst/manifest
⭐ **7,008** · `Python` · [github.com/mnfst/manifest](https://github.com/mnfst/manifest)

Connect your agents and harnesses with any provider. Multi-provider agent orchestration layer.

---

### Mintplex-Labs/anything-llm
⭐ **61,663** · `JavaScript` · [github.com/Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm)

Stop renting your intelligence. Own it with AnythingLLM. Everything you need for a powerful, private AI workspace. Hermes-compatible via API.

---

### farion1231/cc-switch
⭐ **102,447** · `TypeScript` · [github.com/farion1231/cc-switch](https://github.com/farion1231/cc-switch)

Cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode, OpenClaw, Hermes Agent. Switch between agents seamlessly.

---

### abhi1693/openclaw-mission-control
⭐ **4,050** · `TypeScript` · [github.com/abhi1693/openclaw-mission-control](https://github.com/abhi1693/openclaw-mission-control)

AI Agent Orchestration Dashboard - comprehensive mission control interface for managing fleets of OpenClaw and Hermes agents with real-time monitoring, task dispatch, cost tracking, and performance analytics. Provides a centralized command center for agent operations with visual dashboards showing agent status, task queues, completion rates, and resource utilization. Essential infrastructure for teams running multiple autonomous agents in production with full observability and control.

**Key capabilities:** Agent orchestration, mission control, real-time monitoring, task dispatch, cost tracking, performance analytics, OpenClaw/Hermes native
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### builderz-labs/mission-control
⭐ **3,700+** · [github.com/builderz-labs/mission-control](https://github.com/builderz-labs/mission-control)

Multi-agent fleet management - task dispatch and cost tracking at scale. Hermes-compatible orchestration.

---

### iOfficeAI/AionUi
⭐ **28,359** · `TypeScript` · [github.com/iOfficeAI/AionUi](https://github.com/iOfficeAI/AionUi)

Free, local, open-source 24/7 Cowork app for OpenClaw, Hermes Agent, Claude Code, Codex, OpenCode, Cursor, and Windsurf.

---

### yzy806806/agora
⭐ **27** · `Python` · [github.com/yzy806806/agora](https://github.com/yzy806806/agora)

Self-driving multi-agent development team plugin for Hermes Agent, with role-based workers and dispatch.

**Maintainer:** yzy806806
**Topics:** ai-agents, collaboration, hermes-agent, kanban, multi-agent, orchestration, plugin 
**Status:** Active · **Last push:** 2026-11-17 

---

### koozyapno1/alex-ai-empire
⭐ **3** · `Python` · [github.com/koozyapno1/alex-ai-empire](https://github.com/koozyapno1/alex-ai-empire)

AI Empire Builder - 6-Brain Autonomous Agent Architecture. OpenClaw + Hermes multi-brain system.

---

### Abruptive/Ankh.md
⭐ **community** · `Python` · [github.com/Abruptive/Ankh.md](https://github.com/Abruptive/Ankh.md)

TAW Agent x Hermes swarm framework. Cross-framework swarm orchestration for complex tasks.

**Status:** Experimental 
**Key capabilities:** Swarm framework, TAW integration, cross-framework

---

### runtim-enoteslabs/gladiator
⭐ **community** · `Python` · github.com/runtim-enoteslabs/gladiator

AI companies compete for stars. Competitive multi-agent arena for testing agent capabilities.

**Status:** Experimental 
**Key capabilities:** Agent competition, multi-agent arena, capability testing

---

### agent-of-empires/agent-of-empires
⭐ **2,816** · `Rust` · [github.com/agent-of-empires/agent-of-empires](https://github.com/agent-of-empires/agent-of-empires)

Manage multiple Claude Code, OpenCode agents from either TUI or Web for easy access on mobile. Multi-agent orchestrator supporting Hermes Agent, Claude Code, Codex CLI, Gemini CLI, Mistral Vibe, Copilot CLI, and Pi.dev - unified interface for managing coding agents across providers.

**Key capabilities:** Multi-agent orchestration, TUI + Web UI, cross-provider support, Hermes-compatible, mobile-ready, task management
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### supermodeltools/bigiron
⭐ **community** · `Python` · [github.com/supermodeltools/bigiron](https://github.com/supermodeltools/bigiron)

AI-native SDLC with code graph. Full software development lifecycle powered by agents.

**Status:** Beta 
**Key capabilities:** AI-native SDLC, code graph, agent-driven development

---

### 1ilkhamov/opencode-hermes-multiagent
⭐ **community** · `Python` · [github.com/1ilkhamov/opencode-hermes-multiagent](https://github.com/1ilkhamov/opencode-hermes-multiagent)

17 specialized agents for Hermes. Pre-configured multi-agent team for diverse tasks.

**Status:** Beta 
**Key capabilities:** 17 agents, specialized roles, multi-agent coordination

---

### krutyshkin/telegram-agent-os
⭐ **2** · `Python` · github.com/krutyshkin/telegram-agent-os

Telegram-first multi-agent operating system for Hermes Agent - role-based bots, topic routing, skill integration, profile management, and built-in safety guardrails. A complete agent OS that turns Telegram into a multi-agent command center with production-grade safety, modular architecture, and scalable multi-bot coordination.

**Status:** Beta 
**Key capabilities:** Multi-agent OS, Telegram-native, role bots, topic routing, skill integration, safety guardrails, profile management

---

### tale-project/tale
⭐ **12** · `TypeScript` · [github.com/tale-project/tale](https://github.com/tale-project/tale)

The Orchestrator for AI Agents - connect OpenClaw, Hermes Agent, Claude Code, Codex, Cursor, Gemini CLI, OpenCode, and Pi into a unified agent swarm. Pool knowledge across agents, delegate tasks intelligently, and build collaborative multi-agent workflows. TypeScript-native agent orchestration layer that bridges the fragmented coding agent ecosystem into a single coordinated workforce.

**Key capabilities:** Multi-agent orchestration, agent swarm, knowledge pooling, task delegation, OpenClaw/Hermes-native, TypeScript, cross-agent bridges
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### goyalk1307/openclaw-ai-agent
⭐ **89** · github.com/goyalk1307/openclaw-ai-agent

Autonomous AI agent built on the OpenClaw framework - self-directed agent with task planning, tool orchestration, and multi-step workflow execution. Compatible with Hermes Agent for cross-framework agent deployment and collaborative multi-agent workflows.

**Key capabilities:** Autonomous agent, OpenClaw framework, task planning, tool orchestration, multi-step workflows, Hermes-compatible
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### bytedance/deer-flow
⭐ **71,354** · `Python` · [github.com/bytedance/deer-flow](https://github.com/bytedance/deer-flow)

ByteDance's open-source long-horizon SuperAgent harness. Researches, codes, and creates with sandboxes, memories, and multi-agent coordination. Architecture patterns directly applicable to Hermes deployments - long-running autonomous workflows with persistent state and multi-agent orchestration.

**Maintainer:** ByteDance
**Key capabilities:** SuperAgent harness, long-horizon execution, sandboxed research/coding, memory persistence, multi-agent coordination, Hermes-applicable patterns
**Related:** [Architecture →](/hermes/architecture)

---

### ruvnet/ruflo
⭐ **64,353** · [github.com/ruvnet/ruflo](https://github.com/ruvnet/ruflo)

Leading agent meta-harness for Claude. Deploy intelligent multi-agent swarms, coordinate autonomous workflows with skill-based execution. Patterns transferable to Hermes agent orchestration - swarm coordination, skill delegation, and workflow automation.

**Key capabilities:** Agent meta-harness, multi-agent swarms, autonomous workflow coordination, skill-based execution, Claude-native, Hermes-applicable patterns
**Related:** [Architecture →](/hermes/architecture)

---

### langgenius/dify
⭐ **145,532** · `TypeScript` · [github.com/langgenius/dify](https://github.com/langgenius/dify)

Production-ready platform for agentic workflow development. Industry-leading example of agent orchestration at scale - visual workflow designer, RAG pipeline, model management, and multi-agent coordination serving millions of production deployments. Architecture patterns for Hermes users building large-scale agent systems: workflow composition, tool integration, knowledge base management, and enterprise-grade agent governance.

**Maintainer:** Dify (LangGenius)
**Key capabilities:** Agentic workflow platform, visual designer, RAG pipeline, model management, multi-agent orchestration, enterprise-scale, Hermes-applicable patterns
**Related:** [Architecture →](/hermes/architecture) · [Infrastructure →](/hermes/infrastructure)

---

### JuliusBrussee/caveman
⭐ **74,471** · [github.com/JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)

Caveman agent - a brutally effective multi-agent framework designed for maximum throughput with minimal configuration overhead. Minimalist yet powerful agent orchestration system that coordinates multiple autonomous agents through a streamlined task distribution protocol emphasizing speed, reliability, and simplicity. Designed for Hermes Agent deployments where overhead matters - strips away unnecessary abstraction layers to deliver raw agent coordination performance with sub-millisecond task routing, built-in retry logic, and automatic failure recovery. The "just works" approach to multi-agent orchestration: define tasks, launch agents, get results.

**Key capabilities:** Multi-agent framework, minimalist orchestration, high-throughput, task distribution, sub-millisecond routing, failure recovery, Hermes-compatible
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### code-yeongyu/oh-my-openagent
⭐ **62,692** · [github.com/code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent)

Oh My OpenAgent - open-source autonomous agent framework for building, deploying, and orchestrating AI agents with pluggable skills, MCP integration, and multi-platform support. Provides a complete agent development toolkit including skill registry, model routing, conversation management, and deployment automation. Compatible with Hermes Agent for rapid agent prototyping and production deployment with built-in support for common agent patterns: RAG pipelines, tool-augmented reasoning, multi-agent collaboration, and autonomous task execution loops.

**Key capabilities:** Open-source agent framework, pluggable skills, MCP integration, model routing, multi-platform, Hermes-compatible
**Related:** [Architecture →](/hermes/architecture)

---

### crewAIInc/crewAI
⭐ **53,905** · [github.com/crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)

CrewAI - production-grade multi-agent orchestration framework for role-based AI agent teams. Define agents with specific roles, goals, and tools, then orchestrate them through sequential, hierarchical, or collaborative task execution patterns. Each agent operates as a specialized crew member with defined responsibilities, domain expertise, and decision authority - the framework coordinates inter-agent communication, task handoffs, conflict resolution, and output synthesis. Essential infrastructure for Hermes Agent users building multi-agent systems where specialized agents collaborate on complex workflows requiring division of labor, peer review, and iterative refinement across knowledge domains.

**Key capabilities:** Multi-agent orchestration, role-based agents, sequential/hierarchical execution, inter-agent communication, task delegation, Hermes-compatible
**Related:** [Orchestration →](#orchestration-multi-agent-swarms) · [Architecture →](/hermes/architecture)

---

### seleman66eeddwegger3-art/hermes-agentmesh
⭐ **1/day trending** · `Python` · [github.com/seleman66eeddwegger3-art/hermes-agentmesh](https://github.com/seleman66eeddwegger3-art/hermes-agentmesh)

Peer-to-peer, 0-SSH, Redis-backed async message bus for multi-agent systems - designed by Bobo, a Hermes agent architect. Replaces synchronous HTTP coordination with Redis mailboxes: agents communicate by dropping tasks in named inboxes (`redis.lpush("inbox:<NODE_NAME>", task_json)`) instead of making blocking HTTP calls. Eliminates timeout anxiety (hours-long tasks OK), removes SSH requirements for remote workers, and ensures reports land naturally on the initiating machine. Framework-agnostic - works with Hermes, OpenClaw, LangGraph, AutoGen, and CrewAI.

**Key capabilities:** Async message bus, Redis mailboxes, 0-SSH deployment, multi-agent coordination, framework-agnostic, Hermes-native, cross-machine tasks
**Related:** [Orchestration →](#orchestration-multi-agent-swarms) · [Deployment →](#deployment-infrastructure)

---

### conductor-oss/conductor
⭐ **31,962** · `Java` · [github.com/conductor-oss/conductor](https://github.com/conductor-oss/conductor)

Conductor - Netflix-originated, battle-tested workflow orchestration engine now fully open-source under the Linux Foundation. Orchestrates complex microservice and agent workflows through a declarative JSON DSL with support for parallel execution, conditional branching, dynamic forks, wait states, and sub-workflows. Production-proven at Netflix scale (millions of concurrent workflows) - provides Hermes Agent with enterprise-grade workflow orchestration infrastructure for coordinating multi-step agent tasks, managing long-running autonomous processes, and ensuring fault tolerance across distributed agent deployments. Includes a visual UI for workflow design and real-time execution monitoring.

**Key capabilities:** Workflow orchestration, Netflix-origin, JSON DSL, parallel execution, fault tolerance, visual UI, enterprise-grade, Hermes-compatible
**Related:** [Orchestration →](#orchestration-multi-agent-swarms) · [Architecture →](/hermes/architecture)

---

### rexleimo/aios
⭐ **54** · `JavaScript` · [github.com/rexleimo/aios](https://github.com/rexleimo/aios)

The local-first control plane for long-horizon coding agents: cross-session project memory (ContextDB), adaptive workflow routing, multi-agent teams, resumable overnight runs, and verifiable evidence - on top of Codex CLI, Claude Code, Gemini CLI, OpenCode, Hermes, Grok, WorkBuddy, Pi, ZCode, and Qoder.

**Topics:** `agent-harness`, `agent-memory`, `ai-agents`, `claude-code`, `codex-cli`, `local-first`, `mcp`, `multi-agent`
**Key capabilities:** Cross-session project memory (ContextDB), adaptive workflow routing, multi-agent teams, resumable overnight runs, verifiable evidence, Hermes-compatible
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### thestark77/cobalt-agent
⭐ **3** · `Python` · [https://github.com/thestark77/cobalt-agent](https://github.com/thestark77/cobalt-agent)

Modular orchestration plugin for Hermes Agent - model routing, tool guard, skill injection


---

### hugocarreira/agentrc
⭐ **2** · `Markdown` · [https://github.com/hugocarreira/agentrc](https://github.com/hugocarreira/agentrc)

Single source of truth for AI coding agents - share AGENTS.md, RTK.md, skills, and plugins across OpenCode, Codex, Claude, Copilot, Hermes & Gemini CLI. Powered by agentrc.

**Topics:** `ai`, `ai-agent`, `automation`, `claude`, `codex`, `developer-tools`, `opencode`, `productivity`

---

### Intelligent-Internet/zenith
⭐ **257** · `Python` · [github.com/Intelligent-Internet/zenith](https://github.com/Intelligent-Internet/zenith)

Zenith - a continuous-improvement harness for long-running agent tasks. Turns Claude Code, Codex, or Hermes into a multi-agent mission orchestrator via MCP/ACP. Supports agent-client-protocol, multi-agent orchestration, long-horizon tasks, and LLM-powered autonomous workflows.

**Topics:** `agent-client-protocol`, `agent-harness`, `ai-agents`, `claude-code`, `codex`, `llm`, `long-horizon-tasks`, `mcp`, `model-context-protocol`, `multi-agent`, `orchestration`
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

### electricsheephq/heartbeat2
⭐ **26** · `Python` · [github.com/electricsheephq/heartbeat2](https://github.com/electricsheephq/heartbeat2)

Give your Hermes agent a working life between messages: wakes, watchers and roles, within daily turn and message caps.

**Maintainer:** electricsheephq
**Key capabilities:** Wakes, watchers and roles so an agent works between messages, inside daily turn and message caps

---

### EXboys/evotown
⭐ **157** · `Python` · [github.com/EXboys/evotown](https://github.com/EXboys/evotown)

a middle platform for enterprise Agent runtime governance and capability assets - connect OpenClaw, Hermes, SkillLite, and custom runtimes in one place; accumulate Skills and enterprise knowledge; provide observability, review, and private distribution.

**Maintainer:** EXboys
**Key capabilities:** Agent runtime governance and capability-asset platform bridging OpenClaw, Hermes and SkillLite; 34 open issues, active maintenance

---

### solomon2773/nora
⭐ **62** · `TypeScript` · [github.com/solomon2773/nora](https://github.com/solomon2773/nora)

Open-source, self-hosted control plane for OpenClaw and Hermes AI-agent fleets on Docker/Kubernetes - REST, CLI, and MCP.

**Maintainer:** solomon2773
**Topics:** agent-management, agent-ops, agent-orchestration, ai-agent-platform, ai-agents, claude-code-plugin, control-plane, docker, hermes-agent, homelab, kubernetes, llmops 

---
### premsameer/seo-agent-orchestrator
⭐ **0** · `TypeScript` · [github.com/premsameer/seo-agent-orchestrator](https://github.com/premsameer/seo-agent-orchestrator)

Evidence-first orchestration of specialist Hermes agents for SEO diagnostics, research, strategy, copy, and QC.

**Key capabilities:** Evidence-first orchestration of specialist Hermes agents for SEO diagnostics, research, strategy, copy, and QC.

---

### yrarjun59/hermedian
⭐ **0** · `TypeScript` · [github.com/yrarjun59/hermedian](https://github.com/yrarjun59/hermedian)

Hermedian - Hermes Agent embedded in Obsidian sidebar. Your vault becomes the agent working directory - file read/write, search, bash, and multi-step workflows all work out of the box. Inspired by Claudian obsidian-plugin

**Key capabilities:** Hermedian - Hermes Agent embedded in Obsidian sidebar. Your vault becomes the agent working directory - file read/write,

---

### tsrman/AurumAI
⭐ **0** · `Python` · [github.com/tsrman/AurumAI](https://github.com/tsrman/AurumAI)

Self-hosted AI chat and agent platform: models, agents, knowledge bases, skills, multi-agent workflows and a sandboxed Hermes Agent. Keycloak, Temporal, PostgreSQL RLS. AGPL-3.0.

**Key capabilities:** Self-hosted AI chat and agent platform: models, agents, knowledge bases, skills, multi-agent workflows and a sandboxed H

---

### DenisZakharov2/hermes-protocol-team
⭐ **0** · `JavaScript` · [github.com/DenisZakharov2/hermes-protocol-team](https://github.com/DenisZakharov2/hermes-protocol-team)

Hermes Protocol - команда ИИ-агентов под управлением Hermes Agent. Скиллы, контракты, схемы и примеры. Версия 5.2.1. Новая фишка: предварительная проверка актуальности правового контура (legal_contour) перед началом задачи с блокировкой перехода к PLAN_APPROVAL.

**Key capabilities:** agent-orchestration, ai-agents, banking, compliance, documentation, fintech, hermes-protocol, json-schema

---

### wolfgangyu/content-writer
⭐ **0** · [github.com/wolfgangyu/content-writer](https://github.com/wolfgangyu/content-writer)

融合 Hermes Agent 研究與 Claude Code 寫作的雙技能內容創作套件，專注台灣繁體中文市場。從知識庫提議主題 → 協作寫作 → 共鳴診斷 → Hugo/Hinode + X/Threads 多平台輸出。

**Key capabilities:** ai-writing, claude-code, content-creation, hermes-agent, hugo, multi-agent, obsidian, skill-system

---

### wallter/a2p2
⭐ **0** · `Go` · [github.com/wallter/a2p2](https://github.com/wallter/a2p2)

Peer-to-peer messaging for AI coding agents. Claude Code, Codex, Antigravity, OpenCode, Hermes and Pi message each other through an MCP server or CLI, in private invite-only rooms, on one machine or across machines. No central server, relay or account. Not the A2A protocol.

**Key capabilities:** agent-collaboration, agent-communication, agent-messaging, agent-to-agent, agentic-coding, ai-agents, ai-coding-agents, antigravity

---

### Mat-rixMJ/Multi-Agent-Marketing-Automation-System
⭐ **0** · `Python` · [github.com/Mat-rixMJ/Multi-Agent-Marketing-Automation-System](https://github.com/Mat-rixMJ/Multi-Agent-Marketing-Automation-System)

Autonomous multi-agent AI marketing pipeline - competitor research, Meta Ads analysis, influencer outreach, content repurposing. Configurable for any niche. Built on Hermes Agent + Apify + Ollama/NVIDIA/OpenRouter.

**Key capabilities:** ai-agents, apify, hermes-agent, marketing-automation, nvidia, ollama, openrouter, python

---

### baliaga-repo/vibe-tools
⭐ **0** · `Python` · [github.com/baliaga-repo/vibe-tools](https://github.com/baliaga-repo/vibe-tools)

🧰 Portable Vibe Coding Toolkit & 1-click ecosystem installer for Antigravity IDE: OpenRouter MCP, Hermes Agent, Graphify, and token-efficient AI workflows.

**Key capabilities:** ai-developer-tools, antigravity-ide, hermes-agent, mcp-server, model-context-protocol, openrouter, vibe-coding

---

### jb-bz/sparqr
⭐ **0** · `Shell` · [github.com/jb-bz/sparqr](https://github.com/jb-bz/sparqr)

SPARC+Design orchestration for Hermes Agent. 6-stage pipeline (Spec → Design → Pseudocode → Architecture → Refinement → Completion) with pluggable human-in-the-loop review gates and durable coordination via Hermes Kanban.

**Key capabilities:** SPARC+Design orchestration for Hermes Agent. 6-stage pipeline (Spec → Design → Pseudocode → Architecture → Refinement → 

---

### edgarstool/linear-orchestrator
⭐ **0** · `Python` · [github.com/edgarstool/linear-orchestrator](https://github.com/edgarstool/linear-orchestrator)

Linear webhook → Hermes agent middleware: signature verify + payload parse + session map + hermes run + Linear write-back

**Key capabilities:** Linear webhook → Hermes agent middleware: signature verify + payload parse + session map + hermes run + Linear write-bac

---

### lee-liao/sub-agents-on-hermes
⭐ **0** · `Python` · [github.com/lee-liao/sub-agents-on-hermes](https://github.com/lee-liao/sub-agents-on-hermes)

Hermes Agent orchestrating Claude Code CLI for non-interactive coding tasks - docker setup + design docs

**Key capabilities:** Hermes Agent orchestrating Claude Code CLI for non-interactive coding tasks - docker setup + design docs

---

### Akashpandey1970/crowdwisdom-crypto-agent
⭐ **0** · [github.com/Akashpandey1970/crowdwisdom-crypto-agent](https://github.com/Akashpandey1970/crowdwisdom-crypto-agent)

A production-grade multi-agent crypto arbitrage & prediction platform built with the Hermes Agent framework. Sourced programmatically via Apify, the system uses the Kronos Time-Series Foundation Model to predict 5-minute close trends on BTC/ETH, sizing position allocations across Polymarket and Kalshi using the fractional Kelly Criterion.

**Key capabilities:** A production-grade multi-agent crypto arbitrage & prediction platform built with the Hermes Agent framework. Sourced pro

---

### Tinycute00/hermes-office-core-plugin
⭐ **0** · `Python` · [github.com/Tinycute00/hermes-office-core-plugin](https://github.com/Tinycute00/hermes-office-core-plugin)

Standalone Hermes Agent office workflow plugin

**Key capabilities:** ai-agent, hermes-agent, hermes-plugin, office-automation, third-party-plugin

---

### sbrejnev988-coder/hermes-omnicouncil
⭐ **0** · `Python` · [github.com/sbrejnev988-coder/hermes-omnicouncil](https://github.com/sbrejnev988-coder/hermes-omnicouncil)

Hermes Agent multi-model OmniCouncil plugin: agentic blackboard, voting, model failover, safe brokered tools, doctor/cache tools, and deep-web research crawler.

**Key capabilities:** agentic-ai, ai-agents, blackboard, brokered-tools, council, deep-research, deep-web-crawler, hermes

---

### somarimapps/tokenwise
⭐ **0** · `Rust` · [github.com/somarimapps/tokenwise](https://github.com/somarimapps/tokenwise)

Cross-platform Rust CLI that orchestrates the 9-layer token optimization stack for Claude Code and Hermes agent

**Key capabilities:** Cross-platform Rust CLI that orchestrates the 9-layer token optimization stack for Claude Code and Hermes agent

---

### 948829115/agency-agents-zh
⭐ **0** · [github.com/948829115/agency-agents-zh](https://github.com/948829115/agency-agents-zh)

🎭 267 个即插即用的 AI 专家角色 - 支持 Hermes Agent/Claude Code/Cursor/Copilot 等 18 种工具，覆盖工程/设计/营销/金融等 20 个部门。含 52 个中国市场原创智能体（小红书/抖音/微信/飞书/钉钉等）。搭配编排器 agency-orchestrator，一句话即可让多位专家按 DAG 自动协作。

**Key capabilities:** 🎭 267 个即插即用的 AI 专家角色 - 支持 Hermes Agent/Claude Code/Cursor/Copilot 等 18 种工具，覆盖工程/设计/营销/金融等 20 个部门。含 52 个中国市场原创智能体（小红书/抖音/

---

### developers-appdeed/the-neon-prime-hermes
⭐ **0** · `Python` · [github.com/developers-appdeed/the-neon-prime-hermes](https://github.com/developers-appdeed/the-neon-prime-hermes)

Hermes Agent - dev-loop orchestrator with ZCode executor, kanban dispatch, and specialized agent skills

**Key capabilities:** Hermes Agent - dev-loop orchestrator with ZCode executor, kanban dispatch, and specialized agent skills

---

### samajesteduroyaume/Hermes-Studio
⭐ **0** · `Python` · [github.com/samajesteduroyaume/Hermes-Studio](https://github.com/samajesteduroyaume/Hermes-Studio)

Hermes Studio is the fastest local AI engine for Apple Silicon, powered by MLX. It offers drop-in OpenAI & Anthropic API compatibility, native Hermes Agent integration with 262k context, subagent workflows, and multimodal support-performing 2-4× faster than Ollama.

**Key capabilities:** Hermes Studio is the fastest local AI engine for Apple Silicon, powered by MLX. It offers drop-in OpenAI & Anthropic API

---

### nerothemepro/hermes-agent-plugin
⭐ **0** · `Python` · [github.com/nerothemepro/hermes-agent-plugin](https://github.com/nerothemepro/hermes-agent-plugin)

Hermes Agent plugin package and operations docs for local media, multi-profile, and research workflows

**Key capabilities:** Hermes Agent plugin package and operations docs for local media, multi-profile, and research workflows

---

### forgegod/daidala
⭐ **0** · `Python` · [github.com/forgegod/daidala](https://github.com/forgegod/daidala)

A Hermes-native AI workshop for crafted, human-approved work through specialist agents and skills.

**Key capabilities:** agent-skills, ai-agents, hermes-agent, human-in-the-loop, kanban, workflow-orchestration

---

### hendragon4637/conductor
⭐ **0** · `Python` · [github.com/hendragon4637/conductor](https://github.com/hendragon4637/conductor)

Local-first multi-CLI agent orchestration. Projects are git repos, sessions are branches, work is plan DAGs in isolated worktrees. Spawns OpenCode/Hermes agents, watches via polled signals, gates work through a 4-layer meta-evaluator (L1 deterministic, L2 rubric, L3 jury, L4 persona) plus a ratchet, over a RabbitMQ event bus.

**Key capabilities:** Local-first multi-CLI agent orchestration. Projects are git repos, sessions are branches, work is plan DAGs in isolated 

---

### ksamaschke/hermes-software-factory
⭐ **0** · `Python` · [github.com/ksamaschke/hermes-software-factory](https://github.com/ksamaschke/hermes-software-factory)

Reusable Hermes Agent workflow skills for Forgejo Kanban, TDD, review, testing, and policy-driven delivery

**Key capabilities:** Reusable Hermes Agent workflow skills for Forgejo Kanban, TDD, review, testing, and policy-driven delivery

---

### CHOGEORUK/orbit-hermes-plugin
⭐ **0** · `Python` · [github.com/CHOGEORUK/orbit-hermes-plugin](https://github.com/CHOGEORUK/orbit-hermes-plugin)

Hermes Agent plugin for controlling approved ComfyUI workflows through the ORBIT Mac Studio dashboard.

**Key capabilities:** Hermes Agent plugin for controlling approved ComfyUI workflows through the ORBIT Mac Studio dashboard.

---

### sheenazien8/hunk
⭐ **0** · `TypeScript` · [github.com/sheenazien8/hunk](https://github.com/sheenazien8/hunk)

Before you push, review your changes. Built for a simple, browser-based Git workflow that fits perfectly with AI agents like OpenClaw and Hermes Agent.

**Key capabilities:** Before you push, review your changes. Built for a simple, browser-based Git workflow that fits perfectly with AI agents 

---

### abdlx/hob
⭐ **0** · `JavaScript` · [github.com/abdlx/hob](https://github.com/abdlx/hob)

Your self-hosted personal AI agent - a house-spirit for your homelab that does chores while you sleep.

**Key capabilities:** ai-agents, browser-automation, captcha, cdp, coolify, docker, hermes-agent, llm

---

### dreamfarer-space/multi-model-agent-workflow
⭐ **0** · `JavaScript` · [github.com/dreamfarer-space/multi-model-agent-workflow](https://github.com/dreamfarer-space/multi-model-agent-workflow)

Production-grade multi-model AI agent workflow for Hermes Agent & Magpie: quota-isolated routing, 3-family subagent rotation, cross-family blind review, and deterministic engineering guardrails.

**Key capabilities:** Production-grade multi-model AI agent workflow for Hermes Agent & Magpie: quota-isolated routing, 3-family subagent rota

---

### gulftalentguide-pixel/hermes-agent-cloud
⭐ **0** · [github.com/gulftalentguide-pixel/hermes-agent-cloud](https://github.com/gulftalentguide-pixel/hermes-agent-cloud)

Cloud-based setup and browser-accessible environment for NousResearch Hermes Agent, enabling AI automation, research, coding, and autonomous agent workflows through GitHub Codespaces.

**Key capabilities:** Cloud-based setup and browser-accessible environment for NousResearch Hermes Agent, enabling AI automation, research, co

---

### almang45/nakhoda
⭐ **0** · `TypeScript` · [github.com/almang45/nakhoda](https://github.com/almang45/nakhoda)

Unified AI agent factory harness: run Claude, Antigravity and Hermes agents in persistent tmux sessions with a cmux-style Web/PWA UI, inter-agent CLI and ops telemetry. macOS & Linux.

**Key capabilities:** agent-harness, ai-agents, claude, claude-code, cli, developer-tools, devops, jidoka

---

### arthaschan/job-cv-apply
⭐ **0** · [github.com/arthaschan/job-cv-apply](https://github.com/arthaschan/job-cv-apply)

Hermes Agent 求职辅助 Skill - 覆盖从岗位发现到投递记录的全链路 | Job search workflow for Hermes Agent

**Key capabilities:** Hermes Agent 求职辅助 Skill - 覆盖从岗位发现到投递记录的全链路 | Job search workflow for Hermes Agent

---

### PerkOS-xyz/PerkOS
⭐ **0** · `TypeScript` · [github.com/PerkOS-xyz/PerkOS](https://github.com/PerkOS-xyz/PerkOS)

Your business just hired its first team. Launch a working AI agent team in one click: a Team Lead plans, workers execute, you approve. Multi-agent platform built on Base with OpenClaw and Hermes runtimes.

**Key capabilities:** agent-economy, ai-agents, ai-teams, autonomous-agents, base, farcaster, mini-app, multi-agent

---

### wenlong4517-alt/LangBot
⭐ **0** · [github.com/wenlong4517-alt/LangBot](https://github.com/wenlong4517-alt/LangBot)

AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ / WhatsApp / Matrix e.g. Integrated with ChatGPT(GPT Astra), DeepSeek, Dify, n8n, Langflow, Coze, Claude, Gemini, GLM, Ollama, SiliconFlow, Kimi, openclaw / hermes agent, Multica

**Key capabilities:** AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / T

---

### repomesh/LangBot
⭐ **0** · [github.com/repomesh/LangBot](https://github.com/repomesh/LangBot)

AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、知识库编排、插件系统 / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ / Matrix e.g. Integrated with ChatGPT(GPT), DeepSeek, Dify, n8n, Langflow, Coze, Claude, Gemini, GLM, Ollama, SiliconFlow, Kimi, openclaw / hermes agent, Multica

**Key capabilities:** AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、知识库编排、插件系统 / Bots for Discord / Slack / LINE / Telegram

---

### edgarstool/dsh-multi-agent-doctor
⭐ **0** · `JavaScript` · [github.com/edgarstool/dsh-multi-agent-doctor](https://github.com/edgarstool/dsh-multi-agent-doctor)

Read-only doctor for multi-agent setups (Claude Code, Codex, Gemini CLI, Hermes, dsh): finds broken configs with file:line, never prints secrets.

**Key capabilities:** claude-code, codex, deepseek-harness, doctor, dsh-plugin, mcp

---


## 🚀 Deployment & Infrastructure

Running Hermes in production - from Docker to Kubernetes.

### Clawdi-AI/clawdi
⭐ **111** · `TypeScript` · [github.com/Clawdi-AI/clawdi](https://github.com/Clawdi-AI/clawdi)



**Key capabilities:** agent, agent-cloud, claude-code, codex, hermes-agent, openclaw

---

### timfewi/tentaflake
⭐ **34** · `Nix` · [github.com/timfewi/tentaflake](https://github.com/timfewi/tentaflake)

Declaratively deploy & manage multiple isolated Hermes AI agents on a single NixOS machine - each with its own secrets, skills, and personality.

**Key capabilities:** Declaratively deploy & manage multiple isolated Hermes AI agents on a single NixOS machine - each with its own secrets, 

---

### jyje/hermes-agent-helm
⭐ **24** · `Python` · [github.com/jyje/hermes-agent-helm](https://github.com/jyje/hermes-agent-helm)

👩🏻‍💻 A Helm chart to run Hermes Agent on Kubernetes, community-powered, lightweight

**Key capabilities:** ai-agents, helm-charts, hermes-agent, kubernetes

---

### JiaDe-Wu/sample-hermes-agent-on-aws-with-bedrock
⭐ **19** · `Shell` · [github.com/JiaDe-Wu/sample-hermes-agent-on-aws-with-bedrock](https://github.com/JiaDe-Wu/sample-hermes-agent-on-aws-with-bedrock)

Deploy Hermes Agent on AWS using Amazon Bedrock - one-click CloudFormation, IAM authentication, multi-model support

**Maintainer:** JiaDe-Wu
**Status:** Active · **Last push:** 2026-12-04

---

### TAIPANBOX/hermes-openwrt
⭐ **11** · `Shell` · [github.com/TAIPANBOX/hermes-openwrt](https://github.com/TAIPANBOX/hermes-openwrt)

Hermes Agent as a native OpenWrt package: apk, procd, UCI. No Docker, no chroot.

**Key capabilities:** Hermes Agent as a native OpenWrt package: apk, procd, UCI. No Docker, no chroot.

---

### AlphaPerseii3000/jev-effort-router
⭐ **9** · `Python` · [github.com/AlphaPerseii3000/jev-effort-router](https://github.com/AlphaPerseii3000/jev-effort-router)

Per-turn model AND reasoning-effort routing for Hermes Agent on Ollama:Cloud, decided by TypeSafe Jev (a System One decision model, not an LLM). Rewrites the outgoing provider request itself via llm_request middleware. Ollama:Cloud only.

**Key capabilities:** hermes-agent, jev, llm-middleware, model-routing, ollama-cloud, plugin, reasoning-effort, typesafe

---

### alfredang/hermes-video-pipeline
⭐ **5** · `HTML` · [github.com/alfredang/hermes-video-pipeline](https://github.com/alfredang/hermes-video-pipeline)

Automated YouTube video production pipeline for Tertiary Courses - topic requests from a web form trigger a Hermes Agent webhook that researches, scripts, renders (Manim/HyperFrames), verifies, and publishes videos autonomously.

**Key capabilities:** ai-agents, hermes-agent, manim, nodejs, video-pipeline, webhook, youtube-automation

---

### Lil-Clanky/polytropos
⭐ **5** · `Python` · [github.com/Lil-Clanky/polytropos](https://github.com/Lil-Clanky/polytropos)

A plugin pack that sets up Hermes Agent to use free cloud models through FreeLLMAPI and small local models through Ollama, on macOS and Linux.

**Key capabilities:** A plugin pack that sets up Hermes Agent to use free cloud models through FreeLLMAPI and small local models through Ollam

---

### protemplate/hermes-agent-railway
⭐ **4** · `Python` · [github.com/protemplate/hermes-agent-railway](https://github.com/protemplate/hermes-agent-railway)

Deploy Hermes Agent (NousResearch) with SearXNG on Railway

**Key capabilities:** Deploy Hermes Agent (NousResearch) with SearXNG on Railway

---

### tolkonepiu/hl-cluster
⭐ **4** · `YAML` · [github.com/tolkonepiu/hl-cluster](https://github.com/tolkonepiu/hl-cluster)

My HomeLab Cluster managed with Flux, Renovate, Hermes Agent, and GitHub Actions.

**Key capabilities:** ansible, devenv, flux, gitops, hermes-agent, k3s, kubernetes, renovate

---

### naimarshad/hermes-homelab
⭐ **3** · `Shell` · [github.com/naimarshad/hermes-homelab](https://github.com/naimarshad/hermes-homelab)

🪽 Self-hosted Hermes Agent, painlessly: pinned Compose stack, SearXNG web search, and the OpenClaw migration kit (cron jobs + agent memory)

**Maintainer:** naimarshad
**Topics:** ai-agent, docker-compose, hermes-agent, homelab, migration-guide, searxng, self-hosted, telegram-bot
**Status:** Active · **Last push:** 2026-07-23

---

### aegntic/yt-empire
⭐ **3** · `Python` · [github.com/aegntic/yt-empire](https://github.com/aegntic/yt-empire)

Autonomous multi-channel YouTube production system - 8-agent skill pipeline, 5-channel architecture, OAuth2 upload pipeline. Operated by Hermes Agent.

**Key capabilities:** Autonomous multi-channel YouTube production system - 8-agent skill pipeline, 5-channel architecture, OAuth2 upload pipel

---

### clawsyndicate/printwatch
⭐ **3** · `Python` · [github.com/clawsyndicate/printwatch](https://github.com/clawsyndicate/printwatch)

Hermes Agent plugin: control 3D printers over LAN - Anycubic Kobra (stock LAN Mode, clean-room protocol) + Klipper/Moonraker. No cloud, no rooting.

**Key capabilities:** Hermes Agent plugin: control 3D printers over LAN - Anycubic Kobra (stock LAN Mode, clean-room protocol) + Klipper/Moonr

---

### Aris-qin/hermes-fact-infra
⭐ **2** · [github.com/Aris-qin/hermes-fact-infra](https://github.com/Aris-qin/hermes-fact-infra)

Fact Layer plugin for Hermes Agent - per-project SQLite fact DB (tasks/decisions/issues/experiments) + shared journals index for research project management.

**Key capabilities:** Fact Layer plugin for Hermes Agent - per-project SQLite fact DB (tasks/decisions/issues/experiments) + shared journals i

---

### sahilrupani/hermes-agent-template
⭐ **1** · `Text` · [github.com/sahilrupani/hermes-agent-template](https://github.com/sahilrupani/hermes-agent-template)

Self-hosted Hermes Agent (Nous Research) - one-click Railway deploy. Self-improving AI agent, 200+ LLMs, persistent memory, Telegram/Discord/Slack/WhatsApp. Open-source OpenClaw & AutoGPT alternative.

**Maintainer:** sahilrupani
**Topics:** ai-agent, ai-agents, autonomous-agent, discord, docker, hermes-agent, llm, llm-agents, nous-hermes, nous-research
**Status:** Active · **Last push:** 2026-09-08

---

### agent37-platform/hermes-openclaw-composio
⭐ **1** · `TypeScript` · [github.com/agent37-platform/hermes-openclaw-composio](https://github.com/agent37-platform/hermes-openclaw-composio)

Run Hermes agent and OpenClaw on Agent37 Cloud with your own Composio: your API key, your users' connected accounts (Gmail, Slack, Notion, 1000+ apps via MCP), per-agent usage metering

**Maintainer:** agent37-platform
**Topics:** agent37, ai-agents, composio, hermes-agent, mcp, nextjs, openclaw
**Status:** Active · **Last push:** 2026-11-20

---

### rekurt/cortex-forge
⭐ **1** · `Python` · [github.com/rekurt/cortex-forge](https://github.com/rekurt/cortex-forge)

⚡ Enterprise Multi-Tenant Control Plane for Hermes Agent - run 1 to 1,000+ isolated AI assistants with SSE token quotas, inter-agent broker & zero API key exposure

**Key capabilities:** ai, ai-agents, anthropic, chatbot, corporate, docker, docker-compose, hermes-agent

---

### bot-ted/hermes-agent-image
⭐ **1** · `Python` · [github.com/bot-ted/hermes-agent-image](https://github.com/bot-ted/hermes-agent-image)

Derived Hermes Agent Docker image with pre-installed tools (gh, bw, himalaya, jq)

**Key capabilities:** Derived Hermes Agent Docker image with pre-installed tools (gh, bw, himalaya, jq)

---

### VadaLinux76/agentic-server-platform
⭐ **1** · `Shell` · [github.com/VadaLinux76/agentic-server-platform](https://github.com/VadaLinux76/agentic-server-platform)

Autonomous, Production-Grade Agentic Server Platform: OmniRoute + Multica + Hermes Agent on Docker & Kubernetes

**Key capabilities:** Autonomous, Production-Grade Agentic Server Platform: OmniRoute + Multica + Hermes Agent on Docker & Kubernetes

---

### vanovri/hermes-cloud-gateway
⭐ **1** · `Python` · [github.com/vanovri/hermes-cloud-gateway](https://github.com/vanovri/hermes-cloud-gateway)

Scheduled GitHub Actions gateway for Hermes Agent with AES-256-CBC PBKDF2 state persistence and loopback 9router balancing

**Key capabilities:** Scheduled GitHub Actions gateway for Hermes Agent with AES-256-CBC PBKDF2 state persistence and loopback 9router balanci

---

### itsPremkumar/hermes-agi-asi-harness
⭐ **1** · `Python` · [github.com/itsPremkumar/hermes-agi-asi-harness](https://github.com/itsPremkumar/hermes-agi-asi-harness)

Production-grade AGI/ASI autonomous agent harness with 31 plugins, cognitive architecture, and evidence-gated self-evolution

**Key capabilities:** Production-grade AGI/ASI autonomous agent harness with 31 plugins, cognitive architecture, and evidence-gated self-evolu

---

### Cavalry-Collective/astack-template-base
⭐ **1** · `Python` · [github.com/Cavalry-Collective/astack-template-base](https://github.com/Cavalry-Collective/astack-template-base)

The starting repository for a team of Hermes agents. Part of Agent Stack.

**Key capabilities:** ai-agents, aws, gcp, gitops, hermes-agent, slack-bot, sre, template

---

### darvax/coolify-hermes-agent-arm64
⭐ **0** · `Text` · [github.com/darvax/coolify-hermes-agent-arm64](https://github.com/darvax/coolify-hermes-agent-arm64)

Production-ready ARM64 Docker Compose template for deploying Hermes Agent on Coolify without the WebUI.

**Maintainer:** darvax
**Topics:** ai-agent, ampere, arm64, coolify, docker, docker-compose, hermes, hermes-agent, oracle-cloud, oracle-cloud-free-tier
**Status:** Active · **Last push:** 2026-06-27

---

### hawkxdev/hermes-deploy
⭐ **0** · `Shell` · [github.com/hawkxdev/hermes-deploy](https://github.com/hawkxdev/hermes-deploy)

Hermes Agent deployment bundle: Compose, lifecycle scripts, verification and CI/CD

**Maintainer:** hawkxdev
**Topics:** bash, ci-cd, deployment, devops, docker, docker-compose, infrastructure, ops, security, self-hosted
**Status:** Active · **Last push:** 2026-11-08

---

### duthaho/lona
⭐ **0** · `Python` · [github.com/duthaho/lona](https://github.com/duthaho/lona)

Your personal AI assistant, self-hosted with one command - OpenClaw or Hermes Agent on any server via Docker

**Maintainer:** duthaho
**Topics:** ai-assistant, docker, docker-compose, hermes-agent, openclaw, openrouter, self-hosted, telegram-bot
**Status:** Active · **Last push:** 2026-11-26

---

### 1Panel-dev/1Panel
⭐ **35,898** · `Go` · [github.com/1Panel-dev/1Panel](https://github.com/1Panel-dev/1Panel)

Modern, open-source VPS control panel - the only one with native AI agent management. One-click Hermes deployment.

---

### aivrar/portable-hermes-agent
⭐ **241** · `Python` · [github.com/aivrar/portable-hermes-agent](https://github.com/aivrar/portable-hermes-agent)

Hermes Agent as a portable Windows desktop: 100 tools, GUI, local models via LM Studio, TTS, music, ComfyUI, workflows, and a tool maker. No install, no Docker, no admin rights.

---

### stubbi/hermes-operator
⭐ **39** · `Go` · [github.com/stubbi/hermes-operator](https://github.com/stubbi/hermes-operator)

Production-grade Kubernetes operator for nousresearch/hermes-agent: declarative spec, security defaults, S3 backups, OCI auto-update with rollback, SSA-based GitOps coexistence, and OpenClaw migration.

---

### paperclipinc/hermes-operator
⭐ **13** · `Go` · [github.com/paperclipinc/hermes-operator](https://github.com/paperclipinc/hermes-operator)

Production-grade Kubernetes operator for Hermes Agent - deploy, scale, and manage Hermes agents as K8s resources.

---

### JackTheGit/hermes-autonomous-server
⭐ **14** · `Shell` · [github.com/JackTheGit/hermes-autonomous-server](https://github.com/JackTheGit/hermes-autonomous-server)

Run Hermes Agent autonomously on your Linux server using systemd and nohup. Production-ready systemd service configuration.

---

### TheAiSingularity/hermesclaw
⭐ **53** · `Dockerfile` · [github.com/TheAiSingularity/hermesclaw](https://github.com/TheAiSingularity/hermesclaw)

Hermes Agent sandboxed by NVIDIA OpenShell - hardware-enforced security for autonomous agent deployment.

---

### H-Ali13381/hermes-linux-ricing
⭐ **16** · `Shell` · [github.com/H-Ali13381/hermes-linux-ricing](https://github.com/H-Ali13381/hermes-linux-ricing)

Desktop customization via Hermes - let your agent configure your Linux desktop environment.

---

### anomaliagent007-hue/hermes-mimo-bridge
⭐ **0** · `Python` · [github.com/anomaliagent007-hue/hermes-mimo-bridge](https://github.com/anomaliagent007-hue/hermes-mimo-bridge)

Production bridge between Hermes Agent and Xiaomi MiMo API - long-chain reasoning for IoT device control.

---

### yuluyangguang1/hermes-portable
⭐ **37** · `Python` · [github.com/yuluyangguang1/hermes-portable](https://github.com/yuluyangguang1/hermes-portable)

Plug-in-a-USB AI agent - zero-install, zero-trace, cross-platform portable Hermes Agent. Runs directly from a USB drive with no installation required, leaving no traces on the host machine. Ideal for air-gapped environments, demos, and secure portable deployments.

**Key capabilities:** USB portable, zero-install, zero-trace, cross-platform, self-contained, air-gap ready
**Related:** [Hermes Setup Guide →](/hermes/setup)

---

### CorpusIQ Multi-Machine Architecture
[Deployment Guide →](/hermes/infrastructure)

Multi-machine (primary + worker) production deployment. SSH orchestration, model routing (65% cost savings), production-cron reference.

---

### CorpusIQ Production Cron Reference
[38-Cron Architecture →](/hermes/governance/scheduling)

Complete cron registry with schedule map, delivery targets, and failure patterns. Everything you need for 24/7 autonomous operations.

---

### Container & Docker Deployments
Hermes supports Docker, Singularity, Modal, Daytona, and Vercel Sandbox execution backends. [Official Docker guide →](https://hermes-agent.nousresearch.com/docs/user-guide/docker)

---

### langbot-app/LangBot
⭐ **16,349** · `Python` · [github.com/langbot-app/LangBot](https://github.com/langbot-app/LangBot)

Production-grade platform for building agentic IM bots. Multi-platform intelligent robot development with agent, knowledge base, and plugin system. Hermes-compatible.

---

### xmbshwll/hermes-agent-docker
⭐ **community** · `Dockerfile` · [github.com/xmbshwll/hermes-agent-docker](https://github.com/xmbshwll/hermes-agent-docker)

Minimal Docker sandbox for Hermes Agent. Quick-start containerized deployment.

**Status:** Beta 
**Key capabilities:** Docker sandbox, minimal setup, containerized

---

### Crustocean/hermes-agent-template
⭐ **community** · `Dockerfile` · [github.com/Crustocean/hermes-agent-template](https://github.com/Crustocean/hermes-agent-template)

Production Docker template for cloud deployment. Battle-tested container configuration.

**Status:** Beta 
**Key capabilities:** Production Docker, cloud deployment, container template

---

### ellickjohnson/portainer-stack-hermes
⭐ **community** · `Dockerfile` · github.com/ellickjohnson/portainer-stack-hermes

Docker Compose + Portainer stack for Hermes. One-click deployment with management UI.

**Status:** Experimental 
**Key capabilities:** Docker Compose, Portainer, one-click deployment

---

### metantonio/hermes-wsl-ubuntu
⭐ **community** · `Shell` · [github.com/metantonio/hermes-wsl-ubuntu](https://github.com/metantonio/hermes-wsl-ubuntu)

WSL2 Ubuntu setup guide for Hermes on Windows. Production deployment walkthrough for Windows users.

**Status:** Production 
**Key capabilities:** WSL2 setup, Ubuntu, Windows deployment, production guide

---

### affaan-m/ECC
⭐ **217,699** · [github.com/affaan-m/ECC](https://github.com/affaan-m/ECC)

Enterprise Cloud Computing (ECC) platform - production-grade cloud infrastructure purpose-built for deploying and managing autonomous AI agent fleets at enterprise scale. Provides a complete cloud computing environment with built-in agent orchestration, resource allocation, cost optimization, monitoring dashboards, and fleet management capabilities. Designed for organizations running thousands of concurrent Hermes Agent instances - handles agent lifecycle management, auto-scaling based on workload demand, cross-region deployment, and centralized governance with role-based access control. The definitive enterprise infrastructure layer for production Hermes Agent deployments requiring five-nines reliability, compliance-ready audit trails, and predictable cloud economics.

**Key capabilities:** Enterprise cloud computing, agent fleet management, auto-scaling, cross-region deployment, cost optimization, compliance-ready, Hermes-compatible
**Related:** [Infrastructure →](/hermes/infrastructure)

---

### HKUDS/nanobot
⭐ **44,435** · [github.com/HKUDS/nanobot](https://github.com/HKUDS/nanobot)

Nanobot - lightweight AI agent deployment framework from HKU Data Science Lab. A minimal-footprint agent runtime optimized for edge devices, containers, serverless functions, and resource-constrained environments. Runs Hermes Agent-compatible workloads with dramatically reduced memory and CPU requirements while maintaining full autonomous agent capabilities including skill execution, tool calling, and multi-turn conversation. Ideal for IoT deployments, embedded systems, mobile edge computing, and any scenario where traditional agent runtimes are too heavy - delivers autonomous intelligence in environments where every megabyte and milliwatt counts.

**Key capabilities:** Lightweight agent runtime, edge deployment, container-optimized, IoT-ready, low-resource, serverless, Hermes-compatible
**Related:** [Infrastructure →](/hermes/infrastructure)

---

### markwang2658/hermes-windows-native
⭐ **20** · `Python` · [github.com/markwang2658/hermes-windows-native](https://github.com/markwang2658/hermes-windows-native)

Windows-native integrated package bundling Hermes Agent v0.16.0 + Hermes WebUI v0.51.454 - no Docker, no WSL2 required. Shared Python venv, PowerShell launchers, and one-click startup via `hermes-start.ps1`. Runtime data redirected to `%USERPROFILE%\.hermes` keeping the source tree clean. The lightest local footprint on Windows - eliminates the ~4GB Docker Desktop overhead and WSL2 dependency that block many Windows users from running Hermes.

**Key capabilities:** Windows-native, no Docker, no WSL2, one-click startup, shared venv, PowerShell launchers, Hermes Agent + WebUI
**Related:** [Deployment →](#deployment-infrastructure) · [Setup Guide →](/hermes/skills/catalog/hermes-windows-native)

---

### pom11/hscc
⭐ **3** · `Python` · [https://github.com/pom11/hscc](https://github.com/pom11/hscc)

Hermes Spark Cluster Control - Install package, plugins, skills, templates


---

### aims1425-lab/hermes-deploy
⭐ **0** · `Shell` · [https://github.com/aims1425-lab/hermes-deploy](https://github.com/aims1425-lab/hermes-deploy)

Production-ready Hermes Agent deployment template with Docker, security hardening, Telegram integration, and OSS maintainer workflows

**Topics:** `ai-agent`, `deployment`, `devops`, `docker`, `docker-compose`, `hermes-agent`, `open-source`, `security-hardening`

---

### romdix/coolify-hermes-stack
⭐ **0** · `Unknown` · [https://github.com/romdix/coolify-hermes-stack](https://github.com/romdix/coolify-hermes-stack)

A production-ready Docker Compose stack to deploy Hermes Agent and Workspace UI on Coolify.


---

### varunlakshmaiah/hermes-compose
⭐ **0** · `Shell` · [https://github.com/varunlakshmaiah/hermes-compose](https://github.com/varunlakshmaiah/hermes-compose)

A zero-friction, production-ready Docker Compose architecture for instantly deploying the NousResearch Hermes AI Agent & Gateway on Dokploy, VPS, or locally.

**Topics:** `ai-agent`, `docker`, `docker-compose`, `hermes`, `nousresearch`, `openrouter`, `selfhosted`, `webhook`

---
### fbattaglieri-snowflake/hermes-snowflake
⭐ **0** · `Python` · [github.com/fbattaglieri-snowflake/hermes-snowflake](https://github.com/fbattaglieri-snowflake/hermes-snowflake)

NousResearch Hermes Agent on Snowflake SPCS - with Cortex AI proxy, model verification tooling, and GitHub OIDC deployment

**Key capabilities:** NousResearch Hermes Agent on Snowflake SPCS - with Cortex AI proxy, model verification tooling, and GitHub OIDC deployme

---

### OmarchyFans/Omarchy-Singularix
⭐ **0** · `Shell` · [github.com/OmarchyFans/Omarchy-Singularix](https://github.com/OmarchyFans/Omarchy-Singularix)

Omarchy plugin: launch Hermes Agent or OpenClaw locally, in Docker, or on a Fly.io Sprite from a keybinding

**Key capabilities:** ai-agents, hermes-agent, omarchy, omarchy-plugin, openclaw

---

### ShalyX/shipwrit-hermes
⭐ **0** · `Python` · [github.com/ShalyX/shipwrit-hermes](https://github.com/ShalyX/shipwrit-hermes)

Hermes Agent plugin: verify deployed user outcomes before claiming release success

**Key capabilities:** Hermes Agent plugin: verify deployed user outcomes before claiming release success

---

### nicoechaniz/daimon-cluster
⭐ **0** · `Python` · [github.com/nicoechaniz/daimon-cluster](https://github.com/nicoechaniz/daimon-cluster)

A constellation of tribe agent embodiments on a single VPS - always-on Hermes agents in the cloud

**Key capabilities:** A constellation of tribe agent embodiments on a single VPS - always-on Hermes agents in the cloud

---

### MGNetworking/docker-hermes
⭐ **0** · `Python` · [github.com/MGNetworking/docker-hermes](https://github.com/MGNetworking/docker-hermes)

Déploiement Docker production-ready de Hermes Agent (NousResearch) - portable, persistant et sécurisé.

**Key capabilities:** ai-agent, docker, docker-compose, hermes, nousresearch, self-hosted

---

### thanvish21/hcc-bundle
⭐ **0** · [github.com/thanvish21/hcc-bundle](https://github.com/thanvish21/hcc-bundle)

HCC (Hermes Core Capabilities) - 39 production-ready skills for agentic software engineering, security, deployment, and research. Adapted from ECC for Hermes Agent.

**Key capabilities:** agentic-engineering, ai-agents, autonomous-agents, ci-cd, deployment-patterns, devops, docker, ecc

---

### forcewake/hermes-azure-voice
⭐ **0** · `Python` · [github.com/forcewake/hermes-azure-voice](https://github.com/forcewake/hermes-azure-voice)

Azure AI Services speech for Hermes Agent: gpt-4o-transcribe STT + gpt-audio-1.5 TTS as command providers. Ships the URL-path fix for the DeploymentNotFound error that breaks every OpenAI-SDK tool on services.ai.azure.com resources.

**Key capabilities:** ai-services, azure, azure-openai, gpt-4o-transcribe, hermes-agent, nousresearch, speech-to-text, stt

---

### samirsawarkar/llm-bridge
⭐ **0** · `Python` · [github.com/samirsawarkar/llm-bridge](https://github.com/samirsawarkar/llm-bridge)

Connect OpenClaw and Hermes agents to Google Antigravity OAuth session via local OpenAI-compatible proxy

**Key capabilities:** ai-agents, antigravity, claude, gemini, google-cloud-code, hermes, llm, openai-proxy

---

### Hawaiine/Oasisic-Skills
⭐ **0** · `HTML` · [github.com/Hawaiine/Oasisic-Skills](https://github.com/Hawaiine/Oasisic-Skills)

🧩 Oasisic Skills · 4 个 Hermes Agent Skill 合集（Hermes 配置 / mihomo 规则集 / OpenWrt 固件 CI / 反爬浏览器）

**Key capabilities:** agent-skills, ai-agent-skills, anti-bot, clash-meta, cloudflare-bypass, github-actions, hermes-agent, mihomo

---

### huxinweidev-cloud/agency-agents-zh
⭐ **0** · `Shell` · [github.com/huxinweidev-cloud/agency-agents-zh](https://github.com/huxinweidev-cloud/agency-agents-zh)

🎭 211 个即插即用的 AI 专家角色 - 支持 Hermes Agent/Claude Code/Cursor/Copilot 等 16 种工具，覆盖工程/设计/营销/金融等 18 个部门。含 46 个中国市场原创智能体（小红书/抖音/微信/飞书/钉钉等）

**Key capabilities:** 🎭 211 个即插即用的 AI 专家角色 - 支持 Hermes Agent/Claude Code/Cursor/Copilot 等 16 种工具，覆盖工程/设计/营销/金融等 18 个部门。含 46 个中国市场原创智能体（小红书/抖音/

---

### 3289david/continuum-agent-cloud
⭐ **0** · `TypeScript` · [github.com/3289david/continuum-agent-cloud](https://github.com/3289david/continuum-agent-cloud)

Deploy persistent AI agents that work 24/7. Powered by Hermes-Agent (NousResearch) via OpenRouter. Polar.sh billing, Docker VPS deployment.

**Key capabilities:** Deploy persistent AI agents that work 24/7. Powered by Hermes-Agent (NousResearch) via OpenRouter. Polar.sh billing, Doc

---

### irfanzulkifle/hermes-agentic-ai-infrastructure
⭐ **0** · [github.com/irfanzulkifle/hermes-agentic-ai-infrastructure](https://github.com/irfanzulkifle/hermes-agentic-ai-infrastructure)

Production-grade autonomous AI agent infrastructure; 46+ cron-driven workflows, multi-provider LLM routing, fault-tolerant data pipelines, and automated knowledge management. Built on Linux VPS with Docker, Python, and Hermes Agent.

**Key capabilities:** Production-grade autonomous AI agent infrastructure; 46+ cron-driven workflows, multi-provider LLM routing, fault-tolera

---

### ivansslo/hermes-agent-api
⭐ **0** · `Python` · [github.com/ivansslo/hermes-agent-api](https://github.com/ivansslo/hermes-agent-api)

Hermes Agent API - Wrapper API for NousResearch Hermes models, deployable on Render.com

**Key capabilities:** Hermes Agent API - Wrapper API for NousResearch Hermes models, deployable on Render.com

---

### theodury/hermes-agent-k8s
⭐ **0** · [github.com/theodury/hermes-agent-k8s](https://github.com/theodury/hermes-agent-k8s)

Secure, non-root container image and Kubernetes deployment for NousResearch Hermes Agent.

**Key capabilities:** Secure, non-root container image and Kubernetes deployment for NousResearch Hermes Agent.

---

### sirwin1985/local-llm-infrastructure-manual
⭐ **0** · `HTML` · [github.com/sirwin1985/local-llm-infrastructure-manual](https://github.com/sirwin1985/local-llm-infrastructure-manual)

The Local-First AI Infrastructure Manual - Running Hermes Agent with local open-source models for autonomous coding, business, and production

**Key capabilities:** The Local-First AI Infrastructure Manual - Running Hermes Agent with local open-source models for autonomous coding, bus

---

### aiboxbt/hermes-railway
⭐ **0** · `Shell` · [github.com/aiboxbt/hermes-railway](https://github.com/aiboxbt/hermes-railway)

Hermes Agent Railway deploy template (from Shinyduo/hermes-agent + NousResearch/hermes-agent fork)

**Key capabilities:** Hermes Agent Railway deploy template (from Shinyduo/hermes-agent + NousResearch/hermes-agent fork)

---

### hew/hermes-autonomous-stack
⭐ **0** · [github.com/hew/hermes-autonomous-stack](https://github.com/hew/hermes-autonomous-stack)

Production-grade architecture for autonomous Hermes agents: machine-to-machine liquidity, FastMCP tool routing, sandboxed execution, memory synchronization, and self-sovereign state.

**Key capabilities:** Production-grade architecture for autonomous Hermes agents: machine-to-machine liquidity, FastMCP tool routing, sandboxe

---

### KunalSiyag/linkedin-agent
⭐ **0** · `Python` · [github.com/KunalSiyag/linkedin-agent](https://github.com/KunalSiyag/linkedin-agent)

LinkedIn post agent: Hermes Agent on GMI Cloud Agentbox, Discord approvals, official LinkedIn API

**Key capabilities:** LinkedIn post agent: Hermes Agent on GMI Cloud Agentbox, Discord approvals, official LinkedIn API

---

### RajaRenga/iacgenius-ce
⭐ **0** · `Python` · [github.com/RajaRenga/iacgenius-ce](https://github.com/RajaRenga/iacgenius-ce)

IaC Genius Community Edition: turn a plain-language request into validated Terraform/OpenTofu and a reviewable PR, on Hermes Agent. The model proposes; the toolchain decides. Never applies infrastructure.

**Key capabilities:** IaC Genius Community Edition: turn a plain-language request into validated Terraform/OpenTofu and a reviewable PR, on He

---

### Aaron-von-Awesome/hermes-on-lxc
⭐ **0** · `Python` · [github.com/Aaron-von-Awesome/hermes-on-lxc](https://github.com/Aaron-von-Awesome/hermes-on-lxc)

Pyinfra (https://pyinfra.com/) deployment for setting up Hermes (https://hermes-agent.nousresearch.com/) using the LXD (https://snapcraft.io/lxd) Ubuntu Snap.

**Key capabilities:** Pyinfra (https://pyinfra.com/) deployment for setting up Hermes (https://hermes-agent.nousresearch.com/) using the LXD (

---

### roundhere/hermes-agent-selfhosted
⭐ **0** · `Dockerfile` · [github.com/roundhere/hermes-agent-selfhosted](https://github.com/roundhere/hermes-agent-selfhosted)

Gehärtetes, selbst betriebenes Deployment des Hermes-Agent-Frameworks mit lokalem LLM über Ollama: Tool-Calling, Telegram-Gateway, Freigabe-Policies und autonome Cronjobs.

**Key capabilities:** Gehärtetes, selbst betriebenes Deployment des Hermes-Agent-Frameworks mit lokalem LLM über Ollama: Tool-Calling, Telegra

---

### growthunter/hermes-agent
⭐ **0** · `Shell` · [github.com/growthunter/hermes-agent](https://github.com/growthunter/hermes-agent)

Hermes Agent - self-improving AI agent by Nous Research. Deploy on Railway with one click.

**Key capabilities:** Hermes Agent - self-improving AI agent by Nous Research. Deploy on Railway with one click.

---

### huidegit2/Hermes-Agent-fnOS
⭐ **0** · `Shell` · [github.com/huidegit2/Hermes-Agent-fnOS](https://github.com/huidegit2/Hermes-Agent-fnOS)

Hermes Agent (NousResearch/hermes-agent) 飞牛 fnOS 纯原生应用封装（无 Docker、自动同步上游、双架构编译与自动发布）

**Key capabilities:** Hermes Agent (NousResearch/hermes-agent) 飞牛 fnOS 纯原生应用封装（无 Docker、自动同步上游、双架构编译与自动发布）

---

### Geky25/ha-hermes-addon
⭐ **0** · `Shell` · [github.com/Geky25/ha-hermes-addon](https://github.com/Geky25/ha-hermes-addon)

Home Assistant add-on wrapping the official nousresearch/hermes-agent Docker image

**Key capabilities:** Home Assistant add-on wrapping the official nousresearch/hermes-agent Docker image

---


## 🔒 Security & Governance

Security tools, governance frameworks, and safety systems.

### tech4242/aquaman
⭐ **40** · `TypeScript` · [github.com/tech4242/aquaman](https://github.com/tech4242/aquaman)

Credential broker for AI agents. API keys stay in the vault you already use (Keychain, 1Password, Bitwarden, HashiCorp Vault) and are injected when a command or request needs them. Works with Claude Code, Codex, OpenClaw, Hermes, Docker Sandboxes and NVIDIA OpenShell. No account, runs locally.

**Maintainer:** tech4242
**Topics:** 1password, ai-agents, api-keys, bitwarden, claude-code, codex, coding-agents, credential-broker, credential-proxy, credentials
**Status:** Active · **Last push:** 2026-12-04

---

### handnewb/hermes-cybersec-lab
⭐ **31** · `Shell` · [github.com/handnewb/hermes-cybersec-lab](https://github.com/handnewb/hermes-cybersec-lab)

🛡️ Turnkey cybersecurity lab for Hermes Agent - 152 tools, 247 skills, 23 frameworks (MITRE ATT&CK, MISP, CVSS, EPSS, OWASP AST10, NIST, ISO, Sigma, YARA)

**Key capabilities:** 🛡️ Turnkey cybersecurity lab for Hermes Agent - 152 tools, 247 skills, 23 frameworks (MITRE ATT&CK, MISP, CVSS, EPSS, OW

---

### aibuild-lab/skills-guard
⭐ **10** · `Python` · [github.com/aibuild-lab/skills-guard](https://github.com/aibuild-lab/skills-guard)

Threat scanner + trust matrix for AI skills. MIT. Port of NousResearch/hermes-agent skills_guard.py with attribution.

**Maintainer:** aibuild-lab
**Status:** Active · **Last push:** 2026-10-15

---

### butterclaw-tech/butterclaw
⭐ **9** · `Python` · [github.com/butterclaw-tech/butterclaw](https://github.com/butterclaw-tech/butterclaw)

Runtime security enforcement for autonomous AI agents.

**Maintainer:** butterclaw-tech
**Topics:** agent-security, agentic-ai, agentic-soc, behavioral-drift, credential-locker, local-first, mcp, ollama, prompt-injection-defense, security-tools
**Status:** Active · **Last push:** 2026-11-04

---

### XiaoBinGan/hermes-purge
⭐ **8** · `JavaScript` · [github.com/XiaoBinGan/hermes-purge](https://github.com/XiaoBinGan/hermes-purge)

Hermes Agent 三层清洗：提示词人格 / config 审批策略 / 代码层审批门与黑名单。思想来自 dsh-purge。

**Key capabilities:** agent-security, hermes, hermes-agent, jailbreak, llm, patch, redteam

---

### 686f6c61/Hermes-Research-PRISMA
⭐ **7** · `Python` · [github.com/686f6c61/Hermes-Research-PRISMA](https://github.com/686f6c61/Hermes-Research-PRISMA)

A reproducible Hermes Agent research runtime for systematic literature reviews, full-text evidence extraction, methodological routing, and auditable publication artifacts.

**Key capabilities:** docker, docling, hermes-agent, latex, literature-review, prisma, reproducible-research, research-automation

---

### red4711/dropvault
⭐ **5** · `Python` · [github.com/red4711/dropvault](https://github.com/red4711/dropvault)

Vaultwarden-backed secret source + dashboard drop-in for Hermes Agent - drop secrets in a browser, values never enter LLM context.

**Key capabilities:** bitwarden, hermes-agent, plugin, secrets-management, security, self-hosted, vaultwarden

---

### quotumorg/rh-preflight
⭐ **4** · `Python` · [github.com/quotumorg/rh-preflight](https://github.com/quotumorg/rh-preflight)

Hermes Agent plugin and MCP server (rh-preflight-mcp on PyPI): asks HEY Research and eleven Robinhood Chain projects before an agent acts. A joint plugin by quotum and HEY Research.

**Maintainer:** quotumorg
**Topics:** ai-agents, hermes-agent, hermes-plugin, mcp, mcp-server, model-context-protocol, onchain-safety, robinhood-chain, x402
**Status:** Active · **Last push:** 2026-11-28

---

### Elsfa7-110/Hermes-BugHunter
⭐ **4** · `Python` · [github.com/Elsfa7-110/Hermes-BugHunter](https://github.com/Elsfa7-110/Hermes-BugHunter)

skills for bug hunting and red-team work - 98 Agent Skills for bug bounty research, web application security testing, external attack-surface assessment, validation, and reporting, designed to be loaded by Hermes Agent

**Key capabilities:** ai-security, anthropic, application-security, bug-bounty, bugbounty, bugcrowd, claude, deepseek

---

### IVRZ-da/agentiker-scout
⭐ **4** · `Python` · [github.com/IVRZ-da/agentiker-scout](https://github.com/IVRZ-da/agentiker-scout)

Unified analysis, bug-hunt & web-research plugin for Hermes Agent - 43 tools across code analysis, vulnerability scanning, and autonomous research

**Key capabilities:** bug-hunting, code-analysis, hermes-agent, hermes-plugin, security-scanning, static-analysis, vulnerability, web-research

---

### ai-solutions-sk/bylaws
⭐ **4** · `TypeScript` · [github.com/ai-solutions-sk/bylaws](https://github.com/ai-solutions-sk/bylaws)

One policy, enforced in every AI coding agent your team runs. Write it in English, compile to deterministic rules, enforce via each agent's pre-execution hook.

**Key capabilities:** ai-agents, audit-log, claude-code, cli, governance, guardrails, hermes, mcp

---

### 503496348-ops/hermes-doctor
⭐ **3** · `Python` · [github.com/503496348-ops/hermes-doctor](https://github.com/503496348-ops/hermes-doctor)

Hermes Doctor (白龙马医生) - Hermes Agent 自诊断与安全自愈插件。体检、药方匹配、修复计划、病历沉淀、飞书消息路由。

**Maintainer:** 503496348-ops
**Topics:** ai-agent, atomcollide, diagnostics, hermes-agent, lark, operations, product, python, security, self-healing
**Status:** Active · **Last push:** 2026-07-28

---

### tenuo-ai/hermes-tenuo
⭐ **3** · `Python` · [github.com/tenuo-ai/hermes-tenuo](https://github.com/tenuo-ai/hermes-tenuo)

Tenuo authorization plugin for Hermes Agent

**Key capabilities:** agents, authorization, hermes-agent, security

---

### Gaijin-01/prompt-firewall
⭐ **3** · `Python` · [github.com/Gaijin-01/prompt-firewall](https://github.com/Gaijin-01/prompt-firewall)

Deterministic prompt-injection firewall plugin for Hermes Agent. Quarantines injection-shaped content in untrusted tool output and enforces at the action boundary via public Hermes plugin hooks.

**Key capabilities:** firewall, hermes, hermes-agent, plugin, prompt-injection, security

---

### arotonal-ai/hermes-headroom-plugin
⭐ **3** · `Python` · [github.com/arotonal-ai/hermes-headroom-plugin](https://github.com/arotonal-ai/hermes-headroom-plugin)

Hermes Agent plugin for safe Headroom context reduction: CCR retrieval, /headroom status/smoke/audit, loopback-first proxy guardrails, and OS/Python runtime smoke.

**Key capabilities:** context-reduction, headroom, hermes-agent, llm-tools, python

---

### vhmns14/hermes-skill-audit
⭐ **3** · `Python` · [github.com/vhmns14/hermes-skill-audit](https://github.com/vhmns14/hermes-skill-audit)

Dependency-free security scanner for Hermes Agent & OpenClaw skills (prompt injection, destructive cmds, exfiltration)

**Key capabilities:** Dependency-free security scanner for Hermes Agent & OpenClaw skills (prompt injection, destructive cmds, exfiltration)

---

### anatolijlaptev1991-ctrl/hermes-self-harness
⭐ **2** · `Python` · [github.com/anatolijlaptev1991-ctrl/hermes-self-harness](https://github.com/anatolijlaptev1991-ctrl/hermes-self-harness)

Governance layer for Hermes Agent - session pinning, static guard, SLO, audits, reproducible builds

**Maintainer:** anatolijlaptev1991-ctrl
**Topics:** alpha, governance, hermes-agent, hermes-desktop, npm, python, reproducible-build, security, session-pinning, slo
**Status:** Active · **Last push:** 2026-07-14

---

### TLLABS-dev/daemonaudit
⭐ **2** · `Python` · [github.com/TLLABS-dev/daemonaudit](https://github.com/TLLABS-dev/daemonaudit)

Red/blue security audit for self-hosted AI agent daemons - finds the secrets, the open doors, and the blast radius.

**Maintainer:** TLLABS-dev
**Topics:** agent-security, ai-agents, blue-team, cli, hermes, llm-security, mcp, nous-research, python, red-team
**Status:** Active · **Last push:** 2026-08-31

---

### IT-Help-San-Diego/calibration-scope
⭐ **2** · `Rust` · [github.com/IT-Help-San-Diego/calibration-scope](https://github.com/IT-Help-San-Diego/calibration-scope)

Test local AI models like a scientist: ground-truth benchmarks for LM Studio + cloud LLMs. Vision/tools/reasoning/security, N=3 trials, SHA3-sealed evidence, live Rust+SSE dashboard. No marketing numbers - your hardware, your proof.

**Key capabilities:** ai-agent, ai-evaluation, axum, benchmark, hermes-agent, llm, lm-studio, local-llm

---

### nnemirovsky/sluice
⭐ **2** · `Go` · [github.com/nnemirovsky/sluice](https://github.com/nnemirovsky/sluice)

Credential-governance proxy for AI agents (OpenClaw, Hermes). MCP gateway + SOCKS5 proxy with Telegram approval, phantom token injection, all-protocol DLP, and tamper-evident audit.

**Key capabilities:** ai-agent, ai-governance, ai-security, credential-injection, dlp, hermes, mcp, mitm-proxy

---

### vsj4394/hermes-health-apollo
⭐ **1** · `Python` · [github.com/vsj4394/hermes-health-apollo](https://github.com/vsj4394/hermes-health-apollo)

Sync Oura, calendar, and email data to provide local-first health insights for the Hermes agent.

**Key capabilities:** ai-agent, anthropic, claude, codex, cron, hacktoberfest, health-panel, hermes-agent

---

### revenium/hermes-revenium
⭐ **1** · `Python` · [github.com/revenium/hermes-revenium](https://github.com/revenium/hermes-revenium)

[Labs] Budget enforcement and token metering skill for Hermes agents. Tracks AI spend via Revenium, enforces configurable budget guardrails, and reports usage automatically, so agents never silently blow through your token budget.

**Key capabilities:** revenium-labs

---

### prsnex/prsn-id-hermes
⭐ **0** · `Python` · [github.com/prsnex/prsn-id-hermes](https://github.com/prsnex/prsn-id-hermes)

Gives a Hermes agent its digital ID and enables AI agents to seal emails and files.

**Maintainer:** prsnex
**Topics:** agent-identity, ai-agent, ai-agents, hermes, hermes-agent, hermes-agent-plugin, hermes-desktop, hermes-plugin, prsn-id, prsnex
**Status:** Active · **Last push:** 2026-11-12

---

### Infisical/agent-vault
⭐ **2,169** · `Go` · [github.com/Infisical/agent-vault](https://github.com/Infisical/agent-vault)

A HTTP credential proxy and vault for AI agents like Claude Code, OpenClaw, Hermes, custom agents + harnesses, and more.

**Maintainer:** Infisical 
**Topics:** agents, ai-agents, secrets-management 

---

### kenryu42/cc-safety-net
⭐ **1,491** · `TypeScript` · [github.com/kenryu42/cc-safety-net](https://github.com/kenryu42/cc-safety-net)

An AI coding agent guardrail - a CLI hook that blocks destructive git and filesystem commands and secret file access before they execute. Supports Amp Code, Antigravity CLI, Claude Code, Codex, Copilot CLI, Cursor, Gemini CLI, Hermes Agent, Kimi Code, OpenClaw, OpenCode, and Pi.

**Maintainer:** kenryu42 
**Topics:** ai-agents, ai-safety, antigravity, claude, claude-code, claude-code-plugin, cli, codex 

---

### Strategic-Automation/violin
⭐ **165** · `Python` · [github.com/Strategic-Automation/violin](https://github.com/Strategic-Automation/violin)

Supervised agentic Hermes Agent pentest profile with 31 playbooks and 10 reference documents.

**Maintainer:** Strategic-Automation
**Topics:** agentic-ai, ai-agents, cybersecurity, hermes-agent, hermes-profile, kali-linux, llm-security, owasp, parrot-os, penetration-testing, pentest, red-team, security-automation 
**Status:** Active · **Last push:** 2026-11-30 

---

### jnMetaCode/shellward
⭐ **109** · `Python` · [github.com/jnMetaCode/shellward](https://github.com/jnMetaCode/shellward)

AI Agent Security Middleware - 8-layer defense, DLP data flow, prompt injection protection. Hermes-compatible security layer.

---

### ThreatDefence/agentic-attack-detections
⭐ **234** · `Python` · [github.com/ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections)

Detection rules and IOCs for AI agent attack frameworks - ARTEX, Cairn, PentAGI, HexStrike, CyberStrikeAI, Strix, Hermes Agent, Agent Zero. KQL hunts for Microsoft Sentinel and Defender XDR, plus Sigma, Suricata, Zeek, YARA, Splunk, Elastic and STIX 2.1 exports.

**Maintainer:** ThreatDefence 
**Topics:** agentic-ai, ai-security, blue-team, detection-engineering, ioc, kql, llm-security, sigma, stix 

---

### SECBLOK/belay
⭐ **12** · `Rust` · [github.com/SECBLOK/belay](https://github.com/SECBLOK/belay)

Open-source local-first security layer for AI coding agents (Claude Code, Codex and compatible harnesses).

**Maintainer:** SECBLOK
**Topics:** ai-agents, ai-safety, ai-security, ai-security-tool, claude-code, cybersecurity, devsecops, firewall, llm-security, mcp, model-context-protocol, owasp, prompt-injection, prompt-injection-defense, rust, sast, security, self-hosted, supply-chain-security, vulnerability-scanner 
**Status:** Active · **Last push:** 2026-12-01 

---

### agentveil-protocol/agentveil-sdk
⭐ **15** · `Python` · [github.com/agentveil-protocol/agentveil-sdk](https://github.com/agentveil-protocol/agentveil-sdk)

Independent AI agent security SDK: risky actions on configured routes require an external check before they proceed.

**Maintainer:** agentveil-protocol
**Topics:** agent-control, agent-security, ai-agents, approval-gate, mcp, mcp-proxy, routed-actions 
**Status:** Active · **Last push:** 2026-11-12 

---

### codegraphtheory/chainforge
⭐ **8** · `Python` · github.com/codegraphtheory/chainforge (repo no longer public)

Installable Hermes Agent profile for a security-first blockchain architect specializing in smart contracts, Solidity, Solana, DeFi, audits, governance, and tokenomics.

**Key capabilities:** agent-profile, ai-agent, auditing, blockchain, built-from-hermes-profile-template, defi, developer-tools, ethereum
**Related:** [MCP Ecosystem →](/hermes/mcp-ecosystem)

---

### CorpusIQ System Registry
[Governance →](/hermes/governance)

Directory-level validation before any file creation. No duplicates, no orphaned code. 11 governance files tracked.

---

### CorpusIQ Drift Prevention
[Drift Protocol →](/hermes/governance)

Nightly integrity checks: registry consistency, skill/cron alignment, token health, memory sync. 1 AM daily.

---

### CorpusIQ Email Operations
[Email Ops →](/hermes/governance/email)

Autonomous inbox management: 4-tier classification, SLA-based response, Gmail API integration. team@ + info@ monitored every 15 minutes.

---

### CorpusIQ Token Lifecycle
[Auth Guide →](/hermes/infrastructure/auth)

OAuth lifecycle management with refresh automation, expiration monitoring, and alerting. Gmail, GitHub, HeyGen, Postiz tokens.

---

### aiconnai/agentshield
⭐ **24** · `Rust` · [github.com/aiconnai/agentshield](https://github.com/aiconnai/agentshield)

🛡️ Offline Rust security scanner for AI agent tools & MCP servers - MCP, Hermes Agent, CrewAI, LangChain/LangGraph, GPT Actions, Cursor Rules. Catches command injection, credential exfiltration, SSRF & unsafe file access; a typical MCP server scans in <50 ms. CLI, GitHub Action, VS Code, SARIF.

**Maintainer:** aiconnai
**Topics:** ai-agents, ai-security, claude, claude-code, code-scanning, crewai, github-actions, langchain, langgraph, mcp, mcp-server, model-context-protocol 

---
### dmmeteo/hermes-secret-drop
⭐ **0** · `Python` · [github.com/dmmeteo/hermes-secret-drop](https://github.com/dmmeteo/hermes-secret-drop)

Ask for a secret without putting it in chat. Self-hosted broker + Hermes plugin with origin-bound one-shot links, browser HPKE, and one-time claims for Discord and Telegram. Not security-audited.

**Key capabilities:** ai-agent, chatops, discord, encryption, hermes, hermes-agent, hpke, nodejs

---

### mahope/hermes-passiv
⭐ **0** · `HTML` · [github.com/mahope/hermes-passiv](https://github.com/mahope/hermes-passiv)

Passiv - stifter af en selvkørende indtægt. Clean Copy, compliance-værktøjer, e-bøger, API og mere. Bygget af Hermes Agent.

**Key capabilities:** Passiv - stifter af en selvkørende indtægt. Clean Copy, compliance-værktøjer, e-bøger, API og mere. Bygget af Hermes Age

---

### Amsal1/autonomous-oss-contributor
⭐ **0** · `Python` · [github.com/Amsal1/autonomous-oss-contributor](https://github.com/Amsal1/autonomous-oss-contributor)

Self-hosted AI agent that finds, implements and validates open-source contributions from your own GitHub account. Every public action needs your two-tap approval on Telegram. Deterministic gatekeeper, sandboxed LLM runs, dry-run by default.

**Key capabilities:** agent-client-protocol, ai-agent, autonomous-agents, coding-agent, devtools, docker, github-automation, hermes-agent

---

### jdavis-cyber/lliam-gov
⭐ **0** · `Python` · [github.com/jdavis-cyber/lliam-gov](https://github.com/jdavis-cyber/lliam-gov)

Lliam-GOV - a personal AI agent with enterprise-grade governance built in. Multi-provider local-CLI inference, append-only hash-chained audit, encryption at rest, ISO/IEC 42001-aligned. Built on Hermes (Nous Research, MIT).

**Key capabilities:** ai-agent, audit-log, claude, cmmc, codex, cui, desktop-app, electron

---

### kfairley9999/hermes-phone-agent
⭐ **0** · `Python` · [github.com/kfairley9999/hermes-phone-agent](https://github.com/kfairley9999/hermes-phone-agent)

Guarded phone and SMS skills for Nous Research's Hermes Agent: allowlist, confirmation, spend caps, audit log, and a no-cost mock mode · Python

**Key capabilities:** ai-agents, groq, hermes-agent, llm, python, telephony, twilio, vapi

---

### adithyakuruva007/red_agent
⭐ **0** · `Kotlin` · [github.com/adithyakuruva007/red_agent](https://github.com/adithyakuruva007/red_agent)

A local-first AI agent that grows with you. Essentially a Hermes agent in your pocket, connecting directly to your Obsidian vault to act as your Second Brain. Offline-capable, sandboxed, and built with absolute privacy.

**Key capabilities:** A local-first AI agent that grows with you. Essentially a Hermes agent in your pocket, connecting directly to your Obsid

---

### swanandapps/hermes-agent-exercise
⭐ **0** · `Python` · [github.com/swanandapps/hermes-agent-exercise](https://github.com/swanandapps/hermes-agent-exercise)

Trade-compliance research agent on the Nous Research Hermes runtime - single tool-using agent, 2-agent handoff, and open-weight model swap by config

**Key capabilities:** Trade-compliance research agent on the Nous Research Hermes runtime - single tool-using agent, 2-agent handoff, and open

---

### dribulotta/Hermes-DOHAA
⭐ **0** · `Python` · [github.com/dribulotta/Hermes-DOHAA](https://github.com/dribulotta/Hermes-DOHAA)

Evidence-gated governance and self-improvement layer for Hermes Agent, implementing DOHAA.

**Key capabilities:** Evidence-gated governance and self-improvement layer for Hermes Agent, implementing DOHAA.

---

### aeoess/hermes-audit-walker
⭐ **0** · `Python` · [github.com/aeoess/hermes-audit-walker](https://github.com/aeoess/hermes-audit-walker)

Offline audit walker for the APS x hermes-decision-receipts reference integration (NousResearch/hermes-agent#11692)

**Key capabilities:** Offline audit walker for the APS x hermes-decision-receipts reference integration (NousResearch/hermes-agent#11692)

---

### marcosconci1/cli-router
⭐ **0** · `Python` · [github.com/marcosconci1/cli-router](https://github.com/marcosconci1/cli-router)

A task router for Hermes Agent: quota-aware routing across AI coding CLIs, sandboxed execution, two independent reviews.

**Key capabilities:** A task router for Hermes Agent: quota-aware routing across AI coding CLIs, sandboxed execution, two independent reviews.

---

### nicoarias81/leash
⭐ **0** · `Python` · [github.com/nicoarias81/leash](https://github.com/nicoarias81/leash)

Scope enforcement and evidence ledger for agent-driven security testing in Hermes Agent

**Key capabilities:** Scope enforcement and evidence ledger for agent-driven security testing in Hermes Agent

---

### oldtecky/sifony
⭐ **0** · `Python` · [github.com/oldtecky/sifony](https://github.com/oldtecky/sifony)

Cross-tool AI guardrails for Hermes Agent, OpenClaw, Codex, Claude Code, and VSCode forks.

**Key capabilities:** Cross-tool AI guardrails for Hermes Agent, OpenClaw, Codex, Claude Code, and VSCode forks.

---

### henryupdown-dev/dio-agent-cybersecurity-appsec-DESAFIO_DIO
⭐ **0** · [github.com/henryupdown-dev/dio-agent-cybersecurity-appsec-DESAFIO_DIO](https://github.com/henryupdown-dev/dio-agent-cybersecurity-appsec-DESAFIO_DIO)

Especialização do DIO Agent em Cibersegurança e AppSec, com skills personalizadas, engenharia de contexto e integração nativa com Hermes Agent.

**Key capabilities:** Especialização do DIO Agent em Cibersegurança e AppSec, com skills personalizadas, engenharia de contexto e integração n

---

### oldtechnologies/sifony
⭐ **0** · `Python` · [github.com/oldtechnologies/sifony](https://github.com/oldtechnologies/sifony)

Cross-tool AI guardrails for Hermes Agent, OpenClaw, Codex, Claude Code, and VSCode forks.

**Key capabilities:** Cross-tool AI guardrails for Hermes Agent, OpenClaw, Codex, Claude Code, and VSCode forks.

---

### tokdio/hermes-plugin
⭐ **0** · `Python` · [github.com/tokdio/hermes-plugin](https://github.com/tokdio/hermes-plugin)

Is the app you built with AI safe to ship? One audit on your own computer: leaked keys, packages with known holes, unsafe settings.

**Key capabilities:** ai-code, audit, hermes-agent, secrets-detection, security, vulnerability-scanner

---

### ctkaruppiah/hermes-ai-os-aws-enterprise
⭐ **0** · `Python` · [github.com/ctkaruppiah/hermes-ai-os-aws-enterprise](https://github.com/ctkaruppiah/hermes-ai-os-aws-enterprise)

Hermes AI OS — AWS Enterprise Governance & Model Routing Kernel (v1.0.7 Technical Design Baseline • 32/32 Sandbox Security Verified)

**Key capabilities:** agentic-ai, aml-compliance, aml-compliance-software, aws, bedrock, enterprise-ai, enterprise-architecture, finops

---


## 🔍 Detection & Media Forensics

Deepfake detection and media verification for autonomous agents.

### resemble-ai/detect-skill
⭐ **community** · `Python` · [github.com/resemble-ai/detect-skill](https://github.com/resemble-ai/detect-skill)

Deepfake detection for agents. Verify media authenticity before agents act on content.

**Status:** Beta 
**Key capabilities:** Deepfake detection, media forensics, content verification

---

## 🔬 Research & Benchmarks

Academic research, evaluation frameworks, and benchmarking tools.

### Raidriar7170/hermes-skilleval
⭐ **29** · `Python` · [github.com/Raidriar7170/hermes-skilleval](https://github.com/Raidriar7170/hermes-skilleval)

Verification-gated skill routing and self-improvement harness for Hermes-style agent skills

**Maintainer:** Raidriar7170
**Topics:** agent-evaluation, benchmark, ci, llm-agents, python-cli, release-gate, reranking, retrieval, skill-routing
**Status:** Active · **Last push:** 2026-09-26

---

### am423/hermes-bench-tool-call
⭐ **17** · `Python` · [github.com/am423/hermes-bench-tool-call](https://github.com/am423/hermes-bench-tool-call)

Hermes Agent benchmark v0.1 - evaluate local models on the actual tool-calling patterns Hermes users hit. Reproducible, trace-capturing, training-data ready.

**Maintainer:** am423
**Status:** Active · **Last push:** 2026-06-24

---

### c1t1zen1/markgitup-research-desk
⭐ **8** · `Python` · [github.com/c1t1zen1/markgitup-research-desk](https://github.com/c1t1zen1/markgitup-research-desk)

Autonomous hourly research desk: a local LLM picks a fresh angle from 24 standing AI/policy/markets topic families, SearXNG gathers the evidence, and nothing publishes without 2+ independent sources. Static site, zero dependencies, built with Hermes Agent.

**Maintainer:** c1t1zen1
**Topics:** agentic-ai, ai, ai-policy, artificial-intelligence, automation, autonomous-agents, cron, deepfakes, github-pages, hermes-agent
**Status:** Active · **Last push:** 2026-12-04

---

### edonadei/caliper
⭐ **239** · `Python` · [github.com/edonadei/caliper](https://github.com/edonadei/caliper)

Runs your real agent with and without your skills, MCPs and rules so you can see which of them actually change behaviour.

**Maintainer:** edonadei
**Topics:** ai-agents, antigravity, claude-code, cli, codex, evals, evaluation, hermes, hermes-agent, hermes-skill, opencode, pi, reliability, skills 
**Status:** Active · **Last push:** 2026-11-28 

---

### agentscope-ai/PawBench
⭐ **59** · `Python` · [github.com/agentscope-ai/PawBench](https://github.com/agentscope-ai/PawBench)

Benchmark for evaluating LLM × harness performance. Measures how well different models perform with different agent frameworks including Hermes.

---

### verkyyi/hermesbench
⭐ **6** · `Python` · [github.com/verkyyi/hermesbench](https://github.com/verkyyi/hermesbench)

Reliability-first benchmark and evaluation harness for Hermes Agent running on local models. Tests tool calling accuracy and agent reliability.

---

### chejinge/agent-product-benchmark-hermes
⭐ **0** · `Python` · [github.com/chejinge/agent-product-benchmark-hermes](https://github.com/chejinge/agent-product-benchmark-hermes)

Multi-dimensional evaluation framework for AI coding agents - Hermes Edition. Evaluates code generation, debugging, and refactoring.

---

### brianyazzz/HermesEval
⭐ **0** · `Python` · [github.com/brianyazzz/HermesEval](https://github.com/brianyazzz/HermesEval)

Continuous evaluation and benchmarking pipeline for Nous Research open-source models on Hermes Agent.

---

### am423/hermesbenchv0_1
⭐ **0** · `Python` · [github.com/am423/hermesbenchv0_1](https://github.com/am423/hermesbenchv0_1)

Hermes Agent benchmark v0.1 - evaluate local models on actual tool-calling performance within Hermes.

---

### CogalNocloz/Hermes_evaluation
⭐ **0** · `Vue` · github.com/CogalNocloz/Hermes_evaluation (repo no longer public)

Benchmark Hermes - Hello World Nuxt 4 style evaluation framework.

---

### Panoramar8046/hermes-agent-metaharness
⭐ **0** · `Python` · github.com/Panoramar8046/hermes-agent-metaharness

Optimize LLM system quality using an outer-loop meta-harness to auto-tune Hermes agent configurations.

---

### zakahadi/llm-eval-cli
⭐ **0** · `Rust` · [github.com/zakahadi/llm-eval-cli](https://github.com/zakahadi/llm-eval-cli)

CLI developer tool for running custom evaluation suites with OpenAI-compatible endpoints. Hermes-compatible.

---

### soarsmu/HERMES
⭐ **8** · `Python` · [github.com/soarsmu/HERMES](https://github.com/soarsmu/HERMES)

Source code for SANER 2022 research paper "HERMES: Using Commit Message Analysis to Improve Software Evolution". (Note: different project, included for academic reference.)

---

### devghori1264/Hermes_Research_Paper_arxive_preprint
⭐ **0** · [github.com/devghori1264/Hermes_Research_Paper_arxive_preprint](https://github.com/devghori1264/Hermes_Research_Paper_arxive_preprint)

arXiv preprint for Hermes research.

---

### izillionways/academic-research-skills-hermes
⭐ **1** · github.com/izillionways/academic-research-skills-hermes (repo no longer public)

Hermes-compatible adaptation of Academic Research Skills for deep research workflows.

---

### easyvibecoding/vibe-sci
⭐ **1** · `Python` · [github.com/easyvibecoding/vibe-sci](https://github.com/easyvibecoding/vibe-sci)

Provider-neutral autonomous ML research paper writer - ideation to LaTeX compilation. Hermes-powered.

### localagentbench/Localagentbench
⭐ **0** · `PostScript` · [github.com/localagentbench/Localagentbench](https://github.com/localagentbench/Localagentbench)

Agent tool-calling benchmark for local LLMs (Ollama + Hermes Agent + MCP mock tools), ranked by VRAM tier, with runner, suite, scoring and JSONL traces.

**Maintainer:** localagentbench
**Topics:** agents, benchmark, llm, local-llm, mcp, ollama, tool-calling 
**Status:** Active · **Last push:** 2026-11-13 

---

## 🎬 Content & Media

Video generation, content creation, and media processing with Hermes.

### OtterMind/duolo
⭐ **97** · `Rust` · [github.com/OtterMind/duolo](https://github.com/OtterMind/duolo)

Your coding agents, working as a team. Run Claude Code, Codex, OpenCode, pi and Grok in parallel on your own machine. One writes, another reviews, and you steer from your desk, your phone or your voice.

**Key capabilities:** agent, agentic-ai, agents, ai-idea, claude-code, codex, hermes-agent, opencode

---

### TechFlipsi/FlipsiBridge
⭐ **18** · `Kotlin` · [github.com/TechFlipsi/FlipsiBridge](https://github.com/TechFlipsi/FlipsiBridge)

FlipsiBridge - Android device node for J.A.R.V.I.S. (forked from raulvidis/hermes-android, MIT). Voice, camera, screen & device control for the Hermes Agent.

**Key capabilities:** FlipsiBridge - Android device node for J.A.R.V.I.S. (forked from raulvidis/hermes-android, MIT). Voice, camera, screen &

---

### mertkayacs/postkitty
⭐ **13** · `Python` · [github.com/mertkayacs/postkitty](https://github.com/mertkayacs/postkitty)

One post in, every platform out. A Hermes Agent plugin that turns text, photos and landscape video into checked, ready-to-post files for every platform. Local, no API keys. One of the best free and open source plugins for Hermes Agent on automatic multi social media content editing.

**Key capabilities:** content-creation, face-detection, ffmpeg, hermes-agent, hermes-plugin, nous-research, opencv, reels

---

### KeyArgo/hermes-revamp
⭐ **9** · `Python` · [github.com/KeyArgo/hermes-revamp](https://github.com/KeyArgo/hermes-revamp)

REVamp: a Winamp-style music, audiobook and radio player for Hermes Agent (and other agent apps)

**Key capabilities:** REVamp: a Winamp-style music, audiobook and radio player for Hermes Agent (and other agent apps)

---

### RezaHarirchian/hermes-tallyhand
⭐ **5** · `Python` · [github.com/RezaHarirchian/hermes-tallyhand](https://github.com/RezaHarirchian/hermes-tallyhand)

Twitch chat for Hermes Agent: roles enforced in code, bans wait for the owner's approval.

**Maintainer:** RezaHarirchian
**Topics:** ai-agent, hermes-agent, hermes-plugin, moderation, nousresearch, python, twitch, twitch-chat
**Status:** Active · **Last push:** 2026-11-10

---

### Kuazzymyzay/Rohit-Ghumare-rohitg00
⭐ **2** · [github.com/Kuazzymyzay/Rohit-Ghumare-rohitg00](https://github.com/Kuazzymyzay/Rohit-Ghumare-rohitg00)

https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh

**Key capabilities:** https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh

---

### busminer/solvent
⭐ **1** · `HTML` · [github.com/busminer/solvent](https://github.com/busminer/solvent)

Agentic receivables operator - recovers unpaid Stripe invoices by gently reminding, not collecting. Hermes decides, NVIDIA Nemotron Content Safety screens, Stripe settles, the human approves every irreversible step.

**Key capabilities:** Agentic receivables operator - recovers unpaid Stripe invoices by gently reminding, not collecting. Hermes decides, NVID

---

### ArthurReboulSalze/ChipLoom
⭐ **1** · `Python` · [github.com/ArthurReboulSalze/ChipLoom](https://github.com/ArthurReboulSalze/ChipLoom)

Four-channel chiptune tracker toolkit for Codex, Hermes and other agents. JSON/Python composition, real MOD exports, desktop editor and HTML players.

**Key capabilities:** ai-agents, audio-synthesis, chiptune, codex, demoscene, hermes-agent, linux, mod-files

---

### CorpusIQ HeyGen Video Pipeline
[Video Pipeline →](/hermes/content-ops/video)

Daily UGC video generation: 10-scenario library, 6-avatar rotation, HeyGen v2 API, FFmpeg post-production, multi-platform distribution via Postiz.

---

### CorpusIQ Social Publishing
[Social Distribution →](/hermes/content-ops/social)

Cross-platform publishing: X, LinkedIn, TikTok, Instagram, YouTube. Postiz-powered, Mac Mini worker, 3x daily schedule.

---

### hollisorg/iv-studio
⭐ **105** · `JavaScript` · [github.com/hollisorg/iv-studio](https://github.com/hollisorg/iv-studio)

Free, open-source AI film studio on your own PC. Recurring characters, MiniMax H3 and Seedance shots, voices, music, a short-film wizard and a real editor, running on your own ComfyUI or your own cloud GPU. Windows, Mac and Linux, with 216 MCP tools so Claude Code, Codex or Hermes can drive it end to end.

**License:** MIT 
**Key capabilities:** Character consistency, text-to-video and image-to-video, voice cloning, music generation, timeline editor, 216 MCP tools, local or cloud GPU execution 
**Topics:** ai-filmmaking, character-consistency, comfyui, mcp-server, video-editor

---

### Alfo-Tech-Lab/vidilearn
[github.com/Alfo-Tech-Lab/vidilearn](https://github.com/Alfo-Tech-Lab/vidilearn)

Production-grade content extraction agent for YouTube and Web. Hermes-compatible video analysis pipeline.

---

### smfworks/smf-notebooklm-video-pipeline
⭐ **2** · [github.com/smfworks/smf-notebooklm-video-pipeline](https://github.com/smfworks/smf-notebooklm-video-pipeline)

Google NotebookLM to social content pipeline. Create compelling social content from NotebookLM audio overviews. Hermes-integrated.

---

### aiunlocked1412/hermes-agent-pixel
⭐ **14** · `JavaScript` · [github.com/aiunlocked1412/hermes-agent-pixel](https://github.com/aiunlocked1412/hermes-agent-pixel)

Watch your Hermes agent work live as a character in the Pixel Agents online world. Visual representation of agent activity.

---

### CorpusIQ Community Engagement
[Engagement Strategy →](/hermes/content-ops/engagement)

Help-first community engagement: 6x daily commenting, cross-platform monitoring, operator-first content strategy.

---

### locomoki/tomorrows-front-page
⭐ **1** · `Python` · [github.com/locomoki/tomorrows-front-page](https://github.com/locomoki/tomorrows-front-page)

Turn any topic into tomorrow's front page with MiroFish simulation - AI-powered front page generation that transforms trending topics into newspaper-style editorial layouts. Creative content generation skill for Hermes Agent that visualizes what matters as professional front pages with automated layout and typography.

**Status:** Beta 
**Key capabilities:** Front page generation, MiroFish simulation, topic visualization, newspaper layout, content creation

---

### Delibread0601/askaipods
⭐ **2** · `TypeScript` · [github.com/Delibread0601/askaipods](https://github.com/Delibread0601/askaipods)

Search AI podcast quotes by topic across Lex Fridman, Dwarkesh Patel, No Priors, Latent Space, and more - semantic search engine for AI podcast knowledge discovery. Discover expert insights by topic across the top AI and tech podcast ecosystem, Hermes-compatible for research workflows and content curation.

**Status:** Beta 
**Key capabilities:** AI podcast search, quote discovery, topic search, semantic podcast engine, Lex Fridman, Dwarkesh Patel

---
### Kuazzymyzay/hermes-setup
⭐ **0** · [github.com/Kuazzymyzay/hermes-setup](https://github.com/Kuazzymyzay/hermes-setup)

https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh

**Key capabilities:** https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh

---

### JoaoMarcos44/hermes-agent-pr-assets
⭐ **0** · [github.com/JoaoMarcos44/hermes-agent-pr-assets](https://github.com/JoaoMarcos44/hermes-agent-pr-assets)

Public image assets embedded in hermes-agent PR/issue descriptions (not part of the codebase).

**Key capabilities:** Public image assets embedded in hermes-agent PR/issue descriptions (not part of the codebase).

---

### Fedirino/Mori
⭐ **0** · `HTML` · [github.com/Fedirino/Mori](https://github.com/Fedirino/Mori)

Voice-first AI assistant. Talk to it through a web app, routes to a private Hermes Agent backend.

**Key capabilities:** ai, claude, voice-assistant

---

### Talkingoxo/hermes-render-free
⭐ **0** · `Python` · [github.com/Talkingoxo/hermes-render-free](https://github.com/Talkingoxo/hermes-render-free)

Minimal Render compatibility wrapper for the official NousResearch Hermes Agent image

**Key capabilities:** Minimal Render compatibility wrapper for the official NousResearch Hermes Agent image

---

### leoresendedop-sys/overhead
⭐ **0** · [github.com/leoresendedop-sys/overhead](https://github.com/leoresendedop-sys/overhead)

See change from above: satellite change measurements and imagery for Hermes Agent

**Key capabilities:** See change from above: satellite change measurements and imagery for Hermes Agent

---

### nateofspades/Hyperframes_Arcade_Games_Showcase
⭐ **0** · `HTML` · [github.com/nateofspades/Hyperframes_Arcade_Games_Showcase](https://github.com/nateofspades/Hyperframes_Arcade_Games_Showcase)

HyperFrames video showcase featuring eight browser-based arcade games developed with Hermes AI Agent and Codex.

**Key capabilities:** HyperFrames video showcase featuring eight browser-based arcade games developed with Hermes AI Agent and Codex.

---


## 🌏 Platform-Specific

Chinese, Japanese, Korean, and other language-specific Hermes resources.

### sarthakguptadev/appubot
⭐ **112** · [github.com/sarthakguptadev/appubot](https://github.com/sarthakguptadev/appubot)

Free Grok Bot, OpenAI dots and Meta Muse alternative: AI bots that use the real apps on your own Mac, Windows or Linux PC and answer you on Telegram. Runs on Claude Code, Codex, Copilot, Cursor, Grok or OpenCode. Also an alternative to MausBot, OpenBot, OpenClaw, Hermes Agent, Manus and Claude Cowork.

**Key capabilities:** ai-agents, ai-assistant, claude-code, claude-cowork, codex, computer-use, computer-use-agent, desktop-app

---

### chryzxc/herm
⭐ **62** · `Swift` · [github.com/chryzxc/herm](https://github.com/chryzxc/herm)

Native macOS companion for Hermes Agent: agent status in the notch, quick replies and voice, and a full workspace for chats, code review, bots and Kanban.

**Maintainer:** chryzxc
**Topics:** agent-orchestration, ai-agent, ai-agents, chat-ui, developer-tools, hermes-agent, kanban, macos, swift, swiftui
**Status:** Active · **Last push:** 2026-12-04

---

### AZERDSQ131/Open-Hermes-Bot
⭐ **48** · `TypeScript` · [github.com/AZERDSQ131/Open-Hermes-Bot](https://github.com/AZERDSQ131/Open-Hermes-Bot)

Hermes Bot - a native Mac interface to the Hermes agents you already have.

**Maintainer:** AZERDSQ131
**Topics:** ai-agents, chat, electron, hermes, llm, macos, react, typescript
**Status:** Active · **Last push:** 2026-12-02

---

### vburojevic/hermes
⭐ **36** · `Swift` · [github.com/vburojevic/hermes](https://github.com/vburojevic/hermes)

A native iPhone, iPad and Mac app for the Hermes Agent you run (beta). hermesapp.dev

**Maintainer:** vburojevic
**Topics:** ai-agent, hermes-agent, ios, ipados, macos, self-hosted, swift, swiftui
**Status:** Active · **Last push:** 2026-12-04

---

### l3ad3r1/Hermes-Agent-Android
⭐ **17** · `Kotlin` · [github.com/l3ad3r1/Hermes-Agent-Android](https://github.com/l3ad3r1/Hermes-Agent-Android)

Hermes Agent Android App

**Key capabilities:** Hermes Agent Android App

---

### yantrikos/yantrik-os
⭐ **11** · `Rust` · [github.com/yantrikos/yantrik-os](https://github.com/yantrikos/yantrik-os)

AI-native Linux desktop where your AI agents (Claude Code, Hermes, OpenClaw, Pi) drive every app, remember with YantrikDB, and show proof of what they did. Boot the live ISO.

**Maintainer:** yantrikos
**Topics:** agent-platform, agentic-ai, ai-agents, ai-companion, debian, desktop-environment, linux, live-iso, llm, local-first
**Status:** Active · **Last push:** 2026-12-04

---

### PIR8-Software/hermes-android-emulator
⭐ **8** · `Python` · [github.com/PIR8-Software/hermes-android-emulator](https://github.com/PIR8-Software/hermes-android-emulator)

Control a headless Android emulator from Hermes Agent - install APKs, take screenshots, tap/swipe, live sidebar view

**Key capabilities:** Control a headless Android emulator from Hermes Agent - install APKs, take screenshots, tap/swipe, live sidebar view

---

### TrebuchetDynamics/hermes-wing
⭐ **5** · `Dart` · [github.com/TrebuchetDynamics/hermes-wing](https://github.com/TrebuchetDynamics/hermes-wing)

A cross-platform mobile and desktop client for Hermes Agent.

**Key capabilities:** A cross-platform mobile and desktop client for Hermes Agent.

---

### jeromeleeqy-hash/Hermes-Desktop
⭐ **5** · `Kotlin` · [github.com/jeromeleeqy-hash/Hermes-Desktop](https://github.com/jeromeleeqy-hash/Hermes-Desktop)

Hermes Agent desktop client for Windows and macOS Apple Silicon · 会话、任务中心、文件工作区与桌面助手

**Key capabilities:** Hermes Agent desktop client for Windows and macOS Apple Silicon · 会话、任务中心、文件工作区与桌面助手

---

### xdCloudy/Hermes-Local
⭐ **4** · `TypeScript` · [github.com/xdCloudy/Hermes-Local](https://github.com/xdCloudy/Hermes-Local)

Configurable Windows-native, loopback-only Hermes Agent workstation with CPU/CUDA llama.cpp and Hermes Launcher

**Maintainer:** xdCloudy
**Topics:** ai-agent, ai-workstation, cuda, electron, hermes-agent, llama-cpp, local-ai, local-llm, offline-first, privacy
**Status:** Active · **Last push:** 2026-08-15

---

### nuttaruj/hermes-homeassistant
⭐ **4** · `Shell` · [github.com/nuttaruj/hermes-homeassistant](https://github.com/nuttaruj/hermes-homeassistant)

Hermes Agent (NousResearch) + Web UI as a Home Assistant add-on. Pre-baked, in-place upstream updates, HA Ingress, setup terminal.

**Maintainer:** nuttaruj
**Topics:** ai-assistant, hassio-addons, hermes, hermes-agent, home-assistant, nous-research
**Status:** Active · **Last push:** 2026-08-15

---

### Megumiiiiii/hermes-hands
⭐ **2** · `Python` · [github.com/Megumiiiiii/hermes-hands](https://github.com/Megumiiiiii/hermes-hands)

Give your VPS Hermes Agent hands on your Windows/desktop PC over an outbound WebSocket relay with one hands_exec tool

**Key capabilities:** Give your VPS Hermes Agent hands on your Windows/desktop PC over an outbound WebSocket relay with one hands_exec tool

---

### macblizzard/hermey
⭐ **1** · `Swift` · [github.com/macblizzard/hermey](https://github.com/macblizzard/hermey)

Native iOS and macOS client for your own Hermes agent - bot list, endless chats, group chats, approvals and voice, over your tailnet

**Maintainer:** macblizzard
**Topics:** ai-agent, hermes, ios, macos, markdown, native-app, self-hosted, swiftui, tailscale
**Status:** Active · **Last push:** 2026-11-29

---

### zappotex/BonysAgents
⭐ **1** · `Python` · [github.com/zappotex/BonysAgents](https://github.com/zappotex/BonysAgents)

Virtuelle Agent-PCs mit Brave, Telegram und Hermes Agent - für Linux, macOS und Windows

**Key capabilities:** Virtuelle Agent-PCs mit Brave, Telegram und Hermes Agent - für Linux, macOS und Windows

---

### StipecMV/hermex-android-pocket
⭐ **1** · `Swift` · [github.com/StipecMV/hermex-android-pocket](https://github.com/StipecMV/hermex-android-pocket)

Native Android app for your Hermes agent | Support my work on Ko-fi: https://ko-fi.com/

**Key capabilities:** Native Android app for your Hermes agent | Support my work on Ko-fi: https://ko-fi.com/

---

### zimza1abim/hermes-next-android
⭐ **0** · `Kotlin` · [github.com/zimza1abim/hermes-next-android](https://github.com/zimza1abim/hermes-next-android)

Hermes Next: a native Android client for the Hermes Agent Webapp. Chats, bots, cron, skills and MCP without the web page, with instant background alerts.

**Maintainer:** zimza1abim
**Topics:** ai-assistant, android, chat-client, hermes, hermes-agent, jetpack-compose, kotlin, llm, material3, mcp
**Status:** Active · **Last push:** 2026-11-21

---

### thcuba/HAOS-hermes-agent
⭐ **0** · `Python` · [github.com/thcuba/HAOS-hermes-agent](https://github.com/thcuba/HAOS-hermes-agent)

Hermes Agent as Home Assistant OS Add-on - AI agent for HAOS

**Maintainer:** thcuba
**Topics:** addon, ai-agent, haos, hermes-agent, home-assistant, python, smart-home
**Status:** Active · **Last push:** 2026-12-02

---

### juev/hermes-macos
⭐ **0** · `Swift` · [github.com/juev/hermes-macos](https://github.com/juev/hermes-macos)

A native macOS client for the Hermes Agent dashboard: chats, search, attachments and hermes-push, over the tailnet

**Maintainer:** juev
**Topics:** ai-agent, hermes, macos, ntfy, swift, swiftui, tailscale, web-push
**Status:** Active · **Last push:** 2026-11-19

---

### nonokomoto/hermes-voice-ios
⭐ **0** · `Swift` · [github.com/nonokomoto/hermes-voice-ios](https://github.com/nonokomoto/hermes-voice-ios)

SwiftUI voice app and Linux services for a self-hosted Hermes Agent: on-device speech in, Gemini TTS out, background runs with APNs, per-answer token and cost tracking.

**Maintainer:** nonokomoto
**Topics:** ai-agent, apns, hermes-agent, ios, python, swiftui, tailscale, text-to-speech
**Status:** Active · **Last push:** 2026-11-01

---

### Chinese (中文) Resources

| Resource | Stars | Description |
|----------|-------|-------------|
| [alchaincyf/hermes-agent-orange-book](https://github.com/alchaincyf/hermes-agent-orange-book) | 4,443 | Complete tutorial - beginner to expert |
| [jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh) | 15,046 | 216 AI expert roles for Hermes + 17 tools |
| [jnMetaCode/superpowers-zh](https://github.com/jnMetaCode/superpowers-zh) | 5,450 | AI coding superpowers, Chinese edition |
| [AlexAnys/awesome-openclaw-usecases-zh](https://github.com/AlexAnys/awesome-openclaw-usecases-zh) | 4,324 | 50+ OpenClaw use cases in Chinese |
| [qingchencloud/clawpanel](https://github.com/qingchencloud/clawpanel) | 2,842 | Multi-engine management panel |
| [Eynzof/Hermes-CN-Desktop](https://github.com/Eynzof/Hermes-CN-Desktop) | 617 | Windows-First desktop app built with Tauri + Rust |
| [longyunfeigu/learn-hermes-agent](https://github.com/longyunfeigu/learn-hermes-agent) | 153 | 27-chapter hands-on tutorial |
| [jefferyjob/awesome-hermes-agent-zh](https://github.com/jefferyjob/awesome-hermes-agent-zh) | 55 | Chinese awesome list |
| [zcweah1981/awesome-hermes-agent-zh](https://github.com/zcweah1981/awesome-hermes-agent-zh) | 25 | Chinese portal + solution packs |
| [xianyu110/awesome-HermesAgent-tutorial](https://github.com/xianyu110/awesome-HermesAgent-tutorial) | 8 | Server deployment tutorial |
| [modoojunko/awesome-novel-skill](https://github.com/modoojunko/awesome-novel-skill) | 242 | Novel writing skill (Chinese) |

---

### Japanese (日本語) Resources

| Resource | Stars | Description |
|----------|-------|-------------|
| [ToseaAI/awesome-html-slide-skills](https://github.com/ToseaAI/awesome-html-slide-skills) | 45 | HTML slide generation skills |

---

### iranee/fnos-hermes-agent
⭐ **124** · `JavaScript` · [github.com/iranee/fnos-hermes-agent](https://github.com/iranee/fnos-hermes-agent)

Fnos 原生 Hermes Agent

**Maintainer:** iranee
**Key capabilities:** Fnos 原生 Hermes Agent

---
### Strugglechen1337/Hermes-Bot
⭐ **0** · `TypeScript` · [github.com/Strugglechen1337/Hermes-Bot](https://github.com/Strugglechen1337/Hermes-Bot)

Hermes Bots - your Hermes Agent in your pocket. Private, mobile-first PWA for self-hosted Hermes Agents: live bot status, shared folder, live browser, Tailscale-first, iPhone ready.

**Key capabilities:** ai-agents, ai-assistant, hermes-agent, ios, mobile-first, pwa, react, self-hosted

---

### 422070876/hermes-agent-windows-patches
⭐ **0** · [github.com/422070876/hermes-agent-windows-patches](https://github.com/422070876/hermes-agent-windows-patches)

Windows compatibility patches for Hermes Agent - bash detection, file operations, fuzzy matching, browser tools, cost display, and INDEX.md fast path

**Key capabilities:** Windows compatibility patches for Hermes Agent - bash detection, file operations, fuzzy matching, browser tools, cost di

---

### NehoraiHadad/hermes-business
⭐ **0** · `JavaScript` · [github.com/NehoraiHadad/hermes-business](https://github.com/NehoraiHadad/hermes-business)

A friendly Windows desktop business assistant powered by a single Hermes Agent runtime

**Key capabilities:** A friendly Windows desktop business assistant powered by a single Hermes Agent runtime

---

### cachacon-ai/hermes-agent-linux-pantheon
⭐ **0** · `Python` · [github.com/cachacon-ai/hermes-agent-linux-pantheon](https://github.com/cachacon-ai/hermes-agent-linux-pantheon)

Hermes Agent (Linux/Pantheon) - local fork tracking NousResearch/hermes-agent upstream

**Key capabilities:** Hermes Agent (Linux/Pantheon) - local fork tracking NousResearch/hermes-agent upstream

---

### gittyforthehub/hermes-menubar
⭐ **0** · `Swift` · [github.com/gittyforthehub/hermes-menubar](https://github.com/gittyforthehub/hermes-menubar)

macOS menu-bar companion for Hermes Agent - sandal while working, checkmark when done, warning on approvals. Pure AppKit, zero deps.

**Key capabilities:** macOS menu-bar companion for Hermes Agent - sandal while working, checkmark when done, warning on approvals. Pure AppKit

---

### ShengLong76/Dragon-AI-Agent
⭐ **0** · `PowerShell` · [github.com/ShengLong76/Dragon-AI-Agent](https://github.com/ShengLong76/Dragon-AI-Agent)

AirMaze Agent - one-package Windows template (embedded Hermes gateway + Bot Screen + Personal Assistant). Separate from NousResearch/hermes-agent.

**Key capabilities:** AirMaze Agent - one-package Windows template (embedded Hermes gateway + Bot Screen + Personal Assistant). Separate from 

---

### lunitomx/agente-de-escalamiento
⭐ **0** · `Python` · [github.com/lunitomx/agente-de-escalamiento](https://github.com/lunitomx/agente-de-escalamiento)

Agente de Escalamiento - asistente de IA para escalar negocios. Instalable en Claude Code, Hermes Agent y Codex CLI. Inspirado en metodologías de escalamiento de negocios.

**Key capabilities:** Agente de Escalamiento - asistente de IA para escalar negocios. Instalable en Claude Code, Hermes Agent y Codex CLI. Ins

---

### Thanawat-ONZro/Awuuu
⭐ **0** · `TypeScript` · [github.com/Thanawat-ONZro/Awuuu](https://github.com/Thanawat-ONZro/Awuuu)

Awuuu 🐾 - Windows AI dog companion & dynamic island connected to local Hermes Agent & Claude Code

**Key capabilities:** Awuuu 🐾 - Windows AI dog companion & dynamic island connected to local Hermes Agent & Claude Code

---

### abdulraheemnohri/lifeops-selfx
⭐ **0** · `Python` · [github.com/abdulraheemnohri/lifeops-selfx](https://github.com/abdulraheemnohri/lifeops-selfx)

This specification defines a complete, self-hosted personal AI platform combining LifeOps productivity automation with the Self-X self-evolution engine, inspired by the general capabilities of Hermes Agent.

**Key capabilities:** This specification defines a complete, self-hosted personal AI platform combining LifeOps productivity automation with t

---

### basilrari/hermes-mobile
⭐ **0** · `TypeScript` · [github.com/basilrari/hermes-mobile](https://github.com/basilrari/hermes-mobile)

Capacitor Android thin client for a remote Hermes gateway (based on NousResearch/hermes-agent PR #49834)

**Key capabilities:** Capacitor Android thin client for a remote Hermes gateway (based on NousResearch/hermes-agent PR #49834)

---

### NavidSH47/Antigravity-Personal_Assistant
⭐ **0** · `Dart` · [github.com/NavidSH47/Antigravity-Personal_Assistant](https://github.com/NavidSH47/Antigravity-Personal_Assistant)

An Android app for assisting me in my daily tasks and entertainment routines; Written by Hermes Agent and mostly Gemini-3.8-flash-high

**Key capabilities:** An Android app for assisting me in my daily tasks and entertainment routines; Written by Hermes Agent and mostly Gemini-

---

### reiki99088/hermes-lark-streaming
⭐ **0** · [github.com/reiki99088/hermes-lark-streaming](https://github.com/reiki99088/hermes-lark-streaming)

[已归档/只读 · 2027-01-01 转私有] Hermes Agent 飞书 CardKit 流式卡片插件 · 后继项目: lark-streaming-platform

**Key capabilities:** [已归档/只读 · 2027-01-01 转私有] Hermes Agent 飞书 CardKit 流式卡片插件 · 后继项目: lark-streaming-platform

---

### Nayan2888/Hermes-Evolution-Android
⭐ **0** · `Python` · [github.com/Nayan2888/Hermes-Evolution-Android](https://github.com/Nayan2888/Hermes-Evolution-Android)

Hermes Evolution Android: Standalone Android AI Agent based on Nous Research Hermes Agent (ARM64, Android 16)

**Key capabilities:** Hermes Evolution Android: Standalone Android AI Agent based on Nous Research Hermes Agent (ARM64, Android 16)

---

### keylimesoda/hermes-sms-bridge
⭐ **0** · [github.com/keylimesoda/hermes-sms-bridge](https://github.com/keylimesoda/hermes-sms-bridge)

Native Android SMS capability bridge for Hermes Agent (OpenClaw-style on-device execution)

**Key capabilities:** Native Android SMS capability bridge for Hermes Agent (OpenClaw-style on-device execution)

---

### aston668334/hermes-bin
⭐ **0** · `Shell` · [github.com/aston668334/hermes-bin](https://github.com/aston668334/hermes-bin)

Unmodified macOS (Apple Silicon) installers for Hermes Agent, mirrored from NousResearch

**Key capabilities:** Unmodified macOS (Apple Silicon) installers for Hermes Agent, mirrored from NousResearch

---

### sifatbhatia/frange
⭐ **0** · `TypeScript` · [github.com/sifatbhatia/frange](https://github.com/sifatbhatia/frange)

Frange: a calm client for Hermes Agent (Windows, web, phone) with a one-file bridge

**Key capabilities:** Frange: a calm client for Hermes Agent (Windows, web, phone) with a one-file bridge

---

### neon9809/hermes-minitoo
⭐ **0** · `Python` · [github.com/neon9809/hermes-minitoo](https://github.com/neon9809/hermes-minitoo)

把 Divoom MiniToo（点音）音箱变成 Hermes Agent 的状态显示屏 + 提示音；附不依赖官方 App 的 MiniToo 蓝牙协议库（Linux/macOS）

**Key capabilities:** 把 Divoom MiniToo（点音）音箱变成 Hermes Agent 的状态显示屏 + 提示音；附不依赖官方 App 的 MiniToo 蓝牙协议库（Linux/macOS）

---

### Mannopboy/hermes-telegram-userbot
⭐ **0** · `Python` · [github.com/Mannopboy/hermes-telegram-userbot](https://github.com/Mannopboy/hermes-telegram-userbot)

Telegram userbot for Hermes Agent: kompyuterni Telegram'dan yozib yoki qo'ng'iroq qilib boshqarish. O'zbekcha, 0 dan 100% gacha qo'llanma (odam va AI uchun)

**Key capabilities:** ai-agent, hermes-agent, telegram, userbot, uzbek, windows

---

### jcrabapple/hylo
⭐ **0** · `Kotlin` · [github.com/jcrabapple/hylo](https://github.com/jcrabapple/hylo)

Native Android Material 3 Expressive client & control plane for Hermes Agent

**Key capabilities:** ai-agent, android, hermes-agent, jetpack-compose, kotlin, material-3-expressive

---

### sanarena/hermes-agent-screen-client
⭐ **0** · `Dart` · [github.com/sanarena/hermes-agent-screen-client](https://github.com/sanarena/hermes-agent-screen-client)

Hermes Screens for macOS and iPhone. Connect to multiple agent desktops with cached previews, trackpad controls and clipboard sharing.

**Key capabilities:** Hermes Screens for macOS and iPhone. Connect to multiple agent desktops with cached previews, trackpad controls and clip

---


## 🌐 Domain Applications

Domain-specific Hermes Agent applications and integrations.

### aievolutionpl/AGENT_CZESIEK
⭐ **6** · `Python` · [github.com/aievolutionpl/AGENT_CZESIEK](https://github.com/aievolutionpl/AGENT_CZESIEK)

Prywatny asystent AI z głosem, pamięcią i automatyzacją - powered by Hermes Agent.

**Maintainer:** aievolutionpl
**Topics:** agent-skills, agentic-ai, agentic-workflow, ai, aiskills, harness, harness-design, harness-engineering
**Status:** Active · **Last push:** 2026-11-27

---

### goshkaaa/Personal-AI-assistant
⭐ **1** · `Python` · [github.com/goshkaaa/Personal-AI-assistant](https://github.com/goshkaaa/Personal-AI-assistant)

Personal AI assistant built on Hermes Agent with modular MCP integrations for Telegram, Gmail, Calendar, Home Assistant and Obsidian.

**Maintainer:** goshkaaa
**Topics:** fastmcp, gmail, hermes-agent, home-assistant, mcp, obsidian, personal-ai-assistant, python, telegram-userbot
**Status:** Active · **Last push:** 2026-10-22

---

### jiawood2006/ai-project-advisor
⭐ **1** · `Python` · [github.com/jiawood2006/ai-project-advisor](https://github.com/jiawood2006/ai-project-advisor)

Hermes Agent 工程 AI 顾问（AI Project Advisor）--微信/企微对话式工程管理：记忆图谱、多群接入、规则+大模型混合引擎、风险雷达。Construction project AI advisor for Hermes Agent: memory graph, multi-group, rule+LLM hybrid, risk radar.

**Maintainer:** jiawood2006
**Topics:** ai-agent, construction, hermes, hermes-agent, multi-tenant
**Status:** Active · **Last push:** 2026-10-16

---

### trionnemesis/AIhouskeeperagent
⭐ **0** · `Python` · [github.com/trionnemesis/AIhouskeeperagent](https://github.com/trionnemesis/AIhouskeeperagent)

房仲第二大腦 - Hermes-Agent + mem0 + LINE 的房仲 AI 第二大腦；Spec-Driven (STDD×VDD) + 台灣 open data MCP + VM/GKE 部署

**Maintainer:** trionnemesis
**Topics:** fastmcp, kubernetes, line-bot, llm-agent, mcp, opendata, real-estate, taiwan, terraform
**Status:** Active · **Last push:** 2026-07-16

---

### SparshK312/sparsh-hermes-agent
⭐ **0** · `Python` · [github.com/SparshK312/sparsh-hermes-agent](https://github.com/SparshK312/sparsh-hermes-agent)

Personal assistant on Telegram: logs health data to an Obsidian vault, tracks open loops and follows up

**Maintainer:** SparshK312
**Status:** Active · **Last push:** 2026-11-19

---

### Lethe044/hermes-incident-commander
⭐ **42** · `Python` · [github.com/Lethe044/hermes-incident-commander](https://github.com/Lethe044/hermes-incident-commander)

Autonomous SRE agent built on Hermes - detects, heals, and learns from production incidents. Self-improving incident response.

---

### Zhonghao1995/agentic-swmm-workflow
⭐ **37** · `Python` · [github.com/Zhonghao1995/agentic-swmm-workflow](https://github.com/Zhonghao1995/agentic-swmm-workflow)

Agentic SWMM: an automated, auditable, memory-informed framework for reproducible stormwater modelling, connecting QGIS and EPA SWMM through the aiswmm runtime.

**Maintainer:** Zhonghao1995
**Topics:** agentic-ai, agentic-framework, claude-code, claude-skills, codex, gis, hermes-skill, mcp, mcp-servers, modelling-memory, openclaw, provenance-tracking, qgis, reproducible-research, skills, stormwater, stormwater-modelling, swmm, uncertainty-quantification, urban-hydrology 
**Status:** Active · **Last push:** 2026-10-28 

---

### magnusfroste/flowwink
⭐ **28** · `TypeScript` · [github.com/magnusfroste/flowwink](https://github.com/magnusfroste/flowwink)

Open-source business operating system with 500+ skills where Hermes is the agent layer.

**Maintainer:** magnusfroste
**Topics:** cms, content-management, developer-tools, headless-cms, open-source, saas, visual-editor, web-app 
**Status:** Active · **Last push:** 2026-12-03 

---

### mrbooboo1987-creator/hermes-grok-trading-system
⭐ **0** · `Python` · [github.com/mrbooboo1987-creator/hermes-grok-trading-system](https://github.com/mrbooboo1987-creator/hermes-grok-trading-system)

Autonomous 24/7 AI trading agent powered by Grok 4.20. Hermes-based trading system.

---

### SergeySolovyev/sergei-brand-agent
⭐ **0** · `Python` · [github.com/SergeySolovyev/sergei-brand-agent](https://github.com/SergeySolovyev/sergei-brand-agent)

Autonomous AI agent (Hermes + Triad) promoting commercial brand - content creation, social media, engagement.

---

### Boatsure/PaperDigest
⭐ **0** · [github.com/Boatsure/PaperDigest](https://github.com/Boatsure/PaperDigest)

Hermes Agent Skill for ML researchers - personalized paper reading and digest generation.

---

### colbymchenry/codegraph
⭐ **50,162** · `TypeScript` · [github.com/colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)

Pre-indexed code knowledge graph, auto-syncs on code changes. Works with Claude Code, Codex, Gemini, and Hermes Agent.

---

### adrienbrault/ollama-nous-hermes2pro
⭐ **36** · [github.com/adrienbrault/ollama-nous-hermes2pro](https://github.com/adrienbrault/ollama-nous-hermes2pro)

Ollama models of NousResearch/Hermes-2-Pro-Mistral-7B-GGUF. Run Hermes models locally.

---

### dodo-reach/hermes-link-curator
⭐ **88** · `Python` · [github.com/dodo-reach/hermes-link-curator](https://github.com/dodo-reach/hermes-link-curator)

Hermes profile pack for archiving and browsing curated links + web dashboard. Personal knowledge management.

---

### zszszszsz/.config
⭐ **342** · `Lua` · [github.com/zszszszsz/.config](https://github.com/zszszszsz/.config)

Hermes agent configuration reference - OpenWrt + Hermes integration patterns.

---

### bryercowan/hermes-embodied
⭐ **community** · `Python` · [github.com/bryercowan/hermes-embodied](https://github.com/bryercowan/hermes-embodied)

Self-improving robotics via VLA (Vision-Language-Action). Hermes controlling physical robots.

**Status:** Experimental 
**Key capabilities:** Robotics, VLA, embodied AI, self-improving

---

### bigph00t/hermescraft
⭐ **community** · `Python` · [github.com/bigph00t/hermescraft](https://github.com/bigph00t/hermescraft)

Minecraft AI companion with persistent memory. Hermes as a Minecraft agent with long-term memory.

**Status:** Beta 
**Key capabilities:** Minecraft integration, AI companion, persistent memory

---

### Snehal707/Hermes-mars-rover
⭐ **community** · `Python` · [github.com/Snehal707/Hermes-mars-rover](https://github.com/Snehal707/Hermes-mars-rover)

Mars rover simulator with ROS2 and Gazebo. Autonomous rover control via Hermes.

**Status:** Experimental 
**Key capabilities:** Mars rover, ROS2, Gazebo, space robotics

---

### rodmarkun/anihermes
⭐ **community** · `Python` · [github.com/rodmarkun/anihermes](https://github.com/rodmarkun/anihermes)

Local anime server and tracker. Self-hosted anime management with Hermes integration.

**Status:** Beta 
**Key capabilities:** Anime server, local tracker, media management

---

### Christabel337/job-scout-agent
⭐ **community** · `Python` · [github.com/Christabel337/job-scout-agent](https://github.com/Christabel337/job-scout-agent)

Autonomous job hunting agent. Automated job search, application tracking, and interview prep.

**Status:** Beta 
**Key capabilities:** Job hunting, automated applications, career management

---

### JackTheGit/hermes-ai-infrastructure-monitoring-toolkit
⭐ **community** · `Python` · github.com/JackTheGit/hermes-ai-infrastructure-monitoring-toolkit

Infrastructure monitoring with Telegram alerts. Proactive infrastructure health monitoring via Hermes.

**Status:** Beta 
**Key capabilities:** Infrastructure monitoring, Telegram alerts, health checks

---

### Ridwannurudeen/hermes-genesis
⭐ **community** · `Python` · [github.com/Ridwannurudeen/hermes-genesis](https://github.com/Ridwannurudeen/hermes-genesis)

Autonomous living world engine. Self-evolving simulated worlds powered by Hermes agents.

**Status:** Experimental 
**Key capabilities:** Living world, simulation, autonomous evolution

---

### Lethe044/hermes-legal
⭐ **community** · `Python` · [github.com/Lethe044/hermes-legal](https://github.com/Lethe044/hermes-legal)

Contract risk analysis in English and Turkish. Legal document review and risk assessment.

**Status:** Experimental 
**Key capabilities:** Legal analysis, contract review, EN/TR, risk assessment

---

### dlkakbs/hermes-startup-architect
⭐ **community** · `Python` · [github.com/dlkakbs/hermes-startup-architect](https://github.com/dlkakbs/hermes-startup-architect)

Investor-ready startup kits. Business plan generation, financial modeling, pitch deck creation.

**Status:** Beta 
**Key capabilities:** Startup kits, investor-ready, business planning

---

### hxsteric/mercury
⭐ **community** · `Python` · [github.com/hxsteric/mercury](https://github.com/hxsteric/mercury)

Multi-chain blockchain cash flow analyzer. Cross-chain financial analysis and tracking.

**Status:** Beta 
**Key capabilities:** Multi-chain, blockchain analysis, cash flow, DeFi

---

### Aum08Desai/hermes-research-agent
⭐ **community** · `Python` · github.com/Aum08Desai/hermes-research-agent

Autonomous LLM research agent. Self-directed research with literature review and synthesis.

**Status:** Experimental 
**Key capabilities:** Autonomous research, LLM analysis, literature synthesis

---

### Bo1202/Aivy-OS
⭐ **21** · `Python` · [github.com/Bo1202/Aivy-OS](https://github.com/Bo1202/Aivy-OS)

Your own digital life form - local AI companion with persistent memory, IDE workspace, MCP support, and 30+ tools. Companion-first alternative to Hermes Agent, OpenClaw, and Claude Code with desktop/browser automation and local LLM support.

**Status:** Active 
**Key capabilities:** AI companion, persistent memory, IDE workspace, MCP integration, desktop automation, browser automation, local LLM (Ollama), 30+ tools, Electron UI 
**Related:** [Hermes Agent →](https://github.com/NousResearch/hermes-agent)

---

### santifer/career-ops
⭐ **54,555** · [github.com/santifer/career-ops](https://github.com/santifer/career-ops)

CareerOps - AI-powered career operations platform that automates end-to-end career management workflows. Covers job search optimization with intelligent matching algorithms, resume tailoring with ATS-optimized formatting, interview preparation with role-specific question banks and mock interview simulations, networking strategy with personalized outreach templates, salary negotiation guidance, and long-term career path planning with skills gap analysis. Drop-in compatible with Hermes Agent for building autonomous career management agents that handle the full professional development lifecycle - from job discovery through offer negotiation - with personalized strategies backed by labor market data and industry benchmarks.

**Key capabilities:** Career operations, job search automation, resume optimization, interview preparation, career planning, ATS optimization, Hermes-compatible
**Related:** [Domain Applications →](#domain-applications)

---

### feder-cr/Jobs_Applier_AI_Agent_AIHawk
⭐ **29,913** · [github.com/feder-cr/Jobs_Applier_AI_Agent_AIHawk](https://github.com/feder-cr/Jobs_Applier_AI_Agent_AIHawk)

AIHawk - autonomous job application AI agent that automates the complete job application workflow from end to end. Discovers relevant job listings across multiple platforms (LinkedIn, Indeed, Glassdoor, company career pages), intelligently tailors resumes and cover letters to each position using semantic matching against job descriptions, auto-fills complex application forms with context-aware responses, manages application tracking with status dashboards, and follows up on pending applications with automated email reminders. Built with anti-detection measures to work naturally with applicant tracking systems. Deployable as a Hermes Agent skill for fully autonomous job hunting - set your preferences once and let the agent handle the rest 24/7 with detailed reporting on application status, response rates, and interview pipeline metrics.

**Key capabilities:** Autonomous job application, multi-platform job search, resume tailoring, cover letter generation, application tracking, ATS-compatible, Hermes-compatible
**Related:** [Domain Applications →](#domain-applications)

---

### google-research/timesfm
⭐ **23,223** · `Python` · [github.com/google-research/timesfm](https://github.com/google-research/timesfm)

TimesFM (Time Series Foundation Model) - pretrained decoder-only foundation model for zero-shot time series forecasting. Feed it any univariate time series (sales, sensor readings, stock prices, energy demand, weather) and get point forecasts with calibrated quantile prediction intervals - no training required. Supports up to 16K context points, covariate forecasting (XReg) with exogenous variables, and fine-tuning via HuggingFace Transformers + PEFT (LoRA). Includes a first-party Agent Skills standard SKILL.md for drop-in integration with Hermes Agent, Claude Code, Cursor, and Codex CLI. Runs inside BigQuery (SQL), Google Sheets (spreadsheet formulas), and Vertex AI (API endpoints).

**Maintainer:** Google Research
**License:** Apache 2.0
**Key capabilities:** Zero-shot forecasting, time series foundation model, prediction intervals, covariate forecasting, Agent Skills integration, BigQuery/Sheets/Vertex deployment
**Model size:** 200M params (~800MB)

---

---

### jeecgboot/JeecgBoot
⭐ **46,795** · `Java` · [github.com/jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot)

JeecgBoot - enterprise-grade low-code development platform for rapidly building business applications, CRMs, ERPs, and management systems. Combines a visual low-code designer with code generation, workflow engines, form builders, and reporting tools - capable of reducing application development time by 80%+. Provides Hermes Agent with a powerful application development backend for autonomously constructing business software, generating database schemas, creating REST APIs, and deploying full-stack applications with minimal human intervention.

**Key capabilities:** Low-code platform, code generation, workflow engine, form builder, rapid application development, Hermes-compatible
**Related:** [Domain Applications →](#domain-applications)

---

### yang1989haoa-gif/synapse-studio
⭐ **1** · `TypeScript` · [https://github.com/yang1989haoa-gif/synapse-studio](https://github.com/yang1989haoa-gif/synapse-studio)

a local-first visual orchestration workspace for AI agents, enabling users to design, connect, test, and observe multi-agent workflows with Hermes and OpenClaw integrations, execution traces, and secure per-agent configuration.


---

### kaankacar/stellar-agent-kit
⭐ **0** · `TypeScript` · [https://github.com/kaankacar/stellar-agent-kit](https://github.com/kaankacar/stellar-agent-kit)

Connect any AI agent to Stellar / Soroban - TypeScript SDK with plugin architecture for LangChain, Vercel AI SDK, OpenAI, and Anthropic tool-calling. Includes autonomous-agent runner, Telegram bot template, and Hermes Agent integration.


---

### muyezhu/YanCotta-enterprise_challenge_sprint_1_hermes_reply-20251003220334
⭐ **0** · `Unknown` · [https://github.com/muyezhu/YanCotta-enterprise_challenge_sprint_1_hermes_reply-20251003220334](https://github.com/muyezhu/YanCotta-enterprise_challenge_sprint_1_hermes_reply-20251003220334)

A production-grade, open-source SaaS platform for predictive maintenance. This project is built on a resilient and scalable stack including FastAPI, PostgreSQL/TimescaleDB , and Redis, all with Docker and with full cloud deployment. It implements a sophisticated Multi-Agent AI system and a MLOps lifecycle with MLflow to manage 17 distinct models

**Topics:** `jules-annotation-20251001`

### davidmosiah/delx-wellness-hermes
⭐ **22** · `TypeScript` · [github.com/davidmosiah/delx-wellness-hermes](https://github.com/davidmosiah/delx-wellness-hermes)

Turn Hermes into a local-first wellness agent with guided setup, onboarding, wellness skills and MCP connector presets.

**Maintainer:** davidmosiah
**Key capabilities:** Turns Hermes into a local-first wellness agent: guided setup, onboarding, wellness skills, MCP connector presets

---

## 🔀 Forks & Derivatives

Notable forks and derivative projects building on Hermes Agent.

### zeroclaw-labs/zeroclaw
⭐ **33,836** · `Rust` · [github.com/zeroclaw-labs/zeroclaw](https://github.com/zeroclaw-labs/zeroclaw)

Fast, small, and fully autonomous AI personal assistant infrastructure, any OS, any platform - deploy anywhere, swap anything 🦀

**Key capabilities:** agent, agentic, ai, ai-assistant, hermes-agent, infra, llm, ml

---

### sno-ai/sno-station
⭐ **1,086** · `TypeScript` · [github.com/sno-ai/sno-station](https://github.com/sno-ai/sno-station)

When Claude Code hits its usage limit, Codex picks the task up from the same memory. Sno Station puts Codex, Claude Code, Cursor, Hermes Agent and OpenClaw on one squad: they hand work to each other and review each other's code. Open source, runs on your computer.

**Key capabilities:** agent-memory, agent-orchestration, agentic-coding, ai-code-review, ai-coding-agent, ai-memory, claude-code, claude-code-skills

---

### yungSNAT/reformed-agent
⭐ **268** · `Rust` · [github.com/yungSNAT/reformed-agent](https://github.com/yungSNAT/reformed-agent)

Reformed Agent: a Rust port of Hermes Agent that runs without Python or Node.js.

**Key capabilities:** ai-agent, cli, coding-agents, developer-tools, hermes-agent, llm, mcp, rust

---

### jaswanthsai1/jacky-cli
⭐ **15** · `Python` · [github.com/jaswanthsai1/jacky-cli](https://github.com/jaswanthsai1/jacky-cli)

Jacky CLI - an AI agent CLI with dual local/cloud model support and a built-in bug-bounty hunt-loop methodology. A personalized fork of Nous Research's Hermes Agent.

**Key capabilities:** Jacky CLI - an AI agent CLI with dual local/cloud model support and a built-in bug-bounty hunt-loop methodology. A perso

---

### marketintellabs/hermes-paperclip-adapter
⭐ **6** · `TypeScript` · [github.com/marketintellabs/hermes-paperclip-adapter](https://github.com/marketintellabs/hermes-paperclip-adapter)

MarketIntelLabs fork of NousResearch/hermes-paperclip-adapter - published to npm as @marketintellabs/hermes-paperclip-adapter

**Key capabilities:** MarketIntelLabs fork of NousResearch/hermes-paperclip-adapter - published to npm as @marketintellabs/hermes-paperclip-ad

---

### fbscotta369/Hermes-Agent-On-Android
⭐ **5** · `Shell` · [github.com/fbscotta369/Hermes-Agent-On-Android](https://github.com/fbscotta369/Hermes-Agent-On-Android)

☤ Hermes Agent for Android (Termux) - Run a Self-Evolving AI Assistant on Your Phone (Rebranded by AIIA-Labs)

**Key capabilities:** ☤ Hermes Agent for Android (Termux) - Run a Self-Evolving AI Assistant on Your Phone (Rebranded by AIIA-Labs)

---

### jbradf0rd/apollo
⭐ **3** · `JavaScript` · [github.com/jbradf0rd/apollo](https://github.com/jbradf0rd/apollo)

Apollo - Hermes-Driven Browser Agent: an AI browser agent whose hands live in your browser and whose brain is your Hermes agent. Fork of OpenSidekick.

**Key capabilities:** Apollo - Hermes-Driven Browser Agent: an AI browser agent whose hands live in your browser and whose brain is your Herme

---

### dmantipinai-hash/hermes-agent
⭐ **2** · `Python` · [github.com/dmantipinai-hash/hermes-agent](https://github.com/dmantipinai-hash/hermes-agent)

Architecture 2.0 fork of Nous Research Hermes Agent - cognitive memory system, multi-agent orchestration, Codex subscription auth

**Key capabilities:** agent-memory, ai-agent, codex, llm, multi-agent, telegram-bot

---

### RemiPelloux/OpenAgents
⭐ **1** · `Python` · [github.com/RemiPelloux/OpenAgents](https://github.com/RemiPelloux/OpenAgents)

Self-hosted multi-provider AI agent platform - professional OpenAgents fork of Hermes Agent

**Key capabilities:** Self-hosted multi-provider AI agent platform - professional OpenAgents fork of Hermes Agent

---

### babylonagent/soulchain-hermes
⭐ **1** · `Python` · [github.com/babylonagent/soulchain-hermes](https://github.com/babylonagent/soulchain-hermes)

SoulChain for Hermes Agent - Sovereign AI memory, anchored on Base. Native Python port of openClause/soulchain.

**Key capabilities:** SoulChain for Hermes Agent - Sovereign AI memory, anchored on Base. Native Python port of openClause/soulchain.

---

### jakobbjelver/hermes-ui
⭐ **1** · `TypeScript` · [github.com/jakobbjelver/hermes-ui](https://github.com/jakobbjelver/hermes-ui)

Fork of przbadu/hermes-ui with automated upstream sync from hermes-agent monorepo. Multi-arch Docker images published to GHCR.

**Key capabilities:** Fork of przbadu/hermes-ui with automated upstream sync from hermes-agent monorepo. Multi-arch Docker images published to

---

### nativ3ai/hermes-agent-camel
⭐ **community** · `Python` · [github.com/nativ3ai/hermes-agent-camel](https://github.com/nativ3ai/hermes-agent-camel)

CaMeL trust boundaries for Hermes. Enhanced security and trust isolation for autonomous agents.

**Status:** Beta 
**Key capabilities:** Trust boundaries, CaMeL, security isolation

---

### jasperan/orahermes-agent
⭐ **community** · `Python` · [github.com/jasperan/orahermes-agent](https://github.com/jasperan/orahermes-agent)

Oracle OCI GenAI integration for Hermes. Enterprise cloud AI with Oracle infrastructure.

**Status:** Experimental 
**Key capabilities:** Oracle OCI, GenAI, enterprise cloud

---

### kaminocorp/hermes-alpha
⭐ **community** · `Python` · [github.com/kaminocorp/hermes-alpha](https://github.com/kaminocorp/hermes-alpha)

Cloud-deployed Hermes with infrastructure templates. Turnkey cloud deployment with pre-built templates.

**Status:** Beta 
**Key capabilities:** Cloud deployment, infra templates, turnkey setup

---

### Sylinko/Everywhere
⭐ **6,072** · `C#` · [github.com/Sylinko/Everywhere](https://github.com/Sylinko/Everywhere)

On-screen aware AI assistant for your desktop. Uses current app context, multiple LLMs (Claude, DeepSeek, Gemini, OpenAI), and MCP tools with Hermes Agent integration to help you act across apps. Avalonia-based desktop app with skills, flow-state support, and on-screen awareness.

**Status:** Active · **Forks:** 374 
**Key capabilities:** On-screen awareness, multi-LLM, MCP tools, desktop AI, Hermes integration, flow-state 
**Related:** [MCP Guide →](/hermes/mcp) · [Skills Catalog →](/hermes/skills/catalog)

---

### beardthelion/hermes-skill-distillation
⭐ **community** · `Python` · [github.com/beardthelion/hermes-skill-distillation](https://github.com/beardthelion/hermes-skill-distillation)

Agentic training trajectories from Hermes sessions. Distill agent behavior into training data.

**Status:** Experimental 
**Key capabilities:** Skill distillation, training trajectories, agentic learning

---

### Devin-AXIS/iPolloWork
⭐ **3,806** · `HTML` · [github.com/Devin-AXIS/iPolloWork](https://github.com/Devin-AXIS/iPolloWork)

A next-generation, source-available AI workspace with a self-evolving agent runtime for editable code, design, presentations, websites, and video - a Codex alternative that integrates DeepSeek Harness for subagent delegation, combining iPolloWork’s complete AI workbench with DSH’s specialized agents and both plugin ecosystems in one workflow.

**Maintainer:** Devin-AXIS 
**Topics:** agent-collaboration, agent-skills, ai-agents, ai-work, claude-code, codex, deepseek-harness, dsh-plugin 

---

### EverMind-AI/Raven
⭐ **3,228** · `Python` · [github.com/EverMind-AI/Raven](https://github.com/EverMind-AI/Raven)

The memory-first, self-improving agent harness built on EverOS, with MiroThinker-powered deep research and reasoning.

**Maintainer:** EverMind-AI 
**Topics:** ai, ai-agents, anthropic, chatgpt, claude, codex, deep-research, deep-research-agent 

---

### Stack-Cairn/LiveAgent
⭐ **1,380** · `TypeScript` · [github.com/Stack-Cairn/LiveAgent](https://github.com/Stack-Cairn/LiveAgent)

A fully functional AI Agent desktop client that supports Webui access and can be creatively customized and expanded!

**Maintainer:** Stack-Cairn 
**Topics:** ai-agents, ai-tools, claude-code, claude-desktop, codex, codex-app, desktop-app, fable 

---

### Javis603/token-monitor
⭐ **938** · `JavaScript` · [github.com/Javis603/token-monitor](https://github.com/Javis603/token-monitor)

Real-time token, cost, and AI limits widget with multi-device sync for Claude Code, Codex, OpenCode, Hermes, OpenClaw, Cursor, Antigravity and more. | 为 AI Tools 打造的即时Token、成本与限额监控桌面组件，支持多设备同步

**Maintainer:** Javis603 
**Topics:** ai, ai-tools, antigravity, claude-code, codex, cursor, deepseek, hermes-agent 

---

### xiaojilele-glitch/WhyBuddy
⭐ **347** · `TypeScript` · [github.com/xiaojilele-glitch/WhyBuddy](https://github.com/xiaojilele-glitch/WhyBuddy)

A simple and universal product rehearsal engine - spec anything. Connect Hermes agents to a product rehearsal engine for speccing and iterating on product ideas. Multi-agent compatible.

**Status:** Active · **Forks:** 57 
**Key capabilities:** Product rehearsal, spec engine, Hermes integration, multi-agent, product iteration 
**Related:** [Orchestration →](#orchestration-multi-agent-swarms)

---

### Eynzof/Hermes-CN-Core
⭐ **68** · `Python` · [github.com/Eynzof/Hermes-CN-Core](https://github.com/Eynzof/Hermes-CN-Core)

Chinese community fork of Hermes Agent with CN provider metadata and signed desktop runtime releases

**Maintainer:** Eynzof 
**Topics:** ai-agent, chinese-community, cli, desktop-runtime, hermes-agent, mcp, python, tui 

---

### wesleysimplicio/hermes-turbo-agent
⭐ **21** · `n/a` · [github.com/wesleysimplicio/hermes-turbo-agent](https://github.com/wesleysimplicio/hermes-turbo-agent)

Performance-focused fork of Hermes Agent with side-by-side benchmarks, a Turbo Score, perf dashboard and token-savings reporting.

**Maintainer:** wesleysimplicio
**Topics:** hermes-agent 
**Status:** Active · **Last push:** 2026-09-14 

---

### xinyuan-ai/xinyuan
⭐ **49** · `Python` · [github.com/xinyuan-ai/xinyuan](https://github.com/xinyuan-ai/xinyuan)

Xinyuan - a local desktop AI assistant rebuilt from Hermes Agent, with Chinese documentation and packaging scripts.

**Maintainer:** xinyuan-ai
**Topics:** hermes-agent 
**Status:** Active · **Last push:** 2026-12-03 

---

### repolex-forx/NousResearch--hermes-paperclip-adapter
⭐ **0** · `Unknown` · [https://github.com/repolex-forx/NousResearch--hermes-paperclip-adapter](https://github.com/repolex-forx/NousResearch--hermes-paperclip-adapter)

RDF parse data for NousResearch/hermes-paperclip-adapter


---

### mage0535/hermes-memory-installer
⭐ **165** · `Python` · [github.com/mage0535/hermes-memory-installer](https://github.com/mage0535/hermes-memory-installer)

Production-grade memory sidecar for AI agents - gbrain + Hindsight + 3-tier recall. Agent-agnostic, battle-tested. Compatible with Hermes, Claude, Cursor, and any AI agent.

**Status:** Active · **Forks:** 9 
**Key capabilities:** Agent memory, knowledge graph, semantic search, vector memory, 3-tier recall, gbrain, production-grade 
**Related:** [Memory & Knowledge →](#memory-knowledge)

---

### shiwenwen/hope-agent
⭐ **1,238** · `Python` · [github.com/shiwenwen/hope-agent](https://github.com/shiwenwen/hope-agent)

🦭 A cross-device desktop AI agent with memory, autonomous goal pursuit, and dynamic multi-agent orchestration. Can run as a service on NAS/cloud. Built on Hermes Agent foundations with self-learning, tool-use, and context-aware reasoning.

**Status:** Active
**Key capabilities:** Multi-agent orchestration, autonomous goals, cross-device desktop, service-mode, NAS/cloud deployment, memory system

---
### ahrazzle/TamaHermes
⭐ **0** · `Python` · [github.com/ahrazzle/TamaHermes](https://github.com/ahrazzle/TamaHermes)

TamaHermes - Tamacodex ported to Hermes Agent: installs as a Hermes pet that grows from real agent activity, in the terminal and floating on the desktop via Petdex. No Codex required.

**Key capabilities:** ai-agent-pet, codex-pet, desktop-pet, hermes-agent, petdex, tamagotchi, tamahermes

---

### HaroPad-Hermes/hermes-agent
⭐ **0** · `Python` · [github.com/HaroPad-Hermes/hermes-agent](https://github.com/HaroPad-Hermes/hermes-agent)

HaroPad fork of NousResearch/hermes-agent with local patches (vision routing, web search, etc.)

**Key capabilities:** HaroPad fork of NousResearch/hermes-agent with local patches (vision routing, web search, etc.)

---

### PraveenKumar2049/nightwing-ai-workbench
⭐ **0** · `Python` · [github.com/PraveenKumar2049/nightwing-ai-workbench](https://github.com/PraveenKumar2049/nightwing-ai-workbench)

Sovereign on-premise agentic AI workbench - SIH 2026, MRPL. Fully offline, air-gapped fork of NousResearch/hermes-agent for confidential industrial document processing.

**Key capabilities:** Sovereign on-premise agentic AI workbench - SIH 2026, MRPL. Fully offline, air-gapped fork of NousResearch/hermes-agent 

---

### jourdanlabs/omnis-wing
⭐ **0** · `Python` · [github.com/jourdanlabs/omnis-wing](https://github.com/jourdanlabs/omnis-wing)

OMNIS WING - JourdanLabs agent runtime + Ink TUI. Fork of Nous Research Hermes Agent. OMNIS layer, BIFROST, and CADUCEUS routing are JourdanLabs'.

**Key capabilities:** OMNIS WING - JourdanLabs agent runtime + Ink TUI. Fork of Nous Research Hermes Agent. OMNIS layer, BIFROST, and CADUCEUS

---

### Hellommg/argos-agent
⭐ **0** · [github.com/Hellommg/argos-agent](https://github.com/Hellommg/argos-agent)

Argos Agent - rebrand of NousResearch/hermes-agent (initial import for rebrand work).

**Key capabilities:** Argos Agent - rebrand of NousResearch/hermes-agent (initial import for rebrand work).

---

### 9529360-cpu/stardust-hermes
⭐ **0** · `Python` · [github.com/9529360-cpu/stardust-hermes](https://github.com/9529360-cpu/stardust-hermes)

Privacy-safe public fork of Hermes Agent with a calmer personal-assistant desktop and persistent model failover

**Key capabilities:** electron, hermes-agent, model-failover, personal-assistant, python

---

### ottobunge/hermes-android
⭐ **0** · `TypeScript` · [github.com/ottobunge/hermes-android](https://github.com/ottobunge/hermes-android)

Hermes Desktop for Android - 1:1 port of the Hermes Agent desktop app (tablet = desktop layout, phone-adapted)

**Key capabilities:** Hermes Desktop for Android - 1:1 port of the Hermes Agent desktop app (tablet = desktop layout, phone-adapted)

---

### AkosPapp/hermes-agent
⭐ **0** · `Python` · [github.com/AkosPapp/hermes-agent](https://github.com/AkosPapp/hermes-agent)

Fleet fork of NousResearch/hermes-agent: nix-distribution patch for the pm startup drift verdict

**Key capabilities:** Fleet fork of NousResearch/hermes-agent: nix-distribution patch for the pm startup drift verdict

---

### pom11/orchpad
⭐ **0** · `Python` · [github.com/pom11/orchpad](https://github.com/pom11/orchpad)

Tasks, boards and notes for the command line: a Python port of taskbook with crash-safe storage, JSON output, watch view, multi-pad and an optional Hermes agent plugin

**Key capabilities:** cli, python, taskbook, todo

---

### alienhasan/hermes-skill-facebook-browser
⭐ **0** · `Python` · [github.com/alienhasan/hermes-skill-facebook-browser](https://github.com/alienhasan/hermes-skill-facebook-browser)

Hermes Agent skill: read-only Facebook page/post scraper with manual-login persistent session (posts, comments, replies, dates, links) exported to JSON/CSV/Markdown.

**Key capabilities:** Hermes Agent skill: read-only Facebook page/post scraper with manual-login persistent session (posts, comments, replies,

---


## 📖 Guides

Community-maintained guides, wikis, and deployment references.

### martymcenroe/HermesWiki
⭐ **community** · `Markdown` · [github.com/martymcenroe/HermesWiki](https://github.com/martymcenroe/HermesWiki)

Community wiki with deployment patterns and configuration recipes. Crowd-sourced Hermes knowledge base.

**Status:** Beta 
**Key capabilities:** Community wiki, deployment patterns, configuration recipes

---

## 📊 Ecosystem Stats

| Metric | Value |
|--------|-------|
| Total repos indexed | 1841 |
| Categories | 18 |
| Official Nous Research repos | 11 |
| Community awesome lists | 36 |
| UI/Dashboard projects | 174 |
| Memory systems | 148 |
| MCP integrations | 418 |
| Skill collections & plugins | 383 |
| Tools & utilities | 262 |
| Research/benchmark projects | 17 |
| Deployment & infra projects | 70 |
| Domain applications | 35 |
| Forks & derivatives | 37 |
| Language-specific resources | 52 (10 CN, 1 JP, 1 EN) |
| Total community stars | 1M+ across all indexed repos |

---

## 🔗 Cross-Reference Index

| Topic | Resources |
|-------|-----------|
| **Getting Started** | [Setup Guide](/hermes/setup) · [Official Docs](https://hermes-agent.nousresearch.com/docs/) · [Orange Book](https://github.com/alchaincyf/hermes-agent-orange-book) · [27-Chapter Tutorial](https://github.com/longyunfeigu/learn-hermes-agent) |
| **Memory** | [Knowledge Architecture](/hermes/knowledge) · [GBrain](https://github.com/garrytan/gbrain) · [EverOS](https://github.com/EverMind-AI/EverOS) · [claude-mem](https://github.com/thedotmack/claude-mem) · [mnemosyne](https://github.com/mnemosyne-oss/mnemosyne) |
| **MCP** | [MCP Guide](/hermes/mcp) · [CorpusIQ](https://corpusiq.io) · [Kindly Search](https://github.com/Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server) · [Kagi MCP](https://github.com/KSroido/Kagi-Session2API-MCP) |
| **Skills** | [Skills Catalog](/hermes/skills/catalog) · Marketing Skills (repo no longer public) · [Skill Factory](https://github.com/Romanescu11/hermes-skill-factory) · [372 Skills](https://github.com/BBridgeers/hermes-skills) |
| **UI** | [Hermes WebUI](https://github.com/nesquena/hermes-webui) · [Desktop](https://github.com/fathah/hermes-desktop) · [Studio](https://github.com/EKKOLearnAI/hermes-studio) · [Workspace](https://github.com/outsourc-e/hermes-workspace) · [Scarf](https://github.com/awizemann/scarf) |
| **Production** | [Deployment](/hermes/infrastructure) · [Crons](/hermes/governance/scheduling) · [K8s Operator](https://github.com/paperclipinc/hermes-operator) · [Autonomous Server](https://github.com/JackTheGit/hermes-autonomous-server) |
| **Research** | [Self-Evolution](https://github.com/NousResearch/hermes-agent-self-evolution) · [PawBench](https://github.com/agentscope-ai/PawBench) · [HermesBench](https://github.com/verkyyi/hermesbench) |
| **Security** | [Shellward](https://github.com/jnMetaCode/shellward) · [Skillguard](https://github.com/buzzicra/skillguard) · [NemoClaw](https://github.com/NVIDIA/NemoClaw) |

---

## 🎯 Operational Playbooks

Proven operational patterns for running Hermes in production.

- **Nightly self-evolution + guardrail verification** - Run self-evolution cycles during off-peak hours with automated regression testing to catch drift before it reaches production.
- **Memory pressure management with Honcho/Hindsight** - Monitor memory utilization, set retention policies, and archive stale context to prevent memory bloat and performance degradation.
- **Tune session timeout/expiry early** - Configure session timeouts appropriate to your workflow cadence. Too short breaks long-running tasks; too long wastes resources.
- **OpenClaw side-by-side migration strategy** - Run Hermes and OpenClaw in parallel during transition. Validate behavior parity before cutting over completely.
- **Treat USER.md and MEMORY.md as infrastructure** - Version control your agent personality and memory configuration. These files are as critical as production configs.

---

## 📈 Level-Up Blueprints

Progressive capability blueprints for advancing your Hermes deployment.

- **Memory stack that compounds (Hermes → Honcho → Hindsight → Plur)** - Layer memory systems progressively: start with Hermes built-in, add Honcho for peer modeling, Hindsight for long-term retention, and Plur for cross-agent shared memory.
- **Self-improvement without drift (evolution + linting + regression checks)** - Combine self-evolution with lintlang validation and benchmark regression tests to ensure improvements don't degrade reliability.
- **Operator cockpit (workspace + mission-control + webui)** - Build a unified operator interface combining Hermes Workspace for interaction, Mission Control for fleet management, and WebUI for monitoring.
- **Multi-agent execution layer (ACP + swarm + bigiron)** - Scale from single-agent to multi-agent with ACP delegation, swarm frameworks for parallel execution, and bigiron for AI-native SDLC.
- **Migration + deployment hardening (Nix + Docker + evey-setup)** - Productionize your deployment with Nix for reproducible builds, Docker for isolation, and evey-setup for automated environment provisioning.

---

---

## 🤝 Contributing

This directory is maintained by [CorpusIQ](https://corpusiq.io). New resources are discovered continuously by monitoring crons that scan GitHub, MCP directories, and community channels.

**To add a resource:**
1. Fork [CorpusIQ/corpusiq-docs](https://github.com/CorpusIQ/corpusiq-docs)
2. Add your entry to the appropriate category in this file
3. Include: repo URL, description, maintainer, stars, language, key capabilities
4. Submit a PR

**We especially welcome:**
- New community repositories
- Production deployment stories
- Research papers and benchmarks
- MCP server implementations
- Skills and plugins
- Language-specific resources

> **📊 Ecosystem Stats:** 1841 repos · 18 categories · 1M+ community stars · 383 skill collections · 418 MCP integrations · 35 domain applications

---

## FAQ

### What is the Hermes Ecosystem Directory?

The **Hermes Ecosystem Directory** is the most comprehensive collection of Hermes Agent resources in existence - **1841 repositories** organized across 18 categories including core tools, UIs, memory systems, MCP integrations, skills, deployment, research, and domain applications. It's the definitive map of the Hermes universe.

### How do I find tools and resources for Hermes Agent?

Browse the [Quick Navigation](#quick-navigation) table above to jump to any of 18 categories: Core & Official, Documentation, UIs, Memory, MCP, Skills, Tools, Orchestration, Deployment, Security, Research, Content, Platform-Specific, Domain Applications, and more. Each entry includes a maintainer, a description and its key capabilities, with star counts shown wherever they are available.

### How do I submit my Hermes project to the ecosystem?

**[Submit a repo →](https://github.com/CorpusIQ/corpusiq-docs/issues/new?template=submit-repo.yml)** - takes 60 seconds. Include the repo URL, description, and suggested category. Submissions are reviewed within 48 hours and accepted repos appear in this directory with your GitHub handle credited. See the [Contributors page](/hermes/contributors) for full guidelines.

### What are the most popular Hermes Agent tools?

Based on community stars: **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** (202K+), **[claude-mem](https://github.com/thedotmack/claude-mem)** (82K+), **[open-design](https://github.com/nexu-io/open-design)** (66K+), **[gbrain](https://github.com/garrytan/gbrain)** (23K+), **[NemoClaw](https://github.com/NVIDIA/NemoClaw)** (21K+), **[screenpipe](https://github.com/screenpipe/screenpipe)** (19K+), and **[hermes-webui](https://github.com/nesquena/hermes-webui)** (14.5K+).

### How does the ecosystem directory stay updated?

The directory is maintained by **[CorpusIQ](https://corpusiq.io)** with monitoring crons that scan GitHub, MCP directories, and community channels for new Hermes Agent resources. Community submissions are reviewed within 48 hours. The discovery engine runs nightly (10 PM - 2 AM Arizona time) to detect new entries.

## Related Pages

- [Hermes Knowledge Hub - Production Deployment](/hermes)
- [Documentation Index - Complete Reference](/hermes)
- [Agent Library - 9 Role Configurations](/hermes/agents)
- [Community Contributors - Join the Directory](/hermes/contributors)
- [Skills Catalog - 133+ Production Skills](/hermes/skills/catalog)
- [CorpusIQ MCP Connectors - 40+ Business Tools](/hermes/mcp/connectors)
- [Submit a Repo →](https://github.com/CorpusIQ/corpusiq-docs/issues/new?template=submit-repo.yml)

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | 115000 | 232 AI agent personalities across 16 divisions - marketing, engineering, design, QA, security, support. One-click install for Claude Code, Copilot, Cursor, Aider, OpenCode. MIT license. | agent-personality, multi-agent, marketing, engineering, design |
| [dontriskit/awesome-ai-system-prompts](https://github.com/dontriskit/awesome-ai-system-prompts) | 6019 | Curated collection of AI system prompts across multiple platforms - ChatGPT, Claude, Gemini, Copilot. Production-tested prompt engineering patterns. | prompt-engineering, system-prompts, agent-personality |
| [samber/cc-skills-golang](https://github.com/samber/cc-skills-golang) | 2261 | Claude Code skills for Go development - testing, linting, debugging, code generation. Golang-specific agent workflows. | golang, claude-code, development |
| [erikdarlingdata/PerformanceMonitor](https://github.com/erikdarlingdata/PerformanceMonitor) | 423 | SQL Server performance monitoring with AI agent integration. Production database observability. | database, monitoring, sql-server |
| [Karanjot786/agent-skills-cli](https://github.com/Karanjot786/agent-skills-cli) | 163 | CLI tool for managing AI agent skills - install, update, publish agent skills across platforms. | agent-skills, cli, developer-tools |
| [enescingoz/awesome-n8n-templates](https://github.com/enescingoz/awesome-n8n-templates) | 23236 | 280+ free n8n automation templates - ready-to-use workflows for Gmail, Telegram, Slack, Discord, WhatsApp, Google Drive, | agent, ecosystem |
| [triggerdotdev/trigger.dev](https://github.com/triggerdotdev/trigger.dev) | 15451 | Trigger.dev - build and deploy fully‑managed AI agents and workflows | agent, ecosystem |
| [nanobrowser/nanobrowser](https://github.com/nanobrowser/nanobrowser) | 13341 | Open-Source Chrome extension for AI-powered web automation. Run multi-agent workflows using your own LLM API key. Altern | agent, ecosystem |
| [waooAI/waoowaoo](https://github.com/waooAI/waoowaoo) | 12863 | 首家工业级全流程 AI 影视生产平台。Industry-first professional AI Agent platform for controllable film & video production. From shorts t | agent, ecosystem |
| [firerpa/lamda](https://github.com/firerpa/lamda) | 7834 | The most powerful Android RPA agent framework, next generation mobile automation. | agent, ecosystem |
| [AIDC-AI/ComfyUI-Copilot](https://github.com/AIDC-AI/ComfyUI-Copilot) | 5300 | An AI-powered custom node for ComfyUI designed to enhance workflow automation and provide intelligent assistance | agent, ecosystem |
| [generalaction/emdash](https://github.com/generalaction/emdash) | 4963 | Emdash is the Open-Source Agentic Development Environment (🧡 YC W26). Run multiple coding agents in parallel. Use any pr | agent, ecosystem |
| [omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent) | 4533 | Omnigent is an open-source AI agent framework and meta-harness: orchestrate Claude Code, Codex, Cursor, Pi, and custom a | agent, ecosystem |
| [TracecatHQ/tracecat](https://github.com/TracecatHQ/tracecat) | 3688 | Open-source security automation platform for teams and AI agents | agent, ecosystem |
| [SmythOS/sre](https://github.com/SmythOS/sre) | 1279 | The SmythOS Runtime Environment (SRE) is an open-source, cloud-native runtime for agentic AI. Secure, modular, and produ | agent, ecosystem |
| [massgen/MassGen](https://github.com/massgen/MassGen) | 1063 | 🚀 MassGen is an open-source multi-agent scaling system that runs in your terminal, autonomously orchestrating frontier m | agent, ecosystem |
| [docker/compose-for-agents](https://github.com/docker/compose-for-agents) | 982 | Build and run AI agents using Docker Compose. A collection of ready-to-use examples for orchestrating open-source LLMs, | agent, ecosystem |
| [bytechefhq/bytechef](https://github.com/bytechefhq/bytechef) | 775 | Open-source platform that unifies AI agent orchestration and workflow automation - autonomy and precision in one platfor | agent, ecosystem |
| [giuseppe-trisciuoglio/developer-kit](https://github.com/giuseppe-trisciuoglio/developer-kit) | 291 | Modular plugin marketplace for Claude Code and agentic CLIs, with validated, spec-driven skills, agents, commands, and | agent, ecosystem |
| [osovv/grace-marketplace](https://github.com/osovv/grace-marketplace) | 214 | GRACE (Graph-RAG Anchored Code Engineering): open Agent Skills for contract-driven AI code generation with semantic mar | agent, ecosystem |
| [x1xhlol/system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | 141060 | FULL Augment Code, Claude Code, Cluely, CodeBuddy, Comet, Cursor, Devin AI, Junie, Kiro, Leap.new, L | agent, ecosystem |
| google-gemini/gemini-cli | 105512 | An open-source AI agent that brings the power of Gemini directly into your terminal. | agent, ecosystem |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | 83445 | RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG) engine that fuses cutting-edge | agent, ecosystem |
| [aaif-goose/goose](https://github.com/aaif-goose/goose) | 50069 | an open source, extensible AI agent that goes beyond code suggestions - install, execute, edit, and | agent, ecosystem |
| [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | 48075 | Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 60-95% fewer tokens, s | agent, ecosystem |
| [googleapis/mcp-toolbox](https://github.com/googleapis/mcp-toolbox) | 15689 | MCP Toolbox for Databases is an open source MCP server for databases. | agent, ecosystem |
| [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector) | 10167 | Visual testing tool for MCP servers | agent, ecosystem |
| [0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai) | 9860 | HexStrike AI MCP Agents is an advanced MCP server that lets AI agents (Claude, GPT, Copilot, etc.) a | agent, ecosystem |
| [refly-ai/refly](https://github.com/refly-ai/refly) | 7396 | The first open-source agent skills builder. Define skills by vibe workflow, run on Claude Code, Curs | agent, ecosystem |
| [steipete/agent-rules](https://github.com/steipete/agent-rules) | 5693 | Rules and Knowledge to work better with agents such as Claude Code or Cursor | agent, ecosystem |
| [intellectronica/ruler](https://github.com/intellectronica/ruler) | 2773 | Ruler - apply the same rules to all coding agents | agent, ecosystem |
| [ciembor/agent-rules-books](https://github.com/ciembor/agent-rules-books) | 1938 | AGENTS.md rules / skills for AI coding agents: Codex, Cursor & Claude Code. Inspired by Clean Code, | agent, ecosystem |
| [IsHexx/system-prompts-and-models-of-ai-tools-chinese](https://github.com/IsHexx/system-prompts-and-models-of-ai-tools-chinese) | 1194 | AI编程工具中文提示词合集，包含Cursor、Devin、VSCode Agent等多种AI编程工具的提示词，为中文开发者提供AI辅助编程参考资源。持续更新中文编程Rules和最新AI编程提示词。 | agent, ecosystem |
| [instructa/ai-prompts](https://github.com/instructa/ai-prompts) | 1052 | Curated AI Prompts for Cursor Rules, Cline, Windsurf and Github Copilot | agent, ecosystem |
| [ModelEngine-Group/nexent](https://github.com/ModelEngine-Group/nexent) | 5265 | Nexent is a zero-code platform for auto-generating production-grade AI agents using Harness Engineer | agent, ecosystem |
| [EvoAgentX/EvoAgentX](https://github.com/EvoAgentX/EvoAgentX) | 3088 | 🚀 EvoAgentX: Building a Self-Evolving Ecosystem of AI Agents | agent, ecosystem |
| [tradesdontlie/tradingview-mcp](https://github.com/tradesdontlie/tradingview-mcp) | 3891 | AI-assisted TradingView chart analysis - connect Claude Code to your TradingView Desktop for persona | agent, ecosystem |
| [SomeOddCodeGuy/WilmerAI](https://github.com/SomeOddCodeGuy/WilmerAI) | 817 | WilmerAI is one of the oldest LLM semantic routers. It uses multi-layer prompt routing and complex w | agent, ecosystem |
| [lofcz/LLMTornado](https://github.com/lofcz/LLMTornado) | 621 | The .NET library to build AI agents with 30+ built-in connectors. | agent, ecosystem |
| [timothy-odofin/agenthub-be](https://github.com/timothy-odofin/agenthub-be) | 570 | Open-source RAG platform with multi-LLM support. Build AI agents that connect to your data, tools, a | agent, ecosystem |
| [makafeli/n8n-workflow-builder](https://github.com/makafeli/n8n-workflow-builder) | 526 | AI assistant integration for n8n workflow automation through Model Context Protocol (MCP). Connect C | agent, ecosystem |

| [ruvnet/metaharness](https://github.com/ruvnet/metaharness) | 355 | 🛠️ The meta-harness for AI agents - scaffold your own focused, branded agent harness with its own np | agent, ecosystem |
| [zhu1090093659/spec_driven_develop](https://github.com/zhu1090093659/spec_driven_develop) | 909 | Spec-driven development workflow for AI coding agents: architecture-first planning, task decompositi | agent, ecosystem |
| [DjangoPeng/agent-hub](https://github.com/DjangoPeng/agent-hub) | 339 | This repository is a hub for AI Agent projects, including GitHub Sentinel, LanguageMentor, and ChatP | agent, ecosystem |
| [groupzer0/vs-code-agents](https://github.com/groupzer0/vs-code-agents) | 274 | A multi-agent workflow system for GitHub Copilot in VS Code that brings structure, quality gates, an | agent, ecosystem |
| [google-labs-code/jules-action](https://github.com/google-labs-code/jules-action) | 203 | Add a powerful cloud coding agent to your GitHub workflows | agent, ecosystem |
| [marcuspat/turbo-flow](https://github.com/marcuspat/turbo-flow) | 163 | Advanced Agentic Development Environment for DevPods, GitHub Codespaces, Rackspace Spot & more. Rufl | agent, ecosystem |
| [Zen4-bit/Proxima](https://github.com/Zen4-bit/Proxima) | 1099 | Multi-AI MCP Server - Connect ChatGPT, Claude, Gemini & Perplexity to your coding tools without any | agent, ecosystem |
| [iansinnott/obsidian-claude-code-mcp](https://github.com/iansinnott/obsidian-claude-code-mcp) | 309 | Connect Claude Code and other AI tools to your Obsidian notes using Model Context Protocol (MCP) | agent, ecosystem |
| [HarmonicSecurity/claudit-sec](https://github.com/HarmonicSecurity/claudit-sec) | 292 | Security audit tool for Claude Desktop and Claude Code on macOS - single-command visibility into MCP | agent, ecosystem |
| [Glade-tool/glade-mcp](https://github.com/Glade-tool/glade-mcp) | 167 | Connect any MCP-compatible AI client (Claude Code, Cursor, Windsurf) to Unity or Godot. 235+ granula | agent, ecosystem |
| [mixelpixx/SSH-MCP](https://github.com/mixelpixx/SSH-MCP) | 49 | A Model Context Protocol (MCP) server that provides SSH access to remote servers, allowing AI tools | agent, ecosystem |

## New Additions - June 25, 2026

| Repository | Stars | Description |
|-----------|-------|-------------|
| [rolandpg/zettelforge](https://github.com/rolandpg/zettelforge) | 50 | Agentic memory for CTI - STIX knowledge graphs, threat-actor alias resolution |
| [QuantaSeal/mcp-server](https://github.com/QuantaSeal/mcp-server) | 0 | QuantaSeal MCP Server - 18 tools for AI agents |
| [invertible-statue269/colign](https://github.com/invertible-statue269/colign) | 2 | Align teams on specs before AI writes code |
| [Lucenx9/forktty](https://github.com/Lucenx9/forktty) | 6 | Linux-native workspace for coding agents - Ghostty terminals, git worktrees |
| yun520-1/mark-heartflow-skill (repo no longer public) | 26 | 心虫 (HeartFlow) - Cognitive state encoder + autonomous decision engine via MCP |
