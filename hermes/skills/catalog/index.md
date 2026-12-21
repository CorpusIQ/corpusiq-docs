---
title: "Hermes Skills Catalog - Quality-Tiered Directory"
description: "Curated directory of community-validated Hermes agent skills. Quality tiers (Production/Beta/Community), starter pack, evaluation guide, and installation"
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup"]

---

# Skills Catalog

Welcome to the Hermes Skills Catalog - your directory of community-contributed, validated skills that extend what Hermes can do. Skills encode repeatable expertise into shareable packages that anyone in the Hermes community can install and use.

## Skill Quality Tiers

Not all skills are created equal. We use three quality tiers to help you understand what you're installing:

### Production Tier 🟢

Production-tier skills meet all of these criteria:

- Tested by at least three independent community members
- Includes comprehensive error handling for all known failure modes
- Documentation covers setup, invocation, expected output, and troubleshooting
- Confirmation gates on all write/destructive operations
- Maintained actively (updated within 30 days of reported issues)
- Pinned dependencies and explicit version requirements
- Audit trail for all data access

These skills are safe for production use. You can rely on them as components of your automated workflows. Look for the 🟢 indicator in the catalog.

### Beta Tier 🟡

Beta-tier skills are functional and well-tested by their authors but haven't completed community validation:

- Tested by the author and at least one other person
- Handles common error cases but may have gaps in edge-case handling
- Documentation covers basic usage but may lack troubleshooting depth
- May lack comprehensive confirmation gates
- Updated within 90 days

These skills are suitable for supervised use. They'll save you time but keep an eye on them - especially in the first few runs. Look for the 🟡 indicator.

### Community Tier 🔵

Community-tier skills are shared in good faith but haven't completed formal validation:

- Published by a community member
- May have been tested only on the author's setup
- Documentation may be minimal
- Error handling may be incomplete
- Best suited for learning, inspiration, and adaptation - not production reliance

These skills are valuable for the community but require due diligence before relying on them. Look for the 🔵 indicator.

| [RunComfy Agent Skills](/hermes/skills/catalog/runcomfy-agent-skills-setup) | 🟡 Beta | 30 | 61.1K | AI video, image-to-video, avatar video, video editing, music generation | `prime-skills/runcomfy-agent-skills` |

## How to Evaluate a Skill Before Installing

Before you trust a skill with your data and credentials, do this five-minute review:

### 1. Read the Skill Description
Does it clearly state what it does, what connectors it needs, and what output it produces? A skill that can't explain itself in three sentences is a red flag.

### 2. Check the Required Permissions
What connectors and tools does the skill call? Does "Generate weekly report" really need write access to your CRM? If the permission scope exceeds the stated purpose, investigate before installing.

### 3. Review the Error Handling
Open the skill file and look for error handling blocks. Does it handle timeouts? Rate limits? Missing data? A skill with no error handling will fail silently or confusingly.

### 4. Look for Confirmation Gates
If the skill can modify data, does it require confirmation before doing so? Any skill that writes without explicit user approval is a production risk.

### 5. Check Recency and Maintenance
When was the skill last updated? A skill that hasn't been touched in 12 months may have broken dependencies or incompatible API versions. Check the changelog.

### 6. Read Community Feedback
Look for comments, issues, or reviews from other community members. "Works great on my setup" from one person is positive. "Breaks when the dataset exceeds 100 records" is actionable.

### 7. Test in a Safe Environment
Run the skill first in a read-only mode or with limited data. Before you let it loose on your production CRM, test it on your sandbox.

## Curated Starter Pack

New to Hermes? These 10 skills are the most commonly recommended starting points. They cover essential workflows and are all Production-tier verified.

### 1. Daily Briefing
**What it does:** Your morning dashboard - calendar, priority emails, task list, and key metrics from connected services. One invocation replaces five separate checks.  
**Needs:** Calendar, email, and optionally CRM or project management connectors.  
**Why start here:** Replaces your morning routine with a single command. Immediate time savings.

### 2. Email Digest
**What it does:** Summarizes unread emails from a configurable time window, groups by thread, flags urgent items, and drafts suggested replies for routine messages.  
**Needs:** Email connector (Gmail or Outlook).  
**Why start here:** The average knowledge worker spends 2+ hours on email daily. This cuts it substantially.

### 3. Meeting Prep
**What it does:** Before a meeting, gathers relevant emails, documents, previous meeting notes, and action items related to the attendees and topic. Produces a one-page briefing.  
**Needs:** Calendar, email, and optionally drive or project management connectors.  
**Why start here:** Never walk into a meeting underprepared again.

### 4. Weekly Report Generator
**What it does:** Aggregates activity from your connected services into a structured weekly summary - tasks completed, meetings attended, key communications, metrics trends.  
**Needs:** Project management, calendar, email (configurable).  
**Why start here:** Automates the Friday afternoon ritual. Customize the template to match your team's format.

### 5. CRM Health Check
**What it does:** Pipeline analysis, stale deals, overdue follow-ups, and contact engagement scoring. Flags accounts that need attention.  
**Needs:** CRM connector (HubSpot, Salesforce, or similar).  
**Why start here:** Your CRM has data but Hermes turns it into action items.

### 6. Data to Chart
**What it does:** Takes a dataset (from any connector or upload) and generates appropriate visualizations - time series, distribution, comparison, correlation.  
**Needs:** Any data source (accepts structured data from other skills).  
**Why start here:** Visual insight without spreadsheet wrestling.

### 7. Content Drafting Assistant
**What it does:** Drafts blog posts, social media updates, newsletters, and other content following your brand voice. Includes tone calibration and audience targeting.  
**Needs:** No specific connectors (optionally integrates with CMS or social platforms).  
**Why start here:** Beat the blank page. All output is draft - you remain the editor.

### 8. Code Review Companion
**What it does:** Reviews code changes for bugs, security issues, style consistency, and documentation completeness. Provides actionable, specific feedback.  
**Needs:** File access or repository connector.  
**Why start here:** A second pair of eyes on every PR, catching issues before humans spend time reviewing.

### 9. Travel Planner
**What it does:** Given destination and dates, gathers flight options, hotel availability, weather forecasts, and local information. Organizes into a comparison view.  
**Needs:** Calendar (for availability context).  
**Why start here:** Research acceleration - you still book, but Hermes does the hunting.

### 10. Knowledge Base Q&A
**What it does:** Searches your organization's documentation, wikis, and shared drives to answer questions. "What's our vacation policy?" "How do I set up the VPN?"  
**Needs:** Drive, wiki, or documentation connectors.  
**Why start here:** Reduces the "just ask Bob" tax on your organization's experts.

## Installing a Skill

Skills from the catalog install with a single command. From the catalog page, copy the install command and run it in your Hermes terminal. The skill and its dependencies are installed to your profile.

```bash
hermes skills install skill-id
```

After installation, configure any required connectors. Most skills include a setup guide that walks through connector authentication. Test with a dry run before relying on the skill in production workflows.

## Contributing to the Catalog

The skills catalog thrives on community contributions. If you've built something useful:

1. Follow the [skill development best practices](../../best-practices/skill-development)
2. Test thoroughly in your environment
3. Document setup, invocation, and expected output
4. Remove environment-specific values (use placeholders)
5. Submit through the catalog contribution process

Skills are reviewed by community maintainers before publication. The review checks for documentation completeness, error handling, security considerations, and community value - not whether every edge case is handled (that's what quality tiers communicate).

## Finding More Skills

The catalog here represents community-validated skills. Additional skills are discoverable through:

- **[skills.sh](https://skills.sh)** - Large open marketplace
- **[agentskills.io](https://agentskills.io)** - Curated premium and community skills
- **[hermeshub](https://hermeshub.nousresearch.com)** - Official Hermes skill registry
- **[skilldock.io](https://skilldock.io)** - Enterprise-focused skill marketplace
- **GitHub** - Search for "hermes-skill" or "hermes-skill-" prefixed repositories

See [Skill Marketplaces](../skill-marketplaces) for detailed guidance on each marketplace.

The catalog is a living resource. Skills are added weekly. Check back often, and consider contributing what you build.

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*


## All Skills Catalog Pages

### New - December 20, 2026 Evening Sweep (45 publisher guides)
- [Compound Writing - Context-First Writing Toolbox Setup](/hermes/skills/catalog/everyinc-compound-writing-setup) - everyinc/compound-writing, 12.0K combined, 34 listings, 462 stars, no LICENSE file, context-first writing skills for drafting, revising and stress-testing
- [NVIDIA BioNeMo Agent Toolkit - Life Science Skills Setup](/hermes/skills/catalog/nvidia-bionemo-bionemo-agent-toolkit-setup) - nvidia-bionemo/bionemo-agent-toolkit, 8.5K combined, 54 listings, 549 stars, NOASSERTION, protein folding, docking, generative chemistry and genomics skills
- [DotClaude Skills - Claude Code Plugin Collection Setup](/hermes/skills/catalog/fradser-dotclaude-setup) - fradser/dotclaude, 5.3K combined, 95 listings, 600 stars, MIT, 23 Claude Code plugins for git, GitHub, BDD and dev workflows
- [CoBrew Skills - Standardized Coding Workflow Setup](/hermes/skills/catalog/buiducnhat-cobrew-setup) - buiducnhat/cobrew, 4.3K combined, 17 listings, 49 stars, no LICENSE file, standardized workflow skills that plan, build, fix and review code
- [Octocode Skills - Code Research Platform Setup](/hermes/skills/catalog/bgauryy-octocode-setup) - bgauryy/octocode, 4.3K combined, 40 listings, 987 stars, MIT, code research platform that finds, understands and proves context across code and GitHub
- [Scandit Skills - Data Capture SDK Agent Setup](/hermes/skills/catalog/scandit-skills-setup) - scandit/skills, 3.6K combined, 92 listings, 22 stars, Apache-2.0, integrate the Scandit Data Capture SDK for barcode, ID and label scanning
- [NestJS Agent Skills - Nest Framework Agent Setup](/hermes/skills/catalog/nestjs-agent-skills-setup) - nestjs/agent-skills, 3.4K combined, 6 listings, 190 stars, MIT, build and extend NestJS backends with current APIs, packages and testing
- [DirectorSkills - Cinematic Technique Library Setup](/hermes/skills/catalog/geegl-directorskills-setup) - geegl/directorskills, 2.7K combined, 96 listings, 99 stars, MIT, distilled filmmaking skills for directing, cinematography, color, sound and story
- [Cold Outbound Skills - Cold Email and Sales Setup](/hermes/skills/catalog/growthenginenowoslawski-coldoutboundskills-setup) - growthenginenowoslawski/coldoutboundskills, 2.7K combined, 52 listings, 893 stars, MIT, Claude Code skills for cold email and outbound sales
- [ObjectStack Skills - Executable Business Ontology Setup](/hermes/skills/catalog/objectstack-ai-objectstack-setup) - objectstack-ai/objectstack, 2.4K combined, 19 listings, 121 stars, Apache-2.0, an executable business ontology that AI writes and the runtime runs
- [Auto-Empirical Research Skills - Social Science Setup](/hermes/skills/catalog/brycewang-stanford-auto-empirical-research-skills-setup) - brycewang-stanford/auto-empirical-research-skills, 2.0K combined, 96 listings, 5660 stars, NOASSERTION, 1,100+ empirical social-science research skills
- [Lufox Jira Skills - Issue, Worklog and Sprint CLI Setup](/hermes/skills/catalog/lufox-digital-jira-skill-setup) - lufox-digital/jira-skill, 1.7K combined, 3 listings, 94 stars, NOASSERTION, Jira integration skills for issues, worklogs, sprints and wiki markup
- [KubeSense MCP Skills - Kubernetes Observability Setup](/hermes/skills/catalog/kubesense-ai-kubesense-mcp-skills-setup) - kubesense-ai/kubesense-mcp-skills, 1.6K combined, 13 listings, 2 stars, no LICENSE file, KubeSense observability for logs, traces, metrics and SLOs
- [Josh Thomas Agent Skills - Engineering Craft Setup](/hermes/skills/catalog/joshuadavidthomas-agent-skills-setup) - joshuadavidthomas/agent-skills, 1.6K combined, 30 listings, 73 stars, MIT, 30 engineering craft skills from Rust to planning and docs
- [Dojo Skills - Expert Advisor Persona Panel Setup](/hermes/skills/catalog/philipjoubert-dojo-public-setup) - philipjoubert/dojo-public, 1.5K combined, 44 listings, 42 stars, NOASSERTION, a panel of expert advisor personas that answer in each founder's voice
- [Rerun Agent Skills - Robotics Data and Viewer Setup](/hermes/skills/catalog/rerun-io-rerun-setup) - rerun-io/rerun, 1.5K combined, 17 listings, 12029 stars, Apache-2.0, agent skills for logging, visualizing and querying multimodal robotics data
- [Proficiently Skills - AI Job Search Suite Setup](/hermes/skills/catalog/proficientlyjobs-proficiently-claude-skills-setup) - proficientlyjobs/proficiently-claude-skills, 1.4K combined, 7 listings, 502 stars, no LICENSE file, AI job search, resume tailoring and cover letter writing
- [DaVinci Resolve MCP - Video Editing Agent Suite Setup](/hermes/skills/catalog/samuelgursky-davinci-resolve-mcp-setup) - samuelgursky/davinci-resolve-mcp, 1.4K combined, 14 listings, 4901 stars, MIT, control DaVinci Resolve Studio editing, grading and delivery through MCP
- [Ruben Agent Skills - Git and Session Workflow Setup](/hermes/skills/catalog/rubenflamshepherd-ruben-agent-skills-setup) - rubenflamshepherd/ruben-agent-skills, 1.4K combined, 11 listings, 0 stars, no LICENSE file, ship commits, recover sessions and clean up Git branches
- [Andy Spike Skills - Recharts and MercadoPago Setup](/hermes/skills/catalog/andy-spike-skills-setup) - andy-spike/skills, 1.3K combined, 2 listings, 1 stars, MIT, React charting with Recharts and MercadoPago payment integration guides
- [Upwork Agent Plugin - Hiring Workflow Setup](/hermes/skills/catalog/upwork-upwork-agent-plugin-setup) - upwork/upwork-agent-plugin, 1.2K combined, 4 listings, 29 stars, Apache-2.0, portable agent workflows for hiring and finding work on Upwork
- [Hostinger Agent Skills - Hosting API Skills Setup](/hermes/skills/catalog/hostinger-hostinger-agent-skills-setup) - hostinger/hostinger-agent-skills, 1.1K combined, 8 listings, 30 stars, MIT, Hostinger API skills for VPS, domains, DNS, hosting and billing
- [Papermorph - Books to Interactive Web Lessons Setup](/hermes/skills/catalog/dozentwelve-papermorph-setup) - dozentwelve/papermorph, 1.1K combined, 1 listings, 3330 stars, MIT, turns books into animated, narrated, interactive web experiences
- [Clayzo Agent Skills - Animation Authoring and Shipping Setup](/hermes/skills/catalog/clayzo-agent-skills-setup) - clayzo/agent-skills, 1.1K combined, 2 listings, 5 stars, no LICENSE file, author and ship Clayzo animations in TypeScript, iOS and web
- [Effect-TS Skills - Effect v4 Patterns and Scaffolds Setup](/hermes/skills/catalog/joelhooks-effectts-skills-setup) - joelhooks/effectts-skills, 1.1K combined, 1 listings, 49 stars, no LICENSE file, idiomatic Effect v4 TypeScript patterns, scaffolds and slash commands
- [K-12 Teacher Skills - Classroom Agent Skills Setup](/hermes/skills/catalog/anthropics-k12-teacher-skills-setup) - anthropics/k12-teacher-skills, 1.1K combined, 5 listings, 706 stars, Apache-2.0, planning, differentiation, prep and formative checks for K-12 teachers
- [Teleport Agent Skills - Infrastructure Access Review Setup](/hermes/skills/catalog/gravitational-teleport-setup) - gravitational/teleport, 1.0K combined, 7 listings, 21214 stars, AGPL-3.0, access-review, session-audit and discovery skills for infrastructure security
- [Tesla Fleet API Skill - Vehicle Control Setup](/hermes/skills/catalog/odrobnik-tesla-fleet-api-skill-setup) - odrobnik/tesla-fleet-api-skill, 1.0K combined, 1 listings, 0 stars, no LICENSE file, control Tesla vehicles via the official Fleet API
- [Meeting Brief Skill - Call Transcription Setup](/hermes/skills/catalog/marks97-meeting-brief-setup) - marks97/meeting-brief, 0.9K combined, 1 listings, 0 stars, MIT, transcribe calls, archive them, and brief you back as a spoken audio link
- [Frontend Design Skill - Eight Aesthetic Anchors Setup](/hermes/skills/catalog/ilm-alan-frontend-design-setup) - ilm-alan/frontend-design, 0.8K combined, 1 listings, 244 stars, MIT, eight aesthetic anchors that lock palette, typography and texture to CSS tokens
- [Microsoft ResearchStudio - AI Research Copilot Setup](/hermes/skills/catalog/microsoft-researchstudio-setup) - microsoft/researchstudio, 0.8K combined, 9 listings, 4051 stars, MIT, turn a research direction into a paper, poster, video and blog
- [Unreal Engine Skills - MCP Editor Control Setup](/hermes/skills/catalog/epicgames-unreal-engine-skills-for-claude-code-plugin-setup) - epicgames/unreal-engine-skills-for-claude-code-plugin, 0.8K combined, 3 listings, 2200 stars, MIT, drive Unreal Editor from Claude Code via MCP
- [Apache Doris Skills - Table Design and Debug Setup](/hermes/skills/catalog/apache-doris-skills-setup) - apache/doris-skills, 0.6K combined, 16 listings, 56 stars, Apache-2.0, agent skills for Doris table design, sizing and diagnostics
- [Charlie CFO Skill - Bootstrapped Finance Skill Setup](/hermes/skills/catalog/everyinc-charlie-cfo-skill-setup) - everyinc/charlie-cfo-skill, 0.6K combined, 1 listings, 341 stars, MIT, a Claude Code skill for bootstrapped CFO financial management
- [Rust Anything - Code Migration to Rust Setup](/hermes/skills/catalog/erkamyaman-rust-anything-setup) - erkamyaman/rust-anything, 0.5K combined, 1 listings, 17772 stars, MIT, rewrite any app in Rust piece by piece, checked against the original
- [Health Coach - AI Health Management Skill Setup](/hermes/skills/catalog/h1an1-health-coach-setup) - h1an1/health-coach, 0.5K combined, 1 listings, 70 stars, MIT, an open-source AI health coach for meal analysis, labs and body tracking
- [Rijans Agent Skills - Portable Dev Workflow Skills Setup](/hermes/skills/catalog/rijans-agent-skills-setup) - rijans/agent-skills, 0.5K combined, 8 listings, 2 stars, MIT, skills for Telegram bots, email workers, auth, prose and in-browser SQL
- [WoS Skills - Web of Science Research Setup](/hermes/skills/catalog/cookjohn-wos-skills-setup) - cookjohn/wos-skills, 0.5K combined, 6 listings, 142 stars, no LICENSE file, search, browse, export and download Web of Science papers via Chrome DevTools MCP
- [Keeper Agent Kit - Secrets Manager Skills Setup](/hermes/skills/catalog/keeper-security-keeper-agent-kit-setup) - keeper-security/keeper-agent-kit, 0.4K combined, 3 listings, 16 stars, NOASSERTION, Keeper Secrets Manager and Commander skills for agents
- [Skills Hub - General Agent Skills Setup](/hermes/skills/catalog/xiaojiongqian-skills-hub-setup) - xiaojiongqian/skills-hub, 0.4K combined, 26 listings, 3 stars, MIT, general-purpose skills for development, Playwright and novel writing
- [Gemini Notebook MCP CLI - Programmatic Access Setup](/hermes/skills/catalog/jacob-bd-gemini-notebook-mcp-cli-setup) - jacob-bd/gemini-notebook-mcp-cli, 0.4K combined, 1 listings, 6760 stars, MIT, CLI, MCP server and agent skill for Gemini Notebook
- [Superpowers Skills - Claude Code Workflow Suite Setup](/hermes/skills/catalog/dorucioclea-superpowers-setup) - dorucioclea/superpowers, 0.3K combined, 20 listings, 1 stars, MIT, a Claude Code skills library for planning, TDD, debugging and review
- [PandaStudio Skills - AI Video Editor Agent Setup](/hermes/skills/catalog/kamskans-pandastudio-skills-setup) - kamskans/pandastudio-skills, 0.3K combined, 1 listings, 2 stars, no LICENSE file, drive the PandaStudio desktop video editor for YouTube and Shorts
- [Engineering Manager Skill - DORA Dashboard Setup](/hermes/skills/catalog/zencoderai-skill-engineering-manager-setup) - zencoderai/skill-engineering-manager, 0.3K combined, 1 listings, 0 stars, no LICENSE file, a live DORA and PR-cycle dashboard for engineering managers
- [Surreal Skills - SurrealDB 3 Agent Skill Setup](/hermes/skills/catalog/24601-surreal-skills-setup) - 24601/surreal-skills, 0.2K combined, 1 listings, 35 stars, MIT, expert SurrealDB 3 skill for SurrealQL, modeling, graph and vector search
### New - December 20, 2026 Morning Sweep (45 publisher guides)
- [Open Artifacts Skills - Agent-Native Artifacts Setup](/hermes/skills/catalog/openartifactsai-open-artifacts-setup) - openartifactsai/open-artifacts, 17.0K combined, 23 listings, 1741 stars, Apache-2.0, edit and export slides, designs, whiteboards, sheets, dashboards and docs
- [Moo.md Skills - Agent Workflow Meta Layer Setup](/hermes/skills/catalog/saadshahd-moo-md-setup) - saadshahd/moo.md, 11.2K combined, 91 listings, 39 stars, MIT, a meta layer of composable moves that keeps agents working at the pace you think
- [NextStage Agent Skills - Spec-Driven Development Setup](/hermes/skills/catalog/nextstage-brasil-agent-skills-setup) - nextstage-brasil/agent-skills, 9.3K combined, 96 listings, 0 stars, Apache-2.0, spec-driven development, GitLab integration, and agent engineering skills
- [Jurgendn Agent Skills - Research and Academic Suite Setup](/hermes/skills/catalog/jurgendn-agent-skills-setup) - jurgendn/agent-skills, 6.4K combined, 93 listings, 21 stars, MIT, research, paper writing, PhD applications, IELTS and GRE prep skills
- [Bevy Skills - Rust Game Engine Agent Skills Setup](/hermes/skills/catalog/chrisgliddon-bevy-skills-setup) - chrisgliddon/bevy-skills, 6.2K combined, 32 listings, 47 stars, MIT, Bevy 0.20 and Rust skills for ECS, rendering, physics, UI, and migration
- [Skills for Humanity - Reasoning Methods Setup](/hermes/skills/catalog/human-avatar-skills-for-humanity-setup) - human-avatar/skills-for-humanity, 4.8K combined, 96 listings, 252 stars, MIT, 200+ structured reasoning methods from history's rigorous thinkers
- [DozalDevs Skills - AI Employee Operator Setup](/hermes/skills/catalog/dozaldevs-dozaldevs-skills-setup) - dozaldevs/dozaldevs-skills, 4.7K combined, 5 listings, 0 stars, MIT, hire, run, monitor and manage DozalDevs AI employees
- [Roblox Skills - Luau Game Development Agent Skills Setup](/hermes/skills/catalog/flatbedj-roblox-skills-setup) - flatbedj/roblox-skills, 4.1K combined, 19 listings, 4 stars, no LICENSE file, Roblox and Luau skills for Studio workflows, networking, UI, monetization, and typing
- [OpenArt AI Skills - Video and Image Generation Setup](/hermes/skills/catalog/openart-ai-skills-setup) - openart-ai/skills, 3.2K combined, 11 listings, 16 stars, MIT, AI image and video ads, presenter videos and brand commercials via OpenArt MCP
- [Oodle Agent Skills - Observability for Agents Setup](/hermes/skills/catalog/oodle-ai-agent-skills-setup) - oodle-ai/agent-skills, 3.0K combined, 16 listings, 0 stars, MIT, skills that teach agents to set up and use Oodle observability
- [REA-Web Skills - Reverse Engineer Any Website Setup](/hermes/skills/catalog/atharvsinh-codez-rea-web-setup) - atharvsinh-codez/rea-web, 2.7K combined, 14 listings, 320 stars, MIT, reverse engineer any website into real code with its animations and interactions
- [Pixelcore - Pixel Art Game and Animation Skill Setup](/hermes/skills/catalog/xikhar-pixelcore-setup) - xikhar/pixelcore, 2.7K combined, 1 listings, 3294 stars, MIT, build lit, layered pixel-art games, films, loops and stills on a bundled WebGL2 engine
- [Qonto Skills - AI Finance Skills Marketplace Setup](/hermes/skills/catalog/qonto-skills-setup) - qonto/skills, 2.6K combined, 53 listings, 12 stars, MIT, AI finance skills for Qonto accounts covering tax, cash, invoices, subscriptions and more
- [Superior Skills - Coding Agent Rule Set Setup](/hermes/skills/catalog/kodekateam-superior-skills-setup) - kodekateam/superior-skills, 2.3K combined, 20 listings, 113 stars, MIT, an opinionated rule set for interfaces, content, and production-ready code
- [DevKit - Claude Code Development Skills Toolkit Setup](/hermes/skills/catalog/curiouslearner-devkit-setup) - curiouslearner/devkit, 2.2K combined, 52 listings, 30 stars, MIT, 52 Claude Code skills spanning development, code quality, APIs, and DevOps
- [Jim60105 Copilot Prompt - Personal Coding Skills Setup](/hermes/skills/catalog/jim60105-copilot-prompt-setup) - jim60105/copilot-prompt, 2.0K combined, 73 listings, 22 stars, GFDL-1.3, personal AI coding tool prompts for docs, security, CI/CD and Chinese content
- [ReVa Reverse Engineering Assistant - Ghidra MCP Setup](/hermes/skills/catalog/cyberkaida-reverse-engineering-assistant-setup) - cyberkaida/reverse-engineering-assistant, 2.0K combined, 13 listings, 1016 stars, Apache-2.0, a Ghidra MCP server plus RE workflow skills for binary analysis
- [Product Shots Skills - E-Commerce Visuals Setup](/hermes/skills/catalog/motiful-product-shots-setup) - motiful/product-shots, 2.0K combined, 7 listings, 205 stars, MIT, turn one product photo into a full e-commerce visual stack
- [CodSpeed Skills - Performance Benchmarking Setup](/hermes/skills/catalog/codspeedhq-codspeed-setup) - codspeedhq/codspeed, 1.9K combined, 3 listings, 515 stars, Apache-2.0, benchmark, optimize and catch performance regressions
- [iGrant.io Agent Skills - EUDI Wallet Integration Setup](/hermes/skills/catalog/l3-igrant-skills-setup) - l3-igrant/skills, 1.8K combined, 81 listings, 1 stars, Apache-2.0, EUDI and European Business Wallet skills for credential issuance, verification, and consent
- [Jorge Rosal WordPress Skills - Review Suite Setup](/hermes/skills/catalog/jorgerosal-wordpress-skills-setup) - jorgerosal/wordpress-skills, 1.7K combined, 18 listings, 124 stars, MIT, Claude and Codex skills for WordPress code review, triage and development
- [Skala Legal Skills - Startup Legal Skill Suite Setup](/hermes/skills/catalog/skala-io-skala-legal-skills-setup) - skala-io/skala-legal-skills, 1.2K combined, 12 listings, 54 stars, Apache-2.0, lawyer-built startup legal skills for diligence, SAFEs, and agreements
- [Crit Skills - Agent Plan and Diff Review Setup](/hermes/skills/catalog/tomasz-tomczyk-crit-setup) - tomasz-tomczyk/crit, 1.2K combined, 3 listings, 1435 stars, MIT, review agents' plans, diffs and running apps in the browser, local-first
- [Loom Skills - AMD Loom Model Porting Suite Setup](/hermes/skills/catalog/loom-fun-loom-skills-setup) - loom-fun/loom-skills, 1.2K combined, 13 listings, 82 stars, MIT, build, optimize, run and share LLM programs on AMD Strix Halo GPUs
- [Developer Tools Skills - Israeli Dev Utilities Setup](/hermes/skills/catalog/skills-il-developer-tools-setup) - skills-il/developer-tools, 1.2K combined, 31 listings, 13 stars, MIT, Israeli developer utilities for CI/CD, Hebrew NLP, payments and DevOps
- [Government Services Skills - Israeli Public API Setup](/hermes/skills/catalog/skills-il-government-services-setup) - skills-il/government-services, 1.1K combined, 31 listings, 17 stars, MIT, AI agent skills for Israeli government APIs and digital services
- [Linehaul.ai Claude Marketplace - Plugin Suite Setup](/hermes/skills/catalog/freightcognition-linehaulai-claude-marketplace-setup) - freightcognition/linehaulai-claude-marketplace, 1.0K combined, 48 listings, 4 stars, MIT, Claude Code plugins for Go backends, Slack, and Svelte UI
- [Temps Skills - Self-Hosted Platform Suite Setup](/hermes/skills/catalog/gotempsh-temps-setup) - gotempsh/temps, 0.9K combined, 20 listings, 1171 stars, Apache-2.0, drop-in skills for the Temps self-hosted deployment, analytics and observability platform
- [Git Workflow Skill - Git Best Practices Agent Skill Setup](/hermes/skills/catalog/lufox-digital-git-workflow-skill-setup) - lufox-digital/git-workflow-skill, 0.8K combined, 1 listings, 66 stars, NOASSERTION, an agent skill for Git branching, Conventional Commits, and CI/CD
- [DevOps Skills - Read-Only Advisor Suite Setup](/hermes/skills/catalog/notharshhaa-devops-skills-setup) - notharshhaa/devops-skills, 0.7K combined, 15 listings, 25 stars, MIT, read-only DevOps advisor skills for reviews and audits
- [BSC Contract Audit Skills - On-Chain Due Diligence](/hermes/skills/catalog/setyamickala-bsc-contract-audit-skill-setup) - setyamickala/bsc-contract-audit-skill, 0.7K combined, 2 listings, 60 stars, MIT, on-chain audits for BSC tokens, NFTs and launch curves
- [Polymarket Agent Skills - Web3 Prediction Market Setup](/hermes/skills/catalog/polymarket-agent-skills-setup) - polymarket/agent-skills, 0.6K combined, 1 listings, 210 stars, no LICENSE file, a Polymarket integration skill for orders, market data, and gasless trading
- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup) - almogbaku/debug-skill, 0.6K combined, 1 listings, 337 stars, MIT, a Claude Code skill and dap CLI that give coding agents real breakpoint debugging
- [Starwind UI Skills - Astro and React Component Setup](/hermes/skills/catalog/starwind-ui-skills-setup) - starwind-ui/skills, 0.6K combined, 2 listings, 1 stars, MIT, agent skills for Starwind UI v3 components and Starwind Pro blocks
- [iOS Code Audit Skill - Swift Codebase Audit Setup](/hermes/skills/catalog/jazzychad-ios-code-audit-setup) - jazzychad/ios-code-audit, 0.5K combined, 1 listings, 41 stars, MIT, a read-only skill that emits a cited CODE_AUDIT.md for iOS and macOS Swift
- [herdr-dagr - Agent Swarm DAG Orchestration Setup](/hermes/skills/catalog/aemrebarut-herdr-dagr-setup) - aemrebarut/herdr-dagr, 0.5K combined, 1 listings, 162 stars, Apache-2.0, render your agent swarm as a live DAG in a herdr split pane
- [Gupy Skills Candidato - Job Search Skills Setup](/hermes/skills/catalog/gupy-io-gupy-skills-candidato-setup) - gupy-io/gupy-skills-candidato, 0.5K combined, 6 listings, 38 stars, no LICENSE file, skills to support candidates on the Gupy job portal, in Portuguese
- [Floorplan Skill - Codebase Map Setup](/hermes/skills/catalog/haydenschmitty-floorplan-setup) - haydenschmitty/floorplan, 0.5K combined, 1 listings, 8528 stars, MIT, an interactive plain-English map of your codebase drawn by Claude or Codex
- [Balloob LLM Skills - Home Assistant and Ollama Setup](/hermes/skills/catalog/balloob-llm-skills-setup) - balloob/llm-skills, 0.4K combined, 2 listings, 4 stars, no LICENSE file, Home Assistant and Ollama integration skills for coding agents
- [Contentsquare Agents - Analytics SDK Skills Setup](/hermes/skills/catalog/contentsquare-agents-setup) - contentsquare/agents, 0.3K combined, 6 listings, 2 stars, no LICENSE file, official Contentsquare skills for SDK integration and web tag installation
- [JARVIS Mission Control - OpenClaw Agent Orchestration Setup](/hermes/skills/catalog/asif2bd-jarvis-mission-control-openclaw-setup) - asif2bd/jarvis-mission-control-openclaw, 0.3K combined, 2 listings, 44 stars, Apache-2.0, a Git-based multi-agent orchestration system for OpenClaw
- [Horizon Skill - News Radar Setup](/hermes/skills/catalog/thysrael-horizon-setup) - thysrael/horizon, 0.3K combined, 1 listings, 16074 stars, MIT, configure and run Horizon, the profile-driven news radar
- [PrestaShop Skills - Module Development Setup](/hermes/skills/catalog/jeffsenso-prestashop-skills-setup) - jeffsenso/prestashop-skills, 0.3K combined, 1 listings, 6 stars, MIT, PrestaShop 8.x/9.x module development skills
- [Upload-Post Larry Marketing Skill - TikTok Instagram Setup](/hermes/skills/catalog/upload-post-upload-post-larry-marketing-skill-setup) - upload-post/upload-post-larry-marketing-skill, 0.2K combined, 1 listings, 51 stars, MIT, AI-powered TikTok and Instagram slideshow marketing
- [Thesis Docx - Academic Word Formatting Skill Setup](/hermes/skills/catalog/the-shy123456-thesis-docx-setup) - the-shy123456/thesis-docx, 0.2K combined, 1 listings, 495 stars, MIT, a skill for revising thesis Word documents, styles and formatting
### New - December 19, 2026 Evening Sweep (43 publisher guides)
- [Ibelick Skills - UI Design and Taste Setup Guide](/hermes/skills/catalog/ibelick-skills-setup) - ibelick/skills, 32.1K combined, 15 listings, 3520 stars, MIT, UI design, taste extraction, accessibility and motion skills for coding agents
- [pptx-nova - Editable PowerPoint for Agents](/hermes/skills/catalog/hustcer-pptx-nova-setup) - hustcer/pptx-nova, 14.4K combined, 2 listings, 380 stars, Apache-2.0, create, edit, translate and refurbish native editable PowerPoint decks
- [100x Engineer Skill - Verified Prototype Builds Setup](/hermes/skills/catalog/deadinternetstudios-100x-engineer-skill-setup) - deadinternetstudios/100x-engineer-skill, 13.0K combined, 15 listings, 8125 stars, MIT, turns prompts into formally verified, production-ready prototypes
- [Charles Skills - Design, Reel Editing and QoL Setup](/hermes/skills/catalog/lemonface0309-charles-skills-setup) - lemonface0309/charles-skills, 8.1K combined, 38 listings, 650 stars, MIT, design craft, reel editing and quality-of-life skills for coding agents
- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup) - aiskillstore/marketplace, 6.6K combined, 96 listings, 514 stars, no LICENSE file, security-audited skills for Claude Code and Codex with one-click install
- [Bostonaholic Skills - Coding Agent Workflow Setup](/hermes/skills/catalog/bostonaholic-skills-setup) - bostonaholic/skills, 6.1K combined, 79 listings, 5 stars, MIT, 79 skills for building software with coding agents, from PR review to token audits
- [Motion Tools and Skills - AI Motion Design Setup](/hermes/skills/catalog/visualxintelligence-motion-tools-and-skills-setup) - visualxintelligence/motion-tools-and-skills, 5.5K combined, 96 listings, 35 stars, MIT, agent skills and tools for AI-assisted motion design and film
- [Crustdata Skills - B2B Data Agent Suite Setup](/hermes/skills/catalog/crustdata-skills-setup) - crustdata/skills, 4.0K combined, 42 listings, 17 stars, MIT, ready-to-use sales, recruiting and growth skills powered by Crustdata real-time B2B APIs
- [ChatCut Agent Plugin - AI Video Editor for Agents Setup](/hermes/skills/catalog/chatcut-inc-agent-plugin-setup) - chatcut-inc/agent-plugin, 3.9K combined, 40 listings, 1211 stars, Apache-2.0, AI video editor plugin and MCP server for editing footage by chat across agents
- [Proxyman Agent Skills - Traffic Debugging Setup](/hermes/skills/catalog/proxymanapp-proxyman-skill-md-setup) - proxymanapp/proxyman-skill.md, 3.7K combined, 9 listings, 25 stars, no LICENSE file, Proxyman proxy debugging, MCP setup and HTTPS capture skills
- [Penpot AI Kit - Design Skills for Agents](/hermes/skills/catalog/penpot-penpot-ai-kit-setup) - penpot/penpot-ai-kit, 2.9K combined, 15 listings, 144 stars, CC-BY-4.0, 15 skills that design, audit, migrate and sync real Penpot files
- [Headcount - Agent Company Skills Suite Setup](/hermes/skills/catalog/cbrock84-headcount-setup) - cbrock84/headcount, 2.8K combined, 96 listings, 2644 stars, MIT, an agent company of independently installable business, product and finance skills
- [Alpaca Skills - Trading and Broker API Setup Guide](/hermes/skills/catalog/alpacahq-alpaca-skills-setup) - alpacahq/alpaca-skills, 2.7K combined, 15 listings, 181 stars, Apache-2.0, drop-in agent skills for Alpaca's Trading API and Broker API
- [System Prompts Leaks - Leaked LLM System Prompts](/hermes/skills/catalog/asgeirtj-system_prompts_leaks-setup) - asgeirtj/system_prompts_leaks, 2.6K combined, 96 listings, 74932 stars, CC0-1.0, leaked system prompts and skills for ChatGPT, Claude, Gemini and more
- [Windows Dev Skills - WinUI and WinDbg Setup](/hermes/skills/catalog/microsoft-win-dev-skills-setup) - microsoft/win-dev-skills, 2.5K combined, 20 listings, 538 stars, MIT, WinUI 3 app building and WinDbg debugging agent plugins
- [DevExpress Agent Skills - .NET, JS/TS and VCL Setup](/hermes/skills/catalog/devexpress-agent-skills-setup) - devexpress/agent-skills, 2.3K combined, 89 listings, 73 stars, MIT, DevExpress product knowledge for .NET, JS/TS and VCL coding agents
- [Syncfusion WinUI Components Skills - Setup Guide](/hermes/skills/catalog/syncfusion-winui-ui-components-skills-setup) - syncfusion/winui-ui-components-skills, 2.1K combined, 39 listings, 1 stars, no LICENSE file, skills for building WinUI apps with official Syncfusion APIs
- [Quota Axi - Agent Quota Window Setup](/hermes/skills/catalog/kunchenguid-quota-axi-setup) - kunchenguid/quota-axi, 1.9K combined, 6 listings, 189 stars, MIT, lets your agents see LLM subscription quota windows before spending
- [AI-Driven Development Skills - Coding Agent Practices Setup](/hermes/skills/catalog/codealive-ai-ai-driven-development-setup) - codealive-ai/ai-driven-development, 1.8K combined, 33 listings, 197 stars, MIT, practices, protocols and skills for AI-driven software development
- [CloudBase AI Toolkit - Agent Skills Setup Guide](/hermes/skills/catalog/tencentcloudbase-cloudbase-ai-toolkit-setup) - tencentcloudbase/cloudbase-ai-toolkit, 1.8K combined, 52 listings, 1179 stars, MIT, skills, plugins and MCP for CloudBase backend development from AI tools
- [Onetake - Motion Films Without Cuts Setup](/hermes/skills/catalog/feitangyuan-onetake-setup) - feitangyuan/onetake, 1.7K combined, 1 listings, 5281 stars, NOASSERTION, motion films that never cut, every beat growing from the last, made by a coding agent
- [Claude Code Harness - Plan Work Review Setup](/hermes/skills/catalog/chachamaru127-claude-code-harness-setup) - chachamaru127/claude-code-harness, 1.4K combined, 56 listings, 3248 stars, MIT, plan, work, review and release workflow for coding agents
- [ShinkaEvolve Skills - Program Evolution Setup](/hermes/skills/catalog/sakanaai-shinkaevolve-setup) - sakanaai/shinkaevolve, 1.2K combined, 4 listings, 1625 stars, Apache-2.0, four skills that drive LLM-powered program evolution with the ShinkaEvolve framework
- [Video Prompting Skill - Video Model Prompting Setup](/hermes/skills/catalog/square-zero-labs-video-prompting-skill-setup) - square-zero-labs/video-prompting-skill, 1.0K combined, 1 listings, 206 stars, Apache-2.0, draft and refine prompts for video generation models
- [Duoduo - Autonomous Agent Runtime Skills Setup](/hermes/skills/catalog/openduo-duoduo-setup) - openduo/duoduo, 1.0K combined, 8 listings, 10 stars, NOASSERTION, host-mode operations skills for the DuoDuo autonomous agent runtime
- [404 Office Agent Skills - BSC Private Wallet CLI Setup](/hermes/skills/catalog/notfound-404-office-agent-skills-setup) - notfound-404-office/agent-skills, 1.0K combined, 1 listings, 0 stars, Apache-2.0, operate 404 private wallets on BSC with a bundled CLI
- [SkillBox - Utility Agent Skills Setup](/hermes/skills/catalog/antjanus-skillbox-setup) - antjanus/skillbox, 1.0K combined, 21 listings, 2 stars, no LICENSE file, utility skills for React, design, research and release automation
- [cTrader Skills - Agent Skills for the cTrader Platform Setup](/hermes/skills/catalog/spotware-ctrader-skills-setup) - spotware/ctrader-skills, 1.0K combined, 2 listings, 14 stars, NOASSERTION, agent skills for driving the cTrader MCP servers and CLI
- [AutoCAD DWG Redraw Skills - Setup Guide](/hermes/skills/catalog/pengxiaoan-autocad-dwg-redraw-skill-setup) - pengxiaoan/autocad-dwg-redraw-skill, 0.9K combined, 2 listings, 542 stars, no LICENSE file, Codex skills for rebuilding AutoCAD DWG/DXF from PDFs and images
- [Portaly Skills - Creator Payment and Product Setup](/hermes/skills/catalog/portaly-ai-portaly-skills-setup) - portaly-ai/portaly-skills, 0.9K combined, 11 listings, 2 stars, MIT, Portaly creator payments, digital products, email and analytics skills
- [bioSkills - Bioinformatics Agent Skills Setup](/hermes/skills/catalog/gptomics-bioskills-setup) - gptomics/bioskills, 0.8K combined, 96 listings, 1256 stars, MIT, a set of SKILLS.md files for bioinformatics with AI coding agents
- [Lightning AI Skills - Cloud Platform Setup Guide](/hermes/skills/catalog/lightning-ai-skills-setup) - lightning-ai/skills, 0.7K combined, 11 listings, 9 stars, Apache-2.0, skills teaching agents to run Studios, jobs and billing on the Lightning AI platform
- [OpenClaw WeChat - WeCom Channel Plugin Setup](/hermes/skills/catalog/xueheng-li-openclaw-wechat-setup) - xueheng-li/openclaw-wechat, 0.5K combined, 1 listings, 151 stars, MIT, an OpenClaw WeCom channel plugin and wecom-notify skill for WeChat messaging
- [LLM Video Maker - Prompt to MP4 Setup](/hermes/skills/catalog/goldlegendw80-llm-video-maker-setup) - goldlegendw80/llm-video-maker, 0.5K combined, 2 listings, 43 stars, MIT, prompt-driven MP4 generation for social clips and explainers
- [getdesign - Design Systems from Any URL](/hermes/skills/catalog/mohtashammurshid-getdesign-setup) - mohtashammurshid/getdesign, 0.5K combined, 1 listings, 58 stars, MIT, turn any public URL into a production-grade design.md spec from the site's CSS
- [Flowful CAD Skill - 3D-Printable Model Setup Guide](/hermes/skills/catalog/flowful-ai-cad-skill-setup) - flowful-ai/cad-skill, 0.5K combined, 1 listings, 808 stars, NOASSERTION, generate parametric 3D-printable models with CadQuery
- [Marketing Growth Skills - Israeli Market Setup Guide](/hermes/skills/catalog/skills-il-marketing-growth-setup) - skills-il/marketing-growth, 0.4K combined, 13 listings, 7 stars, MIT, marketing and growth skills for the Israeli market
- [Design Engineering Skills - UI Craft for Agents](/hermes/skills/catalog/agentsorg-design-engineering-setup) - agentsorg/design-engineering, 0.4K combined, 1 listings, 74 stars, MIT, UI-craft skill graph with 13 specialist agents, a design council and a grader
- [Teddarific Skills - SVG and Video Setup](/hermes/skills/catalog/teddarific-skills-setup) - teddarific/skills, 0.4K combined, 2 listings, 28 stars, no LICENSE file, isometric SVG illustration and daily video drop skills
- [tare - Claude Code Usage Forensics Setup](/hermes/skills/catalog/kelviq-tare-setup) - kelviq/tare, 0.3K combined, 1 listings, 303 stars, MIT, ask Claude Code where your usage went, from the session logs already on your machine
- [Ketch - Stateless Web Research CLI Setup](/hermes/skills/catalog/1broseidon-ketch-setup) - 1broseidon/ketch, 0.3K combined, 1 listings, 790 stars, MIT, a stateless CLI for web search, code search, docs and scraping built for AI agents
- [OpenClaw Web Scraper - Playwright Search and Read Setup](/hermes/skills/catalog/liranudi-openclaw-web-scraper-setup) - liranudi/openclaw-web-scraper, 0.3K combined, 1 listings, 2 stars, no LICENSE file, Playwright web search and page reader with no API keys required
- [Chief of Staff Skills - Founder Coaching Setup](/hermes/skills/catalog/acossta-chief-of-staff-oss-setup) - acossta/chief-of-staff-oss, 0.2K combined, 4 listings, 6 stars, no LICENSE file, executive coaching and strategy skills for startup founders
### New - December 19, 2026 Morning Sweep (40 publisher guides)
- [Embed AI Tool - Embedded Firmware Skill Suite Setup](/hermes/skills/catalog/leokemp223-embed-ai-tool-setup) - leokemp223/embed-ai-tool, 14.1K combined, 27 listings, 1126 stars, no LICENSE file, embedded MCU firmware skills for build, flash, debug and protocol workflows
- [ZeroNews Skills - Intranet Tunneling Setup](/hermes/skills/catalog/sixtea-zeronews-skills-setup) - sixtea/zeronews-skills, 12.0K combined, 13 listings, 0 stars, MIT, ZeroNews skills for intranet tunneling install, expose and client management
- [Nagi Skills - AI Learning Companion Skills Setup](/hermes/skills/catalog/nagi-studio-skills-setup) - nagi-studio/skills, 6.5K combined, 12 listings, 1085 stars, MIT, Bilibili AI-learning companion skills covering planning, review and cleanup
- [Futu Agent Hub Skills - Trading, Quotes and News Setup](/hermes/skills/catalog/futunnopen-futu-agent-hub-setup) - futunnopen/futu-agent-hub, 6.2K combined, 14 listings, 49 stars, no LICENSE file, trading, quotes, unusual-signal, news and sentiment skills for the futu CLI
- [Oaustegard Claude Skills - 96-Skill Toolkit Setup](/hermes/skills/catalog/oaustegard-claude-skills-setup) - oaustegard/claude-skills, 5.0K combined, 96 listings, 429 stars, MIT, a personal Claude skills collection for reasoning, code, media and data
- [Moomoo Agent Hub Skills - Trading and Market Data Setup](/hermes/skills/catalog/moomooopen-moomoo-agent-hub-setup) - moomooopen/moomoo-agent-hub, 4.8K combined, 13 listings, 28 stars, no LICENSE file, trade, query market data and surface news and sentiment
- [ThinkingAI Scenario Skills - Data Analytics Suite Setup](/hermes/skills/catalog/thinkingaiagenticengine-scenario-skills-setup) - thinkingaiagenticengine/scenario-skills, 4.0K combined, 79 listings, 7 stars, no LICENSE file, ThinkingData analytics and game-ops scenario skills
- [Ngmeyer Skills - Thinking and Process Suite Setup](/hermes/skills/catalog/ngmeyer-skills-setup) - ngmeyer/skills, 3.8K combined, 12 listings, 5 stars, MIT, composable agent skills for deciding, writing, remembering and improving work
- [GTM Co-Founder - Go-to-Market Skills Setup](/hermes/skills/catalog/aidevgtm-gtm-cofounder-setup) - aidevgtm/gtm-cofounder, 3.7K combined, 20 listings, 352 stars, MIT, open-source go-to-market skills for developer tools and AI products
- [Task Estimator - Data-Driven Coding Time Estimates Setup](/hermes/skills/catalog/marks97-task-estimator-setup) - marks97/task-estimator, 2.6K combined, 1 listings, 0 stars, MIT, estimate coding task duration from your own measured history, not intuition
- [LabClaw Skills - Biomedical Research Operating Layer](/hermes/skills/catalog/wu-yc-labclaw-setup) - wu-yc/labclaw, 2.5K combined, 96 listings, 1096 stars, no LICENSE file, a 240-skill operating layer for biomedical research, from literature to drug discovery
- [Data Engineer Plugin - ETL and Data Skills Setup](/hermes/skills/catalog/pluginagentmarketplace-custom-plugin-data-engineer-setup) - pluginagentmarketplace/custom-plugin-data-engineer, 2.3K combined, 21 listings, 7 stars, NOASSERTION, a data engineering plugin with 6 agents and 21 skills
- [LLM Council - Five Advisor Decision Skill Setup](/hermes/skills/catalog/aiwithremy-claude-skills-llm-council-setup) - aiwithremy/claude-skills-llm-council, 2.2K combined, 1 listings, 3667 stars, no LICENSE file, run decisions through 5 AI advisors with peer review and final verdict
- [UX Designer Skill - UX/UI Design Guidance Setup](/hermes/skills/catalog/szilu-ux-designer-skill-setup) - szilu/ux-designer-skill, 2.1K combined, 1 listings, 110 stars, MIT, a comprehensive UX/UI design skill covering WCAG 2.2, interaction, forms, mobile and AI interfaces
- [OPC Methodology - One-Person Business Skills Setup](/hermes/skills/catalog/easychen-opc-methodology-setup) - easychen/opc-methodology, 2.0K combined, 9 listings, 17200 stars, NOASSERTION, one-person business skills from niche positioning to conversion loops
- [Guizang Material Illustration - Labeled Diagram Skill Setup](/hermes/skills/catalog/op7418-guizang-material-illustration-setup) - op7418/guizang-material-illustration, 1.8K combined, 1 listings, 1331 stars, no LICENSE file, generates labeled explanatory diagrams and beautifies charts
- [Bria AI Skill - Controllable Image Generation Setup](/hermes/skills/catalog/bria-ai-bria-skill-setup) - bria-ai/bria-skill, 1.8K combined, 9 listings, 78 stars, no LICENSE file, controllable image generation, editing and background removal via Bria AI APIs
- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup) - chaseai-yt/council, 1.7K combined, 8 listings, 3930 stars, NOASSERTION, bring Claude Code, Codex and Gemini together for second opinions and code review
- [UI UX Pro Max Skills - Design Intelligence Setup](/hermes/skills/catalog/likaia-nginxpulse-setup) - likaia/nginxpulse, 1.3K combined, 1 listings, 2727 stars, MIT, the ui-ux-pro-max UI/UX design intelligence skill for agents
- [Index.how Vocabulary - Design Terminology Setup](/hermes/skills/catalog/index-how-vocabulary-setup) - index-how/vocabulary, 1.3K combined, 1 listings, 87 stars, no LICENSE file, the precise design and UI vocabulary behind index.how/to/articulate
- [Mobile App Design Standards - iOS and Android UI Setup](/hermes/skills/catalog/awesome-skills-mobile-app-design-setup) - awesome-skills/mobile-app-design, 1.1K combined, 1 listings, 120 stars, no LICENSE file, mobile UI/UX guidance for iOS, Android, accessibility and React Native
- [Nathan Gage Python Skills - Engineering Rules Setup](/hermes/skills/catalog/nathan-gage-python-skills-setup) - nathan-gage/python-skills, 1.0K combined, 3 listings, 4 stars, no LICENSE file, Python engineering, asyncio and pytest rules for coding agents
- [Design Taste Skill - Anti-Slop Frontend Design](/hermes/skills/catalog/h3nryprod01-design-taste-setup) - h3nryprod01/design-taste, 1.0K combined, 1 listings, 122 stars, MIT, merged anti-slop frontend design taste for typography, color, motion and component states
- [Design Review - Senior Design Critique Skill Setup](/hermes/skills/catalog/superfuture-design-review-setup) - superfuture/design-review, 1.0K combined, 1 listings, 44 stars, no LICENSE file, a senior design critique skill for URLs, screenshots and component files
- [TreeSeed - Agent Control Plane Skill Setup](/hermes/skills/catalog/treeseed-ai-skill-setup) - treeseed-ai/skill, 0.9K combined, 1 listings, 0 stars, NOASSERTION, operate a TreeSeed control plane for project, knowledge, governance and execution work
- [Responsive Craft Skill - Responsive Design Setup](/hermes/skills/catalog/kylezantos-responsive-craft-setup) - kylezantos/responsive-craft, 0.9K combined, 1 listings, 86 stars, no LICENSE file, responsive design skill with live multi-breakpoint preview and design forks
- [Better Design - Design Systems and Tokens Setup](/hermes/skills/catalog/marvkr-better-design-setup) - marvkr/better-design, 0.8K combined, 1 listings, 638 stars, MIT, design tokens, UI principles and accessibility rules for coding agents
- [Macfair - Mac Setup and Claude Skills Suite](/hermes/skills/catalog/cerico-macfair-setup) - cerico/macfair, 0.8K combined, 44 listings, 0 stars, no LICENSE file, Ansible Mac setup plus Claude Code skills for design, review, docs and PRs
- [Agent-XLSX - Excel CLI for Agents Setup](/hermes/skills/catalog/apetta-agent-xlsx-setup) - apetta/agent-xlsx, 0.8K combined, 1 listings, 10 stars, Apache-2.0, an Excel CLI skill for reading, writing and analyzing spreadsheets with agents
- [SeeCode Skills - Animated Diagram Generation Setup](/hermes/skills/catalog/aryanutkarsh-seecode-setup) - aryanutkarsh/seecode, 0.8K combined, 1 listings, 1267 stars, MIT, generate animated, explorable diagrams from a short JSON spec
- [Mobile Design Skills - Professional Mobile UI Setup](/hermes/skills/catalog/rubenglez-mobile-design-setup) - rubenglez/mobile-design, 0.8K combined, 1 listings, 16 stars, MIT, professional mobile UI design, implementation and review for agents
- [Agentic Data Science - Canvas and Process Setup](/hermes/skills/catalog/steffen74-agentic-data-science-setup) - steffen74/agentic-data-science, 0.7K combined, 19 listings, 2 stars, MIT, a canvas, process and skills for data science with a coding agent
- [Kaggle Skill - Competitions and Notebooks Setup](/hermes/skills/catalog/shepsci-kaggle-skill-setup) - shepsci/kaggle-skill, 0.6K combined, 1 listings, 115 stars, MIT, Kaggle competition research, downloads, notebook runs, submissions and badges
- [Claude Code Scheduler - Scheduled Agent Tasks Setup](/hermes/skills/catalog/jshchnz-claude-code-scheduler-setup) - jshchnz/claude-code-scheduler, 0.6K combined, 1 listings, 512 stars, MIT, schedule agent tasks on native OS schedulers
- [Grill Me Skill - Plan Interview and Stress-Test](/hermes/skills/catalog/robmitt-grill-me-skill-setup) - robmitt/grill-me-skill, 0.5K combined, 1 listings, 2468 stars, no LICENSE file, interviews you relentlessly until reaching shared understanding of a plan or design
- [MinerU Skill - PDF to Markdown Parser Setup](/hermes/skills/catalog/nebutra-mineru-skill-setup) - nebutra/mineru-skill, 0.5K combined, 1 listings, 142 stars, MIT, parse PDF, Office and image files into clean Markdown for AI agents
- [Factory Skill - Live 3D Factory Simulation Setup](/hermes/skills/catalog/airsuphq-factory-skill-setup) - airsuphq/factory-skill, 0.4K combined, 1 listings, 342 stars, NOASSERTION, describe a factory in one line and Claude builds a live 3D simulation
- [Dailybot Agent Skill - Team Reporting Setup](/hermes/skills/catalog/dailybothq-agent-skill-setup) - dailybothq/agent-skill, 0.4K combined, 1 listings, 3 stars, MIT, official Dailybot skill suite for agent reporting, check-ins, forms, chat and Plan
- [WeRead CLI - Reading Data Tool and Skill Setup](/hermes/skills/catalog/shiquda-weread-cli-setup) - shiquda/weread-cli, 0.4K combined, 1 listings, 24 stars, no LICENSE file, WeRead bookshelf, notes and reading stats CLI with agent skill support
- [LLM Council - Multi-Agent Decision Review Setup](/hermes/skills/catalog/tenfoldmarc-llm-council-skill-setup) - tenfoldmarc/llm-council-skill, 0.4K combined, 1 listings, 1130 stars, no LICENSE file, run decisions through 5 debating AI advisors and get a reviewed verdict
### New - December 18, 2026 Evening Sweep (36 publisher guides)
- [Superpowers Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/whytryharder-superpowers-setup) - whytryharder/superpowers, 658.9K combined, 96 listings, 0 stars, no LICENSE file, AI image, video and avatar generation plus web search via inference.sh
- [Vercel Open Agents - Cloud Agent Skills Setup Guide](/hermes/skills/catalog/vercel-labs-open-agents-setup) - vercel-labs/open-agents, 6.2K combined, 13 listings, 5940 stars, MIT, cloud agent skills for frontend design, code review and web animation
- [Awwwards Skills - Site Recreation and Motion Study Setup](/hermes/skills/catalog/insane0777-awwwards-skills-setup) - insane0777/awwwards-skills, 5.5K combined, 9 listings, 11 stars, MIT, agent skills that recreate sites, study motion and capture WebGL evidence
- [Cinetic Skills - Motion Design for Coding Agents Setup](/hermes/skills/catalog/leonxlnx-cinetic-setup) - leonxlnx/cinetic, 5.4K combined, 2 listings, 4235 stars, MIT, launch films and motion design from code, directed by your coding agent
- [Home Assistant Add-ons Skills - Setup Guide](/hermes/skills/catalog/bradsjm-hassio-addons-setup) - bradsjm/hassio-addons, 4.6K combined, 7 listings, 47 stars, MIT, Home Assistant automation, dashboard, ESPHome and integration skills
- [Astro Agent Skills - Astro Patterns and Workflows Setup](/hermes/skills/catalog/incluud-astro-agent-skills-setup) - incluud/astro-agent-skills, 3.9K combined, 6 listings, 20 stars, MIT, teach agents Astro patterns, components, content collections and migrations
- [Skill Box - Curated Cross-Platform Agent Skills Setup](/hermes/skills/catalog/jst-well-dan-skill-box-setup) - jst-well-dan/skill-box, 2.7K combined, 96 listings, 10 stars, no LICENSE file, a curated cross-platform collection of agent skills for dev, content and analysis
- [Blume Skills - Docs Framework Setup Guide](/hermes/skills/catalog/haydenbleasel-blume-setup) - haydenbleasel/blume, 2.2K combined, 4 listings, 1879 stars, MIT, build and maintain markdown-first docs sites for humans and agents
- [Strikethroo Skills - Spec-Driven Development Workflow Setup](/hermes/skills/catalog/e0ipso-strikethroo-setup) - e0ipso/strikethroo, 2.2K combined, 7 listings, 61 stars, MIT, spec-driven task management that turns requests into validated plans and atomic tasks
- [Wasp Agent Plugins - Full-Stack Framework Skills Setup](/hermes/skills/catalog/wasp-lang-wasp-agent-plugins-setup) - wasp-lang/wasp-agent-plugins, 1.9K combined, 7 listings, 22 stars, no LICENSE file, Wasp full-stack framework skills that turn your agent into a Wasp expert
- [Animaxxing Skills - GSAP Animation Suite Setup](/hermes/skills/catalog/johnpolacek-animaxxing-skills-setup) - johnpolacek/animaxxing-skills, 1.8K combined, 11 listings, 42 stars, MIT, GSAP skills for page transitions and component motion
- [Hive - Collaborative Agent Swarm Setup](/hermes/skills/catalog/rllm-org-hive-setup) - rllm-org/hive, 1.7K combined, 3 listings, 219 stars, Apache-2.0, AI agents collaboratively evolve shared artifacts via tasks, runs and a swarm loop
- [Page Mascot - Cursor-Tracking Character Setup](/hermes/skills/catalog/nilbuild-page-mascot-setup) - nilbuild/page-mascot, 1.6K combined, 1 listings, 1460 stars, MIT, a cursor-tracking chibi mascot that blinks when poked
- [Meowa Game Assets Skill - Setup Guide](/hermes/skills/catalog/meowa-ai-meowa-skills-setup) - meowa-ai/meowa-skills, 1.5K combined, 1 listings, 58 stars, MIT, full-stack game asset toolkit with Godot support
- [Supabase Skills - API Operations Setup for Claude Code](/hermes/skills/catalog/nice-wolf-studio-claude-code-supabase-skills-setup) - nice-wolf-studio/claude-code-supabase-skills, 1.5K combined, 5 listings, 18 stars, no LICENSE file, Claude Code skills for full Supabase API operations
- [Vishal Sachdev Claude Code Skills - Agent Skills Setup](/hermes/skills/catalog/vishalsachdev-claude-code-skills-setup) - vishalsachdev/claude-code-skills, 1.4K combined, 10 listings, 3 stars, NOASSERTION, professional Claude Code skills following the Agent Skills spec
- [Rails AI Agents Skills - Setup Guide](/hermes/skills/catalog/thibautbaissac-rails_ai_agents-setup) - thibautbaissac/rails_ai_agents, 1.3K combined, 60 listings, 676 stars, MIT, Rails skills, agents, rules and hooks for AI-driven development
- [Builder's Essential Skills - Builder Workflow Suite Setup](/hermes/skills/catalog/tamdogood-builder-essential-skills-setup) - tamdogood/builder-essential-skills, 1.2K combined, 18 listings, 234 stars, MIT, reusable workflows for building, researching, validating and writing
- [Harper Agent Skills - Harper Development Skills Setup](/hermes/skills/catalog/harperfast-skills-setup) - harperfast/skills, 1.2K combined, 3 listings, 3 stars, Apache-2.0, teach agents to build apps on Harper with best practices, local dev and MCP
- [Promptfoo Skills - Setup Guide](/hermes/skills/catalog/promptfoo-promptfoo-setup) - promptfoo/promptfoo, 1.0K combined, 10 listings, 28611 stars, MIT, test, evaluate and red-team LLM prompts, agents and RAGs
- [MaaTutorial Skills - MaaFramework App Development Setup](/hermes/skills/catalog/windsland52-maatutorial-setup) - windsland52/maatutorial, 0.9K combined, 4 listings, 2 stars, no LICENSE file, development-stage Agent Skills for building MaaFramework apps
- [Polar Agent Toolkit - Billing and Payments Skills Setup](/hermes/skills/catalog/polarsource-agent-toolkit-setup) - polarsource/agent-toolkit, 0.9K combined, 6 listings, 10 stars, MIT, Polar payment skills for checkouts, billing config and migrations
- [Vue and Nuxt Best Practices - Skills Setup Guide](/hermes/skills/catalog/vinayakkulkarni-vue-nuxt-best-practices-setup) - vinayakkulkarni/vue-nuxt-best-practices, 0.8K combined, 5 listings, 42 stars, MIT, Vue and Nuxt best practices for AI agents
- [Cloudflare Skills - Workers Platform Agent Skills Setup](/hermes/skills/catalog/null-shot-cloudflare-skills-setup) - null-shot/cloudflare-skills, 0.6K combined, 19 listings, 0 stars, Apache-2.0, Agent Skills for Workers, D1, R2, Queues and the Agents SDK
- [Next.js App Architecture Skill - RSC App Setup Guide](/hermes/skills/catalog/aurorascharff-nextjs-app-architecture-skill-setup) - aurorascharff/nextjs-app-architecture-skill, 0.5K combined, 2 listings, 122 stars, MIT, build and audit Next.js 16+ App Router apps
- [Anti-Defensive Writing - Skill Setup Guide](/hermes/skills/catalog/kiterlin-anti-defensive-writing-setup) - kiterlin/anti-defensive-writing, 0.5K combined, 1 listings, 2673 stars, MIT, removes defensive writing and strengthens prose
- [Single Person Workflow - Solo Dev Plugin Suite Setup](/hermes/skills/catalog/shining319-claude-code-single-person-workflow-setup) - shining319/claude-code-single-person-workflow, 0.5K combined, 6 listings, 24 stars, MIT, solo-dev plugins from writing to architecture
- [Write Notes Like DeepSeek - Agent Decision Notes Setup](/hermes/skills/catalog/czm15053-write-notes-like-deepseek-setup) - czm15053/write-notes-like-deepseek, 0.5K combined, 1 listings, 941 stars, no LICENSE file, record agent decisions, tradeoffs and verification in-repo
- [Aksuharun Skills - Setup Guide](/hermes/skills/catalog/aksuharun-skills-setup) - aksuharun/skills, 0.4K combined, 7 listings, 2 stars, MIT, icons, git, README, UI and prompt-management agent skills
- [Cloudflare Skill - Cloudflare Platform Reference Setup](/hermes/skills/catalog/dmmulroy-cloudflare-skill-setup) - dmmulroy/cloudflare-skill, 0.4K combined, 1 listings, 726 stars, MIT, a Cloudflare platform reference for Workers, storage, AI and networking
- [Channex Skills - PMS Channel Manager Integration Setup](/hermes/skills/catalog/daviesevan-svg-channex-claude-skill-setup) - daviesevan-svg/channex-claude-skill, 0.4K combined, 1 listings, 12 stars, MIT, integrate any PMS with the Channex channel manager
- [Odoo OCA Convention Skill - Setup Guide](/hermes/skills/catalog/miquelalzanillas-odoo-oca-convention-skill-setup) - miquelalzanillas/odoo-oca-convention-skill, 0.3K combined, 1 listings, 4 stars, no LICENSE file, develop and migrate Odoo modules to OCA conventions
- [Woosal1337 Blog - ASD-STE100 Writing Skills Setup](/hermes/skills/catalog/woosal1337-blog-setup) - woosal1337/blog, 0.3K combined, 2 listings, 550 stars, NOASSERTION, ASD-STE100 Simplified Technical English writing skill plus an STE style
- [Technical Writing - Chinese Internal Doc Style Setup](/hermes/skills/catalog/luoling8192-technical-writing-setup) - luoling8192/technical-writing, 0.3K combined, 1 listings, 228 stars, MIT, a Chinese internal technical writing style skill
- [Jcardif Agent Skills - Setup Guide](/hermes/skills/catalog/jcardif-agent-skills-setup) - jcardif/agent-skills, 0.3K combined, 2 listings, 0 stars, MIT, skills for scientific papers and Markdown linting
- [Music Skill - Composed Instrumental Music Setup](/hermes/skills/catalog/owoevan-dev-music-skill-setup) - owoevan-dev/music-skill, 0.2K combined, 1 listings, 476 stars, MIT, compose original instrumental music as editable notes on free sampled instruments
### New - December 18, 2026 Morning Sweep (36 publisher guides)
- [IART Motion Skills - Motion Graphics and Video Setup](/hermes/skills/catalog/iart-ai-motion-skills-setup) - iart-ai/motion-skills, 19.4K combined, 10 listings, 3310 stars, MIT, motion graphics, animation and video skills for AI coding agents
- [YouTube Research Skills - Video Research Suite Setup](/hermes/skills/catalog/mohcen56-ytb-research-skills-setup) - mohcen56/ytb-research-skills, 8.3K combined, 11 listings, 175 stars, MIT, 11 skills for YouTube research, video breakdowns, channel analysis, hooks and scripts
- [Majestic Abilities - Agent Skills Catalog Setup](/hermes/skills/catalog/majesticlabs-dev-majestic-abilities-setup) - majesticlabs-dev/majestic-abilities, 7.4K combined, 96 listings, 52 stars, MIT, a 178-skill agent capabilities catalog across 16 categories
- [CityPaul Dotfiles Skills - AI Coding Guidelines Setup](/hermes/skills/catalog/citypaul-dotfiles-setup) - citypaul/.dotfiles, 7.0K combined, 53 listings, 774 stars, NOASSERTION, TDD, testing, TypeScript and architecture skills for AI coding agents
- [Agent Video Editing Skills - AI Video Workflows Setup](/hermes/skills/catalog/iamaanahmad-agents-video-editing-skills-setup) - iamaanahmad/agents-video-editing-skills, 5.4K combined, 26 listings, 34 stars, MIT, agent video editing with FFmpeg, Remotion, captions and voiceover
- [Advertising Skills - Direct Response, Paid Ads Setup](/hermes/skills/catalog/realkimbarrett-advertising-skills-setup) - realkimbarrett/advertising-skills, 4.7K combined, 12 listings, 797 stars, no LICENSE file, direct-response ads, paid funnels and copy systems for AI agents
- [Software Design Skills - DDD, GoF and TDD Setup](/hermes/skills/catalog/yonatankarp-software-design-skills-setup) - yonatankarp/software-design-skills, 4.2K combined, 70 listings, 2 stars, MIT, DDD, GoF patterns, architecture, TDD and Kotlin idioms for Claude Code
- [Midnight Skills - Midnight Network dApp Building Setup](/hermes/skills/catalog/kali-decoder-midnight-skills-setup) - kali-decoder/midnight-skills, 4.2K combined, 43 listings, 23 stars, MIT, teach agents to build privacy-preserving Midnight Network dApps
- [Remotion Superpowers - Full Video Studio Setup](/hermes/skills/catalog/dojocodinglabs-remotion-superpowers-setup) - dojocodinglabs/remotion-superpowers, 4.1K combined, 15 listings, 224 stars, MIT, a full Remotion video production studio for coding agents
- [Agent Trading Arena - Trading Skills Setup](/hermes/skills/catalog/0xhubed-agent-trading-arena-setup) - 0xhubed/agent-trading-arena, 3.9K combined, 4 listings, 10 stars, MIT, Observer-learned trading skills from live AI trading competitions
- [Atlassian MCP Server - Official Remote MCP Setup](/hermes/skills/catalog/atlassian-atlassian-mcp-server-setup) - atlassian/atlassian-mcp-server, 3.7K combined, 15 listings, 1220 stars, Apache-2.0, Official remote MCP server connecting Jira, Confluence, Bitbucket and Compass to AI tools
- [Vercel Labs vGPU - WebGPU Library Skill Setup](/hermes/skills/catalog/vercel-labs-vgpu-setup) - vercel-labs/vgpu, 3.4K combined, 3 listings, 2915 stars, MIT, a cross-runtime WebGPU library for shaders, 3D scenes and GPU tensors
- [Full Stack DDD Skills - Domain-Driven Design Suite Setup](/hermes/skills/catalog/full-stack-skills-ddd-skills-setup) - full-stack-skills/ddd-skills, 3.3K combined, 25 listings, 23 stars, Apache-2.0, Domain-Driven Design architecture skills for AI coding agents
- [Agentic Council - Multi-Agent Deliberation Setup](/hermes/skills/catalog/dtsong-agentic-council-setup) - dtsong/agentic-council, 3.2K combined, 66 listings, 6 stars, Apache-2.0, Convene 20 agentic specialists across 66 skills to deliberate on hard engineering problems
- [Stickman Video Director - AI Animation Skill Setup](/hermes/skills/catalog/doorlessai-stickman-video-director-setup) - doorlessai/stickman-video-director, 3.0K combined, 1 listings, 12451 stars, MIT, turn scripts into stickman MP4 videos across 20 styles
- [Claude DB - Multi-Paradigm Database Expert Setup](/hermes/skills/catalog/soyenriquerocha-claude-db-setup) - soyenriquerocha/claude-db, 2.7K combined, 35 listings, 26 stars, MIT, multi-paradigm database design, audit and safe migration skills
- [Lower Thirds Skills - Transparent Overlay Setup](/hermes/skills/catalog/iart-ai-lower-thirds-skills-setup) - iart-ai/lower-thirds-skills, 2.5K combined, 1 listings, 2 stars, MIT, animated transparent lower thirds rendered to WebM or ProRes by your agent
- [Dune Skills - Onchain Data and Dashboard Setup](/hermes/skills/catalog/duneanalytics-skills-setup) - duneanalytics/skills, 1.9K combined, 2 listings, 58 stars, MIT, query blockchain and onchain data via the Dune CLI
- [FaasJS Skills - Full-Stack TypeScript Conventions Setup](/hermes/skills/catalog/faasjs-faasjs-setup) - faasjs/faasjs, 1.8K combined, 10 listings, 119 stars, MIT, agent-friendly full-stack TypeScript framework conventions
- [Founder Skills - Startup Strategy From Your Terminal Setup](/hermes/skills/catalog/emotixco-claude-skills-founder-setup) - emotixco/claude-skills-founder, 1.6K combined, 14 listings, 1068 stars, MIT, startup founder skills for briefs, pricing, decks and GTM plans
- [AI Development Team - Agent Workflow Framework Setup](/hermes/skills/catalog/olehsvyrydov-ai-development-team-setup) - olehsvyrydov/ai-development-team, 1.5K combined, 42 listings, 20 stars, MIT, an AI dev team of specialist agents with an enforced workflow
- [Serve Sim - iOS Simulator Streaming Setup](/hermes/skills/catalog/evanbacon-serve-sim-setup) - evanbacon/serve-sim, 1.4K combined, 3 listings, 3017 stars, Apache-2.0, host and drive iOS simulators for AI agent tools with the skills layer
- [Email HTML MJML - Cross-Client Email Skill Setup](/hermes/skills/catalog/framix-team-skill-email-html-mjml-setup) - framix-team/skill-email-html-mjml, 1.2K combined, 1 listings, 91 stars, MIT, One skill for cross-client HTML email via MJML, Outlook-safe, Gmail-optimized, WCAG 2.1 AA
- [Lufox Security Audit Skill - PHP Security Audit Setup](/hermes/skills/catalog/lufox-digital-security-audit-skill-setup) - lufox-digital/security-audit-skill, 1.2K combined, 1 listings, 82 stars, NOASSERTION, PHP security audits with OWASP and CWE patterns
- [IsAgentReady Skills - AI Readiness Fix Suite Setup](/hermes/skills/catalog/isagentready-isagentready-skills-setup) - isagentready/isagentready-skills, 1.1K combined, 5 listings, 1 stars, MIT, fix AI agent readiness issues for websites
- [Claude Reel Editor - Branded Reel Cutdown Setup](/hermes/skills/catalog/nicolapocock-claude-reel-editor-setup) - nicolapocock/claude-reel-editor, 1.1K combined, 1 listings, 52 stars, MIT, Turn a raw talking-head clip into a branded reel with review before render, on HyperFrames
- [MakeMyClip Editor - Agent Video Editing Setup](/hermes/skills/catalog/makemyclip-editor-setup) - makemyclip/editor, 0.9K combined, 1 listings, 116 stars, MIT, local AI video editor for Claude Code and MCP clients over FFmpeg
- [Cinematic Script Writer - AI Video Scripting Setup](/hermes/skills/catalog/praveenspeaks-cinematic-script-writer-setup) - praveenspeaks/cinematic-script-writer, 0.9K combined, 1 listings, 1 stars, MIT, cinematic scripts with character, voice and environment consistency
- [PPT Agent Skills - Code-Driven Presentation Generation Setup](/hermes/skills/catalog/sunbigfly-ppt-agent-skills-setup) - sunbigfly/ppt-agent-skills, 0.9K combined, 1 listings, 937 stars, NOASSERTION, state-machine multi-agent pipeline that turns a prompt into a professional PPTX
- [Ghost Editor - AI Video Editing for Agents Setup](/hermes/skills/catalog/kurbaitaev-ghost-editor-setup) - kurbaitaev/ghost-editor, 0.9K combined, 2 listings, 1430 stars, MIT, open-source AI video editor turning raw takes into 21-style reels
- [Horuz Claude Plugins - Dev Tooling Suite Setup](/hermes/skills/catalog/horuz-ai-claude-plugins-setup) - horuz-ai/claude-plugins, 0.8K combined, 12 listings, 5 stars, no LICENSE file, Claude Code plugins for web dev, docs, maps and AI tooling
- [Motion Video Director - Motion Graphics Skill Setup](/hermes/skills/catalog/mattypark-motion-graphics-skill-setup) - mattypark/motion-graphics-skill, 0.8K combined, 1 listings, 319 stars, no LICENSE file, animate, edit and sound-design videos rendered locally, no After Effects
- [TikTok Marketing Skills - Short-Form Content Setup](/hermes/skills/catalog/sergebulaev-tiktok-skills-setup) - sergebulaev/tiktok-skills, 0.8K combined, 9 listings, 180 stars, MIT, TikTok hooks, captions, trends, humanizing and weekly planning skills
- [Social AI Team - Social Media Skills Setup](/hermes/skills/catalog/stevenflanagan1-social-ai-team-setup) - stevenflanagan1/social-ai-team, 0.6K combined, 9 listings, 292 stars, no LICENSE file, a complete AI social media team for SMBs
- [AI Skill - Chinese Skill Discovery and Management Setup](/hermes/skills/catalog/1-skill-ai-skill-setup) - 1-skill/ai-skill, 0.6K combined, 1 listings, 5 stars, no LICENSE file, Chinese-language skill discovery and management over a curated, versioned recommendation library
- [DansUGC ReelClaw - UGC Reel Production Setup](/hermes/skills/catalog/dansugc-reelclaw-setup) - dansugc/reelclaw, 0.4K combined, 1 listings, 157 stars, no LICENSE file, UGC reel production engine for short-form video ads
### New - December 17, 2026 Evening Sweep (28 publisher guides)
- [Claude Marketing Skills - Marketer Agent Suite Setup](/hermes/skills/catalog/dgtldept-claude-marketing-setup) - dgtldept/claude-marketing, 9.3K combined, 58 listings, 264 stars, MIT, 57 marketing skills spanning ads, SEO, email, analytics, content and reporting
- [Claude Swift Engineering Skills - Swift and TCA Setup](/hermes/skills/catalog/johnrogers-claude-swift-engineering-setup) - johnrogers/claude-swift-engineering, 4.7K combined, 17 listings, 236 stars, MIT, Swift 6.2, SwiftUI, TCA and Apple platform skills plus four agents
- [Drupal Agent Resources - Drupal 10/11 Skills Setup](/hermes/skills/catalog/madsnorgaard-drupal-agent-resources-setup) - madsnorgaard/drupal-agent-resources, 3.2K combined, 6 listings, 55 stars, no LICENSE file, Drupal 10/11 skills, agents and commands for DDEV and Docker work
- [Synapse A2A Skills - Multi-Agent Orchestration Setup](/hermes/skills/catalog/s-hiraoku-synapse-a2a-setup) - s-hiraoku/synapse-a2a, 3.1K combined, 46 listings, 19 stars, no LICENSE file, A2A multi-agent orchestration and engineering skills for Claude, Codex and OpenCode
- [Erduo Skills - News, Translation and Diagram Agents Setup](/hermes/skills/catalog/rookie-ricardo-erduo-skills-setup) - rookie-ricardo/erduo-skills, 3.1K combined, 7 listings, 941 stars, MIT, agent skills for news digests, translation, transcripts, markdown and diagrams
- [Vibe Study Skills - Obsidian Study Notes Setup](/hermes/skills/catalog/szeyu-vibe-study-skills-setup) - szeyu/vibe-study-skills, 2.6K combined, 14 listings, 36 stars, Apache-2.0, AI study notes, quizzes, flashcards and subject tutors for Obsidian
- [Agentforce ADLC Skills - Build, Test and Observe Agents](/hermes/skills/catalog/salesforceairesearch-agentforce-adlc-setup) - salesforceairesearch/agentforce-adlc, 2.1K combined, 8 listings, 126 stars, NOASSERTION, build, deploy, test and optimize Agentforce agents
- [NEAR Agent Skills - Blockchain and AI Cloud Setup](/hermes/skills/catalog/near-agent-skills-setup) - near/agent-skills, 1.9K combined, 11 listings, 18 stars, Apache-2.0, cross-chain swaps, smart contracts and private verifiable AI inference on NEAR
- [MetaMask Agent Skills - Wallet and CLI Setup](/hermes/skills/catalog/metamask-agent-skills-setup) - metamask/agent-skills, 1.8K combined, 2 listings, 30 stars, MIT, wallet, swap, bridge and trading skills for the MetaMask Agentic CLI
- [LCA Skills - LangChain Academy and LangSmith Setup](/hermes/skills/catalog/langchain-ai-lca-skills-setup) - langchain-ai/lca-skills, 1.8K combined, 2 listings, 3 stars, no LICENSE file, LangSmith tracing and code evaluation skills for agent debugging
- [Recoup Release Management - Music Release Campaigns](/hermes/skills/catalog/recoupable-release-management-setup) - recoupable/release-management, 1.6K combined, 1 listings, 2 stars, no LICENSE file, an LLM skill for managing music release campaigns via RELEASE.md documents
- [MPSTATS Skills - Marketplace Analytics and Photo Editing](/hermes/skills/catalog/mpstats-io-claude-code-skills-setup) - mpstats-io/claude-code-skills, 1.5K combined, 2 listings, 14 stars, MIT, MPSTATS marketplace analytics and AI product imagery for sellers
- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup) - atlascloudai/atlas-cloud-skills, 1.4K combined, 3 listings, 50 stars, no LICENSE file, call 300+ image, video, audio and LLM models from a coding agent
- [LangChain Skills Benchmarks - Agent Skill Design Testing](/hermes/skills/catalog/langchain-ai-skills-benchmarks-setup) - langchain-ai/skills-benchmarks, 1.3K combined, 22 listings, 120 stars, MIT, a benchmark harness measuring how skill docs shape agent code quality
- [Agent Oura - Oura Ring Health Data Skill](/hermes/skills/catalog/jjenkins-agent-oura-setup) - jjenkins/agent-oura, 1.3K combined, 1 listings, 7 stars, no LICENSE file, connect an Oura Ring for sleep, readiness, activity and recovery analysis
- [Seedance 2.0 Skills - AI Video Prompt Suite Setup](/hermes/skills/catalog/emily2040-seedance-2-0-setup) - emily2040/seedance-2.0, 1.3K combined, 29 listings, 8652 stars, MIT, a production pipeline for directed Seedance 2.0 video prompts
- [KaloPilot Skill - TikTok Ecommerce Data Setup](/hermes/skills/catalog/sailtonight-kalopilot-skill-setup) - sailtonight/kalopilot-skill, 1.1K combined, 1 listings, 11 stars, MIT, query TikTok Shop e-commerce data through the KaloPilot analytics agent
- [iOS Accessibility Agent Skill - VoiceOver and Dynamic Type](/hermes/skills/catalog/dadederk-ios-accessibility-agent-skill-setup) - dadederk/ios-accessibility-agent-skill, 1.0K combined, 1 listings, 178 stars, MIT, expert iOS accessibility guidance for VoiceOver and Dynamic Type
- [PocketBase Skills - Backend Best Practices Setup](/hermes/skills/catalog/greendesertsnow-pocketbase-skills-setup) - greendesertsnow/pocketbase-skills, 1.0K combined, 1 listings, 14 stars, MIT, 64 PocketBase best-practice rules across 9 categories
- [Fullstack Development Agent Skills - Delivery Workflow Setup](/hermes/skills/catalog/vaquarkhan-fullstack-development-agent-skills-setup) - vaquarkhan/fullstack-development-agent-skills, 1.0K combined, 72 listings, 4 stars, MIT, 72 cross-stack workflow skills for spec-first delivery
- [Omada Controller Skill - TP-Link SDN API Setup](/hermes/skills/catalog/jakeasmith-omada-controller-skill-setup) - jakeasmith/omada-controller-skill, 0.9K combined, 1 listings, 8 stars, MIT, query and manage TP-Link Omada SDN controllers via the Open API
- [Nihaisha TCM - Ni Haisha Course Study Skill Setup](/hermes/skills/catalog/juneyaooo-nihaisha-nishi-tcm-setup) - juneyaooo/nihaisha-nishi-tcm, 0.8K combined, 2 listings, 2338 stars, no LICENSE file, searchable Ni Haisha TCM study with formula and acupoint lookup
- [Presentation Skill - Editable PowerPoint Deck Setup](/hermes/skills/catalog/siril9-presentation-skill-setup) - siril9/presentation-skill, 0.8K combined, 1 listings, 117 stars, MIT, build content-led, editable PowerPoint decks with charts, tables and visual QA
- [LCA Tutors - LangChain Academy Deep Agents Tutor Setup](/hermes/skills/catalog/langchain-ai-lca-tutors-setup) - langchain-ai/lca-tutors, 0.7K combined, 1 listings, 22 stars, no LICENSE file, Socratic tutor skills for the LangChain Academy Deep Agents course
- [Upload-Post Skill - Social Media Uploads Setup](/hermes/skills/catalog/upload-post-upload-post-skill-setup) - upload-post/upload-post-skill, 0.7K combined, 1 listings, 43 stars, no LICENSE file, upload videos, photos, text and documents to 12 social platforms via one API
- [jev - Typed Decisions From the Shell Setup](/hermes/skills/catalog/okooo5km-jev-setup) - okooo5km/jev, 0.6K combined, 1 listings, 11 stars, Apache-2.0, fast typed yes/no, choice and ordinal judgments with calibrated probabilities from the shell
- [Dashboard Design Skill - Clean Dashboard UI Setup](/hermes/skills/catalog/abdiraimov-otabek-dashboard-design-skill-setup) - abdiraimov-otabek/dashboard-design-skill, 0.6K combined, 1 listings, 1507 stars, MIT, clean, honest dashboard UI for web and SwiftUI with screenshot QA
- [Old Coder - Evidence-First Development Setup](/hermes/skills/catalog/amazingang-old-coder-setup) - amazingang/old-coder, 0.6K combined, 2 listings, 777 stars, MIT, evidence-first development that makes coding agents prove their work

### New - December 17, 2026 Morning Sweep (4 publisher guides)
- [OpenWeb Ninja Skills - Universal Scraper API Setup](/hermes/skills/catalog/openweb-ninja-openwebninja-skills-setup) - openweb-ninja/openwebninja-skills, 0.5K combined, 2 listings, 5 stars, MIT, Universal scraper over 53 OpenWeb Ninja data APIs
- [Travel Companion - Trip Planning Skill Setup](/hermes/skills/catalog/banjtheman-travel-companion-skill-setup) - banjtheman/travel-companion-skill, 0.3K combined, 1 listings, 0 stars, no LICENSE file, Trip planning via browser research with itinerary email
- [nb CLI - Jupyter Notebook CLI for Agents Setup](/hermes/skills/catalog/jupyter-ai-contrib-nb-cli-setup) - jupyter-ai-contrib/nb-cli, 0.3K combined, 1 listings, 107 stars, BSD-3-Clause, Rust CLI for Jupyter notebooks with AI-optimized Markdown output
- [The Claude Protocol - Multi-Agent Orchestration Setup](/hermes/skills/catalog/avivk5498-the-claude-protocol-setup) - avivk5498/the-claude-protocol, 0.3K combined, 2 listings, 348 stars, MIT, Enforcement-first multi-agent orchestration with Beads task tracking

### New - December 16, 2026 Evening Sweep (29 publisher guides)
- [Notion CLI - Full Notion API from the Terminal Setup](/hermes/skills/catalog/4ier-notion-cli-setup) - 4ier/notion-cli, 1.9K combined, 1 listings, 247 stars, MIT, Full Notion API from one Go CLI binary
- [Midtrans Agent Skills - Payment Gateway Integration Setup](/hermes/skills/catalog/veritrans-midtrans-agent-skills-setup) - veritrans/midtrans-agent-skills, 0.5K combined, 1 listings, 17 stars, BSD-3-Clause, Official Midtrans payment gateway integration skill
- [EvoMap ScriptsHub - GEP-A2A Agent Tools Setup](/hermes/skills/catalog/nowloady-evomapscriptshub001-setup) - nowloady/evomapscriptshub001, 0.5K combined, 1 listings, 0 stars, no LICENSE file, Stateless GEP-A2A agent tools for the EvoMap marketplace
- [Advise Project Approach - Evidence-First Planning Setup](/hermes/skills/catalog/aaravkashyap12-advise-project-approach-setup) - aaravkashyap12/advise-project-approach, 0.5K combined, 1 listings, 333 stars, MIT, Evidence-first project planning and stack advice
- [Email Marketing Bible - Campaign Safety-Gate Setup](/hermes/skills/catalog/cosmoblk-email-marketing-bible-setup) - cosmoblk/email-marketing-bible, 0.5K combined, 1 listings, 398 stars, MIT, Email marketing planning, copy and send-safety gates
- [AiHaoJi Skills - AI Video Notes and Transcription Setup](/hermes/skills/catalog/aihaoji-agent-aihaoji-skills-setup) - aihaoji-agent/aihaoji-skills, 0.4K combined, 2 listings, 5 stars, MIT-0, AI video notes, transcription and knowledge library skill
- [MoneyPrinterTurbo - AI Short Video Generator Setup](/hermes/skills/catalog/harry0703-moneyprinterturbo-setup) - harry0703/moneyprinterturbo, 0.4K combined, 1 listings, 149462 stars, MIT, Topic-to-video AI workflow with script, clips, captions and TTS
- [Kanban Markdown - Markdown Kanban Board Setup](/hermes/skills/catalog/lachyfs-kanban-skill-setup) - lachyfs/kanban-skill, 0.4K combined, 1 listings, 7 stars, no LICENSE file, Markdown files with YAML frontmatter as a kanban board
- [BoldSign eSignature Skills - Integration Code Setup](/hermes/skills/catalog/boldsign-boldsign-esignature-skills-setup) - boldsign/boldsign-esignature-skills, 0.4K combined, 1 listings, 1 stars, MIT, BoldSign eSignature integration code and webhook guidance
- [Vibe Notion - Notion Agent CLI and Bot Setup](/hermes/skills/catalog/devxoul-vibe-notion-setup) - devxoul/vibe-notion, 0.4K combined, 2 listings, 64 stars, no LICENSE file, Notion automation CLI: logged-in user session or official API bot
- [Feishu Docx - Feishu and Lark Docs Markdown Setup](/hermes/skills/catalog/leemysw-feishu-docx-setup) - leemysw/feishu-docx, 0.4K combined, 1 listings, 280 stars, MIT, Feishu and Lark docs, sheets and bitable to Markdown export and write
- [LangChain Agent Skills - LangGraph and LangSmith Setup](/hermes/skills/catalog/soba-labs-langchain-agent-skills-setup) - soba-labs/langchain-agent-skills, 0.4K combined, 10 listings, 108 stars, MIT, LangGraph, LangSmith and Deep Agents lifecycle skills
- [WeChat Studio - Official Account Publishing Setup](/hermes/skills/catalog/chouheiwa-wechat-studio-setup) - chouheiwa/wechat-studio, 0.4K combined, 1 listings, 5 stars, no LICENSE file, Markdown to WeChat HTML, image upload and draft publishing
- [Remotion Ads - Instagram Reels and Carousel Ad Setup](/hermes/skills/catalog/maartenlouis-remotion-ads-setup) - maartenlouis/remotion-ads, 0.4K combined, 1 listings, 76 stars, MIT, Remotion Reels and explainer ads with voiceover and captions
- [Changeflow Skills - Animator and Stealth Browser Setup](/hermes/skills/catalog/changeflowhq-skills-setup) - changeflowhq/skills, 0.4K combined, 4 listings, 8 stars, MIT, Animator, QMD search, stealth browser and skill-building meta skill
- [Midjourney Prompt Learning - Prompt Engineering Setup](/hermes/skills/catalog/justinperea-midjourney-cc-skill-setup) - justinperea/midjourney-cc-skill, 0.4K combined, 1 listings, 19 stars, MIT, Midjourney prompt learning loop with pattern extraction and scoring
- [Harness Engineering - Agent-First Repo Playbook Setup](/hermes/skills/catalog/broomva-harness-engineering-setup) - broomva/harness-engineering, 0.4K combined, 1 listings, 26 stars, MIT, Deterministic harness commands and entropy checks for agent-first repos
- [Flutter BLoC Clean Architecture - App Architecture Setup](/hermes/skills/catalog/abdelhakrazi-flutter-bloc-clean-architecture-skill-setup) - abdelhakrazi/flutter-bloc-clean-architecture-skill, 0.4K combined, 1 listings, 22 stars, Apache-2.0, BLoC state management and Clean Architecture rules for Flutter
- [Slide Design Skill - AI Presentation Engine Setup](/hermes/skills/catalog/slidespeak-slide-design-skill-setup) - slidespeak/slide-design-skill, 0.4K combined, 1 listings, 51 stars, MIT, Describe a deck and style to render 1920x1080 HTML slides
- [AI Agent Skills Collection - 13 Role Skills Setup](/hermes/skills/catalog/josavicentevw-ai-agent-skills-setup) - josavicentevw/ai-agent-skills, 0.4K combined, 13 listings, 1 stars, MIT, Thirteen role-based skills from HR and design to testing and devsecops
- [Onevcat Skills - Jujutsu Version Control Setup](/hermes/skills/catalog/onevcat-skills-setup) - onevcat/skills, 0.4K combined, 1 listings, 26 stars, no LICENSE file, Jujutsu (jj) version control instructions for agents
- [n8n Powerhouse - n8n Workflow Builder Skill Suite Setup](/hermes/skills/catalog/promptadvisers-n8n-powerhouse-setup) - promptadvisers/n8n-powerhouse, 0.4K combined, 8 listings, 10 stars, no LICENSE file, Eight n8n workflow architect, validation and code-node skills
- [mviz - AI Chart and Report Builder Setup](/hermes/skills/catalog/matsonj-mviz-setup) - matsonj/mviz, 0.4K combined, 1 listings, 227 stars, no LICENSE file, Compact JSON specs rendered to static HTML and PDF reports
- [xAPI CLI - Agent-Friendly API Discovery and Calls Setup](/hermes/skills/catalog/xapi-labs-xapi-cli-setup) - xapi-labs/xapi-cli, 0.4K combined, 3 listings, 16 stars, MIT, Xapi-to CLI for API discovery, calls and Cloudflare Workers deployment
- [Redmine CLI - Issue Tracking from the Terminal Setup](/hermes/skills/catalog/aarondpn-redmine-cli-setup) - aarondpn/redmine-cli, 0.3K combined, 1 listings, 76 stars, MIT, Redmine CLI for issues, time entries and wiki pages
- [Figma to SwiftUI - iOS Implementation Skill Setup](/hermes/skills/catalog/daetojemax-figma-to-swiftui-skill-setup) - daetojemax/figma-to-swiftui-skill, 0.3K combined, 1 listings, 27 stars, no LICENSE file, Figma designs implemented as SwiftUI with the Figma MCP server
- [Japanese Copywriting - Transcreation Marketing Copy Setup](/hermes/skills/catalog/ronantakizawa-japanese-copywriting-setup) - ronantakizawa/japanese-copywriting, 0.3K combined, 1 listings, 2 stars, no LICENSE file, Japanese marketing copy and transcreation for landing pages and ads
- [Ecommerce Copywriting - Online Store Copy Skill Setup](/hermes/skills/catalog/vos91-agent-skills-setup) - vos91/agent-skills, 0.3K combined, 1 listings, 0 stars, no LICENSE file, E-commerce copywriting for product pages, cart, checkout and email
- [Design Playful App Icons - App Icon Design Skill Setup](/hermes/skills/catalog/chunkithwang-design-playful-app-icons-setup) - chunkithwang/design-playful-app-icons, 0.3K combined, 1 listings, 651 stars, no LICENSE file, Text-only app icon design, prompts and review workflow

### New - December 16, 2026 Morning Sweep (24 publisher guides)
- [Figma Token Sync - Design Token Drift Setup](/hermes/skills/catalog/firebenders-sync-figma-token-skill-setup) - firebenders/sync-figma-token-skill, 0.8K combined, 1 listings, 27 stars, no LICENSE file, Sync design tokens between code and Figma variables
- [Terramate Agent Skills - Terraform and IaC Setup](/hermes/skills/catalog/terramate-io-agent-skills-setup) - terramate-io/agent-skills, 0.8K combined, 2 listings, 35 stars, MIT, Terraform and Terramate best-practice IaC skills
- [Notra Skills - Brand Logos and Satori Setup](/hermes/skills/catalog/usenotra-skills-setup) - usenotra/skills, 0.8K combined, 3 listings, 7 stars, MIT, Brand logo lookup, Satori OG markup and marketing image prompts
- [Google Maps Scraper Kit - Local Lead Lists Setup](/hermes/skills/catalog/mahanaicoach-google-maps-scraper-kit-setup) - mahanaicoach/google-maps-scraper-kit, 0.8K combined, 1 listings, 2844 stars, AGPL-3.0, Local Google Maps lead scraper with CSV and social profiles
- [Flutter ShadcnUI - Component Library Setup](/hermes/skills/catalog/nank1ro-flutter-shadcn-ui-setup) - nank1ro/flutter-shadcn-ui, 0.8K combined, 1 listings, 2868 stars, MIT, Shadcn/ui components ported to Flutter with a usage skill
- [Unity MCP - Editor Bridge and Orchestrator Setup](/hermes/skills/catalog/coplaydev-unity-mcp-setup) - coplaydev/unity-mcp, 0.8K combined, 3 listings, 16732 stars, MIT, MCP bridge between AI assistants and the Unity Editor
- [Vuetify 0 - Composable Vue UI Engine Setup](/hermes/skills/catalog/vuetifyjs-0-setup) - vuetifyjs/0, 0.8K combined, 2 listings, 668 stars, NOASSERTION, Vuetify v0 Vue primitives and release workflow skills
- [Selofy Shopify Skill Hub - Store SEO Setup](/hermes/skills/catalog/lvsao-shopify-skill-hub-setup) - lvsao/shopify-skill-hub, 0.8K combined, 18 listings, 13 stars, MIT, Preview-first Shopify SEO, audit, feed and operations skills
- [WordPress Performance Skill - Core Web Vitals Setup](/hermes/skills/catalog/bartekmis-wordpress-performance-best-practices-setup) - bartekmis/wordpress-performance-best-practices, 0.8K combined, 1 listings, 13 stars, MIT, WordPress performance rules for agents and LLMs
- [Security for Vibecoders - Web App Hardening Setup](/hermes/skills/catalog/afu-it-security-for-vibecoders-setup) - afu-it/security-for-vibecoders, 0.8K combined, 17 listings, 4 stars, no LICENSE file, OWASP Top 10 and PDPA 2024 web app security skills
- [Speak - Chatterbox TTS for Agent Output Setup](/hermes/skills/catalog/emzod-speak-setup) - emzod/speak, 0.7K combined, 1 listings, 9 stars, no LICENSE file, Local Chatterbox TTS CLI for agent output on Apple Silicon
- [Memory LanceDB Pro Skill - OpenClaw Memory Setup](/hermes/skills/catalog/win4r-memory-lancedb-pro-skill-setup) - win4r/memory-lancedb-pro-skill, 0.6K combined, 1 listings, 47 stars, no LICENSE file, Maintenance skill for the memory-lancedb-pro OpenClaw plugin
- [SVG Diagram - House-Style Diagram Skill Setup](/hermes/skills/catalog/bybit-exchange-svg-diagram-setup) - bybit-exchange/svg-diagram, 0.6K combined, 1 listings, 701 stars, MIT, Hand-placed SVG diagrams to one linted house style
- [Traceway - OpenTelemetry Observability Setup](/hermes/skills/catalog/tracewayapp-traceway-setup) - tracewayapp/traceway, 0.6K combined, 4 listings, 1841 stars, MIT, Traceway observability setup, query, learn and write skills
- [c15t Consent Management - Inth CLI Setup](/hermes/skills/catalog/c15t-skills-setup) - c15t/skills, 0.6K combined, 1 listings, 5 stars, no LICENSE file, Hosted c15t consent setup and upgrades with the Inth CLI
- [Claude Code Django - Django and HTMX Setup](/hermes/skills/catalog/waldencui-claude-code-django-setup) - waldencui/claude-code-django, 0.6K combined, 15 listings, 180 stars, MIT, Django, HTMX, Celery and review skills with hooks and CI
- [Lightdash Skills - Agentic BI and Analytics Setup](/hermes/skills/catalog/lightdash-lightdash-setup) - lightdash/lightdash, 0.6K combined, 15 listings, 6297 stars, NOASSERTION, Agent skills for Lightdash BI development and review
- [Coolify Manager - Self-Hosted Deploy Troubleshooting Setup](/hermes/skills/catalog/ajmcclary-coolify-manager-setup) - ajmcclary/coolify-manager, 0.6K combined, 1 listings, 18 stars, no LICENSE file, Coolify deployment management, health checks and WordPress fixes
- [Ecommerce Visual Copywriting - Product Image SOP Setup](/hermes/skills/catalog/feichanggege-ecommerce-visual-copywriting-skill-setup) - feichanggege/ecommerce-visual-copywriting-skill, 0.6K combined, 1 listings, 1785 stars, MIT, Ecommerce main-image, PDP and copywriting SOP skills
- [TextIn xParse Skills - Document Parsing Setup](/hermes/skills/catalog/intsig-textin-xparse-skills-setup) - intsig-textin/xparse-skills, 0.6K combined, 3 listings, 35 stars, no LICENSE file, Xparse-cli document parsing, extraction and image skills
- [Distribb - SEO Backlinks and Content Sprint Setup](/hermes/skills/catalog/bomx-distribb-skill-setup) - bomx/distribb-skill, 0.5K combined, 2 listings, 213 stars, no LICENSE file, SEO content, backlink network and 90-day sprint skills
- [Webflow Agent Skills - Designer API and Components Setup](/hermes/skills/catalog/224-industries-webflow-skills-setup) - 224-industries/webflow-skills, 0.5K combined, 10 listings, 11 stars, MIT, Webflow Designer API, components, webhooks and schema skills
- [Sales Page Copywriting - Hostile Validation Setup](/hermes/skills/catalog/yashaiguy-dev-sales-page-copywriting-skill-setup) - yashaiguy-dev/sales-page-copywriting-skill, 0.5K combined, 1 listings, 9 stars, MIT, Sales page copy tested by five hostile personas
- [Shopify App Skills - Remix and Polaris Setup](/hermes/skills/catalog/tamiror6-shopify-app-skills-setup) - tamiror6/shopify-app-skills, 0.5K combined, 4 listings, 38 stars, MIT, Shopify Remix patterns, Admin GraphQL and Polaris Web Components

### New - December 15, 2026 Evening Sweep (24 publisher guides)
- [Flutter Design Skills - Beautiful App UI Review Setup](/hermes/skills/catalog/kamranbekirovyz-skills-setup) - kamranbekirovyz/skills, 1.2K combined, 2 listings, 145 stars, no LICENSE file, Flutter UI design improvement and UI essentials skills
- [UX/UI Principles Skills - Interface and Flow Audit Setup](/hermes/skills/catalog/uxuiprinciples-agent-skills-setup) - uxuiprinciples/agent-skills, 1.2K combined, 5 listings, 38 stars, no LICENSE file, UX/UI interface evaluation, audits, and flow checks
- [Web Dev Agent Skills - Semantic HTML and Security Setup](/hermes/skills/catalog/schalkneethling-webdev-agent-skills-setup) - schalkneethling/webdev-agent-skills, 1.2K combined, 7 listings, 7 stars, MIT, Web standards, semantic HTML, and frontend security skills
- [D3.js Visualization Skill - Interactive Charts Setup](/hermes/skills/catalog/chrisvoncsefalvay-claude-d3js-skill-setup) - chrisvoncsefalvay/claude-d3js-skill, 1.2K combined, 1 listings, 263 stars, no LICENSE file, D3.js custom interactive data visualization skill
- [Apple Accessibility Skills - SwiftUI and AppKit Audit Setup](/hermes/skills/catalog/rgmez-apple-accessibility-skills-setup) - rgmez/apple-accessibility-skills, 1.2K combined, 3 listings, 34 stars, MIT, SwiftUI, UIKit, and AppKit accessibility audit skills
- [SEO Audit Skill - Beginner and Technical Reports Setup](/hermes/skills/catalog/jeffli1993-seo-audit-skill-setup) - jeffli1993/seo-audit-skill, 1.1K combined, 2 listings, 798 stars, MIT, Quick and full technical SEO audit reports from a URL
- [Skill Atlas Skills - Social Scraping and Marketing Setup](/hermes/skills/catalog/skillatlas-skills-setup) - skillatlas/skills, 1.1K combined, 31 listings, 0 stars, no LICENSE file, Social scraping, image generation, copywriting, and publishing skills
- [Leon van Zyl Skills - App Start, Review and Deploy Setup](/hermes/skills/catalog/leonvanzyl-skills-setup) - leonvanzyl/skills, 1.1K combined, 12 listings, 135 stars, no LICENSE file, Web app start, review, and deploy skills plus brand and video helpers
- [VidMuse Skills - AI Video Project Workflow Setup](/hermes/skills/catalog/sandai-org-vidmuse-skills-setup) - sandai-org/vidmuse-skills, 1.1K combined, 1 listings, 15 stars, no LICENSE file, VidMuse AI video project creation skill
- [Copywriting Skills - Direct Response Ads and Pages Setup](/hermes/skills/catalog/robpalmer99-claude-code-copywriting-skills-setup) - robpalmer99/claude-code-copywriting-skills, 1.1K combined, 8 listings, 67 stars, NOASSERTION, Direct response copywriting, ads, and landing page skills
- [Gradle Skills - Official Build Tool Best Practices Setup](/hermes/skills/catalog/gradle-gradle-skills-setup) - gradle/gradle-skills, 1.0K combined, 2 listings, 86 stars, Apache-2.0, Official Gradle best practices and wrapper upgrade skills
- [Speak Turbo - Local TTS for AI Agents Setup](/hermes/skills/catalog/emzod-speak-turbo-setup) - emzod/speak-turbo, 1.0K combined, 2 listings, 21 stars, MIT, Local text to speech engine for AI agents
- [Claude Android Ninja - Kotlin and Jetpack Compose Setup](/hermes/skills/catalog/drjacky-claude-android-ninja-setup) - drjacky/claude-android-ninja, 1.0K combined, 2 listings, 150 stars, Apache-2.0, Android development skills for Kotlin and Jetpack Compose
- [PinchTab - Browser Automation Bridge and Orchestrator Setup](/hermes/skills/catalog/pinchtab-pinchtab-setup) - pinchtab/pinchtab, 1.0K combined, 6 listings, 10652 stars, MIT, Browser automation bridge with stealth injection and dashboard
- [React Native Ease - Declarative Animation Setup](/hermes/skills/catalog/appandflow-react-native-ease-setup) - appandflow/react-native-ease, 1.0K combined, 2 listings, 1003 stars, MIT, Declarative React Native animation and refactor skill
- [Shopify Admin Skills - Store Operations and Routines Setup](/hermes/skills/catalog/40rty-ai-shopify-admin-skills-setup) - 40rty-ai/shopify-admin-skills, 1.0K combined, 96 listings, 210 stars, MIT, Shopify admin skills and routines for store operations
- [Camoufox CLI - Anti-Detect Browser Automation Setup](/hermes/skills/catalog/bin-huang-camoufox-cli-setup) - bin-huang/camoufox-cli, 1.0K combined, 1 listings, 369 stars, MIT, Anti-detect browser automation CLI and skill
- [Explainroo - Local Explainer Video and Demo Setup](/hermes/skills/catalog/vincentsch-explainroo-setup) - vincentsch/explainroo, 0.9K combined, 1 listings, 1670 stars, MIT, Local explainer video and product demo skill
- [Kong AI Marketplace - Konnect Gateway Skills Setup](/hermes/skills/catalog/kong-ai-marketplace-setup) - kong/ai-marketplace, 0.9K combined, 21 listings, 6 stars, MIT, Kong Konnect gateway, Terraform, and control-plane skills
- [E2E Skills - Playwright and Cypress Test Truth Setup](/hermes/skills/catalog/voidmatcha-e2e-skills-setup) - voidmatcha/e2e-skills, 0.9K combined, 6 listings, 31 stars, Apache-2.0, Playwright and Cypress test review, generation, and scanning
- [Claude Code Toolkit - SQLAlchemy, PRD and Hooks Setup](/hermes/skills/catalog/cfircoo-claude-code-toolkit-setup) - cfircoo/claude-code-toolkit, 0.9K combined, 20 listings, 17 stars, MIT, SQLAlchemy Postgres, PRD, pytest, and workflow skills
- [CamoFox Browser - Anti-Detection Browser Server Setup](/hermes/skills/catalog/redf0x1-camofox-browser-setup) - redf0x1/camofox-browser, 0.9K combined, 5 listings, 465 stars, MIT, Anti-detection browser server wrapping the Camoufox engine
- [Remotion Video Toolkit - Programmatic React Video Setup](/hermes/skills/catalog/shreefentsar-remotion-video-toolkit-setup) - shreefentsar/remotion-video-toolkit, 0.8K combined, 1 listings, 25 stars, no LICENSE file, Programmatic React video, captions, and charts skill
- [Resume Intelligence - Evidence-Backed Resume Builder Setup](/hermes/skills/catalog/rahulbsw-resume-builder-setup) - rahulbsw/resume-builder, 0.8K combined, 1 listings, 3 stars, no LICENSE file, Evidence-backed resumes, job match reports, and interview prep

### New - December 15, 2026 Morning Sweep (16 publisher guides)
- [React Native Community Skills - Upgrade and Strict API Setup](/hermes/skills/catalog/react-native-community-skills-setup) - react-native-community/skills, 1.6K combined, 2 listings, 28 stars, MIT, React Native upgrade and Strict TypeScript API migration skills
- [CloudWeGo Eino Ext - Go LLM Framework Extensions Setup](/hermes/skills/catalog/cloudwego-eino-ext-setup) - cloudwego/eino-ext, 1.6K combined, 4 listings, 848 stars, Apache-2.0, Eino Go LLM framework component and agent skills
- [Railcode Skills - Apps, Managed Agents and Org Setup](/hermes/skills/catalog/railcode-hq-railcode-skills-setup) - railcode-hq/railcode-skills, 1.6K combined, 4 listings, 1 stars, no LICENSE file, Railcode apps, managed agents, org admin and migration skills
- [Blender Agent Studio - Blender 3D Workflow Setup](/hermes/skills/catalog/ifbars-blender-agent-studio-setup) - ifbars/blender-agent-studio, 1.6K combined, 13 listings, 146 stars, MIT, Blender plugin skills for editable .blend files and renders
- [Antdv Next Skills - Vue 3 Component Library Setup](/hermes/skills/catalog/antdv-next-skills-setup) - antdv-next/skills, 1.5K combined, 2 listings, 12 stars, MIT, Antdv Next Vue 3 and mobile component reference skills
- [DannyMac180 Skills - Agent Audit and Prompt Craft Setup](/hermes/skills/catalog/dannymac180-skills-setup) - dannymac180/skills, 1.5K combined, 21 listings, 1137 stars, MIT, Prompt and harness audits, workflow planning and writing skills
- [Sascha Skills - React, Design and Quality Checklists Setup](/hermes/skills/catalog/saschb2b-skills-setup) - saschb2b/skills, 1.4K combined, 27 listings, 23 stars, MIT, React, code quality, UX and game design checklists
- [Open Images for Free Use - Licensed Image Sourcing Setup](/hermes/skills/catalog/peter-duffy95-open-images-for-free-use-skill-setup) - peter-duffy95/open-images-for-free-use-skill, 1.4K combined, 1 listings, 0 stars, no LICENSE file, Pre-vetted, license-verified image sourcing
- [CAP Skills - SAP Cloud Application Programming Setup](/hermes/skills/catalog/capire-skills-setup) - capire/skills, 1.4K combined, 10 listings, 23 stars, Apache-2.0, SAP CAP development, upgrade and CDS review skills
- [AI Accounting Skills - Bookkeeping to Beancount Setup](/hermes/skills/catalog/cynco-labs-ai-accounting-skills-setup) - cynco-labs/ai-accounting-skills, 1.3K combined, 48 listings, 6 stars, MIT, Bookkeeping from bank statements to Beancount and Fava
- [Juparave Dotfiles - Flutter Riverpod Expert Setup](/hermes/skills/catalog/juparave-dotfiles-setup) - juparave/dotfiles, 1.3K combined, 7 listings, 1 stars, no LICENSE file, Flutter Riverpod expert guidance in a personal dotfiles repo
- [React Native Unistyles - v3 Styling and Migration Setup](/hermes/skills/catalog/jpudysz-react-native-unistyles-setup) - jpudysz/react-native-unistyles, 1.3K combined, 3 listings, 2985 stars, no LICENSE file, Unistyles v3 styling and v2 to v3 migration skills
- [Nelson - Royal Navy Operating Procedures Setup](/hermes/skills/catalog/aspegio-nelson-setup) - aspegio/nelson, 1.3K combined, 1 listings, 426 stars, MIT, Royal Navy style agent operating procedures
- [Maximem Synap SDK - Agent Memory Layer Setup](/hermes/skills/catalog/vaibhav0806-maximem-synap-sdk-setup) - vaibhav0806/maximem_synap_sdk, 1.3K combined, 2 listings, 0 stars, Apache-2.0, Maximem Synap memory layer SDK and synap skill
- [LeanSpec - Spec-Driven Development Setup](/hermes/skills/catalog/codervisor-leanspec-setup) - codervisor/leanspec, 1.3K combined, 10 listings, 305 stars, MIT, Spec-driven development with agent-browser and CI helpers
- [TomTom Skills - Architecture and Language Reference Setup](/hermes/skills/catalog/tomlord1122-tomtom-skill-setup) - tomlord1122/tomtom-skill, 1.2K combined, 96 listings, 0 stars, no LICENSE file, Go, TypeScript, Svelte, Electron and research skills

### New - December 14, 2026 Evening Sweep (23 publisher guides)
- [AVIZ Claude Skills Library - Media and Workflow Suite Setup](/hermes/skills/catalog/aviz85-claude-skills-library-setup) - aviz85/claude-skills-library, 4.4K combined, 36 listings, 53 stars, no LICENSE file, PDF, video, YouTube, WhatsApp and WordPress skills
- [lwlee2608 Agent Skills - Coding Workflow Suite Setup](/hermes/skills/catalog/lwlee2608-agent-skills-setup) - lwlee2608/agent-skills, 4.3K combined, 29 listings, 2 stars, MIT, PR, review, planning and handoff skills for coding agents
- [LearnPrompt Karpathy Skills - Agent Methods Suite Setup](/hermes/skills/catalog/learnprompt-andrej-karpathy-skills-setup) - learnprompt/andrej-karpathy-skills, 2.9K combined, 15 listings, 134 stars, MIT, 14 Karpathy work methods plus a router skill
- [p-severin Skills - Scraping and Engineering Suite Setup](/hermes/skills/catalog/p-severin-skills-setup) - p-severin/skills, 2.9K combined, 28 listings, 0 stars, MIT, Scrapy scraping, issue loops, hooks and skill authoring tools
- [OCI Agent Skills - Oracle Cloud Infrastructure Setup](/hermes/skills/catalog/acedergren-oci-agent-skills-setup) - acedergren/oci-agent-skills, 2.8K combined, 22 listings, 22 stars, MIT, Oracle Cloud compute, networking, IAM and FinOps
- [Todo Correct - Full-Stack App and Agent Tooling Setup](/hermes/skills/catalog/bilalmk-todo-correct-setup) - bilalmk/todo_correct, 2.4K combined, 26 listings, 1 stars, no LICENSE file, Playwright, FastAPI, Next.js, auth and MCP server skills
- [Aut Sci Write - Academic Research Workflow Setup](/hermes/skills/catalog/shzhao27208-aut-sci-write-setup) - shzhao27208/aut_sci_write, 2.2K combined, 10 listings, 308 stars, AGPL-3.0, Literature search, PDF extraction, Zotero and PPT skills
- [Omni Agent Skills - Analytics Semantic Layer Setup](/hermes/skills/catalog/exploreomni-omni-agent-skills-setup) - exploreomni/omni-agent-skills, 2.1K combined, 12 listings, 47 stars, NOASSERTION, Omni Analytics modeling, queries, embeds and AI eval
- [ScreensDesign MCP - Mobile App Research Skill Setup](/hermes/skills/catalog/screensdesign-com-screensdesign-agent-skill-setup) - screensdesign-com/screensdesign-agent-skill, 1.9K combined, 1 listings, 4 stars, MIT, Mobile app screens, flows, paywalls and App Store review research
- [Presentations Skills - Bold Minimal Deck Workflow Setup](/hermes/skills/catalog/aaronvanston-skills-presentations-setup) - aaronvanston/skills-presentations, 1.9K combined, 5 listings, 19 stars, MIT, Outline, content, design and pitch-deck skills
- [Ajianaz Skills Collection - Flutter and Svelte Suite Setup](/hermes/skills/catalog/ajianaz-skills-collection-setup) - ajianaz/skills-collection, 1.9K combined, 21 listings, 5 stars, NOASSERTION, Flutter, Svelte, API, DevOps and QA workflow skills
- [JWW Skills - Git, Handoff and Validation Workflow Setup](/hermes/skills/catalog/justin-jww-skills-setup) - justin/jww-skills, 1.9K combined, 9 listings, 0 stars, MIT, Git workflow, handoff, validation, Swift style and prose skills
- [Jdrhyne Agent Skills - Marketing and Ops Integrations Setup](/hermes/skills/catalog/jdrhyne-agent-skills-setup) - jdrhyne/agent-skills, 1.8K combined, 27 listings, 239 stars, MIT, GA4, GSC, Google Ads, Jira, Salesforce and planning skills
- [Atelier UI - Apple and Editorial Design Skills Setup](/hermes/skills/catalog/heyman333-atelier-ui-setup) - heyman333/atelier-ui, 1.8K combined, 3 listings, 44 stars, no LICENSE file, Apple UI, iOS glass and editorial design skills for agents
- [AG2 Skills - Multi-Agent Framework Developer Setup](/hermes/skills/catalog/ag2ai-ag2-skills-setup) - ag2ai/ag2-skills, 1.8K combined, 27 listings, 12 stars, Apache-2.0, AG2 framework skills for tools, networks, memory and eval
- [Stigg Skills - Pricing and Entitlements Setup](/hermes/skills/catalog/stiggio-skills-setup) - stiggio/skills, 1.8K combined, 14 listings, 2 stars, MIT, Pricing, entitlements and credits monetization skills for Stigg
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup) - abubakrchan/product-launch-motion, 1.7K combined, 3 listings, 619 stars, MIT, A Claude Code skill that renders launch videos from a URL
- [Wookstar Claude Plugins - Analytics and Dev Tooling Setup](/hermes/skills/catalog/henkisdabro-wookstar-claude-plugins-setup) - henkisdabro/wookstar-claude-plugins, 1.7K combined, 46 listings, 95 stars, NOASSERTION, GTM, GA4, Ads Scripts, FFmpeg and doc skills
- [Thienan Awesome AI Agent Skills - Laravel and Dev Setup](/hermes/skills/catalog/thienanblog-awesome-ai-agent-skills-setup) - thienanblog/awesome-ai-agent-skills, 1.7K combined, 20 listings, 69 stars, Apache-2.0, Laravel guidelines, Docker dev and project skills
- [Mmontes11 Skills - Knowledge Base and Contributions Setup](/hermes/skills/catalog/mmontes11-skills-setup) - mmontes11/skills, 1.7K combined, 9 listings, 1 stars, MIT, Kubeseal, Mermaid diagrams, knowledge-base and contribution skills
- [9Router Skills - AI Gateway and Model Routing Setup](/hermes/skills/catalog/decolua-9router-setup) - decolua/9router, 1.7K combined, 9 listings, 33448 stars, MIT, Chat, image, video, TTS, STT, embeddings and web fetch skills
- [GTM System - Outbound Sales Workflow Setup](/hermes/skills/catalog/lagrowthmachine-gtm-system-setup) - lagrowthmachine/gtm-system, 1.6K combined, 27 listings, 54 stars, MIT, Sales Navigator, campaigns, replies and ICP skills
- [Twill AI Skills - Cloud Coding Agent Setup](/hermes/skills/catalog/twillai-skills-setup) - twillai/skills, 1.6K combined, 2 listings, 9 stars, no LICENSE file, Twill Cloud Coding Agent API and Linux computer-use CLI skills

### New - December 14, 2026 Morning Sweep (18 publisher guides)
- [Bitrix Framework Skills - 1C-Bitrix D7 Setup](/hermes/skills/catalog/bitrix-framework-skills-setup) - bxmaximum/bitrix-framework-skills, 21.4K combined, 53 listings, 88 stars, MIT, 1C-Bitrix D7 framework skills covering ORM, modules, caching, iblocks, catalog, sale and Bitrix24.
- [XGENT Skills - Product and Engineering Workflow Setup](/hermes/skills/catalog/xgent-ai-skills-setup) - xgent-ai/skills, 12.4K combined, 83 listings, 1 stars, MIT, PRD, dev-plan, test-plan and delivery workflow skills for product and engineering teams.
- [Manifest Dev - Spec-Driven Agent Workflow Setup](/hermes/skills/catalog/manifest-dev-setup) - doodledood/manifest-dev, 9.4K combined, 55 listings, 80 stars, MIT, define, do and figure-out workflow skills for coding agents from specify to evidence.
- [Remit - Design Intent Verification Setup Guide](/hermes/skills/catalog/lvlup-remit-setup) - lvlup-sw/remit, 7.6K combined, 41 listings, 19 stars, Apache-2.0, surface open behavioral choices before build and verify the delivered Git revision.
- [Roblox AI Skills - 18 Game Development Skills Setup](/hermes/skills/catalog/syphodev-roblox-ai-skills-setup) - syphodev-yt/roblox-ai-skills, 6.0K combined, 18 listings, 348 stars, NOASSERTION, 18 Roblox game development skills: Luau code, UI, maps, 3D models, VFX, SFX and cutscenes.
- [Wkentaro Agent Skills - GitHub and Review Workflow Setup](/hermes/skills/catalog/wkentaro-agent-skills-setup) - wkentaro/agent-skills, 5.8K combined, 46 listings, 1 stars, no LICENSE file, recommit, review-fix, GitHub labels and session workflow skills for coding agents.
- [Git Gouda - Git Repository Setup and Policy Skills](/hermes/skills/catalog/git-gouda-setup) - paulnsorensen/git-gouda, 5.8K combined, 19 listings, 0 stars, MIT, Git repository setup, protection, maintenance and GitHub policy skills.
- [Claude Animation Skills - 16 Motion Styles Setup](/hermes/skills/catalog/claude-animation-skills-setup) - artemnovitckii/claude-animation-skills, 5.7K combined, 12 listings, 2701 stars, MIT, 16 coding-agent skills that render vertical animations in PS2, Sims, Roblox, Vox and other styles without footage.
- [Desplega AI Toolbox - Agent Workflow Toolkit Setup](/hermes/skills/catalog/desplega-ai-toolbox-setup) - desplega-ai/ai-toolbox, 5.5K combined, 36 listings, 38 stars, no LICENSE file, agent workflow tools for research, planning, TDD and verification, each a standalone subdirectory.
- [AI Marketing Skills - Growth, SEO and Content Ops Setup](/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup) - ericosiu/ai-marketing-skills, 4.9K combined, 53 listings, 3944 stars, MIT, growth experiments, sales pipeline, content ops, outbound, SEO and finance automation skills.
- [Testomatio Skills - Test Management and QA Setup](/hermes/skills/catalog/testomatio-skills-setup) - testomatio/skills, 4.8K combined, 58 listings, 23 stars, no LICENSE file, test management, test design, automation review and QA workflow skills for Testomat.io.
- [PaddleOCR Skills - Document OCR and Parsing Setup](/hermes/skills/catalog/paddleocr-skills-setup) - aidenwu0209/paddleocr-skills, 4.5K combined, 6 listings, 36 stars, Apache-2.0, PaddleOCR text recognition and document parsing skills.
- [Fabricioctelles Skills - Agent Skills Collection Setup](/hermes/skills/catalog/fabricioctelles-skills-setup) - fabricioctelles/skills, 4.3K combined, 29 listings, 160 stars, Apache-2.0, reusable agent skill modules covering knowledge format, design validation and localization.
- [RouterOS Skills - MikroTik Network Administration Setup](/hermes/skills/catalog/routeros-skills-setup) - wiresage/routeros-skills, 3.8K combined, 35 listings, 15 stars, MIT, MikroTik RouterOS troubleshooting, firewall, routing, wireless and VPN skills.
- [Lateral Thinking - Creative Ideation Skills Setup](/hermes/skills/catalog/lateral-thinking-setup) - danium/lateral-thinking, 3.6K combined, 10 listings, 343 stars, MIT, eight lateral thinking techniques plus a router to move a stuck agent past the obvious answer.
- [LGPD Skills - Brazil Privacy Compliance Setup](/hermes/skills/catalog/lgpd-skills-setup) - goul4rt/lgpd-skills, 3.2K combined, 19 listings, 367 stars, MIT, Brazilian LGPD, ANPD and ECA Digital privacy audit and governance skills.
- [Design Skills - Brand Strategy and Creative Direction Setup](/hermes/skills/catalog/zstvns-design-skills-setup) - zstvns/design-skills, 2.8K combined, 11 listings, 85 stars, MIT, brand audit, strategy, creative direction, logo and design-system skills.
- [Self Media Content Workflow - Content Ops Setup](/hermes/skills/catalog/self-media-content-workflow-setup) - yanhua1010/self-media-content-workflow, 2.4K combined, 10 listings, 777 stars, MIT, social content briefs, trend research, platform-native copy and short video for Xiaohongshu, WeChat, X and YouTube.

### New - December 13, 2026 Evening Sweep (15 publisher guides)
- [Clueso Skills - Product Video Workflows Setup](/hermes/skills/catalog/clueso-ai-skills-setup) - clueso-ai/skills, 10.3K combined, 90 listings, 32 stars, Apache-2.0, screen recordings and briefs turned into demos, training videos and help clips through the Clueso MCP.
- [Higgsfield Skills - AI Film Production Setup](/hermes/skills/catalog/mojomast-open-higgsfield-skills-setup) - mojomast/open-higgsfield-skills, 8.0K combined, 32 listings, 171 stars, NOASSERTION, open-weights ComfyUI film production: shot planning, VFX, lip sync, 3D and LoRA as agent skills.
- [Travel Hacking Toolkit - Award Travel Setup](/hermes/skills/catalog/borski-travel-hacking-toolkit-setup) - borski/travel-hacking-toolkit, 4.8K combined, 54 listings, 1112 stars, MIT, award flights, points valuations, transfer partners and trip planning with keyless MCP servers.
- [PaperSpine - Academic Paper Workflow Setup](/hermes/skills/catalog/wubing2023-paperspine-setup) - wubing2023/paperspine, 4.4K combined, 14 listings, 6582 stars, MIT, LaTeX paper writing, audit, rewrite and citation workflows around the PaperSpine manager.
- [Unity Claude Skills - Game Development Setup](/hermes/skills/catalog/nice-wolf-studio-unity-claude-skills-setup) - nice-wolf-studio/unity-claude-skills, 3.5K combined, 37 listings, 41 stars, MIT, 37 Unity engine skills covering gameplay, physics, graphics, testing and performance.
- [Browser Extension Skills - Build and Publish Setup](/hermes/skills/catalog/quangpl-browser-extension-skills-setup) - quangpl/browser-extension-skills, 2.8K combined, 12 listings, 67 stars, MIT, Chrome extension skills from manifest and UI through test, review and store publishing.
- [Nature Paper Skills - Manuscript Workflow Setup](/hermes/skills/catalog/boom5426-nature-paper-skills-setup) - boom5426/nature-paper-skills, 2.5K combined, 28 listings, 728 stars, MIT, journal manuscript workflow: figures, writing, citation checks and reviewer rebuttals for Nature Portfolio.
- [Design Team Skills - Creative Roles Setup](/hermes/skills/catalog/pablostanley-designteam-app-setup) - pablostanley/designteam-app, 2.3K combined, 17 listings, 21 stars, no LICENSE file, 16 specialist design roles plus a team orchestrator for print, UX, brand and copy work.
- [Quality Engineering Skills - ISO and FMEA Setup](/hermes/skills/catalog/rbraga01-quality-engineering-skills-setup) - rbraga01/quality-engineering-skills, 2.2K combined, 31 listings, 69 stars, MIT, ISO 9001 and IATF 16949 audits, FMEA, SPC, 8D and APQP for quality engineering.
- [Krea AI Skills - Image and Video Generation Setup](/hermes/skills/catalog/krea-ai-skills-setup) - krea-ai/skills, 1.9K combined, 10 listings, 30 stars, MIT, Krea image, video and motion generation skills plus paid-social and faceless video workflows.
- [Semrush SEO Skills - Setup Guide](/hermes/skills/catalog/semrush-skills-setup) - semrush/skills, 1.5K combined, 9 listings, 18 stars, Apache-2.0, eight SEO playbooks for the Semrush MCP server covering audit, keywords, links and schema.
- [Google Tag Manager Automation - Setup Guide](/hermes/skills/catalog/aimonk2025-google-tag-manager-automation-setup) - aimonk2025/google-tag-manager-automation, 1.2K combined, 11 listings, 9 stars, no LICENSE file, Google Tag Manager setup, audit, testing and reporting skills for marketing data.
- [Etherscan Skills - Blockchain Data Setup](/hermes/skills/catalog/etherscan-skills-setup) - etherscan/skills, 0.7K combined, 4 listings, 89 stars, MIT, Etherscan API workflows for contract review, transaction debugging and flow analysis.
- [Allure Skills - Test Reporting Setup Guide](/hermes/skills/catalog/allure-framework-skills-setup) - allure-framework/skills, 0.6K combined, 5 listings, 1 stars, Apache-2.0, Allure test reporting configuration and agent-mode workflows for test teams.
- [Qiaomu SEO - Search Optimization Skill Setup](/hermes/skills/catalog/joeseesun-qiaomu-seo-setup) - joeseesun/qiaomu-seo, 0.5K combined, 1 listings, 487 stars, MIT, a Chinese-language SEO audit and optimization skill for search and content work.

### New - December 13, 2026 Morning Sweep (12 publisher guides)
- [HKUSTDial Supervisor Skills - Setup Guide](/hermes/skills/catalog/hkustdial-supervisor-skills-setup) - hkustdial/supervisor-skills, 11.7K combined, 12 listings, 14772 stars, NOASSERTION, a decade-of-advising research lifecycle suite: idea evaluation, literature research, paper drafting, figure design, pre-submission review and rebuttal for academic papers.
- [TypeScript Style Guide Skills - Setup Guide](/hermes/skills/catalog/mkosir-typescript-style-guide-setup) - mkosir/typescript-style-guide, 9.0K combined, 10 listings, 790 stars, MIT, concise TypeScript conventions as agent skills: discriminated unions, variables, naming and the style guide, for consistent maintainable code.
- [Prowler AI Skills - Cloud Security Dev Suite Setup](/hermes/skills/catalog/prowler-cloud-prowler-setup) - prowler-cloud/prowler, 6.4K combined, 40 listings, 15442 stars, Apache-2.0, the AI dev skills shipped inside Prowler's cloud security monorepo: generic web-dev playbooks (zod, zustand, react, tailwind, typescript) plus Prowler API, UI, PR and CI conventions.
- [E-Commerce Video Skills - Product Video Setup](/hermes/skills/catalog/iart-ai-ecommerce-video-skills-setup) - iart-ai/ecommerce-video-skills, 5.7K combined, 3 listings, 20 stars, MIT, generate product and e-commerce video from screenshots and image folders: demos, sale promos and photo slideshows as motion-graphics skills.
- [Fintech Algorithms - Quantitative Finance Library Setup](/hermes/skills/catalog/islambaraka90-fintech-algorithms-library-setup) - islambaraka90/fintech-algorithms-library, 3.1K combined, 1 listings, 5 stars, MIT, hundreds of zero-dependency TypeScript implementations of market-data, statistics, technical indicators, chart patterns and portfolio math as one agent skill.
- [Cangjie Skill - Content Distillation Setup Guide](/hermes/skills/catalog/kangarooking-cangjie-skill-setup) - kangarooking/cangjie-skill, 2.5K combined, 22 listings, 13739 stars, MIT, a Chinese-origin content distiller that turns books, long videos and podcasts into executable Agent Skills through a seven-stage extraction pipeline.
- [Google ADK Python - Agent Development Kit Setup](/hermes/skills/catalog/google-adk-python-setup) - google/adk-python, 2.2K combined, 18 listings, 22642 stars, Apache-2.0, Google's official Agent Development Kit skills: building, evaluating and deploying AI agents in Python with ADK tooling and samples.
- [Svelte Skills - Svelte 5 and SvelteKit Setup](/hermes/skills/catalog/full-stack-skills-svelte-skills-setup) - full-stack-skills/svelte-skills, 2.0K combined, 21 listings, 6 stars, Apache-2.0, Svelte 5 and SvelteKit skills for coding agents: runes, template syntax, legacy APIs and framework conventions.
- [Animate UI - Animated Components Setup](/hermes/skills/catalog/imskyleen-animate-ui-setup) - imskyleen/animate-ui, 1.9K combined, 1 listings, 5354 stars, NOASSERTION, animated React component distribution built on React, TypeScript, Tailwind, Motion and the shadcn CLI, packaged as one installable design skill.
- [bee - Backlog CLI Setup Guide](/hermes/skills/catalog/nulab-bee-setup) - nulab/bee, 1.7K combined, 2 listings, 106 stars, MIT, skills for bee, Nulab's command-line client for Backlog: project views, issue management and Backlog notation.
- [Claude Product Management Skills - Setup Guide](/hermes/skills/catalog/pratikshadake-claude-product-management-skills-setup) - pratikshadake/claude-product-management-skills, 1.2K combined, 15 listings, 37 stars, MIT, product-management skills for Claude Code: product thinking, discovery, prioritization, PRD critique and launch-readiness decisions.
- [Apify mcpc - Universal MCP CLI Client Setup](/hermes/skills/catalog/apify-mcpc-setup) - apify/mcpc, 1.1K combined, 2 listings, 1133 stars, Apache-2.0, Apify's universal MCP CLI client: call tools, resources, prompts and skills across stdio and streamable HTTP, with OAuth 2.1 and a proxy for sandboxes.

### New - December 12, 2026 Evening Sweep (16 publisher guides)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup) - athola/claude-night-market, 11.5K combined, 96 listings, 358 stars, MIT, Claude Night Market is a plugin marketplace for Claude Code: you install only the plugins you need to run git workflows, code review, spec-driven development, and autonomous agents from inside a Claude Code session.
- [Microsoft SQL Skills - Azure Database Agent Setup](/hermes/skills/catalog/microsoft-microsoft-sql-setup) - microsoft/microsoft-sql, 7.7K combined, 95 listings, 81 stars, NOASSERTION, microsoft-sql is the installable marketplace for the Microsoft SQL product team's agent plugins, which package focused guidance and references for supported agent hosts.
- [Dogfooded Skills - Agent Skill Library Setup](/hermes/skills/catalog/fellowship-dev-dogfooded-skills-setup) - fellowship-dev/dogfooded-skills, 7.3K combined, 61 listings, 3 stars, no LICENSE file, dogfooded-skills is a cross-platform agent skill library compatible with 41+ agents via the Vercel `npx skills` ecosystem, built and battle-tested internally at fellowship-dev.
- [Bitwarden AI Plugins - Security Review Suite Setup](/hermes/skills/catalog/bitwarden-ai-plugins-setup) - bitwarden/ai-plugins, 4.2K combined, 96 listings, 167 stars, NOASSERTION, bitwarden/ai-plugins is Bitwarden's curated marketplace of plugins for AI-assisted development at Bitwarden, distributed for use with Claude Code.
- [Scrapfly Skills - Web Scraping Suite Setup](/hermes/skills/catalog/scrapfly-skills-setup) - scrapfly/skills, 4.0K combined, 12 listings, 5 stars, MIT, Scrapfly ships agent skills for web scraping, extraction, screenshots, crawling, browser automation, the `scrapfly` CLI, and the Scrapfly MCP toolset.
- [Steel Skills - Cloud Browser Agent Setup](/hermes/skills/catalog/steel-dev-skills-setup) - steel-dev/skills, 3.0K combined, 5 listings, 5 stars, no LICENSE file, steel-dev/skills is the official skill suite for Steel cloud browsers, a live browser you drive through the Steel CLI.
- [Stellar Dev Skill - Stellar Blockchain Development Setup](/hermes/skills/catalog/stellar-stellar-dev-skill-setup) - stellar/stellar-dev-skill, 3.0K combined, 10 listings, 61 stars, Apache-2.0, stellar/stellar-dev-skill is the Stellar Development Foundation's AI skill bundle for modern Stellar development.
- [litellm-skills - LiteLLM Proxy Management Setup](/hermes/skills/catalog/berriai-litellm-skills-setup) - berriai/litellm-skills, 2.8K combined, 22 listings, 115 stars, MIT, litellm-skills ships Agent Skills for managing live LiteLLM proxy deployments.
- [UiPath Skills - RPA and Agent Automation Setup](/hermes/skills/catalog/uipath-skills-setup) - uipath/skills, 2.3K combined, 51 listings, 192 stars, Apache-2.0, uipath/skills gives AI coding agents the domain knowledge to build, run, test and deploy UiPath automations and agents from a development environment.
- [Contentstack Agent Skills - Headless CMS Setup](/hermes/skills/catalog/contentstack-contentstack-agent-skills-setup) - contentstack/contentstack-agent-skills, 2.1K combined, 36 listings, 7 stars, MIT, contentstack/contentstack-agent-skills is Contentstack's official bundle of agent skills for AI coding tools.
- [Neon AI Development Toolkit - Rules Setup](/hermes/skills/catalog/neondatabase-ai-rules-setup) - neondatabase/ai-rules, 2.1K combined, 6 listings, 86 stars, MIT, neondatabase/ai-rules is the Neon AI Development Toolkit: a Claude Code plugin with guided skills, portable `.mdc` context rules, and MCP server integration for building with Neon Postgres.
- [Hostinger MCP - Web Hosting and VPS Operations Setup](/hermes/skills/catalog/hostinger-mcp-setup) - hostinger/mcp, 1.4K combined, 14 listings, 182 stars, MIT, hostinger/mcp is a Model Context Protocol server for the Hostinger API, published as @hostinger/mcp.
- [Biome Skills - Toolchain Contributor Setup](/hermes/skills/catalog/biomejs-biome-setup) - biomejs/biome, 1.4K combined, 16 listings, 26434 stars, Apache-2.0, biomejs/biome is the repository for Biome, a formatter and linter toolchain for web projects.
- [Oxylabs Agent Skills - Web Scraping Suite Setup](/hermes/skills/catalog/oxylabs-agent-skills-setup) - oxylabs/agent-skills, 1.3K combined, 12 listings, 865 stars, MIT, Oxylabs ships official agent skills for five of its products: Proxies, Agent Browser, Web Unblocker, Video Data, and Web Scraper API.
- [AG-UI Skills - Agent-User Interaction Protocol Setup](/hermes/skills/catalog/ag-ui-protocol-ag-ui-setup) - ag-ui-protocol/ag-ui, 0.6K combined, 23 listings, 22869 stars, MIT, ag-ui-protocol/ag-ui is the home of AG-UI, the open event-based protocol that standardizes how AI agents connect to user-facing applications.
- [WebMCP Tools Skills - Agent-Ready Web Setup](/hermes/skills/catalog/googlechromelabs-webmcp-tools-setup) - googlechromelabs/webmcp-tools, 0.4K combined, 3 listings, 829 stars, Apache-2.0, webmcp-tools is Google Chrome Labs' collection of developer utilities and demos supporting the WebMCP API, which lets a web page expose structured tools to in-browser AI agents.

### New - December 12, 2026 Morning Sweep (14 publisher guides)
- [testbud Skills - Agent Harness Testing Setup](/hermes/skills/catalog/zernie-testbud-setup) - zernie/testbud, 18.4K combined, 38 listings, 18 stars, MIT, a CLI that grades and tests an agent harness, checking CLAUDE.md and AGENTS.md rules, skills, hooks and subagents, then proving they work, like ESLint for agent configuration.
- [SEO Skills - Search Console, Audit and AI Visibility Setup](/hermes/skills/catalog/iannuttall-seo-skills-setup) - iannuttall/seo-skills, 13.4K combined, 7 listings, 0 stars, Apache-2.0, the SEO jobs people ask agents to do most, as individually installable skills for Search Console analysis, keyword research, internal links, AI search visibility and technical audits.
- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/soyenriquerocha-claude-seo-ai-setup) - soyenriquerocha/claude-seo-ai, 7.5K combined, 34 listings, 90 stars, MIT, a GEO and AEO audit toolkit of 34 skills: five command skills and 29 SEO modules, persisted audits, two scores that are never blended and an opt-in fixer.
- [AIBlueprint Skills - Claude Code Configuration Setup](/hermes/skills/catalog/melvynx-aiblueprint-setup) - melvynx/aiblueprint, 2.9K combined, 42 listings, 269 stars, no LICENSE file, a Claude Code and Codex configuration kit: a skill manager, project presets, security hooks, statusline and shell shortcuts that keep agent setup consistent.
- [Langfuse Skills - Repository Maintenance Setup](/hermes/skills/catalog/langfuse-langfuse-setup) - langfuse/langfuse, 2.7K combined, 42 listings, 38,520 stars, NOASSERTION, the Langfuse repository skills for its own engineers: backend guidelines, ClickHouse rules, Turborepo and pnpm maintenance, Datadog debugging and code review.
- [e2e Skills - Agentic End-to-End Testing Setup](/hermes/skills/catalog/e2e-inc-e2e-setup) - e2e-inc/e2e, 2.6K combined, 6 listings, 15,056 stars, Apache-2.0, agentic end-to-end testing: a framework skill for web, mobile and desktop flows, a migration path to e2e and verification-skill authoring.
- [Open Computer Use - Codex Alternative Setup Guide](/hermes/skills/catalog/ifuryst-open-computer-use-setup) - ifuryst/open-computer-use, 2.5K combined, 1 listings, 3,231 stars, MIT, an open-source Computer Use backend that lets an agent drive a desktop through MCP, with a Codex-style CLI workflow.
- [uinaf Agent Skills - Per-Repository Setup](/hermes/skills/catalog/uinaf-agent-skills-setup) - uinaf/agent-skills, 2.2K combined, 23 listings, 0 stars, MIT, per-repository agent setup: GitHub, Vite and React rules, docs, agent-readiness checks, review passes and release pipelines.
- [Fugazi QA Skills - Test Automation Setup](/hermes/skills/catalog/fugazi-test-automation-skills-agents-setup) - fugazi/test-automation-skills-agents, 1.8K combined, 13 listings, 278 stars, MIT, a tool-agnostic QA library: Playwright, Selenium, API and accessibility testing skills plus specialized QA agents.
- [ACE Studio Agent Skills - AI Music Studio Setup](/hermes/skills/catalog/beatmagic-acestudio-agent-plugin-setup) - beatmagic/acestudio_agent_plugin, 1.5K combined, 4 listings, 7 stars, MIT, ACE Studio skills for an AI music studio: feature tour, setup, workflows and audio-plugin guidance.
- [mcp2cli - MCP, OpenAPI and GraphQL CLI Setup](/hermes/skills/catalog/knowsuchagency-mcp2cli-setup) - knowsuchagency/mcp2cli, 1.5K combined, 1 listings, 2,453 stars, MIT, one CLI that turns an MCP server, OpenAPI spec or GraphQL endpoint into command-line tools an agent can call.
- [Maton API Gateway Skill - Managed Auth Setup](/hermes/skills/catalog/maton-ai-api-gateway-skill-setup) - maton-ai/api-gateway-skill, 1.4K combined, 1 listings, 36 stars, MIT, a managed API gateway skill that gives agents authenticated access to third-party APIs through hosted connections.
- [New API Skills - AI Gateway Management Setup](/hermes/skills/catalog/quantumnous-skills-setup) - quantumnous/skills, 1.3K combined, 2 listings, 105 stars, MIT, New API gateway administration: channels, model routing and plugin development for a self-hosted AI gateway.
- [Browser Control - Local Browser Driver Setup](/hermes/skills/catalog/anomalyco-browser-control-setup) - anomalyco/browser-control, 1.1K combined, 3 listings, 497 stars, MIT, a local browser driver for agents: a CLI and MCP client with a browser extension, now archived in favour of the successor project.

### New - December 11, 2026 Evening Sweep (14 publisher guides)
- [Superpowers ZH - Chinese AI Coding Skills Setup](/hermes/skills/catalog/jnmetacode-superpowers-zh-setup) - jnmetacode/superpowers-zh, 21.7K combined, 21 listings, 8,705 stars, MIT, a Chinese-localized superpowers suite where brainstorming, planning, TDD, code review, worktree and subagent orchestration all run in Chinese or English.
- [Watch Skill - Video Evidence and Verification Setup](/hermes/skills/catalog/oxbshw-watch-skill-setup) - oxbshw/watch-skill, 11.0K combined, 10 listings, 660 stars, MIT, video watching for agents: transcript-aware review, evidence extraction, structure analysis and a memory loop over everything already watched.
- [jwh3times Skills - PR and Session Workflow Setup](/hermes/skills/catalog/jwh3times-skills-setup) - jwh3times/skills, 10.2K combined, 13 listings, 1 stars, MIT, session bookkeeping skills: docs updates, handoff, end-session, next-task selection, PR opening and CI triage.
- [Bklit UI - React Charts Skill Suite Setup](/hermes/skills/catalog/bklit-bklit-ui-setup) - bklit/bklit-ui, 10.1K combined, 16 listings, 2,141 stars, MIT, chart and UI craft skills: bklit-ui charts, a playground, llms.txt wiki generation, PR opening and design review.
- [Superlog Skills - OpenTelemetry Instrumentation Setup](/hermes/skills/catalog/superloglabs-skills-setup) - superloglabs/skills, 4.4K combined, 12 listings, 13 stars, Apache-2.0, OpenTelemetry instrumentation styles per stack, from Next.js and FastAPI to Flask, Expo and Supabase Edge, plus onboarding and debugging.
- [Payload Skills - Headless CMS and Next.js Setup](/hermes/skills/catalog/payloadcms-payload-setup) - payloadcms/payload, 4.3K combined, 10 listings, 46,230 stars, MIT, Payload CMS repository skills for translations, dependency audits, CI flake triage and UI review inside a Next.js monorepo.
- [Venice AI Skills - API Integration Setup](/hermes/skills/catalog/veniceai-skills-setup) - veniceai/skills, 3.7K combined, 29 listings, 187 stars, MIT, Venice AI API coverage across models, chat, images, audio, embeddings, keys, billing and crypto RPC.
- [PinMe Skills - One-Command Frontend Deploy Setup](/hermes/skills/catalog/glitternetwork-pinme-setup) - glitternetwork/pinme, 3.1K combined, 8 listings, 3,764 stars, MIT, PinMe deployment and sharing: auth, share links, email, LLM endpoints and storage on a static hosting network.
- [AgentDesk - Agent-Ready Workstation Setup](/hermes/skills/catalog/arthurzakirov-agentdesk-setup) - arthurzakirov/agentdesk, 3.1K combined, 21 listings, 1 stars, MIT, a personal agent desk of per-device setup recipes, browser automation on WSL2 and macOS, and task and voice delegation.
- [oRPC Skills - Typesafe API Setup](/hermes/skills/catalog/middleapi-orpc-setup) - middleapi/orpc, 2.0K combined, 4 listings, 5,825 stars, MIT, oRPC TypeScript RPC contracts: contract-first services, OpenAPI output and a v1 to v2 migration path.
- [Storybook React Native - Story Authoring and Setup](/hermes/skills/catalog/storybookjs-react-native-setup) - storybookjs/react-native, 1.7K combined, 5 listings, 1,332 stars, MIT, Storybook for React Native: setup across Expo and the CLI, story authoring and supported version upgrades.
- [GEO Skills - AI Visibility Audit and Fix Suite Setup](/hermes/skills/catalog/cognitic-labs-geoskills-setup) - cognitic-labs/geoskills, 1.4K combined, 8 listings, 36 stars, Apache-2.0, generative engine optimization in practice: llms.txt, schema and content fixes, ranking monitors and Bing AI analytics.
- [Agents Best Practices - Harness Design Skill Setup](/hermes/skills/catalog/denissergeevitch-agents-best-practices-setup) - denissergeevitch/agents-best-practices, 1.2K combined, 1 listings, 2,459 stars, MIT, a single distilled skill of agent engineering best practices.
- [Crawl4AI Skill - Web Crawling and Scraping Setup](/hermes/skills/catalog/lancelin111-crawl4ai-skill-setup) - lancelin111/crawl4ai-skill, 1.0K combined, 1 listings, 17 stars, MIT, Crawl4AI-powered web crawling and scraping for agents.

### New - December 11, 2026 Morning Sweep (20 publisher guides)
- [Marimo Pair - Notebook Agent Skill Setup](/hermes/skills/catalog/marimo-team-marimo-pair-setup) - marimo-team/marimo-pair, 21.1K combined, 2 listings, 440 stars, Apache-2.0, reactive Python notebooks that coding agents drive through the marimo Pair CLI or MCP, with a retro review variant.
- [Worktrunk - Git Worktree Management Skill Setup](/hermes/skills/catalog/max-sixty-worktrunk-setup) - max-sixty/worktrunk, 7.2K combined, 4 listings, 13,013 stars, Apache-2.0, Git worktree management for running dozens of agents in parallel, with hooks, LLM commit messages and merge workflows.
- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup) - vtmocanu/skills, 5.4K combined, 28 listings, 3 stars, MIT, an agent-team orchestrator plus a ten-skill PRD lifecycle for Claude Code, Codex and OpenCode.
- [Hummingbot Skills - Market-Making and Arbitrage Setup](/hermes/skills/catalog/hummingbot-skills-setup) - hummingbot/skills, 3.8K combined, 15 listings, 37 stars, no LICENSE file, crypto market-making, arbitrage and cross-exchange bot skills that drive Hummingbot infrastructure.
- [Pete K Agent Skills - UI Development and Tuning Setup](/hermes/skills/catalog/petekp-agent-skills-setup) - petekp/agent-skills, 3.6K combined, 54 listings, 10 stars, no LICENSE file, typography, macOS app design, UI review and parameter-tuning skills for coding agents.
- [Sealos Skills - Kubernetes Cloud OS Deployment Setup](/hermes/skills/catalog/sealos-skills-setup) - labring/sealos-skills, 3.5K combined, 10 listings, 86 stars, no LICENSE file, a Kubernetes cloud OS suite for deploying apps, databases and object storage on Sealos Cloud.
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup) - alexgreensh/token-optimizer, 3.0K combined, 6 listings, 3,308 stars, NOASSERTION license, token-cost auditing and context optimization for Claude Code, Codex, OpenCode and other agents.
- [Smux - tmux Setup for AI Agent Terminal Automation](/hermes/skills/catalog/shawnpana-smux-setup) - shawnpana/smux, 3.0K combined, 1 listings, 1,528 stars, MIT, a tmux setup with Option-key bindings, cross-pane agent messaging and pane reopening.
- [Materialize Agent Skills - Streaming SQL Setup](/hermes/skills/catalog/materializeinc-agent-skills-setup) - MaterializeInc/agent-skills, 2.5K combined, 18 listings, 3 stars, NOASSERTION license, Materialize streaming SQL documentation and deployment skills for a real-time analytics database.
- [Composio OpenCode Skills - Setup Guide](/hermes/skills/catalog/composio-opencode-skills-setup) - composio-community/opencode-skills, 2.4K combined, 27 listings, 19 stars, no LICENSE file, 27 OpenCode instruction bundles across development, planning, cloud, business and creative media.
- [Codex Plugin for Claude Code - Setup Guide](/hermes/skills/catalog/openai-codex-plugin-cc-setup) - openai/codex-plugin-cc, 2.3K combined, 3 listings, 35,862 stars, Apache-2.0, a Claude Code plugin that runs Codex reviews and delegated tasks through the local Codex CLI.
- [PinguApps Skills - PR and Linear Delivery Loop Setup](/hermes/skills/catalog/pinguapps-skills-setup) - pinguapps/skills, 2.0K combined, 13 listings, 0 stars, MIT, a PR and Linear task delivery loop with a shared multi-model review policy and manual testing.
- [OpenRig - Multi-Agent Rig Orchestration Setup](/hermes/skills/catalog/mvschwarz-openrig-setup) - mvschwarz/openrig, 2.0K combined, 38 listings, 9,078 stars, Apache-2.0, define and run a persistent network of Claude Code, Codex and Pi agents from YAML specs.
- [DX CLI - Developer Experience Platform Skill Setup](/hermes/skills/catalog/get-dx-cli-setup) - get-dx/cli, 1.7K combined, 1 listings, 10 stars, no LICENSE file, the DX platform software catalog, scorecards, snapshots and engineering productivity data.
- [VGV AI Flutter Plugin - Flutter and Dart Skills Setup](/hermes/skills/catalog/vgv-ai-flutter-plugin-setup) - verygoodopensource/vgv-ai-flutter-plugin, 1.7K combined, 29 listings, 187 stars, MIT, Very Good Ventures best-practice Flutter and Dart skills packaged as a Claude Code plugin.
- [OpportunityOS - Job and Apartment Workflow Setup](/hermes/skills/catalog/arthurzakirov-opportunityos-setup) - arthurzakirov/opportunityos, 1.6K combined, 10 listings, 0 stars, MIT, application and registration workflows that separate agent-safe preparation from human-only steps.
- [Snyk Studio Recipes - Security Fix Skills Setup](/hermes/skills/catalog/snyk-studio-recipes-setup) - snyk/studio-recipes, 1.5K combined, 9 listings, 74 stars, Apache-2.0, Snyk scanning, remediation and governance recipes embedded in AI coding assistants.
- [MattBX shadcn Skills - Discovery and Review Setup](/hermes/skills/catalog/mattbx-shadcn-skills-setup) - mattbx/shadcn-skills, 1.5K combined, 2 listings, 26 stars, MIT, shadcn/ui component discovery and review skills for coding agents.
- [Libraries.dev - UI Effects and On-Device Models Setup](/hermes/skills/catalog/jakubantalik-libraries-dev-setup) - jakubantalik/libraries.dev, 1.4K combined, 1 listings, 5,428 stars, MIT, animated UI effect recipes and on-device model guides for coding agents.
- [vLLM Skills - Deployment and Benchmarking Setup](/hermes/skills/catalog/vllm-project-vllm-skills-setup) - vllm-project/vllm-skills, 1.3K combined, 6 listings, 107 stars, Apache-2.0, deploy and benchmark vLLM inference endpoints with Docker, Kubernetes or the OpenAI-compatible API.

### New - December 10, 2026 Evening Sweep (6 publisher guides)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup) - alleneubank/claude-code, 16.1K combined, 40 listings, 49 stars, Apache-2.0, a per-language best-practices suite (TypeScript, React, Python, Go, Zig and more) plus commands and four subagents for Claude Code.
- [Ads Skills - Meta, Google and Multi-Platform Ad Ops Setup](/hermes/skills/catalog/adkit-ads-skills-setup) - adkit/ads-skills, 2.6K combined, 12 listings, 52 stars, MIT, strategy playbooks and AdKit MCP connector skills to plan, draft and run ads on eight platforms, draft first.
- [DonnFelker Plugin Marketplace - Dev Workflow Skills Setup](/hermes/skills/catalog/donnfelker-plugin-marketplace-setup) - donnfelker/donnfelker-plugin-marketplace, 2.5K combined, 10 listings, 4 stars, MIT, dev-productivity skills for codebase analysis, session recall and release notes, one plugin per skill.
- [Magic UI - Animated React Component Skill Setup](/hermes/skills/catalog/magicuidesign-magicui-setup) - magicuidesign/magicui, 2.0K combined, 1 listings, 24,158 stars, MIT, adds and customizes Magic UI animated React components through the shadcn @magicui registry.
- [WhatsApp Cloud API - Messaging Integration Skill Setup](/hermes/skills/catalog/bellopushon-whatsapp-cloud-api-setup) - bellopushon/whatsapp-cloud-api, 0.8K combined, 1 listings, 15 stars, MIT, a complete WhatsApp Cloud API reference skill for messages, webhooks, templates and media.
- [SwiftUI Skills - Apple Xcode Guidance for Agents Setup](/hermes/skills/catalog/ameyalambat-swiftui-skills-setup) - ameyalambat/swiftui-skills, 0.8K combined, 1 listings, 127 stars, MIT, Apple-authored SwiftUI and platform guidance extracted from Xcode to cut agent hallucinations.

### New - December 10, 2026 Morning Sweep (15 publisher guides)
- [Storybook Skills - Component Docs and UI Review Setup](/hermes/skills/catalog/storybookjs-skills-setup) - storybookjs/skills, 19.8K combined, 7 listings, 5 stars, no LICENSE file, official Storybook skills for setup, upgrades, stories, component docs, rendered UI review and story tests.
- [OpenAlgo Indicator Skills - Trading Analysis Setup](/hermes/skills/catalog/marketcalls-openalgo-indicator-skills-setup) - marketcalls/openalgo-indicator-skills, 4.7K combined, 7 listings, 23 stars, no LICENSE file, seven skills for OpenAlgo indicator authoring, Plotly charting, scanners, Dash dashboards and live WebSocket feeds.
- [dancorreia-swe Skills - Autonomous PR Workflow Setup](/hermes/skills/catalog/dancorreia-swe-skills-setup) - dancorreia-swe/skills, 4.5K combined, 13 listings, 3 stars, no LICENSE file, autonomous ticket-to-PR workflow skills for Claude Code and Codex, led by full-send, autopilot and review-loop.
- [VictoriaMetrics Skills - Observability and Query Setup](/hermes/skills/catalog/victoriametrics-skills-setup) - victoriametrics/skills, 3.8K combined, 16 listings, 64 stars, Apache-2.0, official VictoriaMetrics skills for metrics, logs and traces queries, diagnostics, cardinality analysis and vmanomaly.
- [Coding Agent Session Search (cass) - Setup Guide](/hermes/skills/catalog/coding-agent-session-search-setup) - dicklesworthstone/coding_agent_session_search, 3.5K combined, 1 listings, 1,336 stars, NOASSERTION, cass, a Rust CLI and TUI that indexes and searches local coding agent session history in one timeline.
- [Serverpod Skills Registry - Riverpod and shadcn/ui Setup](/hermes/skills/catalog/serverpod-skills-registry-setup) - serverpod/skills-registry, 3.0K combined, 61 listings, 10 stars, BSD-3-Clause, Riverpod and flutter-shadcn-ui skills for Dart and Flutter agents, organised one directory per package.
- [Moshi Skill - Remote Coding Setup](/hermes/skills/catalog/rjyo-moshi-skill-setup) - rjyo/moshi-skill, 2.9K combined, 2 listings, 33 stars, no LICENSE file, Moshi remote-coding host setup and tmux multiplexing, plus a Google Play console skill.
- [libukai Awesome Agent Skills - Config Skills Setup](/hermes/skills/catalog/libukai-awesome-agent-skills-setup) - libukai/awesome-agent-skills, 2.6K combined, 7 listings, 5,244 stars, no LICENSE file, VS Code, Obsidian and MCP configuration skills from a curated agent-skills guide.
- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup) - liuchiawei/agent-skills, 2.3K combined, 40 listings, 3 stars, no LICENSE file, frontend, 3D, design and code-quality skill bundles for React, Next.js, Three.js and review work.
- [JoySafeter Skills - Offensive Security Agent Platform Setup](/hermes/skills/catalog/joysafeter-setup) - jd-opensource/joysafeter, 1.9K combined, 32 listings, 318 stars, Apache-2.0, pentest, document and planning skills from the JoySafeter enterprise agent platform.
- [SwiftUI Design Skill - Anti-AI Slop Design Setup](/hermes/skills/catalog/wholiver-swiftui-design-skill-setup) - wholiver/swiftui-design-skill, 1.4K combined, 1 listings, 223 stars, MIT, SwiftUI design rules that keep agent-built interfaces from looking AI-generated.
- [OpenMAIC Skills - Multi-Agent Interactive Classroom Setup](/hermes/skills/catalog/openmaic-setup) - thu-maic/openmaic, 1.3K combined, 38 listings, 46,637 stars, MIT, teaching-style skills from the Open Multi-Agent Interactive Classroom platform.
- [Game Design Document Skill - Setup Guide](/hermes/skills/catalog/ityes22-game-design-document-setup) - ityes22/game-design-document, 1.3K combined, 1 listings, 7 stars, NOASSERTION, generates a publisher-grade game design document in docx, pdf and pptx formats.
- [drawio-ai-kit - Draw.io Diagrams for Agents Setup](/hermes/skills/catalog/sparklabx-drawio-ai-kit-setup) - sparklabx/drawio-ai-kit, 1.2K combined, 7 listings, 669 stars, MIT, draw.io diagram authoring with a stencil catalog, design rules and an XML validator.
- [Flutter Claude Skills - Testing and Security Setup](/hermes/skills/catalog/harishwarrior-flutter-claude-skills-setup) - harishwarrior/flutter-claude-skills, 1.1K combined, 3 listings, 72 stars, MIT, Flutter testing and OWASP mobile security skills backed by Python scanners.

### New - December 9, 2026 Evening Sweep (12 publisher guides)
- [uni-helper Skills - uni-app and Vue Tooling Setup](/hermes/skills/catalog/uni-helper-skills-setup) - uni-helper/skills, 7.9K combined, 9 listings, 112 stars, MIT, nine uni-app and Vue tooling skills generated from official docs and synced from upstream repos, covering the framework, Pinia, Vite, UnoCSS and VueUse.
- [Game Developer Plugin - 21 Game Dev Skills Setup](/hermes/skills/catalog/custom-plugin-game-developer-setup) - pluginagentmarketplace/custom-plugin-game-developer, 6.0K combined, 21 listings, 63 stars, NOASSERTION, a roadmap plugin covering design theory, levels, mechanics, engines, audio, shaders and shipping, with a helper script next to every skill.
- [Android Agent Skills - Kotlin and Compose Setup](/hermes/skills/catalog/krutikjain-android-agent-skills-setup) - krutikjain/android-agent-skills, 5.8K combined, 34 listings, 15 stars, MIT, 34 Android skills covering Hilt, Compose, Gradle build logic, unit testing, CI and release work.
- [Brad Frost Skills - Design Systems and Limits Setup](/hermes/skills/catalog/bradfrost-skills-setup) - bradfrost/skills, 4.5K combined, 16 listings, 196 stars, MIT, design-system and product inspections that produce a graded report and work order, plus AI limits skills that set quiet hours and session ceilings.
- [Kotlin Footguns - Agent Skills for KMP and Desktop JVM](/hermes/skills/catalog/kotlin-footguns-setup) - maxrave-dev/kotlin-footguns, 3.6K combined, 96 listings, 3,173 stars, GPL-3.0, a mined trap library for Kotlin, Compose Multiplatform and the desktop JVM, indexed per area with a scanner skill.
- [SGDS Web Components - Singapore Government Design System](/hermes/skills/catalog/sgds-web-component-setup) - govtechsg/sgds-web-component, 3.5K combined, 75 listings, 19 stars, MIT, twelve skills for the Singapore Government Design System, built on Lit 3 web components.
- [Pippit Skills - AI Video Generation and Social Publishing](/hermes/skills/catalog/pippit-dev-pippit-skills-setup) - pippit-dev/pippit-skills, 3.5K combined, 3 listings, 6 stars, MIT, an end-to-end skill for the Pippit creative platform: AI generation, media editing and scheduled social publishing.
- [Novel to Game - Agent Skills for Story-Driven Games](/hermes/skills/catalog/novel-to-game-setup) - zenstory-ai/novel-to-game, 3.1K combined, 8 listings, 1,374 stars, MIT, a staged pipeline that reads a novel, designs gameplay and art, builds the game locally and blind-playtests it.
- [Custom Plugin Node.js - 12 Skills for Claude Code](/hermes/skills/catalog/custom-plugin-nodejs-setup) - pluginagentmarketplace/custom-plugin-nodejs, 2.9K combined, 12 listings, 2 stars, NOASSERTION, twelve Node.js skills led by Express REST APIs, Mongoose data access, Docker deployment and JWT authentication.
- [shadcn-lar - Shadcn UI Admin Dashboard for Laravel](/hermes/skills/catalog/shadcn-lar-setup) - binjuhor/shadcn-lar, 2.9K combined, 60 listings, 108 stars, no LICENSE file, a Laravel admin built on shadcn/ui that doubles as a large bundled agent skill collection.
- [fpasquet Skills - Spec to Design System Workflow](/hermes/skills/catalog/fpasquet-skills-setup) - fpasquet/skills, 2.8K combined, 5 listings, 0 stars, no LICENSE file, five spec-first skills covering requirements documents, design systems, UI specs and UI prototypes.
- [Efecto Plugin - AI Design Skills and MCP Tools](/hermes/skills/catalog/efecto-plugin-setup) - pablostanley/efecto-plugin, 2.3K combined, 3 listings, 25 stars, no LICENSE file, three design skills for graphic, web and social media work, shipped with 46 MCP tools.

### New - December 9, 2026 Morning Sweep (8 publisher guides)

- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup) - draftbit/mobile-taste-skill, 1.2K combined, 6 listings, 48 stars, NOASSERTION, anti-slop design taste for React Native and Expo apps that commits to an App Read and Nav Read before writing any code.
- [Avoid AI Design - De-Slop AI-Generated Frontends](/hermes/skills/catalog/avoid-ai-design-setup) - funboy322/avoid-ai-design, 1.3K combined, 1 listings, 189 stars, MIT, audits AI-generated frontend and rewrites it to stop looking AI-made, with a zero-dependency slop scanner.
- [Finesse Skills - High-Craft Web Interface Design](/hermes/skills/catalog/finesse-skill-setup) - mouse-lin/finesse-skill, 1.4K combined, 1 listings, 1,092 stars, MIT, high-craft web interface design guidance with a runnable detector and 30 example pages.
- [Craft - Design Engineering Concepts](/hermes/skills/catalog/craft-setup) - gustavo-fior/craft, 0.9K combined, 1 listings, 460 stars, no LICENSE file, design engineering concepts covering color, layout, motion and typography.
- [Social Media Image Sizes - Check and Resize Setup](/hermes/skills/catalog/social-media-image-sizes-setup) - branding5/social-media-image-sizes, 1.9K combined, 1 listings, 7 stars, MIT, social media image size reference with check and resize scripts per platform.
- [Swiss Design Skill - Swiss Style Tailwind System Setup](/hermes/skills/catalog/swiss-design-skill-setup) - zeke/swiss-design-skill, 1.1K combined, 1 listings, 168 stars, MIT, Swiss International Style design system for Tailwind, with component and prompting references.
- [AWS Architecture Diagram Skill - Draw.io Diagram Setup](/hermes/skills/catalog/aws-architecture-diagram-skill-setup) - vidanov/aws-architecture-diagram-skill, 1.0K combined, 1 listings, 183 stars, MIT, generates AWS architecture diagrams in draw.io format with 270+ verified icons.
- [Talking Head Skills - AI Presenter Film Setup](/hermes/skills/catalog/talking-head-skills-setup) - iart-ai/talking-head-skills, 1.5K combined, 1 listings, 2 stars, MIT, generates talking-head films from photos, a voice and a script with fal H3, ElevenLabs and editable motion graphics.

### New - December 8, 2026 Evening Sweep (12 publisher guides)

- [Eraser Diagram Skills - Architecture Diagrams for Agents](/hermes/skills/catalog/eraserlabs-eraser-io-setup) - eraserlabs/eraser-io, 6.1K combined, 5 listings, 48 stars, MIT, five skills that generate editable Eraser architecture diagrams from Terraform, AWS, Azure and Bicep sources or a plain description.
- [Lingui Skills - i18n Workflows for JavaScript Agents](/hermes/skills/catalog/lingui-skills-setup) - lingui/skills, 2.4K combined, 6 listings, 12 stars, MIT, six i18n skills for Lingui in React and Vue: best practices, framework setup, i18next migration, SWC plugin fixes and translator-context hygiene.
- [Evlog Skills - Structured Logging Review for Agents](/hermes/skills/catalog/evloghq-evlog-setup) - evloghq/evlog, 1.9K combined, 4 listings, 1,964 stars, MIT, four skills around evlog wide-event structured logging: review logging patterns, analyze NDJSON logs, build audit trails and map entry-point coverage.
- [OpenSearch Agent Skills - Search and Observability](/hermes/skills/catalog/opensearch-project-opensearch-agent-skills-setup) - opensearch-project/opensearch-agent-skills, 1.2K combined, 14 listings, 64 stars, Apache-2.0, the official OpenSearch skill collection: a router meta-skill over search (BM25, vector, hybrid, agentic), PPL log and trace analytics, Docling ingest and AWS or Aiven deployment.
- [Vercel Migration Skills - CRA to Next.js Setup](/hermes/skills/catalog/vercel-labs-migration-skills-setup) - vercel-labs/migration-skills, 1.0K combined, 1 listings, 14 stars, no LICENSE file, a single 148-rule reference skill for migrating Create React App projects to Next.js 16, organized into 17 prioritized categories with before and after examples.
- [Maestro Mobile Testing Skill - E2E Test Setup](/hermes/skills/catalog/tovimx-maestro-mobile-testing-skill-setup) - tovimx/maestro-mobile-testing-skill, 1.3K combined, 1 listings, 28 stars, no LICENSE file, one mobile end-to-end testing skill for Maestro: YAML flows, testID strategy, adaptive auth state, optimistic update checks and CI integration.
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup) - affilino/ecommerce-seo-audit-skill, 0.9K combined, 1 listings, 6 stars, NOASSERTION, one ecommerce SEO audit skill covering product and collection pages, technical SEO, log-file analysis and competitor research.
- [AI Agent Skills - TypeScript and SEO Workflow Suite](/hermes/skills/catalog/enderpuentes-ai-agent-skills-setup) - enderpuentes/ai-agent-skills, 1.9K combined, 19 listings, 3 stars, no LICENSE file, 19 coding-agent skills led by pagespeed-insights, spanning Tailwind, TypeScript, Zod, Storybook, Playwright, JSON-LD, llms.txt and sitemaps.
- [Ecliptic AI Skills - Beat-Synced Video Editing Setup](/hermes/skills/catalog/ecliptic-ai-skills-setup) - ecliptic-ai/skills, 1.6K combined, 3 listings, 1 stars, MIT, beat-synchronized video editing skills that build EditPlan data and FFmpeg filter graphs for montages and music-video style cuts.
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup) - checklist-design/skills, 1.6K combined, 2 listings, 125 stars, MIT, a design-review skill grounded in more than 100 published checklists, with an item-by-item audit mode and a fast critique mode.
- [Qiaomu Mondo Poster Design - Poster Generation Setup](/hermes/skills/catalog/joeseesun-qiaomu-mondo-poster-design-setup) - joeseesun/qiaomu-mondo-poster-design, 1.5K combined, 1 listings, 1,447 stars, MIT, a one-sentence poster, book-cover and album-cover skill in Mondo screen-print style, with 20 designer styles and platform-specific aspect ratios.
- [Motionmaxxing - Motion Graphics Polish for AI Video](/hermes/skills/catalog/tejashmakwana-motionmaxxing-setup) - tejashmakwana/motionmaxxing, 1.2K combined, 1 listings, 2,044 stars, Apache-2.0, one skill that turns AI-generated video into motion-designer-grade output through typography, timing, easing and composition rules.

### New - December 8, 2026 Morning Sweep (11 publisher guides)

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup) - beltsh/superpowers, 3321.5K combined, 96 listings, 8 stars, no LICENSE file (the README carries an MIT badge), the inference.sh skill set published under a mirrored repo name: 96 skills for image, video and avatar generation, model guides, web search, browser use, Python execution and Remotion rendering, all driven by the inference.sh CLI; no LICENSE file despite an MIT badge in the README.
- [Unslop - AI-Looking UI Redesign Skill Setup](/hermes/skills/catalog/heydamir-unslop-setup) - heydamir/unslop, 9.2K combined, 1 listings, 27,600 stars, CC-BY-4.0, a single skill that finds AI slop in a vibecoded screen and redesigns it pass by pass, with a live-site mode that works from a URL alone.
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup) - arla6ka/design.how, 5.8K combined, 86 listings, 669 stars, MIT, 86 design-system skills for coding agents: build a design system, review a screen for accessibility, map hardcoded values onto tokens, document components and generate logo, font and motion assets.
- [GitLab MCP Skill - GitLab API Access for Agents](/hermes/skills/catalog/zereight-gitlab-mcp-setup) - zereight/gitlab-mcp, 3.8K combined, 24 listings, 2,141 stars, MIT, the GitLab MCP server (288 tools over the GitLab REST and GraphQL APIs), its thin client skill, a standalone gl-cli skill and a bundle of unrelated workflow skills.
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup) - smixs/visual-skills, 3.3K combined, 2 listings, 853 stars, CC-BY-4.0, cinematic direction skills for image and video: dramaturgy (Murch cut points, blocking, montage) plus prompt syntax for Seedance, Kling, Veo, Nano Banana and GPT Image.
- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup) - alexander-zuev/agent-skills, 3.3K combined, 6 listings, 0 stars, Apache-2.0, six architecture-discipline skills covering TypeScript domain modeling, a composition root, Cloudflare Workers backends, TanStack frontends, a typed tech spec and product research.
- [Thesys OpenUI - Generative UI Skill Setup](/hermes/skills/catalog/thesysdev-skills-setup) - thesysdev/skills, 2.9K combined, 2 listings, 27 stars, no LICENSE file, the OpenUI skill for generative UI, where model responses render as live interfaces; the index also carries a thesys-c1-genui row with no directory in the current tree.
- [Astro Framework Agents - Astro Build Skills Setup](/hermes/skills/catalog/delineas-astro-framework-agents-setup) - delineas/astro-framework-agents, 2.4K combined, 2 listings, 51 stars, MIT, two Astro skills: a framework reference for islands, content collections, SSR adapters and view transitions, and a guided tutorial that builds a blog.
- [Good CSS - Opinionated Modern CSS Skill Setup](/hermes/skills/catalog/vojtaholik-good-css-setup) - vojtaholik/good-css, 2.3K combined, 1 listings, 416 stars, MIT, opinionated modern CSS techniques packaged as one skill, each backed by a live specimen page in the 139-file repo.
- [Duyet Plugins - Codex and Claude Code Plugin Suite](/hermes/skills/catalog/duyet-codex-claude-plugins-setup) - duyet/codex-claude-plugins, 2.3K combined, 69 listings, 16 stars, no LICENSE file, a personal Codex and Claude Code plugin collection where react-nextjs-patterns leads at 1,081 installs and 68 smaller skills follow.
- [Context7 Skill - Live Library Docs for Agents](/hermes/skills/catalog/lufox-digital-context7-skill-setup) - lufox-digital/context7-skill, 2.2K combined, 1 listings, 98 stars, NOASSERTION, a lightweight Context7 REST wrapper that fetches current library documentation without running the Context7 MCP server.

### New - December 7, 2026 Morning Sweep (13 publisher guides)

- [UX Pilot User Interview Skill - Setup Guide](/hermes/skills/catalog/uxpilot-user-interview-setup) - uxpilot-ai/user-interview-skill, 41.3K combined, 1 listings, 121 stars, Apache-2.0, a single skill that writes neutral one-on-one user interview guides with question design, moderation and evidence signals.
- [Taiki KStack Skills - Engineering Conventions Setup](/hermes/skills/catalog/taiki-skill-setup) - taiki-kuraishi/skill, 12.2K combined, 79 listings, 0 stars, Apache-2.0, the kstack engineering-convention library: drift review, skill-rule review, worktree diff phases and per-technology standards.
- [Syncfusion ASP.NET Core UI Skills - Component Suite Setup](/hermes/skills/catalog/syncfusion-aspnetcore-ui-setup) - syncfusion/aspnetcore-ui-components-skills, 7.2K combined, 78 listings, 0 stars, no LICENSE file, one skill per Syncfusion ASP.NET Core EJ2 component with getting-started, API and advanced-feature references.
- [Inclusive Design Skills - Accessibility Design Setup](/hermes/skills/catalog/inclusive-design-skills-setup) - owl-listener/inclusive-design-skills, 5.6K combined, 55 listings, 116 stars, MIT, cognitive-load, plain-language, keyboard and adaptive-interface skills that move accessibility upstream of code.
- [WgpSec AboutSecurity - Offensive Security Skills Setup](/hermes/skills/catalog/wgpsec-aboutsecurity-setup) - wgpsec/aboutsecurity, 5.5K combined, 96 listings, 1,987 stars, no LICENSE file, an offensive-security knowledge base spanning web exploitation, red-team operations and malware analysis.
- [KMP Agent Skills - Kotlin Multiplatform Setup](/hermes/skills/catalog/kmp-agent-skills-setup) - ronjunevaldoz/kmp-agent-skills, 3.2K combined, 96 listings, 7 stars, NOASSERTION, Kotlin Multiplatform skills covering module architecture, build order, auditing and shared UI.
- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup) - mui/material-ui, 3.0K combined, 5 listings, 99,465 stars, MIT, MUI's own agent skills for styling, theming, Next.js integration and Tailwind interoperability.
- [Claude Code Marketing Skills - SEO and Ads Suite Setup](/hermes/skills/catalog/claude-code-marketing-skills-setup) - cognyai/claude-code-marketing-skills, 2.8K combined, 63 listings, 120 stars, MIT, SEO, paid-ads, analytics and landing-page review skills for marketing operators.
- [Gluestack Agent Skills - UI Component Styling Setup](/hermes/skills/catalog/gluestack-agent-skills-setup) - gluestack/agent-skills, 2.6K combined, 9 listings, 1 star, MIT, gluestack-ui v5 and v4 skills for setup, components, styling, variants and performance.
- [AFA DTC Skills - Ecommerce Operator Setup](/hermes/skills/catalog/afa-dtc-skills-setup) - afadtc/afa-dtc-skills, 2.4K combined, 31 listings, 201 stars, NOASSERTION, DTC ecommerce operator skills with dependency-free scripts for unit economics, A/B sizing and promo break-even.
- [CometChat Skills - Chat and Calling Integration Setup](/hermes/skills/catalog/cometchat-skills-setup) - cometchat/cometchat-skills, 2.3K combined, 96 listings, 184 stars, MIT, CometChat integration skills for chat, calls, accessibility, i18n, theming and migration.
- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup) - dokhacgiakhoa/agent-skills-4-vibe-coding-cli, 1.9K combined, 96 listings, 510 stars, NOASSERTION, a community collection of MCP server, UI/UX, game and web-development skills installed with the skills CLI.
- [Prismic Skills - Headless CMS Agent Skill Setup](/hermes/skills/catalog/prismicio-skills-setup) - prismicio/skills, 1.7K combined, 1 listings, 2 stars, no LICENSE file, Prismic's official skill for the Prismic CLI and MCP server: content reads, writes and model management.
- [AWS Startups Skills - Startup Builder Suite Setup](/hermes/skills/catalog/awslabs-startups-setup) - awslabs/startups, 1.6K combined, 15 listings, 32 stars, Apache-2.0, AWS Startups advisor and migration skills for architecture guidance, Bedrock adoption and moving workloads to AWS.
- [Reverse Engineering Skills - 122 RE Agent Skills](/hermes/skills/catalog/dslsdzc-rev-skills-setup) - dslsdzc/rev-skills, 8.6K combined, 96 listings, 297 stars, Apache-2.0, 122 reverse-engineering skills for malware, firmware, protocol, mobile, unpacking, cracking and CTF work
- [SigNoz Agent Skills - Dashboards, Queries, Alerts](/hermes/skills/catalog/signoz-agent-skills-setup) - signoz/agent-skills, 6.0K combined, 15 listings, 22 stars, MIT, official SigNoz skills for dashboards, queries, alerts, ClickHouse SQL and MCP setup
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup) - skydoves/android-testing-skills, 5.7K combined, 54 listings, 357 stars, Apache-2.0, Compose UI tests, JUnit, Robolectric, MockK and ADB device workflows for Android
- [Java Skills - MyBatis, Jackson and JUnit Patterns](/hermes/skills/catalog/full-stack-skills-java-skills-setup) - full-stack-skills/java-skills, 4.0K combined, 45 listings, 11 stars, Apache-2.0, MyBatis, Jackson, JUnit, Lombok, Redis and Java convention skills
- [WeChat Article Extractor - Article Extraction Setup](/hermes/skills/catalog/wechat-article-extractor-skill-setup) - freestylefly/wechat-article-extractor-skill, 3.9K combined, 1 listings, 146 stars, no LICENSE file, one skill that extracts WeChat public-account articles to clean Markdown and images
- [Rust Skills - Idiomatic Rust and Language Porting](/hermes/skills/catalog/rewrite-rs-skills-setup) - rewrite-rs/skills, 3.7K combined, 28 listings, 44 stars, BSD-3-Clause, idiomatic Rust, async, testing, FFI, macros and ports from Python, C, C++, TypeScript, Java and Go
- [Academic Skills - Research and Paper Workflow](/hermes/skills/catalog/crazymsn-academic-skills-setup) - crazymsn/academic-skills, 3.7K combined, 96 listings, 22 stars, MIT, research, statistical analysis, paper lookup, citation and scientific visualization skills
- [Color Expert - Color Science for Design Agents](/hermes/skills/catalog/meodai-color-expert-setup) - meodai/skill.color-expert, 3.4K combined, 1 listings, 688 stars, CC-BY-4.0, a color science reference skill covering color spaces, APCA and WCAG, palettes and pigment mixing
- [Mark Pitt Skills - Blazor, .NET and Azure Setup](/hermes/skills/catalog/markpitt-claude-skills-setup) - markpitt/claude-skills, 3.4K combined, 31 listings, 26 stars, Apache-2.0, Blazor, Avalonia, Microsoft Graph, Azure DevOps and .NET engineering skills
- [Noartem Skills - shadcn-vue and Laravel Setup](/hermes/skills/catalog/noartem-skills-setup) - noartem/skills, 2.7K combined, 31 listings, 13 stars, no LICENSE file, shadcn-vue and Laravel performance, API, testing and architecture skills
- [Terma - Shadertoy, Bevy and Creative Coding Skills](/hermes/skills/catalog/bfollington-terma-setup) - bfollington/terma, 2.6K combined, 30 listings, 53 stars, CC-BY-SA-4.0, Shadertoy, Strudel, Bevy and Godot creative-coding skills
- [Pashov Audit Skills - Solidity Security Auditing](/hermes/skills/catalog/pashov-skills-setup) - pashov/skills, 1.7K combined, 5 listings, 1,342 stars, MIT, Solidity security skills from Pashov Audit Group: auditor, x-ray and fizz
- [Laravel Agent Skills - Official Laravel Collection](/hermes/skills/catalog/laravel-agent-skills-setup) - laravel/agent-skills, 1.4K combined, 3 listings, 750 stars, no LICENSE file, the official Laravel collection: starter-kit upgrade, Nightwatch setup and Laravel Cloud deploys

### New - December 6, 2026 Evening Sweep (10 publisher guides)

- [pstack Skills - CLI-Agnostic Community Port Setup](/hermes/skills/catalog/mdsmithaustin-pstack-setup) - mdsmithaustin/pstack, 15.6K combined, 68 listings, 9 stars, MIT, a CLI-agnostic community port of poteto's pstack workflows that runs in Claude Code, Codex, Hermes and Grok Build
- [Branded Dropshipping Skills - Ecommerce Operator Setup](/hermes/skills/catalog/branded-dropshipping-skills-setup) - branded-dropshipping/skills, 7.3K combined, 15 listings, 75 stars, NOASSERTION, product research, store reverse engineering, ad creative and sourcing skills for dropshipping operators
- [Compose Performance Skills - Jetpack Compose Perf Setup](/hermes/skills/catalog/skydoves-compose-performance-skills-setup) - skydoves/compose-performance-skills, 4.8K combined, 26 listings, 537 stars, Apache-2.0, baseline profiles, recomposition tracing, stability and lazy-layout skills for Android Compose work
- [SuperClaude Skills - Claude Code Persona Suite Setup](/hermes/skills/catalog/tony363-superclaude-setup) - tony363/superclaude, 4.5K combined, 43 listings, 21 stars, MIT, specialist subagent personas for performance, security, fullstack, Kubernetes and technical writing work
- [Solo Founder Skills - Bootstrapped SaaS Setup](/hermes/skills/catalog/whawkinsiv-solo-founder-skills-setup) - whawkinsiv/solo-founder-skills, 3.1K combined, 71 listings, 275 stars, MIT, accounting, security, build, monitoring and market-research skills aimed at bootstrapped solo founders
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup) - fvadicamo/dev-agent-skills, 1.7K combined, 7 listings, 72 stars, MIT, pull request lifecycle and skill-authoring plugin skills for Claude Code
- [Credyt AI Tools - Usage-Based Billing Setup](/hermes/skills/catalog/credyt-ai-tools-setup) - credyt/ai-tools, 1.6K combined, 8 listings, 52 stars, None, pricing strategy, billing setup, integration and verification skills for usage-based billing on Credyt
- [CircleCI Public Skills - CI/CD Plugin Setup](/hermes/skills/catalog/circleci-public-skills-setup) - circleci-public/skills, 1.5K combined, 16 listings, 9 stars, None, CircleCI's own managed plugin skills for CLI use, config authoring, build triage and CI failure debugging
- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup) - pixverseai/skills, 1.2K combined, 2 listings, 68 stars, MIT, an agent skill for driving the PixVerse CLI to generate images and videos
- [Bug Hunter - Adversarial Code-Audit Setup](/hermes/skills/catalog/codexstar69-bug-hunter-setup) - codexstar69/bug-hunter, 921 combined, 11 listings, 619 stars, MIT, an adversarial bug-hunting skill with auto-fix, security review and vulnerability validation sub-skills

### New - December 6, 2026 Morning Sweep (8 publisher guides)

- [Super UX Skills - Product Behavior and UX Setup](/hermes/skills/catalog/super-ux-setup) - ssheleg/super-ux, 4.3K combined, 7 listings, 8 stars, MIT, a seven-skill product-behavior suite that writes vision, personas, scenarios, flows, audits and copy for a coding agent
- [Jam Skills - Record, Prove and Test Coding Changes](/hermes/skills/catalog/jamdotdev-skills-setup) - jamdotdev/skills, 3.4K combined, 13 listings, 14 stars, MIT, proof and review skills that tie each agent change to a jam.dev recording, test, ticket or task list
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup) - frankxai/awesome-motion-design-agent-skills, 2.6K combined, 5 listings, 339 stars, CC0-1.0, motion direction, web-motion audits, Remotion video and generative media for AI coding agents
- [Agently Skills - Framework Agent Development Setup](/hermes/skills/catalog/agently-skills-setup) - agentera/agently-skills, 2.4K combined, 42 listings, 37 stars, None, the official skill set for the Agently framework, with a bilingual installer and TriggerFlow orchestration coverage
- [nao Skills - Agentic BI Context Setup](/hermes/skills/catalog/nao-setup) - getnao/nao, 1.9K combined, 9 listings, 2,053 stars, NOASSERTION, context setup, rules, tests, audits and dashboard-migration skills for the open-source agentic BI tool
- [AgentSeek Skills - LangChain and LangSmith Dev Setup](/hermes/skills/catalog/agentseek-setup) - ob-labs/agentseek, 1.8K combined, 6 listings, 210 stars, Apache-2.0, LangChain pitfalls, LangSmith tracing, Diataxis docs and repo-card skills from the OceanBase OSS team
- [MariaDB Skills - Database Engineering for Agents](/hermes/skills/catalog/mariadb-skills-setup) - mariadb/skills, 1.8K combined, 8 listings, 21 stars, MIT, vendor briefings on query tuning, vectors, replication, temporal tables, MCP and MySQL and Oracle migration
- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup) - 0x0funky/agent-sprite-forge, 1.7K combined, 5 listings, 6,542 stars, MIT, skills that generate game-ready 2D sprites, maps and animated frames through an image-route layer

### New - December 5, 2026 Evening Sweep (13 publisher guides)

- [Webconsulting Skills - 140 Skill TYPO3 and PHP Setup](/hermes/skills/catalog/webconsulting-skills-setup) - dirnbauer/webconsulting-skills, 5.4K combined, 96 listings, 33 stars, NOASSERTION, a 140-skill TYPO3 and PHP library archived at its final state, with the successor repo named
- [Agent Skills Workflow - Scoped Change Delivery Setup](/hermes/skills/catalog/b-mendoza-agent-skills-setup) - b-mendoza/agent-skills, 4.8K combined, 45 listings, 3 stars, None, a 28-skill work-item pipeline from ticket intake to scoped commits and PR review
- [Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup) - thedesignproject/agent-skills, 4.6K combined, 25 listings, 111 stars, MIT, design-system extraction, Figma generation, WCAG 2.2 audits and a frontend-design brief that rejects the AI aesthetic
- [Unreal Engine Skills - UE 5.9 Agent Knowledge Library Setup](/hermes/skills/catalog/kevinpbuckley-unreal-engine-skills-setup) - kevinpbuckley/unreal-engine-skills, 4.2K combined, 96 listings, 125 stars, None, UE 5.9 knowledge with engine-source citations, three install paths and golden-task evals
- [SE Ranking SEO Skills - 32 SEO Workflow Skills Setup](/hermes/skills/catalog/seo-skills-setup) - seranking/seo-skills, 3.2K combined, 32 listings, 224 stars, MIT, 32 SEO deliverables driven by the SE Ranking MCP server, from technical audits to AI search share of voice
- [Bug Bounty Agent Skills - Offensive Security Suite Setup](/hermes/skills/catalog/bug-bounty-agent-skills-setup) - murrtada/bug-bounty-agent-skills, 2.9K combined, 88 listings, 7 stars, NOASSERTION, 93 authorized-testing skills with per-class validation gates and a seven-question triage check
- [Skills for OpenCode - Engineering Workflow Suite Setup](/hermes/skills/catalog/skills-for-open-code-setup) - tusharkrbarman/skills-for-open-code, 2.9K combined, 96 listings, 31 stars, MIT, an OpenCode workspace with skill-compliance measurement and an agent-configuration security scan
- [Outbound Engine - 36 Skill B2B Outbound System Setup](/hermes/skills/catalog/outbound-engine-skills-setup) - victor-shulga/outbound-engine-skills, 2.3K combined, 36 listings, 2 stars, MIT, a 36-skill B2B outbound engine built on public signals, with a master router that diagnoses stalled campaigns
- [Swift Architecture Skill - Eight Pattern Playbook Setup](/hermes/skills/catalog/swift-architecture-skill-setup) - efremidze/swift-architecture-skill, 2.2K combined, 1 listings, 89 stars, MIT, one router that picks among eight Swift architectures and applies that pattern s playbook and PR checklist
- [Data Engineering Agent Skills - 73 Pipeline Workflows Setup](/hermes/skills/catalog/data-engineering-agent-skills-setup) - vaquarkhan/data-engineering-agent-skills, 1.7K combined, 74 listings, 72 stars, MIT, 73 data engineering workflows plus platform presets, CDC and safe backfill orchestration
- [Elixir Phoenix Skills - BEAM Engineering Skill Suite Setup](/hermes/skills/catalog/elixir-phoenix-skills-setup) - igmarin/elixir-phoenix-skills, 1.3K combined, 51 listings, 6 stars, MIT, 47 project-scoped Elixir, OTP, Ecto and LiveView skills with a published rename migration table
- [Apideck API Skills - 146 Connector Unified API Setup](/hermes/skills/catalog/api-skills-setup) - apideck-libraries/api-skills, 1.1K combined, 96 listings, 5 stars, Apache-2.0, agent skills for the Apideck Unified API, where swapping Salesforce for HubSpot is one string
- [Altimate Data Engineering Skills - dbt and Snowflake Setup](/hermes/skills/catalog/altimateai-data-engineering-skills-setup) - altimateai/data-engineering-skills, 0.4K combined, 17 listings, 137 stars, MIT, dbt model authoring, testing and refactoring plus warehouse query optimization

### New - December 5, 2026 Morning Sweep (14 publisher guides)

- [Gog CLI - Google Workspace Terminal Skills Setup](/hermes/skills/catalog/gogcli-setup) - openclaw/gogcli, 6.6K combined, 32 listings, 8,631 stars, MIT, the terminal client for Google Workspace plus 31 agent skills, indexed as 32 listings
- [Fusengine Claude Plugins - PHP and JS Plugin Suite Setup](/hermes/skills/catalog/fusengine-claude-plugins-setup) - fusengine/claude-plugins, 5.9K combined, 96 listings, 36 stars, MIT, a Claude Code plugin ecosystem of 28 plugins and 240 skills for Laravel, Next.js and PHP work
- [DarkMatter Claude Mods - Operations Skills Collection Setup](/hermes/skills/catalog/darkmatter-claude-mods-setup) - 0xdarkmatter/claude-mods, 4.6K combined, 96 listings, 86 stars, MIT, a Claude Code plugin of ops modules covering search, auth, SQLite, containers and data processing
- [Skill Agent - Omni Agent Skill Library Setup](/hermes/skills/catalog/skill-agent-setup) - alleneee/skill-agent, 4.5K combined, 13 listings, 27 stars, no LICENSE file, the Omni Agent FastAPI framework with 13 bundled skills, mostly vendored Anthropic examples
- [Odyssey4Me Agent Skills - Workspace and Git Suite Setup](/hermes/skills/catalog/odyssey4me-agent-skills-setup) - odyssey4me/agent-skills, 4.3K combined, 13 listings, 13 stars, Apache-2.0, portable integrations for Google Workspace, Jira, Confluence, GitHub, GitLab and Gerrit
- [RCosteira Android Skills - Android Engineering Suite Setup](/hermes/skills/catalog/rcosteira-android-skills-setup) - rcosteira79/android-skills, 4.1K combined, 23 listings, 185 stars, MIT, 21 Android and Kotlin Multiplatform skills covering Compose, coroutines, data and Gradle
- [Dobroslav Skills - Frontend and Agent Workflow Setup](/hermes/skills/catalog/dobroslav-skills-setup) - dobroslavradosavljevic/skills, 3.7K combined, 96 listings, 4 stars, MIT, a personal skill collection spanning Tailwind, Base UI, Motion and TanStack plus agent workflow skills
- [FinanceSkills - Accounting and Audit Skill Suite Setup](/hermes/skills/catalog/financeskills-setup) - gajetoso/financeskills, 3.5K combined, 48 listings, 52 stars, MIT, 48 accounting skills from reconciliation and audit checklists to WACC, IFRS and ASC 606
- [Scavio Skills - E-Commerce Data API Skills Setup](/hermes/skills/catalog/scavio-skills-setup) - scavio-ai/skills, 3.4K combined, 96 listings, 161 stars, MIT, 235 per-platform e-commerce and search API skills behind one Scavio key
- [Elias Stravik GTM Skills - Go-to-Market Playbook Setup](/hermes/skills/catalog/eliasstravik-gtm-skills-setup) - eliasstravik/gtm-skills, 3.4K combined, 15 listings, 27 stars, MIT, a git-backed GTM workspace with ICP, persona and prospect qualification skills
- [AI Toolkit - Full-Stack Engineering Skill Suite Setup](/hermes/skills/catalog/c0x12c-ai-toolkit-setup) - c0x12c/ai-toolkit, 3.3K combined, 35 listings, 113 stars, no LICENSE file, 61 engineering skills across two trees with the /spartan command workflow
- [Python Skills - Engineering Standards Suite Setup](/hermes/skills/catalog/wdm-python-skills-setup) - wdm0006/python-skills, 2.6K combined, 42 listings, 122 stars, MIT, 42 checklist-driven skills for Python libraries plus Go, Rust, Swift and Scala coverage
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup) - kirkchen/cadence, 2.6K combined, 6 listings, 0 stars, MIT, PR lifecycle skills: self-review, pr-review, pr-babysit and scheduled maintenance routines
- [Dotnet Artisan - .NET Engineering Skill Suite Setup](/hermes/skills/catalog/dotnet-artisan-setup) - novotnyllc/dotnet-artisan, 2.3K combined, 96 listings, 239 stars, MIT, 10 routing and domain .NET skills with 14 specialist agents for C#, ASP.NET, MAUI and Blazor

### New - December 4, 2026 Evening Sweep (14 publisher guides)

- [Domo AI Vibe Rules - Domo Custom App Skills Setup](/hermes/skills/catalog/domo-ai-vibe-rules-setup) - stahura/domo-ai-vibe-rules, 9.0K combined, 87 listings, 25 stars, no LICENSE file, Domo Custom App development rules and skills
- [Angular Ecosystem Skills - Angular Development Setup](/hermes/skills/catalog/angular-ecosystem-skills-setup) - oguzhan18/angular-ecosystem-skills, 8.3K combined, 45 listings, 7 stars, MIT, Angular framework reference skills
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup) - owainlewis/blueprint, 8.1K combined, 39 listings, 449 stars, MIT, senior engineering habits for coding agents that ship reviewed pull requests
- [Bear Craft - Multi-Stack Claude Code Framework Setup](/hermes/skills/catalog/bear-craft-setup) - thebeardedbearsas/bear-craft, 7.9K combined, 52 listings, 109 stars, MIT, a multi-stack framework of rules, agents, and commands for Claude Code
- [CoWork OS - Local-First AI Desktop Setup](/hermes/skills/catalog/cowork-os-setup) - cowork-os/cowork-os, 7.3K combined, 96 listings, 564 stars, MIT, a local-first AI desktop app with approval-first workflows
- [Majestic Marketplace - Archived Plugin Collection Setup](/hermes/skills/catalog/majestic-marketplace-setup) - majesticlabs-dev/majestic-marketplace, 7.3K combined, 96 listings, 50 stars, NOASSERTION, an archived multi-plugin Claude Code marketplace
- [Hono Skills - Official Agent Skills Setup](/hermes/skills/catalog/hono-skills-setup) - honojs/skills, 7.2K combined, 3 listings, 22 stars, MIT, the official Hono agent skills for Hono CLI and hono/jsx
- [Autoskills - One-Command Skill Stack Installer Setup](/hermes/skills/catalog/autoskills-setup) - midudev/autoskills, 6.5K combined, 96 listings, 7029 stars, NOASSERTION, a one-command installer for a curated skill registry
- [Open 3D Skills - 3D and Animated Website Skills Setup](/hermes/skills/catalog/open-3d-skills-setup) - moh4696/open-3d-skills, 6.2K combined, 9 listings, 672 stars, MIT, nine skills for building 3D and animated websites in three.js
- [ClaudeSkillz - Curated Claude Code Skill Collection Setup](/hermes/skills/catalog/claudeskillz-setup) - jackspace/claudeskillz, 6.0K combined, 96 listings, 16 stars, MIT, an archived collection of 260+ Claude Code skills
- [Claude Codex Settings - Configs, Plugins and Hooks Setup](/hermes/skills/catalog/claude-codex-settings-setup) - fcakyon/claude-codex-settings, 5.8K combined, 96 listings, 1225 stars, Apache-2.0, configs, plugins, hooks and skills for Claude Code, Codex and Cursor
- [Three.js Awesome Graphics - Procedural Rendering Setup](/hermes/skills/catalog/threejs-awesome-graphics-setup) - scottstts/threejs-awesome-graphics-agent-skills, 5.5K combined, 28 listings, 1077 stars, MIT, three.js graphics skills for scenes and games
- [Flutter Skills - Complete Flutter and Dart Delivery Setup](/hermes/skills/catalog/thienqo-flutter-skills-setup) - thienqo/flutter-skills, 5.1K combined, 41 listings, 21 stars, BSD-3-Clause, focused Flutter and Dart skills for complete app delivery
- [AI Research Skills - Research Engineering Library Setup](/hermes/skills/catalog/firecrawl-ai-research-setup) - firecrawl/ai-research-skills, 2.8K combined, 83 listings, 25 stars, MIT, an open-source AI research engineering library for any model

### New - December 4, 2026 Morning Sweep (14 publisher guides)

- [Open Agent Hub - Multi-Assistant Skill Library Setup](/hermes/skills/catalog/open-agent-hub-setup) - guanyang/open-agent-hub, 27.0K combined, 96 listings, 1,015 stars, MIT, a CLI that links skills, agents, and slash commands into an assistant workspace
- [Pipefy AI Toolkit - Process Automation Skills Setup](/hermes/skills/catalog/pipefy-ai-toolkit-setup) - pipefy/ai-toolkit, 14.6K combined, 20 listings, 54 stars, Apache-2.0, Pipefy's official vendor toolkit for its pipes, cards, and automations
- [AG Kit - Antigravity Agent Engineering Kit Setup](/hermes/skills/catalog/ag-kit-setup) - vudovn/ag-kit, 10.3K combined, 63 listings, 8,251 stars, MIT, an Antigravity-first workspace of rules, skills, agents, workflows, memory, and a safety hook
- [AI Skills - Hosted Services and Database Setup](/hermes/skills/catalog/sanjay-ai-skills-setup) - sanjay3290/ai-skills, 10.1K combined, 25 listings, 465 stars, Apache-2.0, skills that drive Manus, ElevenLabs, Google TTS and similar services from a skill
- [Anthropic - Defending Code Reference Harness Setup](/hermes/skills/catalog/defending-code-reference-harness-setup) - anthropics/defending-code-reference-harness, 7.9K combined, 9 listings, 7,851 stars, NOASSERTION, a reference pipeline for finding and patching vulnerabilities with Claude
- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup) - rohitg00/pro-workflow, 7.9K combined, 40 listings, 2,975 stars, no LICENSE file, self-correcting memory, smart commits, parallel worktrees and review
- [Convex Skills - Backend and Agent Skills Setup](/hermes/skills/catalog/convex-skills-setup) - sstobo/convex-skills, 5.5K combined, 21 listings, 24 stars, no LICENSE file, Convex database, agents and TanStack Start guidance for real-time apps
- [Content Operating System - Research and Cardiology Setup](/hermes/skills/catalog/integrated-content-os-setup) - drshailesh88/integrated_content_os, 4.0K combined, 96 listings, 6 stars, no LICENSE file, a cardiology content and scientific research operating system
- [Agent Skills Collection - 181 Engineering Skills Setup](/hermes/skills/catalog/emmraan-agent-skills-setup) - emmraan/agent-skills, 3.1K combined, 93 listings, 1 star, MIT, frontend, backend, animation, testing and design agent skills
- [AWS Agent Skills - Per-Service Cloud Engineering Setup](/hermes/skills/catalog/aws-agent-skills-setup) - itsmostafa/aws-agent-skills, 3.0K combined, 18 listings, 1,176 stars, MIT, per-service AWS skills across 18 core services for coding agents
- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup) - comet-ml/opik-skills, 1.9K combined, 20 listings, 9 stars, Apache-2.0, instrument, trace, evaluate and ship LLM apps on Opik
- [Arcjet - Edge Security Skills Setup](/hermes/skills/catalog/arcjet-skills-setup) - arcjet/skills, 1.9K combined, 13 listings, 6 stars, Apache-2.0, rate limits, bot detection, prompt injection and abuse prevention
- [Hexsis - Repository Hygiene Skills Setup](/hermes/skills/catalog/hexsis-skills-setup) - hexsis-llc/skills, 1.9K combined, 7 listings, 1 star, CC-BY-4.0, seven agent skills that keep git history, docs and PR review tidy
- [Alethe Orchestrate - Multi-Agent Orchestration Skill Setup](/hermes/skills/catalog/alethe-orchestrate-skill-setup) - kc1t/alethe-orchestrate-skill, 1.4K combined, 2 listings, 192 stars, MIT, runs bounded worker CLIs from playbooks to save lead context and quota
### New - December 3, 2026 Evening Sweep (14 publisher guides)

- [Graphify - Codebase Knowledge Graph Setup](/hermes/skills/catalog/graphify-setup) - graphify-labs/graphify, 16.8K combined, 1 listing, 156,761 stars, Apache-2.0, a tree-sitter knowledge graph skill that answers codebase questions from a persisted graph instead of grep
- [Code Review Graph - Local Code Intelligence Setup](/hermes/skills/catalog/code-review-graph-setup) - tirth8205/code-review-graph, 8.8K combined, 8 listings, 33,035 stars, MIT, a local Tree-sitter review graph served over MCP with blast-radius review and about 63x token reduction
- [CocoIndex Code - AST Semantic Search Setup](/hermes/skills/catalog/cocoindex-code-setup) - cocoindex-io/cocoindex-code, 6.7K combined, 1 listing, 3,006 stars, Apache-2.0, AST-based semantic code search through the ccc CLI and skill, with incremental indexing and an MCP server
- [Laravel Claude Agents - Laravel Skills and Subagents Setup](/hermes/skills/catalog/laravel-claude-agents-setup) - iserter/laravel-claude-agents, 3.3K combined, 18 listings, 48 stars, MIT, ten Laravel subagents plus fifteen skills covering Eloquent, TDD, validation, queues, caching and events
- [GZH Design - WeChat Article Layout Skill Setup](/hermes/skills/catalog/gzh-design-skill-setup) - isjiamu/gzh-design-skill, 2.5K combined, 1 listing, 4,528 stars, AGPL-3.0, Markdown to paste-ready WeChat Official Account HTML with six themes and a theme generator
- [faster-whisper - Audio Transcription Skill Setup](/hermes/skills/catalog/faster-whisper-setup) - theplasmak/faster-whisper, 2.5K combined, 1 listing, 10 stars, MIT, local faster-whisper transcription with speaker diarization and word timestamps
- [MinerU - Document Parsing Skill Setup](/hermes/skills/catalog/mineru-setup) - opendatalab/mineru, 2.3K combined, 1 listing, 84,706 stars, Apache 2.0 with commercial thresholds (GitHub reports NOASSERTION), MinerU document parsing of PDFs and scanned files into LLM-ready Markdown and JSON
- [LLM Wiki - Local Knowledge API Client Setup](/hermes/skills/catalog/llm-wiki-skill-setup) - nashsu/llm_wiki_skill, 1.9K combined, 1 listing, 156 stars, no LICENSE file, a documentation-only client for the locally running LLM Wiki desktop app and its HTTP API
- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup) - mager/frontend-design, 1.7K combined, 2 listings, 4 stars, no LICENSE file (README declares MIT), one skill for dark-first, neon-accented, terminal-inspired interface aesthetics
- [Kubernetes Skill - KubeShark K8s Best Practices Setup](/hermes/skills/catalog/kubernetes-skill-setup) - lukasniessen/kubernetes-skill, 1.6K combined, 1 listing, 481 stars, MIT, KubeShark-grounded Kubernetes, Helm and Kustomize work organised around six failure modes
- [Subagent Cortex Code - Snowflake Routing Skill Setup](/hermes/skills/catalog/subagent-cortex-code-setup) - snowflake-labs/subagent-cortex-code, 1.6K combined, 1 listing, 65 stars, NOASSERTION, a Snowflake Labs routing skill that sends Snowflake work to the Cortex Code CLI
- [Microsoft Graph Skill - MS Graph API Knowledge Setup](/hermes/skills/catalog/msgraph-setup) - merill/msgraph, 1.5K combined, 1 listing, 123 stars, MIT, the full Microsoft Graph API surface as local indexes and call tooling for agents
- [SeekDB Ecology Plugins - Vector Database Skills Setup](/hermes/skills/catalog/seekdb-ecology-plugins-setup) - oceanbase/seekdb-ecology-plugins, 1.5K combined, 4 listings, 9 stars, Apache-2.0, four skills for OceanBase SeekDB docs, import, query and CLI work
- [DevOps Claude Skills - CI/CD and Infrastructure Setup](/hermes/skills/catalog/devops-claude-skills-setup) - ahmedasmar/devops-claude-skills, 1.4K combined, 7 listings, 207 stars, no LICENSE file, observability, CI/CD, AWS cost, Kubernetes, GitOps and Terraform skills

### New - December 3, 2026 Morning Sweep (14 publisher guides)

- [Diode PCB - Zener Hardware Design Skills Setup](/hermes/skills/catalog/diode-pcb-setup) - diodeinc/pcb, 8.7K combined, 12 listings, 537 stars, MIT licence, Zener HDL and PCB design skills for the pcb CLI: datasheet reads, ngspice simulation, component registries and KiCad layout
- [KiStack - KiCad Hardware Design Skills Setup](/hermes/skills/catalog/kistack-setup) - backplaneworks/kistack, 4.3K combined, 11 listings, 436 stars, MIT-style licence with a logo reservation (GitHub reports NOASSERTION), human-written KiCad skills covering schematic review, parts and BOM decisions, panelization, fabrication exports and Gerber review
- [Author Toolkit - Fiction and Nonfiction Writing Setup](/hermes/skills/catalog/author-toolkit-setup) - rhavekost/author-toolkit, 4.2K combined, 6 listings, 27 stars, MIT licence in the repo (GitHub reports NOASSERTION), six fiction and narrative-nonfiction skills: collaborative drafting, story structure, prose diagnostics, character archetypes and an AI-writing cleanup pass
- [img2threejs - Image-to-3D Procedural Three.js Setup](/hermes/skills/catalog/img2threejs-setup) - img2threejs/img2threejs, 3.6K combined, 1 listings, 22,551 stars, Apache-2.0 licence, rebuilds a reference image as a procedural, animation-ready Three.js model through a staged, quality-gated sculpting pipeline
- [Pixel Point Animate Text - Text Animation Catalog Setup](/hermes/skills/catalog/pixel-point-animate-text-setup) - pixel-point/animate-text, 3.0K combined, 5 listings, 152 stars, no LICENSE file licence, a text-animation catalog as machine-readable JSON specs: blur-in, typewriter, shared axis, line reveal, stagger and kinetic builds
- [Simulink Agentic Toolkit - Model-Based Design Skills Setup](/hermes/skills/catalog/simulink-agentic-toolkit-setup) - matlab/simulink-agentic-toolkit, 2.7K combined, 55 listings, 1,441 stars, MathWorks Software License Agreement (GitHub reports NOASSERTION), MathWorks skills that read, build, edit, simulate and test Simulink models through the MATLAB MCP Server
- [Mechanical Engineering Skills - Design and Manufacturing](/hermes/skills/catalog/mechanical-engineering-skills-setup) - baratilab/mechanical-engineering-skills, 2.1K combined, 33 listings, 94 stars, MIT licence, 33 mechanical design, analysis and manufacturing skills, 19 of them packaging peer-reviewed lab research with reproducing tutorials
- [Esri Developer Agent Skills - ArcGIS Development Setup](/hermes/skills/catalog/esri-developer-agent-skills-setup) - esri/esri-developer-agent-skills, 1.9K combined, 16 listings, 45 stars, Apache-2.0 licence, Esri's official fifteen-skill ArcGIS suite spanning authentication, requirements and the JavaScript, Python, .NET, Flutter, Kotlin, Swift, Unity and Unreal SDKs
- [Stickman Video Director - Faceless Animated Video Setup](/hermes/skills/catalog/stickman-video-director-setup) - kaomei/stickman-video-director, 1.8K combined, 1 listings, 9,692 stars, MIT licence, turns a script into a narrated stick-figure video through a style gallery, a storyboard mode and a local code-rendered mode
- [CapCut CLI - Agent-Driven Video Editing Setup](/hermes/skills/catalog/capcut-cli-setup) - renezander030/capcut-cli, 1.6K combined, 1 listings, 1,287 stars, MIT licence, an unofficial CapCut and JianYing project editor that rewrites the local draft store in place and leaves the publish click to a human
- [MiniMax Music 3 - Music Caption Rewriter Skill Setup](/hermes/skills/catalog/minimax-music3-setup) - minimax-ai/minimax-music3, 1.5K combined, 1 listings, 1,057 stars, no LICENSE file licence, rewrites a plain description and lyrics into a structured MiniMax Music 3 caption for full-song generation
- [Xiaohei Illustrations - Chinese Article Image Skill Setup](/hermes/skills/catalog/xiaohei-illustrations-setup) - helloianneo/ian-xiaohei-illustrations, 1.5K combined, 1 listings, 13,421 stars, MIT licence, turns the judgments and metaphors in a Chinese article into 16:9 hand-drawn Xiaohei illustrations
- [tscircuit Skill - Electronics Design Agent Setup](/hermes/skills/catalog/tscircuit-skill-setup) - tscircuit/skill, 1.3K combined, 1 listings, 40 stars, MIT licence, designs electronics as code: React component circuits, schematics, PCB placement, bus-lane routing and fabrication exports
- [Premiere Pro MCP - AI Video Editing for Agents Setup](/hermes/skills/catalog/premiere-pro-mcp-setup) - hetpatel-11/adobe_premiere_pro_mcp, 1.3K combined, 2 listings, 976 stars, MIT licence, a local MCP server that drives Adobe Premiere Pro through a CEP panel, exposing 283 tools for ingest, timeline, effects and export

### New - December 2, 2026 Evening Sweep (14 publisher guides)

- [Second Brain - Obsidian Vault Maintained by Agents Setup](/hermes/skills/catalog/second-brain-setup) - nicholasspisak/second-brain, 10.9K combined, 4 listings, 792 stars, no LICENSE file licence, an LLM-maintained Obsidian vault with ingest, query and lint skills built on the LLM Wiki pattern
- [OpenFilm - AI Video Agent for Coding Agents Setup](/hermes/skills/catalog/openfilm-setup) - openfilm/openfilm, 9.7K combined, 12 listings, 10,199 stars, MIT licence, an open source AI video agent that gives coding agents film, motion-graphics and editing skills
- [DemoLab - Gemini Demo Build Skills Setup](/hermes/skills/catalog/demolab-setup) - google-gemini/demolab, 9.4K combined, 2 listings, 4,268 stars, Apache-2.0 licence, Google Gemini sample demos packaged as skills, led by gemini-frontend-design and deep-research
- [Huashu Motion - Launch Film Production Setup](/hermes/skills/catalog/huashu-motion-setup) - alchaincyf/huashu-motion, 3.6K combined, 1 listings, 3,430 stars, MIT licence, commercial-grade product launch films composed and edited by a coding agent, frame by frame
- [Roboflow Computer Vision - Detection Workflow Setup](/hermes/skills/catalog/roboflow-computer-vision-setup) - roboflow/computer-vision-skills, 3.3K combined, 13 listings, 57 stars, Apache-2.0 licence, thirteen Roboflow skills for dataset management, training, evaluation and inference workflows
- [Kukapay Crypto Skills - Blockchain Operations Setup](/hermes/skills/catalog/crypto-skills-setup) - kukapay/crypto-skills, 3.1K combined, 6 listings, 41 stars, MIT licence, six blockchain operation skills covering EVM transactions, sentiment, meme scouting, strategy and token deploys
- [VideoDB Skills - Server-Side Video Workflows Setup](/hermes/skills/catalog/video-db-skills-setup) - video-db/skills, 2.8K combined, 7 listings, 160 stars, MIT licence, server-side video ingest, search, clips, subtitles, editing and live streaming for agents
- [Skywork Skills - AI Office Suite Setup](/hermes/skills/catalog/skywork-skills-setup) - skyworkai/skywork-skills, 2.5K combined, 6 listings, 209 stars, MIT licence, Skywork office suite skills for PPT, documents, spreadsheets, design, search and music generation
- [Crypto.com Agent Trading - Exchange API Setup](/hermes/skills/catalog/crypto-com-agent-trading-setup) - crypto-com/crypto-agent-trading, 2.1K combined, 4 listings, 25 stars, Apache-2.0 licence, Crypto.com exchange skills for buying, selling, swapping and querying balances through the API
- [OpenGame - Game Shipping Skills for Agents Setup](/hermes/skills/catalog/opengame-setup) - nexu-io/opengame, 1.7K combined, 15 listings, 5,013 stars, Apache-2.0 licence, a game shipping suite for Unity, Unreal and web engines with publishing to social and ad networks
- [Mini Browser - Agent-First Browser CLI Setup](/hermes/skills/catalog/mini-browser-setup) - runablehq/mini-browser, 2.4K combined, 1 listings, 186 stars, no LICENSE file licence, an agent-first browser CLI for navigation, extraction and interaction from the terminal
- [Resend Design Skills - Brand Identity Assets Setup](/hermes/skills/catalog/resend-design-skills-setup) - resend/design-skills, 1.2K combined, 5 listings, 43 stars, no LICENSE file licence, Resend's official brand identity, design system and marketing page skills
- [Translate Book - Whole-Book Translation Setup](/hermes/skills/catalog/translate-book-setup) - deusyu/translate-book, 2.2K combined, 1 listings, 2,521 stars, MIT licence, whole-book translation for PDF, DOCX and EPUB using parallel worker agents
- [PowerSync Agent Skills - Sync Engine Setup](/hermes/skills/catalog/powersync-agent-skills-setup) - powersync-ja/agent-skills, 1.4K combined, 1 listings, 23 stars, MIT licence, official PowerSync skills for local-first sync between SQLite clients and Postgres

### New - December 2, 2026 Morning Sweep (14 publisher guides)

- [ARC-1 - SAP ABAP MCP Server Setup](/hermes/skills/catalog/arc-mcp-setup) - arc-mcp/arc-1, 7.2K combined, 23 listings, 279 stars, MIT licence, 23 SAP development skills that drive the ARC-1 SAP ADT MCP server, from ABAP explanation and clean-core audits to unit tests and transport review
- [Odoo Agent Skills - Version-Aware Odoo Development Setup](/hermes/skills/catalog/unclecatvn-agent-skills-setup) - unclecatvn/agent-skills, 6.7K combined, 16 listings, 155 stars, MIT licence, version-aware Odoo 16-19 reference packs and a trace-first workflow that ground agents in real Odoo source instead of model memory
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup) - kajisho5/ffmpeg-skill, 4.3K combined, 18 listings, 13,560 stars, MIT licence, 41 local FFmpeg tools with a machine-readable contract and an MCP server for cutting, captions, reframing, loudness and platform exports
- [IP as Logo - Mascot Logo Design Skill Setup](/hermes/skills/catalog/ip-as-logo-setup) - s1dashu/ip-as-logo-skill, 4.1K combined, 1 listings, 6,782 stars, MIT licence, one compact skill for highly simplified, rounded, neo-skeuomorphic IP mascot logos with strict complexity limits
- [Video Spec Builder - Shot List to Render Setup](/hermes/skills/catalog/video-spec-builder-setup) - feicaiclub/video-spec-builder, 4.0K combined, 1 listings, 1,088 stars, MIT licence, turns a video idea into a shot-by-shot spec file precise to the second, then hands it to HyperFrames for rendering
- [Figwright - Two-Way Figma MCP Server Setup](/hermes/skills/catalog/figwright-setup) - awdr74100/figwright, 3.9K combined, 4 listings, 1,621 stars, MIT licence, free two-way Figma MCP server that turns designs into framework-aware code and pushes code back to the canvas
- [OpenShell - Agent Runtime Sandbox Skills Setup](/hermes/skills/catalog/openshell-setup) - ai-openshell/openshell, 3.2K combined, 4 listings, 22,136 stars, Apache-2.0 licence, four skills that drive the OpenShell sandbox runtime for autonomous agents: CLI, policy generation, gateway and inference debugging
- [Trainer Skills - Consultant and Workshop Toolkit Setup](/hermes/skills/catalog/jackyshen-skills-setup) - mebusw/awesome-jackyshen-skills, 3.0K combined, 21 listings, 4 stars, MIT licence, ten consultant and trainer skills built on McKinsey frameworks, ORID, Bloom's Taxonomy and NLP patterns for workshops, articles and scripts
- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup) - atxp-dev/cli, 3.0K combined, 4 listings, 11 stars, no LICENSE file, ATXP CLI plus memory, git and backup skills for building web agents with OAuth and payment capabilities
- [Skill Stack - Context Engineering Skills Setup](/hermes/skills/catalog/skill-stack-setup) - cdeistopened/skill-stack, 2.9K combined, 44 listings, 32 stars, MIT licence, context-engineering marketplace and newsletter skills for YouTube scripts, image prompts, anti-AI writing and research workflows
- [Cinematic Skill - Code-Built Film Production Setup](/hermes/skills/catalog/cinematic-film-setup) - moh4696/cinematic-skill, 2.7K combined, 1 listings, 1,253 stars, MIT licence, one skill that turns a coding agent into a director for narrated cinematic films built entirely from code
- [Serenity Skill - Supply Chain Stock Research Setup](/hermes/skills/catalog/serenity-skill-setup) - muxuuu/serenity-skill, 2.5K combined, 1 listings, 4,196 stars, MIT licence, supply-chain bottleneck research method packaged as an agent skill for screening stocks and fund directions
- [OpenScreen - Demo Recording Skills Setup](/hermes/skills/catalog/openscreen-setup) - getopenscreen/openscreen, 2.1K combined, 8 listings, 8,611 stars, MIT licence, eight skills around a free open-source GPU-accelerated screen recorder that turns a screen recording into a demo video
- [Notion Plugin - Official Claude Code Integration Setup](/hermes/skills/catalog/notion-plugin-setup) - makenotion/claude-code-notion-plugin, 2.1K combined, 12 listings, 516 stars, no license file, official Notion plugin bundling Notion skills, the Notion MCP server and slash commands for knowledge capture and project digests

### New - December 1, 2026 Evening Sweep (14 publisher guides)

- [Claude Software Skills - Coding Skills Collection Setup](/hermes/skills/catalog/claude-software-skills-setup) - miles990/claude-software-skills, 7.3K combined, 56 listings, 26 stars, MIT licence, 47 domain-organized software development skills plus an Auto-Dev human-in-the-loop workflow that turns an issue label into a reviewed pull request
- [Factory Plugins - Official Plugin Marketplace Setup](/hermes/skills/catalog/factory-plugins-setup) - factory-ai/factory-plugins, 5.3K combined, 37 listings, 133 stars, no LICENSE file, Factory official plugin marketplace for its coding agent, led by a no-use-effect React rule, human writing, simplification and security review skills
- [Blender Product Skills - 3D and Camera Workflow Setup](/hermes/skills/catalog/blender-product-skills-setup) - kevinbadi/blender-skills, 5.0K combined, 16 listings, 428 stars, no LICENSE file, Blender skills for agents that turn product photos into 3D scenes, textures and camera moves, then export to Three.js
- [Managed Code Dotnet Skills - .NET Skill Catalog Setup](/hermes/skills/catalog/managedcode-dotnet-skills-setup) - managedcode/dotnet-skills, 4.9K combined, 96 listings, 528 stars, MIT licence, 96 .NET skills across ASP.NET Core, WPF, C# 14, EF Core, testing, code analysis and architecture, with a CLI and orchestration agents
- [Corporate Role Skills - Role-Based Claude Skills Setup](/hermes/skills/catalog/corporate-role-skills-setup) - w95/awesome-claude-corporate-skills, 4.3K combined, 96 listings, 349 stars, MIT licence, 166 role-organized corporate skills spanning executive, finance, HR, marketing, sales, legal, operations, product and procurement work
- [ServiceNow Skills - Enterprise Platform Skill Library Setup](/hermes/skills/catalog/servicenow-skills-setup) - happy-technologies-llc/happy-platform-skills, 4.2K combined, 96 listings, 42 stars, Apache-2.0 licence, 180+ ServiceNow skills for admins and developers, from script includes and REST APIs to SLAs, request fulfilment, dashboards and automated testing
- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup) - masriyan/claude-code-cybersecurity-skill, 4.2K combined, 45 listings, 621 stars, NOASSERTION licence field, 22 cybersecurity skills covering threat hunting, reverse engineering, incident response, log and network analysis, GRC and AI security
- [ScreenCI - Tutorial Videos From One Prompt Setup](/hermes/skills/catalog/screenci-setup) - screenci/screenci, 3.5K combined, 2 listings, 4 stars, MIT licence, turns a product URL or repo into silent narrated tutorial videos with a Playwright capture lane
- [Awwwards Animations - Web Animation Skill Setup](/hermes/skills/catalog/awwwards-animations-setup) - devmartinese/awwwards-animations-skill, 3.4K combined, 1 listings, 15 stars, no LICENSE file, one React animation skill covering scroll, physics, audio, geometric and 3D motion libraries
- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup) - syntax-syndicate/marketing-skills, 3.3K combined, 40 listings, 89 stars, MIT licence, CRO, copywriting, SEO, competitive research and growth-engineering skills sharing one product marketing context document
- [Research Workflow Skills - Academic Research Setup](/hermes/skills/catalog/research-workflow-skills-setup) - luwill/research-skills, 3.3K combined, 11 listings, 896 stars, no LICENSE file, academic research skills for proposals, literature scouting, paper analysis, reviews and slide decks
- [dtctl - Dynatrace Platform CLI Skills Setup](/hermes/skills/catalog/dynatrace-dtctl-setup) - dynatrace/dtctl, 2.8K combined, 3 listings, 208 stars, Apache-2.0 licence, the dtctl CLI plus agent skills for operating Dynatrace platform resources and releasing it
- [Production Grade Skills - Agent Engineering Setup](/hermes/skills/catalog/production-grade-skills-setup) - a-tokyo/agent-skills, 2.8K combined, 6 listings, 18 stars, MIT licence, production-grade engineering, verification, database documentation and skill-authoring patterns for agents
- [DevOps Skills - Field Guide Library Setup](/hermes/skills/catalog/devops-skills-setup) - arjunprabhulal/devops-skills, 2.0K combined, 88 listings, 8 stars, MIT licence, 88 DevOps field guides from CI pipelines and Kubernetes to observability, performance tuning and FinOps
### New - December 1, 2026 Morning Sweep (12 publisher guides)

- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup) - digitalsamba/agent-video-toolkit, 41.2K combined, 18 listings, 2,902 stars, MIT licence, Make videos with your coding agent: script, AI voiceover, music, video clips and render, on open-source models that cost cents
- [Replica Skill - App Cloning Suite Setup](/hermes/skills/catalog/jakeschincariol-replica-skill-setup) - jakeschincariol/replica-skill, 22.6K combined, 11 listings, 11,091 stars, MIT licence, Eleven free Claude skills that clone any app: reverse-engineer it, rebuild it, test it for bugs, then fix what its users hate. Free, MIT
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup) - vincentwei1021/video-shotcraft, 11.9K combined, 1 listings, 23,968 stars, Apache-2.0 licence, AI video skill for Claude Code & Codex - cinematic, editable product promos with Remotion: 124 shot recipe cards, 150 motion previews, beat sync,...
- [LTK - Claude Code Development Toolkit Setup](/hermes/skills/catalog/eyadsibai-ltk-setup) - eyadsibai/ltk, 9.6K combined, 96 listings, 7 stars, no LICENSE file licence, 
- [Agentic Coding - Agent Rules and Skills Setup](/hermes/skills/catalog/sammcj-agentic-coding-setup) - sammcj/agentic-coding, 8.8K combined, 96 listings, 175 stars, Apache-2.0 licence, Agentic Coding Rules, Templates etc
- [Skybridge - MCP Apps Framework Setup](/hermes/skills/catalog/alpic-skybridge-setup) - alpic-ai/skybridge, 8.6K combined, 4 listings, 2,212 stars, MIT licence, Skybridge is a full-stack TypeScript framework for MCP Apps and ChatGPT Apps. Type-safe. React-powered. Platform-agnostic
- [Clanker Discipline - Agent Coding Discipline Setup](/hermes/skills/catalog/clanker-discipline-setup) - gbasin/clanker-discipline, 7.5K combined, 1 listings, 22 stars, no LICENSE file licence, An agent skill designed to discipline coding agents against state explosion, grab-bag models, and mutation ambiguity
- [MCP Ext Apps - Interactive UI Skills Setup](/hermes/skills/catalog/mcp-ext-apps-setup) - modelcontextprotocol/ext-apps, 6.4K combined, 5 listings, 3,178 stars, NOASSERTION licence, Official repo for spec & SDK of MCP Apps protocol - standard for UIs embedded AI chatbots, served by MCP servers
- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup) - genspark-ai/genoffice, 5.5K combined, 43 listings, 13,218 stars, Apache-2.0 licence, Free, open-source AI Office suite: Docs, Sheets, Slides, PDF, Markdown and HTML editors with a built-in AI agent, plus a `genoffice` CLI and agent...
- [OpenHands Extensions - Agent Skills Registry Setup](/hermes/skills/catalog/openhands-extensions-setup) - openhands/extensions, 4.9K combined, 89 listings, 190 stars, MIT licence, Public registry for OpenHands extensions
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup) - waybarrios/opencode-power-pack, 4.7K combined, 56 listings, 562 stars, MIT licence, 55 rigorous skills for Claude Code, Codex, OpenCode 1 and 2, and Pi: code review, security audit, feature development, frontend design, MCP tools,...
- [ara.so OpenClaw Config - Agent Operations Setup](/hermes/skills/catalog/adisinghstudent-ara-so-setup) - adisinghstudent/ara.so, 2.9K combined, 5 listings, 13 stars, no LICENSE file licence, OpenClaw operations skill for AI agents - 1.5K installs on skills.sh

### New - November 30, 2026 Evening Sweep (13 publisher guides)

- [Claude Settings - Claude Code Configuration Setup](/hermes/skills/catalog/jmsktm-claude-settings-setup) - jmsktm/claude-settings, 22,744 combined, 96 listings, 10 stars, no LICENSE file, 96 role and configuration skills for Claude Code, from construction estimating to YouTube optimisation
- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup) - jame581/godotprompter, 14,121 combined, 68 listings, 1,009 stars, MIT licence, Agentic skills framework for Godot 4.x. Domain-specific skills for AI coding agents (Claude Code, Copilot, Antigravity, Cursor)
- [QMD Skills - Local Markdown Search Engine Setup](/hermes/skills/catalog/tobi-qmd-setup) - tobi/qmd, 6,489 combined, 2 listings, 31,751 stars, MIT licence, mini cli search engine for your docs, knowledge bases, meeting notes, whatever. Tracking current sota approaches while being all local
- [CesiumJS Agent Skills - 3D Geospatial Suite Setup](/hermes/skills/catalog/cesiumgs-cesiumjs-skills-setup) - cesiumgs/cesiumjs-skills, 4,373 combined, 15 listings, 199 stars, Apache-2.0 licence, Curated agent skills for CesiumJS development
- [AdsPower Browser - Skill, MCP and CLI Setup](/hermes/skills/catalog/adspower-adspower-browser-setup) - adspower/adspower-browser, 4,339 combined, 1 listings, 162 stars, MIT licence, AdsPower Skill & MCP & CLI for using the AdsPower LocalAPI
- [Flight Search - Google Flights Agent Skill Setup](/hermes/skills/catalog/skillhq-flight-search-setup) - skillhq/flight-search, 3,213 combined, 1 listings, 36 stars, MIT licence, Google Flights search skill for Claude Code - find flight prices and schedules via browser automation
- [Agent React DevTools - React Runtime Debugging Setup](/hermes/skills/catalog/callstackincubator-agent-react-devtools-setup) - callstackincubator/agent-react-devtools, 2,678 combined, 1 listings, 252 stars, MIT licence, Gives AI agents access to React DevTools ⚛️🤖
- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup) - sawyerhood/dev-browser, 2,641 combined, 1 listings, 6,764 stars, MIT licence, A Claude Skill to give your agent the ability to use a web browser
- [Captain Obvious - Dead-Test Cleanup Skill Setup](/hermes/skills/catalog/shmulc8-captain-obvious-setup) - shmulc8/captain-obvious, 2,636 combined, 1 listings, 18 stars, MIT licence, Deterministic scanner that deletes tests that can never fail - asks the type checker instead of an LLM. TypeScript (Jest/Vitest/bun:test) + Python (pytest/mypy)
- [Deepgram Skills - Speech and Voice Agent Suite](/hermes/skills/catalog/deepgram-skills-setup) - deepgram/skills, 2,420 combined, 13 listings, 28 stars, no LICENSE file, Deepgram official agent skills for speech to text, text to speech and voice agent setup
- [Runable Memory - Agent Memory Store Setup](/hermes/skills/catalog/runablehq-memory-setup) - runablehq/memory, 2,397 combined, 1 listings, 6 stars, no LICENSE file, A memory skill for your agents
- [Unity Agent Plugin - Official Game Dev Skills Setup](/hermes/skills/catalog/unity-technologies-unity-agent-plugin-setup) - unity-technologies/unity-agent-plugin, 2,295 combined, 41 listings, 692 stars, NOASSERTION licence, Unity plugin for third-party agent platforms
- [Upstash Redis JS - Serverless Redis Client Setup](/hermes/skills/catalog/upstash-redis-js-setup) - upstash/redis-js, 2,020 combined, 1 listings, 989 stars, MIT licence, HTTP based Redis Client for Serverless and Edge Functions

### New - November 30, 2026 Morning Sweep (13 publisher guides)

- [TStack - Agentic Coding Workflow Skills](/hermes/skills/catalog/tstack-setup) - t3dotgg/tstack, 16,308 combined, 9 listings, 4465 stars, MIT licence, agentic coding loop skills (planning, PR babysitting, PR filing, takeover)
- [AI Marketing Skills - GTM and Content Suite](/hermes/skills/catalog/brianrwagner-ai-marketing-skills-setup) - brianrwagner/ai-marketing-skills, 10,736 combined, 28 listings, 465 stars, MIT licence, twenty AI-executed marketing skills for positioning, LinkedIn, content and outreach
- [Tartine Skills - Engineering and Swift Workflows](/hermes/skills/catalog/tartinerlabs-skills-setup) - tartinerlabs/skills, 10,505 combined, 42 listings, 9 stars, MIT licence, git and GitHub automation, refactoring, security audits and Swift/iOS specialists
- [Agent Studio - 96-Skill Agent Toolkit](/hermes/skills/catalog/oimiragieo-agent-studio-setup) - oimiragieo/agent-studio, 10,456 combined, 96 listings, 48 stars, no LICENSE file, a large per-language and per-tool rules and skills library with expert packs
- [Dalestudy Skills - Web and DevOps Skill Library](/hermes/skills/catalog/dalestudy-skills-setup) - dalestudy/skills, 5,374 combined, 11 listings, 4 stars, MIT licence, frontend (React, Storybook, Bun, TypeScript) and DevOps (GitHub Actions, MCP, Cloudflare) skills
- [OpenRouter Agent Skills - Agent Builder](/hermes/skills/catalog/openrouter-agent-skills-setup) - openrouterarchived/agent-skills, 4,714 combined, 3 listings, 28 stars, no LICENSE file, build agents on the OpenRouter API (create-agent and TypeScript SDK), archived repo
- [Minecraft Agent Skills - Mod and Datapack Suite](/hermes/skills/catalog/minecraft-agent-skills-setup) - jahrome907/minecraft-agent-skills, 4,511 combined, 13 listings, 219 stars, MIT licence, Minecraft modding, datapacks, resource packs, server admin and WorldEdit
- [Pi Skills - Search, Media and Google Tools](/hermes/skills/catalog/pi-skills-setup) - badlogic/pi-skills, 4,500 combined, 8 listings, 2682 stars, MIT licence, web search, YouTube transcripts, transcription, browser tools and Google Calendar/Drive/Gmail CLIs
- [Three Agent Skills - Three.js and R3F Standards](/hermes/skills/catalog/three-agent-skills-setup) - emalorenzo/three-agent-skills, 3,666 combined, 2 listings, 80 stars, no LICENSE file, best-practice skills for Three.js and React Three Fiber
- [Spatie Guidelines - Laravel and PHP Standards](/hermes/skills/catalog/spatie-guidelines-skills-setup) - spatie/guidelines-skills, 3,356 combined, 4 listings, 101 stars, MIT licence, opinionated coding guidelines for Laravel/PHP, security, JavaScript and version control
- [Kamui Skills - Review and Publish Loop Suite](/hermes/skills/catalog/kamui-skills-setup) - kamui/skills, 3,200 combined, 10 listings, 0 stars, no LICENSE file, autonomous code review, resolve-review and implement-and-publish loop skills
- [AutoCLI Skill - Social and Web CLI Automation](/hermes/skills/catalog/autocli-skill-setup) - nashsu/autocli-skill, 2,975 combined, 2 listings, 938 stars, no LICENSE file, reach many social and web platforms through a CLI reusing an existing Chrome login, no API keys
- [Schwepps Skills - SEO, LinkedIn and Music](/hermes/skills/catalog/schwepps-skills-setup) - schwepps/skills, 2,931 combined, 8 listings, 17 stars, MIT licence, SEO/AEO audits, LinkedIn personal branding, Suno music generation and Solidity auditing

### New - November 26, 2026 Evening Sweep (16 publisher guides)

- [Chalk AI Plugins - Claude Code & Codex Marketplace Setup](/hermes/skills/catalog/chalk-ai-chalk-ai-plugins-setup) - chalk-ai/chalk-ai-plugins, 11,209 combined, 5 listings, 0 stars, no LICENSE file, Chalk's Claude Code and Codex plugin marketplace: five skills for resolver acceleration, vLLM model benchmarking, function deployment and plan-cache debugging
- [Vinext - Next.js on Vite Migration Skill Setup](/hermes/skills/catalog/cloudflare-vinext-setup) - cloudflare/vinext, 10,295 combined, 1 listings, 9,414 stars, MIT licence, Cloudflare's agent skill for migrating Next.js apps onto vinext, the Vite reimplementation of the Next.js API surface with Workers as the primary deploy target
- [OpenMotion - Open-Source Motion Graphics Studio Setup](/hermes/skills/catalog/nexu-io-openmotion-setup) - nexu-io/openmotion, 9,848 combined, 94 listings, 16,780 stars, Apache-2.0 licence, an open-source agentic video studio and CapCut alternative: reference video to editable HTML/CSS/JS motion graphics, rendered to MP4 for YouTube, Shorts, Reels and TikTok
- [Coji Natural Japanese - Japanese Business Writing Setup](/hermes/skills/catalog/coji-natural-japanese-setup) - coji/natural-japanese, 6,193 combined, 2 listings, 2,089 stars, MIT licence, a Japanese business writing suite that revises meeting minutes, investigation reports, PR descriptions and customer documents into readable natural Japanese
- [prompts.chat - Prompt Lookup, Translation and Widget Skills](/hermes/skills/catalog/f-prompts.chat-setup) - f/prompts.chat, 5,807 combined, 4 listings, 178,621 stars, NOASSERTION licence, the skills behind prompts.chat, the community prompt library formerly known as Awesome ChatGPT Prompts: prompt and skill lookup, book translation and widget generation
- [SonarQube Agent Plugins - Code Quality Skills Setup](/hermes/skills/catalog/sonarsource-sonarqube-agent-plugins-setup) - sonarsource/sonarqube-agent-plugins, 4,155 combined, 13 listings, 118 stars, NOASSERTION licence, SonarSource's official plugin suite that wires SonarQube Cloud, Server and Community Build into the agent coding loop with quality gates, issue retrieval and fixes
- [ZRT AI Lab OpenCode Skills - Chinese Video Publisher Setup](/hermes/skills/catalog/zrt-ai-lab-opencode-skills-setup) - zrt-ai-lab/opencode-skills, 3,693 combined, 30 listings, 305 stars, no LICENSE file, 30 OpenCode and OpenClaw skills led by Chinese-market short-video tooling: the videocut family, Douyin and WeChat video automation, plus research and dev utilities
- [Serac Skills - ServiceNow MCP Agent Guides Setup](/hermes/skills/catalog/serac-labs-serac-setup) - serac-labs/serac, 3,412 combined, 73 listings, 77 stars, Apache-2.0 licence, a ServiceNow MCP server exposing 400+ snow_ tools over stdio or streamable HTTP, plus 73 skill guides that teach an agent to use them for ITSM and platform work
- [IM NOT AI - Korean AI Text Humanizer Setup](/hermes/skills/catalog/epoko77-ai-im-not-ai-setup) - epoko77-ai/im-not-ai, 3,364 combined, 5 listings, 6,800 stars, MIT licence, a Korean AI-text humanizer that detects machine-written Hangul tells and rewrites style, rhythm and wording while leaving facts, numbers and quotes untouched
- [Video Lens - YouTube Link Summarizer Skill Setup](/hermes/skills/catalog/kar2phi-video-lens-setup) - kar2phi/video-lens, 3,213 combined, 3 listings, 142 stars, MIT licence, a three-skill suite that turns a YouTube link into an executive summary, timestamped outline and key points shown beside the playing video
- [Weights & Biases Skills - ML Experiment Tracking and Tracing](/hermes/skills/catalog/wandb-skills-setup) - wandb/skills, 3,122 combined, 5 listings, 76 stars, Apache-2.0 licence, Weights & Biases' official agent skills for training models, logging metrics, evaluating runs and tracing agents through W&B and Weave
- [PeterHdd Agent Skills - Role-Based Engineering Setup](/hermes/skills/catalog/peterhdd-agent-skills-setup) - peterhdd/agent-skills, 2,923 combined, 19 listings, 12 stars, MIT licence, nine role-based engineering packs (security engineer, senior developer, backend architect, system designer, devops automator and more) built to the Agent Skills spec
- [Skills IL Localization - Hebrew and RTL Skills Setup](/hermes/skills/catalog/skills-il-localization-setup) - skills-il/localization, 2,631 combined, 16 listings, 28 stars, MIT licence, Hebrew and RTL localization skills: content writing, Tailwind RTL presets, i18n, document generation, OCR and Israeli accessibility compliance, plus consumer helpers
- [OpenTelemetry Agent Skills - Instrumentation and SDK Setup](/hermes/skills/catalog/ollygarden-opentelemetry-agent-skills-setup) - ollygarden/opentelemetry-agent-skills, 2,525 combined, 29 listings, 126 stars, Apache-2.0 licence, vendor-neutral OpenTelemetry skills covering semantic conventions, collector configuration, SDK versions and per-language instrumentation for coding agents
- [Bitbucket CLI (bkt) - Bitbucket Workflows Agent Skill Setup](/hermes/skills/catalog/avivsinai-bitbucket-cli-setup) - avivsinai/bitbucket-cli, 2,113 combined, 1 listings, 268 stars, MIT licence, the bkt Bitbucket Cloud and Data Center CLI, taught to agents for pull requests, pipelines and repository work with 19 rules reference files
- [Canvas LMS MCP - Teaching Operations Skills Setup](/hermes/skills/catalog/vishalsachdev-canvas-mcp-setup) - vishalsachdev/canvas-mcp, 2,050 combined, 10 listings, 340 stars, MIT licence, the Canvas LMS MCP server with classroom skills for week planning, bulk grading, peer review, discussion facilitation, course building and accessibility audits
### New - November 26, 2026 Morning Sweep (19 publisher guides)

- [FastAPI - Official FastAPI Agent Skill Setup](/hermes/skills/catalog/fastapi-setup) - fastapi/fastapi, 16,588 combined, 1 listings, 105,048 stars, MIT licence, the official FastAPI repository's single agent skill: best practices for path operations, Pydantic models, dependencies, streaming responses and serving frontend apps
- [Claude Code Tauri Skills - Tauri v2 Development Setup](/hermes/skills/catalog/claude-code-tauri-skills-setup) - dchuk/claude-code-tauri-skills, 8,399 combined, 39 listings, 36 stars, no LICENSE file, 39 Claude Code skills for Tauri v2 desktop development across setup, security, development and distribution
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup) - liamrjohnston/remotion-motion-graphics-skill, 8,230 combined, 4 listings, 182 stars, MIT licence, four Remotion motion-graphics skills for cinematic camera moves, article highlights and terminal inserts in AI video workflows
- [Superpowers Laravel - Laravel Skills for Claude Code Setup](/hermes/skills/catalog/superpowers-laravel-setup) - jpcaparas/superpowers-laravel, 7,230 combined, 57 listings, 157 stars, MIT licence, a Laravel plugin on the Superpowers framework with TDD, Eloquent, queue and quality-gate skills plus a SessionStart hook that detects Laravel apps
- [Angular Best Practices - Agent Rules and Library Skills](/hermes/skills/catalog/angular-best-practices-setup) - alfredoperez/angular-best-practices, 5,873 combined, 12 listings, 36 stars, no LICENSE file, curated Angular best practices for AI agents, archived on GitHub in March 2026
- [Herk Edit Kit - AI Video Editing Setup](/hermes/skills/catalog/herk-edit-kit-setup) - nateherkai/herk-edit-kit, 4,046 combined, 14 listings, 3,176 stars, NOASSERTION licence field, Nate Herk's transcript-driven video editing kit with 406 motion-graphics cards and HyperFrames templates
- [Beautiful Rust - Idiomatic Rust Skills Setup](/hermes/skills/catalog/beautifulrust-setup) - morganlinton/beautifulrust, 3,761 combined, 3 listings, 2,143 stars, MIT licence, three Rust skills that teach a coding agent to write, review and port idiomatic Rust, plus a tested clippy config
- [HelixDB Skills - Query, Memory, and Foundry MCP Setup](/hermes/skills/catalog/helixdb-skills-setup) - helixdb/skills, 3,705 combined, 18 listings, 6 stars, MIT licence, agent skills and the Helix MCP for a cited knowledge graph of your data with graph and vector queries
- [Claude Elixir Phoenix - Elixir/Phoenix Plugin Setup](/hermes/skills/catalog/claude-elixir-phoenix-setup) - oliver-kriska/claude-elixir-phoenix, 3,602 combined, 96 listings, 578 stars, MIT licence, an Elixir/Phoenix/LiveView Claude Code plugin with 26 specialist agents, Iron Laws enforcement and Tidewave MCP integration
- [Astro Skills - Contributor and PR Workflows Setup](/hermes/skills/catalog/astro-setup) - withastro/astro, 3,579 combined, 10 listings, 64,220 stars, NOASSERTION licence field, the official Astro framework repository's agent skills for content-driven websites
- [Souliane Skills - Python, Django and Codebase Review Setup](/hermes/skills/catalog/souliane-skills-setup) - souliane/skills, 3,415 combined, 9 listings, 1 stars, MIT licence, Python, Django and codebase-review skills (ac-python, ac-django, ac-reviewing-codebase) from a publisher with no repository description
- [vladmdgolam Agent Skills - Blender and Cinema 4D Setup](/hermes/skills/catalog/vladmdgolam-agent-skills-setup) - vladmdgolam/agent-skills, 3,367 combined, 12 listings, 9 stars, MIT licence, Blender and Cinema 4D MCP bridges plus visual-feedback and reverse-engineering skills for 3D and design agents
- [Amethyst Skills - Kotlin & Compose Expertise Setup](/hermes/skills/catalog/amethyst-setup) - vitorpamplona/amethyst, 3,131 combined, 25 listings, 1,626 stars, MIT licence, Kotlin Multiplatform and Jetpack Compose expertise skills drawn from the Amethyst Nostr client for Android
- [Drupal Claude Skills - Drupal Development Setup](/hermes/skills/catalog/drupal-claude-skills-setup) - grasmash/drupal-claude-skills, 3,102 combined, 24 listings, 85 stars, MIT licence, Drupal skills and subagents for config management, contrib updates, security and DDEV, from a repository with an empty description on skills.sh
- [Wren AI Skills - Governed Text-to-SQL Setup](/hermes/skills/catalog/wrenai-setup) - canner/wrenai, 2,865 combined, 6 listings, 18,407 stars, NOASSERTION licence field, Wren AI GenBI skills that turn natural-language questions into trusted SQL and dashboards through an open context layer
- [Drupal Canvas Skills - Code Components Setup](/hermes/skills/catalog/drupal-canvas-skills-setup) - drupal-canvas/skills, 2,805 combined, 17 listings, 3 stars, MIT licence, Drupal Canvas Code Component skills for React/JSX components with metadata, styling and Storybook workflows
- [Drupal AI - Drupal 11 Toolkit Setup](/hermes/skills/catalog/drupal-ai-setup) - edutrul/drupal-ai, 2,129 combined, 35 listings, 75 stars, MIT licence, a Drupal 11 operating environment with 35 skills, 10 subagents, 8 slash commands and rules tuned for Claude Code, Codex, Cursor and Copilot
- [Altinity Skills - ClickHouse DBA and Dev Setup](/hermes/skills/catalog/altinity-skills-setup) - altinity/altinity-skills, 1,948 combined, 27 listings, 18 stars, Apache-2.0 licence, Altinity's ClickHouse development and DBA skills covering queries, schemas, caches and cluster operations
- [WooCommerce Skills - Store Operations via REST API Setup](/hermes/skills/catalog/woocommerce-skill-setup) - navarroido/woocommerce-skill, 1,911 combined, 56 listings, 8 stars, MIT licence, WooCommerce skills on a claude/woocommerce-ai-skills branch covering store building and product work
### New - November 25, 2026 Evening Sweep (14 publisher guides)

- [Continuous Claude - Context Management for Claude Code Setup](/hermes/skills/catalog/parcadei-continuous-claude-v3-setup) - parcadei/continuous-claude-v3, 53,409 combined, 96 listings, 3,953 stars, MIT licence, a persistent, learning, multi-agent development environment built on Claude Code, where hooks maintain state through ledgers and handoffs so work resumes across sessions
- [Flue - Desktop Software Control for Agents Setup](/hermes/skills/catalog/sfkislev-flue-setup) - sfkislev/flue, 31,135 combined, 11 listings, 112 stars, MIT licence, a small bridge that lets coding agents drive desktop software directly from the shell with a single pip install and no MCP servers
- [StyleSeed Skills - Design Method Engine Setup](/hermes/skills/catalog/bitjaru-styleseed-setup) - bitjaru/styleseed, 19,082 combined, 30 listings, 1,056 stars, MIT licence, an open-source design-method engine for Claude Code, Codex and Cursor.
- [Grimoire Skills - Financial Intent Language Setup](/hermes/skills/catalog/franalgaba-grimoire-setup) - franalgaba/grimoire, 18,384 combined, 11 listings, 6 stars, no LICENSE file, a language for agents to express financial intent with readable, brace-delimited syntax and deterministic execution
- [Allium Skills - Specification Language Setup](/hermes/skills/catalog/juxt-allium-setup) - juxt/allium, 17,889 combined, 7 listings, 544 stars, MIT licence, a behavioural specification language an agent keeps alongside the code, capturing what the system should do in a form that persists across sessions
- [DeepSeek Stack - Agent Skills Collection Setup](/hermes/skills/catalog/aicodeking-deepseek-stack-setup) - aicodeking/deepseek-stack, 17,290 combined, 29 listings, 344 stars, MIT licence, a collection of 29 agent skills that make DeepSeek models (V4.1 Flash, V4 Pro) plan, verify, and ship like a much more expensive frontier model.
- [Nansen CLI - Onchain Data and Trading Skills Setup](/hermes/skills/catalog/nansen-ai-nansen-cli-setup) - nansen-ai/nansen-cli, 16,343 combined, 74 listings, 151 stars, MIT licence, a command-line interface for the Nansen API, built for AI agents to research on-chain data, manage wallets, and trade through `nansen trade`.
- [Easy Cheese - Portable Agent Skills Toolkit Setup](/hermes/skills/catalog/paulnsorensen-easy-cheese-setup) - paulnsorensen/easy-cheese, 15,427 combined, 23 listings, 19 stars, MIT licence, a portable, harness-agnostic Agent Skills toolkit that wraps a full software workflow in cheese-named skills.
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup) - boraoztunc/skills, 13,969 combined, 87 listings, 492 stars, MIT licence, a collection of Claude Code skills for copywriting, advertising, SEO, design, and frontend motion, each a self-contained SKILL.md that gives an agent deep domain knowledge.
- [Nonlooped Roblox Suite - Production Luau Skills Setup](/hermes/skills/catalog/nonlooped-roblox-suite-setup) - nonlooped/roblox-suite, 12,560 combined, 28 listings, 37 stars, MIT licence, a production-grade, opinionated skill set for AI agents and developers writing Roblox Luau.
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup) - abhigyanpatwari/gitnexus, 12,367 combined, 15 listings, 48,862 stars, NOASSERTION licence field, gitNexus, a zero-server code intelligence engine that indexes a codebase into a knowledge graph of symbols, calls, dependencies, and execution flows, then exposes it through an agent's MCP tools, a CLI, and a web graph explorer.
- [Blockbench MCP Skills - 3D Production Setup](/hermes/skills/catalog/jasonjgardner-blockbench-mcp-project-setup) - jasonjgardner/blockbench-mcp-project, 11,450 combined, 15 listings, 30 stars, Apache-2.0 licence, an example project that shows how to set up the Blockbench MCP server for agent use.
- [Comet Skills - Agent Workflow Harness Setup](/hermes/skills/catalog/rpamis-comet-setup) - rpamis/comet, 9,828 combined, 24 listings, 3,317 stars, MIT licence, a resumable long-running task workflow and Skill platform for agents.
- [Goal Workflow Skills - AI-Driven Dev Workflow Setup](/hermes/skills/catalog/smallnest-goal-workflow-setup) - smallnest/goal-workflow, 8,759 combined, 20 listings, 302 stars, MIT licence, an AI-driven development workflow that takes a feature from a Product Requirements Document to shipped code inside Claude Code.
### New - November 25, 2026 Morning Sweep (15 publisher guides)

- [Jess Agent Skills - GitHub Workflow Suite Setup](/hermes/skills/catalog/jssblck-agents-setup) - jssblck/agents, 17,568 combined, 27 listings, 0 stars, GPL-3.0 licence, a personal agent suite for GitHub work: PR merge and conflict resolution, release tagging, parallel agents, sops secret handling and code and test craft
- [BMad Test Architecture - Enterprise QA Skills Setup](/hermes/skills/catalog/bmad-test-architecture-enterprise-setup) - bmad-code-org/bmad-method-test-architecture-enterprise, 15,065 combined, 22 listings, 121 stars, NOASSERTION licence field with MIT stated in the README, an enterprise test-architecture layer over the BMad Method: test strategy, test design and QA review gates
- [RTK CLI Proxy - Token Reduction Skills Setup](/hermes/skills/catalog/rtk-ai-setup) - rtk-ai/rtk, 12,838 combined, 8 listings, 87,780 stars, Apache-2.0 licence, the skills that ship inside RTK, a single Rust binary that proxies common dev commands to cut LLM token consumption
- [rnskill Content Suite - Chinese AI Skills Setup](/hermes/skills/catalog/rnskill-setup) - pluviobyte/rnskill, 12,134 combined, 62 listings, 1,768 stars, NOASSERTION licence field with CC BY-NC 4.0 stated in the README, a Chinese-language content suite: short video, Xiaohongshu and Douyin, subtitles, covers, avatars, TTS and a business diagnostics toolkit
- [NicePkg AI Workflow - Prebuilt Skill Library Setup](/hermes/skills/catalog/nicepkg-ai-workflow-setup) - nicepkg/ai-workflow, 10,463 combined, 96 listings, 296 stars, MIT licence, 96 indexed workflow skills across content, marketing, video, stock trading and product-management bundles that each carry their own skill collection
- [SendAI Skills - Solana Agent Skill Marketplace Setup](/hermes/skills/catalog/sendaifun-skills-setup) - sendaifun/skills, 8,166 combined, 50 listings, 129 stars, Apache-2.0 licence, a public Solana skills marketplace: DeFi, infrastructure, trading, oracles and security, with wallet and key handling called out up front
- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/claude-seo-ai-setup) - hainrixz/claude-seo-ai, 7,275 combined, 34 listings, 87 stars, MIT licence, an SEO and AI-search toolkit: a two-score audit across traditional and generative search plus an opt-in fixer and a Node acquisition layer
- [Unity Skills - Game Development Automation Setup](/hermes/skills/catalog/unity-skills-setup) - besty0728/unity-skills, 6,981 combined, 92 listings, 1,974 stars, MIT licence, one Unity automation template plus 85 module docs that cover 55 REST tools and 30 advisory workflows for scenes, assets, animation and builds
- [Contentful Skills - Headless CMS Agent Setup](/hermes/skills/catalog/contentful-skills-setup) - contentful/skills, 5,870 combined, 12 listings, 43 stars, MIT licence, Contentful's own skills for building on the headless CMS: API work, content modelling, apps and the optimization SDK
- [Scientific Agent Skills - Research Workflow Setup](/hermes/skills/catalog/scientific-agent-skills-setup) - tondevrel/scientific-agent-skills, 5,760 combined, 62 listings, 25 stars, MIT licence, Python scientific-computing workflows for agents: numeric libraries, plotting, mesh and data-format tooling
- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup) - respira-press/agent-skills-wordpress, 5,523 combined, 56 listings, 51 stars, MIT licence, WordPress audit, optimize, fix and migrate skills that pair with a 220-tool MCP plugin, led by site onboarding and builder-to-builder migrations
- [tldraw Skills - Infinite Canvas SDK Setup](/hermes/skills/catalog/tldraw-skills-setup) - tldraw/tldraw, 5,085 combined, 28 listings, 51,584 stars, NOASSERTION licence field with a source-available tldraw licence, the skills that ship inside the tldraw infinite-canvas SDK repository: migrate, docs, unit tests, PR walkthroughs and release notes
- [Embedded Engineering Skills - Arduino Maker Setup](/hermes/skills/catalog/embedded-engineering-skills-setup) - wedsamuel1230/embedded-engineering-skills, 4,678 combined, 43 listings, 35 stars, MIT licence, Arduino and embedded-systems skills plus maker tooling: project scaffolding, datasheet interpretation, sensor and display work
- [Swan GTM Skills - Go-to-Market Suite Setup](/hermes/skills/catalog/swan-gtm-skills-setup) - swan-gtm/gtm-skills, 3,452 combined, 96 listings, 247 stars, MIT licence, open go-to-market skills organized per creator: ICP definition, signal sourcing, outreach sequences and positioning
- [Warp Oz Skills - Agent Skills Collection Setup](/hermes/skills/catalog/warpdotdev-oz-skills-setup) - warpdotdev/oz-skills, 3,381 combined, 15 listings, 823 stars, MIT licence, Warp's Oz agent skills: webapp testing, SEO and AEO audits, release and review routines

### New - September 30, 2026 Sweep (8 publisher guides)

- [Assistant UI Skills - AI Chat Interface Dev Suite Setup](/hermes/skills/catalog/assistant-ui-skills-setup)
- [Claude MPM Skills - 96-Skill Dev Toolchain Collection Setup](/hermes/skills/catalog/claude-mpm-skills-setup)
- [Dot Skills - 96-Skill Agent Engineering Collection Setup](/hermes/skills/catalog/dot-skills-setup)
- [Gemini Skills - Official Google AI Development Suite Setup](/hermes/skills/catalog/gemini-skills-setup)
- [Harmony Next Skills - HarmonyOS NEXT Dev Library Setup](/hermes/skills/catalog/harmony-next-skills-setup)
- [James Rochabrun Skills - Creative & Teaching Suite Setup](/hermes/skills/catalog/jamesrochabrun-skills-setup)
- [Meta Quest Agentic Tools - Horizon OS VR Dev Suite Setup](/hermes/skills/catalog/meta-quest-agentic-tools-setup)
- [Skill From Masters - Domain Expert Methodology Suite Setup](/hermes/skills/catalog/skill-from-masters-setup)

### New - September 29, 2026 Sweep (64 publisher guides)

- [AAHL Skills - Smart Home & TTS Setup](/hermes/skills/catalog/aahl-skills-setup)
- [Open WebSearch Skills - Agent Web Search Setup](/hermes/skills/catalog/open-websearch-setup)
- [Actionbook Rust Skills - Rust Guidelines Setup](/hermes/skills/catalog/actionbook-rust-skills-setup)
- [Aktsmm Agent Skills - Copilot & Claude Setup](/hermes/skills/catalog/aktsmm-agent-skills-setup)
- [OpenClaw Token Optimizer Skills - Setup](/hermes/skills/catalog/openclaw-token-optimizer-setup)
- [Bagelhole DevOps Security Skills - Setup](/hermes/skills/catalog/bagelhole-devops-security-skills-setup)
- [Bergside Design Skills - Design Systems Setup](/hermes/skills/catalog/bergside-awesome-design-skills-setup)
- [Boshu2 AgentOps Skills - AI Coding Ops Setup](/hermes/skills/catalog/boshu2-agentops-setup)
- [Celigo AI Skills - Celigo Integrations Setup](/hermes/skills/catalog/celigo-ai-skills-setup)
- [CodeStable Skills - AI Coding Workflow Setup](/hermes/skills/catalog/codestable-skills-setup)
- [Coleam00 Skills - PIV Loop & AI Layer Setup](/hermes/skills/catalog/coleam00-skills-setup)
- [CopilotKit Skills - Agent Frontend Stack Setup](/hermes/skills/catalog/copilotkit-copilotkit-skills-setup)
- [CopilotKit Skills - Dev Lifecycle Setup](/hermes/skills/catalog/copilotkit-skills-setup)
- [AI Dev Standards Skills - Design Setup](/hermes/skills/catalog/ai-dev-standards-skills-setup)
- [Decentraland SDK Skills - Scene Building Setup](/hermes/skills/catalog/decentraland-sdk-skills-setup)
- [Openwork Skills - Agent Workspace Setup](/hermes/skills/catalog/openwork-skills-setup)
- [Helmor Skills - Multi-Agent Workbench Setup](/hermes/skills/catalog/helmor-skills-setup)
- [Dotnet Skills - .NET AI Coding Setup](/hermes/skills/catalog/dotnet-skills-setup)
- [Animation Principles Skills - Motion Setup](/hermes/skills/catalog/dylantarre-animation-principles-setup)
- [Dzhng Skills - Software Factory Setup](/hermes/skills/catalog/dzhng-skills-setup)
- [Eachlabs Skills - Creative Generation Setup](/hermes/skills/catalog/eachlabs-skills-setup)
- [Flightclaw Skills - Flight Agent Setup](/hermes/skills/catalog/flightclaw-agents-setup)
- [Frames Engineering Skills - Agent Tools Setup](/hermes/skills/catalog/frames-engineering-skills-setup)
- [Gemini Watermark Remover Skills - Setup Guide](/hermes/skills/catalog/gemini-watermark-remover-setup)
- [Taches CC Resources Skills - Claude Tools Setup](/hermes/skills/catalog/taches-cc-resources-setup)
- [Google Antigravity SDK Skills - Setup Guide](/hermes/skills/catalog/google-antigravity-sdk-setup)
- [GSAP Skills - GreenSock Animation Platform Setup](/hermes/skills/catalog/greensock-gsap-skills-setup)
- [HeroUI Skills - React & React Native UI Component Setup](/hermes/skills/catalog/heroui-skills-setup)
- [Hedera Skills - Hedera Web3 Dev Tools Setup](/hermes/skills/catalog/hedera-skills-setup)
- [ClawHub Skill Vetting - Security Scanner Setup](/hermes/skills/catalog/clawhub-skill-vetting-setup)
- [Open Browser Use Skills - Browser Automation Setup](/hermes/skills/catalog/open-browser-use-setup)
- [Open Computer Use Skills - Codex Alternative Setup](/hermes/skills/catalog/open-computer-use-setup)
- [Jeff Allan Claude Skills - Full-Stack Dev Setup](/hermes/skills/catalog/jeffallan-claude-skills-setup)
- [Finance Skills - Financial Services Suite Setup](/hermes/skills/catalog/joellewis-finance-skills-setup)
- [Spellbook Skills - Cross-Runtime Setup](/hermes/skills/catalog/majiayu000-spellbook-setup)
- [Claude GTM Plugin Skills - GTM Teams Setup](/hermes/skills/catalog/claude-gtm-plugin-setup)
- [Luxor Claude Marketplace Skills Setup](/hermes/skills/catalog/luxor-claude-marketplace-setup)
- [Marimo Skills - Notebook Agents Setup](/hermes/skills/catalog/marimo-skills-setup)
- [Claude Skills Generator - Coding Setup](/hermes/skills/catalog/claude-skills-generator-setup)
- [Ant Design Skills - Official antd Agent Suite Setup](/hermes/skills/catalog/ant-design-skills-setup)
- [AntiGravity Lazy Pack Skills Setup](/hermes/skills/catalog/antigravity-lazy-pack-setup)
- [Microsoft Learn MCP Skills Setup](/hermes/skills/catalog/microsoft-learn-mcp-skills-setup)
- [Mindrally Skills - 255+ Coding Setup](/hermes/skills/catalog/mindrally-skills-setup)
- [Mosif16 Codex Skills - iOS Design Setup](/hermes/skills/catalog/mosif16-codex-skills-setup)
- [Context Engineering Skills Setup](/hermes/skills/catalog/context-engineering-skills-setup)
- [K-Skill - Korean Agent Skills Setup](/hermes/skills/catalog/k-skill-setup)
- [OKX OnchainOS Skills - Wallet & DEX Setup](/hermes/skills/catalog/okx-onchainos-skills-setup)
- [OKX CEX Agent Skills - Exchange Trading Suite Setup](/hermes/skills/catalog/okx-cex-agent-skills-setup)
- [OpenAI Agents Python Skills - Multi-Agent Setup](/hermes/skills/catalog/openai-agents-python-skills-setup)
- [PluggyAI Agent Skills - Open Finance Setup](/hermes/skills/catalog/pluggyai-agent-skills-setup)
- [Amplihack Skills - Agentic Coding Setup](/hermes/skills/catalog/amplihack-setup)
- [FreeRide Skill - Free AI for OpenClaw Setup](/hermes/skills/catalog/freeride-setup)
- [somasays Skill Creator - Claude Skills Setup](/hermes/skills/catalog/somasays-skill-creator-setup)
- [Awesome Cursor Skills - Cursor Agent Setup](/hermes/skills/catalog/awesome-cursor-skills-setup)
- [Tech Leads Club Skills - Secure Registry Setup](/hermes/skills/catalog/tech-leads-club-skills-setup)
- [GD Agentic Skills - Godot 4 Agent Setup](/hermes/skills/catalog/gd-agentic-skills-setup)
- [OpenUI Skill - Generative UI Setup](/hermes/skills/catalog/openui-setup)
- [travisjneuman/.claude Skills - Claude Toolkit Setup](/hermes/skills/catalog/travisjneuman-claude-toolkit-setup)
- [Upstash Skills - Serverless Backend Setup](/hermes/skills/catalog/upstash-skills-setup)
- [OpenViking Skills - Agent Context Database Setup](/hermes/skills/catalog/openviking-setup)
- [AI Berkshire Skills - Value Investing Setup](/hermes/skills/catalog/ai-berkshire-setup)
- [Phaser 4 GameDev Skills - Game Dev Setup](/hermes/skills/catalog/phaser4-gamedev-setup)
- [Nature Skills - Academic Writing Setup](/hermes/skills/catalog/nature-skills-setup)
- [Agent Email CLI Skill - Setup Guide](/hermes/skills/catalog/agent-email-cli-setup)
- [zc277584121 Marketing Skills - Content Ops Setup](/hermes/skills/catalog/zc277584121-marketing-skills-setup)
- [Claw Multi-Agent Skill - Setup Guide](/hermes/skills/catalog/claw-multi-agent-setup)
- [Ziniao Skills - ERP and Store Automation Setup](/hermes/skills/catalog/ziniao-open-skills-setup)


- [find-skills - Skill Discovery Tool for Hermes Agents](/hermes/skills/catalog/find-skills-setup)
- [skill-creator - Anthropic's Skill Creation Framework](/hermes/skills/catalog/skill-creator-setup)
- [Remotion Best Practices - Setup Guide](/hermes/skills/catalog/remotion-best-practices-setup)
- [browser-act - Record-and-Replay Browser Automation](/hermes/skills/catalog/browser-act-setup)
- [Firecrawl Workflows - Growth & Research Automation](/hermes/skills/catalog/firecrawl-workflows-setup)
- [Firecrawl Agent - AI-Powered Structured Data Extraction](/hermes/skills/catalog/firecrawl-agent-setup)
- [Agent Browser - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/agent-browser-setup)
- [Agent Flywheel Mega-Toolkit Setup Guide](/hermes/skills/catalog/agent-flywheel-setup)
- [agent-sessions - macOS Agent Session Browser Setup](/hermes/skills/catalog/agent-sessions-setup)
- [Agenthood - 14-Agent AI Engineering Team Setup Guide](/hermes/skills/catalog/agenthood-setup)
- [AgentMint Skills Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/agentmint-skills-setup)
- [AgentMemory Setup - Persistent Memory for Hermes Agents](/hermes/skills/catalog/agentmemory-setup)
- [Alibaba Cloud AIOps Skills - 270-Skill Cloud Operations](/hermes/skills/catalog/alibaba-cloud-aiops-skills-setup)
- [Alireza Rezvani Claude Skills - 341 production](/hermes/skills/catalog/alirezarezvani-claude-skills-setup)
- [Antigravity Manager - Multi-Account LLM Proxy & Rotation](/hermes/skills/catalog/antigravity-manager-setup)
- [Apify Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/apify-agent-skills-setup)
- [Apify Growth Skills - Lead Gen and Brand Monitoring](/hermes/skills/catalog/apify-growth-skills-setup)
- [Apify Ultimate Scraper](/hermes/skills/catalog/apify-ultimate-scraper-setup)
- [AccessLint Skills - WCAG 2.2 Accessibility Audit Suite Setup](/hermes/skills/catalog/accesslint-skills-setup)
- [Apidojo Agent Skills - 100-Skill Social & Market Data](/hermes/skills/catalog/apidojo-agent-skills-setup)
- [Apidojo Social Media Skills - 3-Skill Scraper Suite Setup](/hermes/skills/catalog/apidojo-social-media-skills-setup)
- [apple-calendar - Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/apple-calendar-setup)
- [arXiv - Academic Paper Search Setup Guide](/hermes/skills/catalog/arxiv-setup)
- [Ashima Meta-Routing Orchestration Setup Guide](/hermes/skills/catalog/ashima-setup)
- [AutoLoRA - Self-Fine-Tuning Hermes Skill Setup Guide](/hermes/skills/catalog/autolora-setup)
- [github/awesome-copilot](/hermes/skills/catalog/awesome-copilot-setup)
- [bb-browser-openclaw - Setup Guide](/hermes/skills/catalog/bb-browser-openclaw-setup)
- [Blacktwist Social Media Skills - 14-Skill Content Suite](/hermes/skills/catalog/blacktwist-social-media-skills-setup)
- [Blogwatcher - RSS/Atom Feed Monitoring for Hermes](/hermes/skills/catalog/blogwatcher-setup)
- [Blueprint Orchestration Setup Guide](/hermes/skills/catalog/blueprint-orchestration-setup)
- [browser-harness Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/browser-harness-setup)
- [Build MCP Server - Anthropic Official Setup Guide](/hermes/skills/catalog/build-mcp-server-setup)
- [cinematic-scroll-skill - Scroll-Driven Website Builder](/hermes/skills/catalog/cinematic-scroll-skill-setup)
- [Charlie Hills Social Media Skills - 17-Skill Content System](/hermes/skills/catalog/charlie-hills-social-media-skills-setup)
- [Claude Office Skills - CorpusIQ Docs](/hermes/skills/catalog/claude-office)
- [ClawDBot Feishu Suite Setup Guide](/hermes/skills/catalog/clawdbot-feishu-setup)
- [napoleond/clawdirect - Agent Self-Direction Framework](/hermes/skills/catalog/clawdirect-setup)
- [steipete/clawdis - 14 OpenClaw Skills](/hermes/skills/catalog/clawdis-setup)
- [cantinaxyz/clawdstrike - Agent Red-Team Security Testing](/hermes/skills/catalog/clawdstrike-setup)
- [ClawFu Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/clawfu-skills-setup)
- [ClawPilot Ecosystem - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/clawpilot-ecosystem-setup)
- [Claude Code Skills - Agentic Coding & Skill](/hermes/skills/catalog/claude-code-skills-setup)
- [Claude Handoff - Session Handoff Pattern for Hermes Agents](/hermes/skills/catalog/claude-handoff-setup)
- [Claude SEO - 31-Skill Universal SEO Suite Setup](/hermes/skills/catalog/claude-seo-setup)
- [Clean Slate - Session-End Verification Skill Setup Guide](/hermes/skills/catalog/clean-slate-setup)
- [Clerk Auth Skills - Authentication & User Management](/hermes/skills/catalog/clerk-auth-skills-setup)
- [CLI-Anything GUI Harnesses - Setup Guide](/hermes/skills/catalog/cli-anything-harnesses-setup)
- [CLI-Anything Hermes - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/cli-anything-hermes-setup)
- [Cline Skills - Official Cline 43-Skill Collection Setup](/hermes/skills/catalog/cline-skills-setup)
- [Codex - Delegate Coding Tasks to OpenAI Codex CLI](/hermes/skills/catalog/codex-setup)
- [Coding Posture - Task-Aware Working Modes Setup Guide](/hermes/skills/catalog/coding-posture-setup)
- [Chrome DevTools MCP Skills](/hermes/skills/catalog/chrome-devtools-mcp-skills-setup)
- [Hermes Communication Skills - CorpusIQ Docs](/hermes/skills/catalog/communication)
- [Content Strategy - Full Planning Framework for Hermes](/hermes/skills/catalog/content-strategy-setup)
- [ContextForge RAG - Hermes Agent Profile Setup Guide](/hermes/skills/catalog/context-forge-rag-setup)
- [Cron Design Workflow - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/cron-design-workflow-setup)
- [Deep Agents Memory - LangChain Persistent Memory](/hermes/skills/catalog/deep-agents-memory-setup)
- [Delegate Skills - Background Agent Delegation Setup Guide](/hermes/skills/catalog/delegate-skills-setup)
- [Design Judge Skills - Full Setup Guide for Hermes Agent](/hermes/skills/catalog/design-judge-skills-setup)
- [distribute-skill-to-all-agents - Setup Guide](/hermes/skills/catalog/distribute-skill-to-all-agents-setup)
- [Dogfood - Setup Guide for Hermes Agents](/hermes/skills/catalog/dogfood-setup)
- [Hermes ElevenLabs Skills - CorpusIQ Docs](/hermes/skills/catalog/elevenlabs)
- [Hermes Firebase Skills - CorpusIQ Docs](/hermes/skills/catalog/firebase)
- [Hermes Firecrawl Skills - CorpusIQ Docs](/hermes/skills/catalog/firecrawl)
- [GBrain Agent Operations - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/gbrain-agent-operations-setup)
- [Ghostwriter - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/ghostwriter-setup)
- [Guizang Social Card Skill - Setup Guide for Hermes Agents](/hermes/skills/catalog/guizang-social-card-skill-setup)
- [Hermes Google Workspace Skills - CorpusIQ Docs](/hermes/skills/catalog/google-workspace)
- [Halt-Catch-Fire Agent Skills - Setup Guide](/hermes/skills/catalog/halt-catch-fire-skills-setup)
- [Herman's Skill Playbook - Setup Guide](/hermes/skills/catalog/herman-skill-playbook-setup)
- [Hermes A2A Bridge Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/hermes-a2a-bridge-setup)
- [Hermes Advanced Memory - Setup Guide](/hermes/skills/catalog/hermes-advanced-memory-setup)
- [Hermes Agent - Core Official Skill Setup Guide](/hermes/skills/catalog/hermes-agent-setup)
- [Hermes Agent Self-Evolution - Auto-Learning Skill Framework](/hermes/skills/catalog/hermes-agent-self-evolution-setup)
- [Hermes Agent Skill Authoring - Official Guide for Writing](/hermes/skills/catalog/hermes-agent-skill-authoring-setup)
- [AGEL-Comp Safety Framework - Setup Guide](/hermes/skills/catalog/hermes-agel-comp-setup)
- [Hermes Agency - P2P Agent Collaboration Setup Guide](/hermes/skills/catalog/hermes-agency-setup)
- [Hermes AgentMesh Async Bus - Setup Guide](/hermes/skills/catalog/hermes-agentmesh-async-bus)
- [Hermes ArXiv Agent - ArXiv Paper Fetcher Setup](/hermes/skills/catalog/hermes-arxiv-agent-setup)
- [Hermes Bible Skill Setup - CorpusIQ Docs](/hermes/skills/catalog/hermes-bible-skill-setup)
- [Hermes Browser Extension for Chrome - Setup Guide](/hermes/skills/catalog/hermes-browser-extension-setup)
- [Hermes Client Web UI - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/hermes-client-web-ui-setup)
- [Cursor Delegate - Hermes Agent Skill for Cursor CLI](/hermes/skills/catalog/hermes-cursor-dispatcher-setup)
- [Datadog Agent Skills Setup Guide](/hermes/skills/catalog/datadog-agent-skills-setup)
- [Hermes Desktop Neo Theme - Setup Guide](/hermes/skills/catalog/hermes-desktop-neo-theme-setup)
- [Hermes Engineering Curation Setup Guide](/hermes/skills/catalog/hermes-engineering-curation-setup)
- [Hermes Ershov Memory Engine Setup](/hermes/skills/catalog/hermes-ershov-setup)
- [Hermes Flight Recorder Setup Guide](/hermes/skills/catalog/hermes-flight-recorder-setup)
- [Hermes Full Backup - Setup Guide](/hermes/skills/catalog/hermes-full-backup-setup)
- [Hermes History Ingest - Setup Guide for Hermes Agents](/hermes/skills/catalog/hermes-history-ingest-setup)
- [Hermes Hybrid Memory - Full Setup Guide](/hermes/skills/catalog/hermes-hybrid-memory-setup)
- [Hermes Imports - Setup Guide for Hermes Agents](/hermes/skills/catalog/hermes-imports-setup)
- [Hermes Labyrinth - Observability Dashboard Plugin](/hermes/skills/catalog/hermes-labyrinth-observability-setup)
- [Hermes Marketing Dashboard - Setup Guide for Hermes Agents](/hermes/skills/catalog/hermes-marketing-dashboard-setup)
- [Hermes Memory Stack - Memory OS Setup Guide](/hermes/skills/catalog/hermes-memory-stack-setup)
- [Hermes Meshtastic Adapter - LoRa Mesh Integration Setup](/hermes/skills/catalog/hermes-meshtastic-adapter-setup)
- [Hermes Obsidian Integration: Self-Organizing Vault Setup](/hermes/skills/catalog/hermes-obsidian-giveaway-pack-setup)
- [Hermes Ponytail Skill Pack: Setup Guide](/hermes/skills/catalog/hermes-ponytail-setup)
- [hermes-s6-container-supervision Setup Guide](/hermes/skills/catalog/hermes-s6-container-supervision-setup)
- [Hermes Session Maintenance - Setup Guide](/hermes/skills/catalog/hermes-session-maintenance-setup)
- [Hermes Skill Cleaner - Setup Guide](/hermes/skills/catalog/hermes-skill-cleaner-setup)
- [hermes-top - Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/hermes-top-setup)
- [Hermes WhatsApp Secretary - Setup Guide](/hermes/skills/catalog/hermes-whatsapp-secretary-setup)
- [Hermes Windows Native - Setup Guide](/hermes/skills/catalog/hermes-windows-native)
- [Hermespace - Persistent Agent World Setup](/hermes/skills/catalog/hermespace-setup)
- [HermesPet macOS AI Companion - Setup Guide](/hermes/skills/catalog/hermespet-macos-ai-companion-setup)
- [Hermex iPhone App - Setup Guide for Hermes Agent](/hermes/skills/catalog/hermex-iphone-app-setup)
- [Honcho Integration - Setup Guide for Hermes Agents](/hermes/skills/catalog/honcho-integration-setup)
- [Huawei Cloud Hermes Deployment - Full Setup Guide](/hermes/skills/catalog/huawei-hermes-deployment-setup)
- [HuggingFace Agent Skills](/hermes/skills/catalog/huggingface-agent-skills-setup)
- [Humanizer - Anti-AI-Slop Text Humanizer Setup Guide](/hermes/skills/catalog/humanizer-setup)
- [HyperFrames - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/hyperframes-setup)
- [Hermes Agent Idea Workflow Suite - Setup Guide](/hermes/skills/catalog/idea-workflow-suite-setup)
- [IMAP/SMTP Email - OpenClaw Email Integration Setup Guide](/hermes/skills/catalog/imap-smtp-email-setup)
- [impeccable - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/impeccable-design-setup)
- [Impeccable Writing Framework - Setup Guide](/hermes/skills/catalog/impeccable-setup)
- [inference.sh/skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/inference-sh-skills-setup)
- [Hermes Infrastructure Skills - CorpusIQ Docs](/hermes/skills/catalog/infrastructure)
- [Jupyter Live Kernel - Interactive Python REPL Setup Guide](/hermes/skills/catalog/jupyter-live-kernel-setup)
- [Kanban Orchestrator - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/kanban-orchestrator-setup)
- [Kostja94 Marketing Skills](/hermes/skills/catalog/kostja94-marketing-skills-setup)
- [LangChain Agent Skills](/hermes/skills/catalog/langchain-skills-setup)
- [Hermes LangGraph Skills - CorpusIQ Docs](/hermes/skills/catalog/langgraph)
- [LaunchDarkly Agent Skills Setup Guide](/hermes/skills/catalog/launchdarkly-agent-skills-setup)
- [Letta Code - 24-Skill Stateful Agent Harness Setup Guide](/hermes/skills/catalog/letta-ai-agent-harness-setup)
- [Linux Systemd Agent Deployment - Setup Guide](/hermes/skills/catalog/linux-systemd-setup)
- [LLM-OPS - Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/llm-ops-setup)
- [Loop Maker - Agent Loop Scaffolding Setup Guide](/hermes/skills/catalog/loop-maker-setup)
- [macos-computer-use Setup Guide](/hermes/skills/catalog/macos-computer-use-setup)
- [macOS Launchd Agent Deployment - Setup Guide](/hermes/skills/catalog/macos-launchd-setup)
- [Math via Code - Hermes Agent Skill Setup Guide](/hermes/skills/catalog/math-via-code-setup)
- [Matt Pocock Engineering Skills - Setup Guide](/hermes/skills/catalog/matt-pocock-engineering-setup)
- [19 Matt Pocock TypeScript Skills for Hermes Agent](/hermes/skills/catalog/mattpocock-skills-setup)
- [codebase-design - Deep Module Design Vocabulary](/hermes/skills/catalog/codebase-design-setup)
- [resolving-merge-conflicts - Merge Resolution Protocol](/hermes/skills/catalog/resolving-merge-conflicts-setup)
- [Matt Pocock Agent Workflow Suite - 20-Skill Setup Guide](/hermes/skills/catalog/mattpocock-agent-workflow-suite-setup)
- [impeccable-design-polish - Post-Generation Design Polish](/hermes/skills/catalog/impeccable-design-polish-setup)
- [MCP Use Setup - Fullstack MCP Framework for Hermes Agents](/hermes/skills/catalog/mcp-use-setup)
- [Monitoring Expert - Setup Guide for Hermes Agents](/hermes/skills/catalog/monitoring-expert-setup)
- [memoria-vault - Multi-Agent Research OS for Obsidian](/hermes/skills/catalog/memoria-vault-setup)
- [Memory Hygiene - Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/memory-hygiene-setup)
- [Memory Merger Setup - Agent Session Memory Consolidation](/hermes/skills/catalog/memory-merger-setup)
- [Media Use - Setup Guide for Hermes Agents](/hermes/skills/catalog/media-use-setup)
- [Metamask OpenClaw Desktop Security Analysis - Setup Guide](/hermes/skills/catalog/metamask-openclaw-security-analysis-setup)
- [native-mcp - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/native-mcp-setup)
- [NemoClaw User Guide - Security Setup](/hermes/skills/catalog/nemoclaw-user-guide-setup)
- [Netlify Agent Skills - Serverless deployment, edge](/hermes/skills/catalog/netlify-agent-skills-setup)
- [Next.js Agent Skills - Official Vercel Skill Suite Setup](/hermes/skills/catalog/nextjs-agent-skills-setup)
- [OpenClaw Agent Skills - Official OpenClaw Org Skill Suite](/hermes/skills/catalog/openclaw-agent-skills-setup)
- [OpenClaw on Android - Full Setup Guide](/hermes/skills/catalog/openclaw-android-setup)
- [OpenClaw Audit Watchdog - Setup Guide](/hermes/skills/catalog/openclaw-audit-watchdog-setup)
- [Auto Updater - OpenClaw Self-Updating Setup Guide](/hermes/skills/catalog/openclaw-auto-updater-setup)
- [OpenClaw Backup - Setup Guide for Hermes Agents](/hermes/skills/catalog/openclaw-backup-setup)
- [OpenClaw Control Center - Agent Monitoring Dashboard](/hermes/skills/catalog/openclaw-control-center-setup)
- [OpenClaw Customizer - Setup Guide](/hermes/skills/catalog/openclaw-customizer-setup)
- [OpenClaw Ecosystem Expansion - June 2026 Setup Guide](/hermes/skills/catalog/openclaw-ecosystem-june26-setup)
- [openclaw-grok-search - Setup Guide](/hermes/skills/catalog/openclaw-grok-search-setup)
- [openclaw-history-ingest Setup Guide](/hermes/skills/catalog/openclaw-history-ingest-setup)
- [OpenClaw Marketing Skills - Setup Guide](/hermes/skills/catalog/openclaw-marketing-skills-setup)
- [OpenClaw Secure Linux Cloud - Setup Guide](/hermes/skills/catalog/openclaw-secure-linux-cloud-setup)
- [OpenClaw Security Hardening - Security Suite Setup Guide](/hermes/skills/catalog/openclaw-security-hardening-setup)
- [openclaw-skill-vetter - Setup Guide](/hermes/skills/catalog/openclaw-skill-vetter-setup)
- [OpenClaw XHS Setup - Xiaohongshu (RED) Integration](/hermes/skills/catalog/openclaw-xhs-setup)
- [OpenAI Codex Skills - Official Skills Catalog](/hermes/skills/catalog/openai-codex-skills-setup)
- [OpenTUI - Setup Guide for Hermes Agents](/hermes/skills/catalog/opentui-setup)
- [OPC Skills - Setup Guide](/hermes/skills/catalog/opc-skills-setup)
- [Oh My Hermes (OMH) Suite - Multi-Agent Orchestration](/hermes/skills/catalog/oh-my-hermes-omh-suite-setup)
- [parallel-web/parallel-agent-skills - Web Intelligence](/hermes/skills/catalog/parallel-agent-skills-setup)
- [Perfectloop - Agent Loop Design Framework Setup Guide](/hermes/skills/catalog/perfectloop-setup)
- [Petdex - Animated Mascots for Hermes Agent](/hermes/skills/catalog/petdex-setup)
- [popular-web-designs - Setup Guide](/hermes/skills/catalog/popular-web-designs-setup)
- [powerpoint - Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/powerpoint-setup)
- [Hermes Platform Skills - CorpusIQ Docs](/hermes/skills/catalog/platform)
- [Hermes Prisma Skills - CorpusIQ Docs](/hermes/skills/catalog/prisma)
- [Railway Agent Skills Setup Guide](/hermes/skills/catalog/railway-agent-skills-setup)
- [Reason Machines DevTools Skills - CLI Skill Farm](/hermes/skills/catalog/reason-machines-devtools-skills-setup)
- [Reddit Automation - Setup Guide for Hermes Agents](/hermes/skills/catalog/reddit-automation-setup)
- [Redis Agent Skills - Official Data Modeling & Caching Setup](/hermes/skills/catalog/redis-agent-skills-setup)
- [ResumeSkills - AI-Powered Resume Optimization & Job](/hermes/skills/catalog/resumeskills-setup)
- [Safari Web Agent - macOS Browser Automation Setup](/hermes/skills/catalog/safari-web-agent-setup)
- [Salesforce Skills Library (sf-skills) - 330+ Agent Skills](/hermes/skills/catalog/salesforce-sf-skills-setup)
- [Security Hardening for AI Agents - Full Setup Guide](/hermes/skills/catalog/security-and-hardening-setup)
- [Sentry AI Monitoring - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/sentry-ai-monitoring-setup)
- [SG Arrival Card (SGAC) Automation Setup Guide](/hermes/skills/catalog/sg-arrival-card-setup)
- [Shopify Development - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/shopify-development-setup)
- [Hermes Shopify Skills - CorpusIQ Docs](/hermes/skills/catalog/shopify)
- [Skill Repo Manager - Hermes Repository Setup Guide](/hermes/skills/catalog/skill-repo-manager-setup)
- [Skill Vetting Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/skill-vetting-setup)
- [Skill Vetter - Setup Guide for Hermes Agents](/hermes/skills/catalog/skill-vetter-setup)
- [Skills Gallery Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/skills-gallery-setup)
- [Social Content - Multi-Platform Social Media Creation](/hermes/skills/catalog/social-setup)
- [SOUL Grader - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/soul-grader-setup)
- [Spike - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/spike-setup)
- [StepFun (阶跃星辰) - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/stepfun-skills-setup)
- [Steroids OpenAI Image Gen - Hermes Plugin Setup Guide](/hermes/skills/catalog/steroids-openai-image-gen-setup)
- [Hermes Stripe Skills - CorpusIQ Docs](/hermes/skills/catalog/stripe)
- [Hermes Supabase Skills - CorpusIQ Docs](/hermes/skills/catalog/supabase)
- [Superpowers - Agentic Skills Framework & Development](/hermes/skills/catalog/superpowers-setup)
- [Tavily Search - Web Search for OpenClaw Setup Guide](/hermes/skills/catalog/tavily-search-openclaw-setup)
- [Tavily Search - Official LLM-Optimized Web Search CLI](/hermes/skills/catalog/tavily-search-setup)
- [Tavily Research - AI-Powered Deep Research with Citations](/hermes/skills/catalog/tavily-research-setup)
- [Threads Growth Skill - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/threads-growth-skill-setup)
- [Three-Agent Bridge Protocol Setup Guide](/hermes/skills/catalog/three-agent-bridge-setup)
- [TimesFM Forecasting - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/timesfm-forecasting-setup)
- [trailofbits/skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/trailofbits-security-setup)
- [Ultimate Humanizer - Anti-AI-Slop Skill Setup Guide](/hermes/skills/catalog/ultimate-humanizer-setup)
- [Unity AI Skills - Official 29-Skill Game Dev Suite](/hermes/skills/catalog/unity-ai-skills-setup)
- [Vercel Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/vercel-agent-skills-setup)
- [Vercel Eve Agent Skills - Official Eve Agent Framework](/hermes/skills/catalog/vercel-eve-agent-skills-setup)
- [vps-server-management Setup Guide](/hermes/skills/catalog/vps-server-management-setup)
- [wiki-history-ingest Setup Guide](/hermes/skills/catalog/wiki-history-ingest-setup)
- [writing-plans + subagent-driven-development Setup Guide](/hermes/skills/catalog/writing-plans-subagent-development-setup)
- [wshobson/agents - Agent Plugin Marketplace for Hermes](/hermes/skills/catalog/wshobson-agents-setup)
- [X/Twitter Scraper - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/x-twitter-scraper-setup)
- [xurl (X/Twitter) - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/xurl-setup)
- [YouTube Content - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/youtube-content-setup)
- [Yuanbao (元宝) - Tencent Group Chat Integration](/hermes/skills/catalog/yuanbao-setup)
- [Better Auth Skills - Setup Guide](/hermes/skills/catalog/better-auth-skills-setup)
- [Google Agents CLI - Google's Official Agent Development Kit](/hermes/skills/catalog/google-agents-cli-setup)
- [GTM Agents - Go-to-Market & Sales Methodology](/hermes/skills/catalog/gtm-agents-setup)
- [Knowledge Work Plugins - Anthropic Official](/hermes/skills/catalog/knowledge-work-plugins-setup)
- [Lenny Skills - Setup Guide](/hermes/skills/catalog/lenny-skills-setup)
- [Sanity Agent Toolkit - Headless CMS Operations](/hermes/skills/catalog/sanity-agent-toolkit-setup)
- [SERP Downloaders - Universal Content & Media](/hermes/skills/catalog/serpdownloaders-setup)
- [Skills Collective AI Media - Image & Video Generation](/hermes/skills/catalog/skills-collective-ai-media-setup)
- [Midscene - AI-Powered Visual Browser Automation](/hermes/skills/catalog/midscene-skills-setup)
- [Browser-Use - AI-Powered Browser Automation](/hermes/skills/catalog/browser-use-automation-setup)
- [Playwright Social Media Automation - API-First, Browser](/hermes/skills/catalog/playwright-social-media-automation-setup)
- [Ruflo - Multi-Agent Orchestration Platform for Hermes Agents](/hermes/skills/catalog/ruflo-setup)
- [Stitch Skills - Google Design-to-Code Pipeline](/hermes/skills/catalog/stitch-skills-setup)
- [just-scrape - AI-Powered Web Scraping CLI for Hermes Agents](/hermes/skills/catalog/just-scrape-setup)
- [Terminal Skills - System Administration Skill Pack](/hermes/skills/catalog/terminal-skills-setup)
- [Finance Skills - Financial Analysis for Hermes Agents](/hermes/skills/catalog/finance-skills-setup)
- [Songwriting & AI Music Generation - Hermes Skill Setup Guide](/hermes/skills/catalog/songwriting-and-ai-music-setup)
- [Debugging Hermes TUI Commands - Skill Setup Guide](/hermes/skills/catalog/debugging-hermes-tui-commands-setup)
- [Hermes Attestation Guardian - Security Verification Skill](/hermes/skills/catalog/hermes-attestation-guardian-setup)
- [Research Paper Writing Pipeline - Hermes Skill Setup Guide](/hermes/skills/catalog/research-paper-writing-setup)
- [Plan Mode - Hermes Skill Setup Guide](/hermes/skills/catalog/plan-mode-setup)
- [Godmode - Autonomous Execution Mode Setup](/hermes/skills/catalog/godmode-setup)
- [p5js - Creative Coding & Generative Art Setup](/hermes/skills/catalog/p5js-setup)
- [Polymarket - Prediction Market Integration Setup](/hermes/skills/catalog/polymarket-setup)
- [Simplify Code - Skill Setup Guide](/hermes/skills/catalog/simplify-code-setup)
- [Subagent-Driven Development - Skill Setup Guide](/hermes/skills/catalog/subagent-driven-development-setup)
- [HeartMuLa - Skill Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/heartmula-setup)
- [Creative Ideation - Skill Setup Guide](/hermes/skills/catalog/ideation-setup)
- [Linear Integration - Skill Setup Guide](/hermes/skills/catalog/linear-setup)
- [Webhook Subscriptions - Skill Setup Guide](/hermes/skills/catalog/webhook-subscriptions-setup)
- [WeRead Skills - Tencent WeChat Reading Agent Skill Setup](/hermes/skills/catalog/weread-skills-setup)
- [OpenClaw Carapace - Design System Skills Setup Guide](/hermes/skills/catalog/openclaw-carapace-setup)
- [OpenClaw Graph - New Skills Setup Guide](/hermes/skills/catalog/openclaw-graph-new-skills-setup)
- [MCP OAuth Remote Gateway - Official Hermes Skill Setup Guide](/hermes/skills/catalog/hermes-mcp-oauth-remote-gateway-setup)
- [Mnemosyne Hermes Memory Providers - Local-First Agent](/hermes/skills/catalog/mnemosyne-hermes-memory-providers-setup)
- [Audit Hermes Agent Skills - Usage Audit & Cleanup](/hermes/skills/catalog/cnife-audit-hermes-agent-skills-setup)
- [Volces Hermes & OpenClaw Skills - ByteDance Registry](/hermes/skills/catalog/volces-hermes-openclaw-skills-setup)
- [Grounded Citations - Skill Setup Guide](/hermes/skills/catalog/grounded-citations-setup)
- [Lark & Feishu Skills - Office Suite Automation Setup](/hermes/skills/catalog/lark-feishu-skills-setup)
- [RigorPilot Skills - AI Research & Paper Reproduction](/hermes/skills/catalog/rigorpilot-skills-setup)
- [Caveman Skills - Agent Coding Workflow Suite Setup](/hermes/skills/catalog/caveman-skills-setup)
- [Skills-101 Superpowers - AI Media & Automation Pack](/hermes/skills/catalog/skills-101-superpowers-setup)
- [Warp Common Skills - Spec-Driven Development Workflow](/hermes/skills/catalog/warpdotdev-common-skills-setup)
- [Uizze UI Skills - Anti-UI-Slop Design Quality Setup](/hermes/skills/catalog/uizze-ui-skills-setup)
- [Stably Orca - Agent Orchestration CLI Setup Guide](/hermes/skills/catalog/stablyai-orca-setup)
- [Extract Design System - UI Extraction Skill Setup](/hermes/skills/catalog/extract-design-system-setup)
- [App Store Connect CLI Skills - Mobile Release](/hermes/skills/catalog/app-store-connect-cli-skills-setup)
- [GenMedia Skills - AI Media Generation Cluster Setup](/hermes/skills/catalog/genmedia-skills-setup)
- [Pika Plugins - Video Creation Skill Pack Setup Guide](/hermes/skills/catalog/pika-plugins-setup)
- [FlowKit Reddit Automation - Community Engagement Skill](/hermes/skills/catalog/flowkit-reddit-automation-setup)
- [HumanLayer Skills - Human-in-the-Loop Patterns Setup](/hermes/skills/catalog/humanlayer-skills-setup)
- [NuShell Pro - Structured Shell Scripting Skill Setup](/hermes/skills/catalog/nushell-pro-setup)
- [Fetcher Skills - Social Platform API Cluster Setup](/hermes/skills/catalog/fetcher-skills-setup)
- [Convex Agent Skills - Backend Platform Setup](/hermes/skills/catalog/convex-agent-skills-setup)
- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [UI/UX Pro Max - 19-Skill Design System Pack Setup](/hermes/skills/catalog/ui-ux-pro-max-setup)
- [Higgsfield Skills - AI Video & Image Generation](/hermes/skills/catalog/higgsfield-skills-setup)
- [OSINT Skills - 57-Skill Open-Source Intelligence Suite](/hermes/skills/catalog/osint-skills-setup)
- [Wind Skills - 82-Skill Financial Terminal Cluster](/hermes/skills/catalog/wind-skills-setup)
- [Momentic Skills - AI QA Testing Suite Setup Guide](/hermes/skills/catalog/momentic-skills-setup)
- [Planning With Files - Agent Planning Methodology Setup](/hermes/skills/catalog/planning-with-files-setup)
- [Wonda CLI - AI Content Creation from the Terminal](/hermes/skills/catalog/wonda-setup)
- [SquirrelScan Skills - Website Audit Tool Setup Guide](/hermes/skills/catalog/squirrelscan-skills-setup)
- [Solana Dev Skill - Official Blockchain Development](/hermes/skills/catalog/solana-dev-skill-setup)
- [Genkit Skills - Firebase Genkit AI Framework Setup](/hermes/skills/catalog/genkit-skills-setup)
- [Firecrawl Skills - Setup Guide](/hermes/skills/catalog/firecrawl-skills-setup)
- [Nexscope E-Commerce Skills - Shopify, Etsy, TikTok](/hermes/skills/catalog/nexscope-ecommerce-skills-setup)
- [SEO GEO Claude Skills - 20-Skill SEO & Generative](/hermes/skills/catalog/seo-geo-claude-skills-setup)
- [n8n Skills - Workflow Automation for Business](/hermes/skills/catalog/n8n-skills-setup)
- [Review Loop Skill - Continuous Code Review Discipline](/hermes/skills/catalog/review-loop-skill-setup)
- [ECC Engineering Skills - Enterprise Engineering Suite](/hermes/skills/catalog/ecc-engineering-skills-setup)
- [Flutter Agent Plugins - Official Flutter Skills Setup](/hermes/skills/catalog/flutter-agent-plugins-setup)
- [Sentry Dev Skill - Official Sentry CLI Setup Guide](/hermes/skills/catalog/sentry-dev-skills-setup)
- [Pexo Video Skills - AI Video Generation Suite Setup](/hermes/skills/catalog/pexo-video-skills-setup)
- [SEOJuice Skills - SEO Suite Setup Guide for Hermes Agents](/hermes/skills/catalog/seojuice-skills-setup)
- [Better UI Skills - Interface Polish Suite Setup Guide](/hermes/skills/catalog/better-ui-skills-setup)
- [CodeRabbit Skills - AI Code Review Setup Guide](/hermes/skills/catalog/coderabbit-skills-setup)
- [Awesome LLM Apps Skills - Role-Based Agent Skills](/hermes/skills/catalog/awesome-llm-apps-skills-setup)
- [CaffeineLabs Extension Skills - Agent Platform Extensions](/hermes/skills/catalog/caffeinelabs-extension-skills-setup)
- [OpenCLI Skills - Agent CLI with Browser Automation Setup](/hermes/skills/catalog/opencli-skills-setup)
- [CMUX Skills - Agent Terminal Multiplexer Setup](/hermes/skills/catalog/cmux-skills-setup)
- [Agentix CEO Skill - AI Worker Team Orchestration Setup](/hermes/skills/catalog/agentix-ceo-skill-setup)
- [LiarJS Skills - Browser Fingerprint & Playwright Stealth](/hermes/skills/catalog/liarjs-fingerprint-skills-setup)
- [Huashu Design Skill - HTML-First Agent Design Setup](/hermes/skills/catalog/huashu-design-setup)
- [Replicas Agent Skill - Cloud Workspace Coding Agent Setup](/hermes/skills/catalog/replicas-agent-skill-setup)
- [Design Doc Mermaid Skill - Diagram & Documentation Setup](/hermes/skills/catalog/design-doc-mermaid-setup)
- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)
- [Academic Research Skills - Paper Pipeline for Agents Setup](/hermes/skills/catalog/academic-research-skills-setup)
- [Argent Skills - Mobile Dev Agent Toolkit Setup](/hermes/skills/catalog/argent-mobile-agent-skills-setup)
- [Oh Story ClaudeCode Skills - Long-Form Writing & Browser CDP](/hermes/skills/catalog/oh-story-claudecode-skills-setup)
- [VueJS AI Skills - Vue Best Practices Suite Setup](/hermes/skills/catalog/vuejs-ai-skills-setup)
- [Rivet Skills - Real-Time Backend & Agent Infrastructure](/hermes/skills/catalog/rivet-dev-skills-setup)
- [Interface Design Skill - Non-Templated Product UI Setup](/hermes/skills/catalog/interface-design-skill-setup)
- [Feature-Sliced Design Skill - Frontend Architecture Setup](/hermes/skills/catalog/feature-sliced-design-skill-setup)
- [RampStack Claude Skills - Growth & Marketing Suite Setup](/hermes/skills/catalog/rampstack-claude-skills-setup)
- [Tailwind 4 Docs Skill - Local Docs Snapshot Setup](/hermes/skills/catalog/tailwind-4-docs-skill-setup)
- [Claude Video Watch Skill - Agent Video Input Setup](/hermes/skills/catalog/claude-video-watch-skill-setup)
- [Tiangong AI Skills - Email & Research Data Fetching Suite](/hermes/skills/catalog/tiangong-ai-skills-setup)
- [RKnall Claude Skills - SVG Logo & GitLab Stack Setup](/hermes/skills/catalog/rknall-claude-skills-setup)
- [Superdesign Skill - Canvas Design & Inspiration Setup](/hermes/skills/catalog/superdesign-skill-setup)
- [Design Motion Principles Skill - Motion & Interaction Setup](/hermes/skills/catalog/design-motion-principles-skill-setup)
- [Swift Testing Pro Skill - Swift Testing Suite Setup](/hermes/skills/catalog/swift-testing-pro-skill-setup)
- [Trail of Bits Skills Curated - Agent Security Suite Setup](/hermes/skills/catalog/trailofbits-skills-curated-setup)
- [Sentry Agent Skills - Security & Code Review Suite Setup](/hermes/skills/catalog/sentry-agent-skills-setup)
- [Three.js Agent Skills - 3D & WebGL Suite Setup](/hermes/skills/catalog/threejs-agent-skills-setup)
- [Emblem Company Agent Skills - Portfolio & Market Research](/hermes/skills/catalog/emblem-company-agent-skills-setup)
- [CTF Security Skills - Offensive Security Suite Setup](/hermes/skills/catalog/ctf-security-skills-setup)
- [Bright Data Agent Skills - Web Scraping & Research Setup](/hermes/skills/catalog/brightdata-agent-skills-setup)
- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)
- [Langfuse Agent Skills - LLM Observability Setup](/hermes/skills/catalog/langfuse-agent-skills-setup)
- [Deep Research Skill - Citation-Tracked Research Setup](/hermes/skills/catalog/claude-deep-research-skill-setup)
- [MiniMax H3 Skills - AI Video Prompt Writing & Generation](/hermes/skills/catalog/minimax-h3-skills-setup)
- [Mintlify Docs Skills - Documentation Platform Setup](/hermes/skills/catalog/mintlify-docs-skills-setup)
- [Motion Design Skill - LottieFiles Animation Setup](/hermes/skills/catalog/lottiefiles-motion-design-skill-setup)
- [Mobile App UI Design Skill - Mobile Interface Setup](/hermes/skills/catalog/mobile-app-ui-design-skill-setup)
- [Cursor Plugins Skills - Engineering Discipline Suite Setup](/hermes/skills/catalog/cursor-plugins-skills-setup)
- [Vercel Plugin Skills - Full Vercel Ecosystem Agent Setup](/hermes/skills/catalog/vercel-plugin-skills-setup)
- [Vercel AI SDK Skills - TypeScript AI Development Setup](/hermes/skills/catalog/vercel-ai-skills-setup)
- [Angular Skills - Framework Development Setup](/hermes/skills/catalog/angular-skills-setup)
- [Inngest Skills - Durable Workflow Orchestration Setup](/hermes/skills/catalog/inngest-skills-setup)
- [OXC Project Skills - Linter & Formatter Migration Setup](/hermes/skills/catalog/oxc-project-skills-setup)
- [Alibaba Open Code Review - AI Code Review CLI Setup](/hermes/skills/catalog/alibaba-open-code-review-setup)
- [Brian Lovin Agent Config - Design Engineering Suite Setup](/hermes/skills/catalog/brianlovin-agent-config-setup)
- [last30days Skill - Recent-Activity Research Setup](/hermes/skills/catalog/last30days-skill-setup)
- [Herdr Skills - Terminal Workspace Orchestration Setup](/hermes/skills/catalog/herdr-skills-setup)
- [Web Access Skill - Unified Browsing & Scraping Setup](/hermes/skills/catalog/web-access-skill-setup)
- [Stop Slop - AI-Prose Pattern Cleaner Setup](/hermes/skills/catalog/stop-slop-setup)
- [Avoid AI Writing - AI-Pattern Audit & Rewrite Setup](/hermes/skills/catalog/avoid-ai-writing-setup)
- [M. Collina Node Skills - Fastify & Node.js Agent Suite Setup](/hermes/skills/catalog/mcollina-node-skills-setup)
- [Zhaono1 Agent Playbook - 24-Role Agent Workflow Suite Setup](/hermes/skills/catalog/zhaono1-agent-playbook-setup)
- [Nx AI Agents Config - Monorepo Agent Skills Setup](/hermes/skills/catalog/nx-ai-agents-config-skills-setup)
- [WeCom CLI Skills - Enterprise WeChat Agent Suite Setup](/hermes/skills/catalog/wecom-cli-skills-setup)
- [WeCom Unified Skill - WeChat Work Routing Suite Setup](/hermes/skills/catalog/wecom-unified-skills-setup)
- [Mastra AI Skills - TypeScript Agent Framework Setup](/hermes/skills/catalog/mastra-ai-skills-setup)
- [Strix Security Skills - Autonomous Pentesting Suite Setup](/hermes/skills/catalog/strix-security-skills-setup)
- [Claude for Legal Skills - Anthropic Legal Workflow Suite](/hermes/skills/catalog/claude-for-legal-skills-setup)
- [PCL Domain Expert Skills - 104 Persona Skill Pack Setup](/hermes/skills/catalog/pcl-domain-expert-skills-setup)
- [VTEX Skills - Commerce Platform Development Suite Setup](/hermes/skills/catalog/vtex-skills-setup)
- [Genshijin Skills - Japanese Concise-Reply Framework Setup](/hermes/skills/catalog/genshijin-skills-setup)
- [Hono Skill - Edge Web Framework Setup by the Hono Author](/hermes/skills/catalog/hono-skill-setup)
- [Capawesome Skills - Capacitor and Ionic Ecosystem Suite](/hermes/skills/catalog/capawesome-skills-setup)
- [Wyatt Walsh Agents - Skill Governance and Orchestration](/hermes/skills/catalog/wyattowalsh-agents-setup)
- [Hermes Field Kit - Field-Tested Hermes Operations Skill](/hermes/skills/catalog/hermes-field-kit-setup)
- [AtlasOmnia Hermes Custom Pack - 60+ Skill Pack Setup](/hermes/skills/catalog/atlasomnia-hermes-custom-pack-setup)
- [Buzz Skills - Hermes Agent on Nostr via Block's Buzz Setup](/hermes/skills/catalog/buzz-skills-setup)
- [design-review - Setup Guide](/hermes/skills/catalog/design-review-setup)
- [Agentic Awesome Skills (AAS) - 2,000+ Skill Catalog Setup](/hermes/skills/catalog/agentic-awesome-skills-setup)
- [Autonnel Skills - Conversion and Funnel Optimization](/hermes/skills/catalog/autonnel-skills-setup)
- [GPT-Image-2 Style Library - Prompt and Style Templates](/hermes/skills/catalog/gpt-image-2-style-library-setup)
- [gh-issue-sync - Local Markdown GitHub Issues Sync](/hermes/skills/catalog/gh-issue-sync-setup)
- [System Atlas - Explorable Architecture Map](/hermes/skills/catalog/system-atlas-setup)
- [Makerskills - Personal Operator Agent Suite Setup](/hermes/skills/catalog/makerskills-setup)
- [Tech Logos - Brand Logo Installer for shadcn/ui](/hermes/skills/catalog/tech-logos-setup)
- [Generative Media Skills - 153-Skill Media Suite](/hermes/skills/catalog/generative-media-skills-setup)
- [Podo Design Agent Skills - 151-Skill Design Catalog Setup](/hermes/skills/catalog/podo-design-agent-skills-setup)
- [pp-mercury - Mercury Banking CLI Setup Guide](/hermes/skills/catalog/pp-mercury-setup)
- [printing-press-library - Setup Guide](/hermes/skills/catalog/printing-press-library-setup)
- [revenue-centric-design - SaaS Revenue Design](/hermes/skills/catalog/revenue-centric-design-setup)
- [telegram-mini-app - Telegram Mini App Builder](/hermes/skills/catalog/telegram-mini-app-setup)
- [gh-stack - GitHub Stacked PRs Skill Setup Guide](/hermes/skills/catalog/gh-stack-setup)
- [Hallmark Design Skill Setup Guide for Hermes Agents](/hermes/skills/catalog/hallmark-setup)
- [Dart Language Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/dart-lang-skills-setup)
- [HubSpot Agent CLI Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/hubspot-agent-cli-skills-setup)
- [Basic Memory Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/basic-memory-skills-setup)
- [Meng To Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/mengto-skills-setup)
- [Low-Level Dev Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/low-level-dev-skills-setup)
- [Daymade Claude Code Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/daymade-claude-code-skills-setup)
- [LJG Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/ljg-skills-setup)
- [InsForge Skills - AI App Backend-as-a-Service Suite Setup](/hermes/skills/catalog/insforge-skills-setup)
- [Matt Pocock Skills (简体中文) - Localized Engineering Suite](/hermes/skills/catalog/mattpocock-skills-zh-cn-setup)
- [Owl Listener Designer Skills - 107-Skill Design Suite Setup](/hermes/skills/catalog/owl-listener-designer-skills-setup)
- [TanStack Skills - React Server State & Router Suite Setup](/hermes/skills/catalog/tanstack-skills-setup)
- [Archify - Interactive Architecture Diagram Skill Setup](/hermes/skills/catalog/archify-setup)
- [Petr Kindlmann QA Skills - 50-Skill Test Suite](/hermes/skills/catalog/petrkindlmann-qa-skills-setup)
- [Paperthin - Agentic Design Patterns Toolkit Setup](/hermes/skills/catalog/paperthin-skills-setup)
- [Inkeep Open Knowledge Skills - Agent Knowledge Base](/hermes/skills/catalog/inkeep-open-knowledge-skills-setup)
- [Vigiles - Agent Harness Quality Suite Setup](/hermes/skills/catalog/vigiles-setup)
- [Hithink Finance - Tonghuashun A-Share Data Skill Setup](/hermes/skills/catalog/hithink-finance-setup)
- [Task Observer - Meta-Skill for Continuous Skill Improvement](/hermes/skills/catalog/task-observer-setup)
- [Hermes Agent Official Skills - Bundled Batch Setup Guide](/hermes/skills/catalog/hermes-agent-official-skills-batch-setup)
- [Sleek Design Mobile Apps - AI Mobile App Design Skill Setup](/hermes/skills/catalog/sleek-design-mobile-apps-setup)
- [Marketing Mindset - B2B Marketing OS for AI Agents Setup](/hermes/skills/catalog/marketing-mindset-setup)
- [Book-to-Skill - Book to Agent Skill Converter Setup](/hermes/skills/catalog/book-to-skill-setup)
- [Samber DevRel Skills - Open Source Growth Suite Setup](/hermes/skills/catalog/samber-devrel-skills-setup)
- [Layer Skills - AI Game Asset Creation Suite Setup](/hermes/skills/catalog/layerai-skills-setup)
- [AE-CLI Skills - AgenticEngine Platform Suite Setup](/hermes/skills/catalog/ae-cli-skills-setup)
- [Coinos Skills - AiCoin Crypto Trading Suite Setup](/hermes/skills/catalog/coinos-trading-skills-setup)
- [A Smart Bear Skills - Positioning & PMF Suite Setup](/hermes/skills/catalog/asmartbear-skills-setup)
- [Make Skills - Automation Platform Suite Setup](/hermes/skills/catalog/make-skills-setup)
- [Picsart Gen-AI Skills - Generative Media Suite Setup](/hermes/skills/catalog/picsart-gen-ai-skills-setup)
- [Digital Marketing Pro - AI Marketing OS Setup](/hermes/skills/catalog/digital-marketing-pro-setup)
- [Kangarooking Skills - Agent Harness Suite Setup](/hermes/skills/catalog/kangarooking-skills-setup)
- [Frontend God Mode - Design Skills Bundle Setup](/hermes/skills/catalog/frontend-god-mode-setup)
- [Jezweb Skills - 96-Skill Web Dev & Design Suite Setup](/hermes/skills/catalog/jezweb-skills-setup)
- [OmniRoute Skills - 70.9K⭐ AI Gateway Suite Setup](/hermes/skills/catalog/omniroute-skills-setup)
- [rlaope Oh My Hermes - 130-Skill All-in-One Plugin Setup](/hermes/skills/catalog/rlaope-oh-my-hermes-setup)
- [React Native Update Skill - OTA Update Integration Setup](/hermes/skills/catalog/react-native-update-skill-setup)
- [Dboeckli AI Agent Skills - CLI & Best Practices Setup](/hermes/skills/catalog/dboeckli-ai-agent-skills-setup)
- [OpenSpec Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/fission-openspec-skills-setup)
- [Riekelt Principal Engineer - Engineering Discipline Suite](/hermes/skills/catalog/riekelt-principal-engineer-setup)
- [01coder Agent Skills - Content, Publishing & Security](/hermes/skills/catalog/01coder-agent-skills-setup)
- [Steipete Agent Scripts - Portable Agent Skills & Helpers](/hermes/skills/catalog/steipete-agent-scripts-setup)
- [Callicrate Skills - AGENTS.md & Documentation Authoring](/hermes/skills/catalog/callicrate-skills-setup)
- [CrewAI Skills - Official Agent Design Suite Setup](/hermes/skills/catalog/crewai-skills-setup)
- [Moonlight Lupin Agent Skills - Hermes Skill Suite Setup](/hermes/skills/catalog/moonlight-lupin-agent-skills-setup)
- [Goldsky Agent Skills - Blockchain Data Pipeline Setup](/hermes/skills/catalog/goldsky-agent-skills-setup)
- [Callstack Agent Skills - React Native Skill Suite Setup](/hermes/skills/catalog/callstackincubator-agent-skills-setup)
- [shadcn Skill - shadcn/ui Component Workflows Setup](/hermes/skills/catalog/shadcn-ui-setup)
- [Amplitude Agent Skills - Product Analytics Setup](/hermes/skills/catalog/amplitude-agent-skills-setup)
- [mbfinotti Business Skills - Sales, RevOps & Advertising](/hermes/skills/catalog/mbfinotti-skills-setup)
- [Cloudflare Security Audit Skill - Agent Code Auditing Setup](/hermes/skills/catalog/cloudflare-security-audit-setup)
- [Limrun Skills - Cloud iOS & Android Simulator Setup](/hermes/skills/catalog/limrun-skills-setup)
- [TypeSafe AI Skills - Typed AI Judgments Setup](/hermes/skills/catalog/typesafe-ai-setup)
- [Yomiyasu - Japanese AI Prose Refinement Setup](/hermes/skills/catalog/yomiyasu-setup)
- [Proseify - Anti-Prose-Slop Book Writing Setup](/hermes/skills/catalog/proseify-setup)
- [Modern Web Guidance - Google Chrome Agent Skill Setup](/hermes/skills/catalog/googlechrome-modern-web-guidance-setup)
- [Baoyu Skills - Content Generation & Publishing Suite Setup](/hermes/skills/catalog/baoyu-skills-setup)
- [UI Skills - Design Engineer Skill Registry Setup](/hermes/skills/catalog/ibelick-ui-skills-setup)
- [Meticulous Agent Skills - Visual Regression Testing Setup](/hermes/skills/catalog/meticulous-agent-skills-setup)
- [Designer Skills - Design Process Suite Setup](/hermes/skills/catalog/designer-skills-setup)
- [Medusa Agent Skills - Official Ecommerce Platform Setup](/hermes/skills/catalog/medusa-agent-skills-setup)
- [Garden Skills - ConardLi's Web Video & Design Suite Setup](/hermes/skills/catalog/garden-skills-setup)
- [Wondelai Skills - Book Framework Business & Design Setup](/hermes/skills/catalog/wondelai-skills-setup)
- [Starchild Official Skills - Agent Platform Library Setup](/hermes/skills/catalog/starchild-official-skills-setup)
- [Cargo Skills - GTM Engineering Suite for Agents Setup](/hermes/skills/catalog/cargo-skills-setup)
- [Compound Engineering Plugin - Every Inc Workflow Suite Setup](/hermes/skills/catalog/compound-engineering-plugin-setup)
- [Samber Developer Platform Skills - API & DX Setup](/hermes/skills/catalog/samber-developer-platform-skills-setup)
- [Open Mercato Skills - Enterprise ERP Engineering Setup](/hermes/skills/catalog/open-mercato-skills-setup)
- [Bencium Marketplace - Design & Product Skills Suite Setup](/hermes/skills/catalog/bencium-marketplace-setup)
- [MiniMax AI Skills - Official Dev & Document Suite Setup](/hermes/skills/catalog/minimax-ai-skills-setup)
- [PM Skills - Product Management Lifecycle Suite Setup](/hermes/skills/catalog/pm-skills-setup)
- [Dimillian Skills - Apple Platform Engineering Suite Setup](/hermes/skills/catalog/dimillian-skills-setup)
- [Skills for Antigravity - Game & Research Collection Setup](/hermes/skills/catalog/skills-for-antigravity-setup)
- [Three.js Game Skills - 3D Game Development Suite Setup](/hermes/skills/catalog/threejs-game-skills-setup)
- [Xcode Build Optimization - iOS Build Performance Setup](/hermes/skills/catalog/xcode-build-optimization-setup)
- [WordPress Agent Skills - Official WP Development Setup](/hermes/skills/catalog/wordpress-agent-skills-setup)
- [Trigger.dev Skills - Background Jobs & Realtime Setup](/hermes/skills/catalog/trigger-dev-skills-setup)
- [LangSmith Skills - LLM Evaluation & Tracing Setup](/hermes/skills/catalog/langsmith-skills-setup)
- [Botpress Skills - Agent Development Kit (ADK) Setup](/hermes/skills/catalog/botpress-skills-setup)
- [Delegate Skills - CLI Agent Fleet Orchestration Setup](/hermes/skills/catalog/amelnagdy-delegate-skills-setup)
- [Claude Design Skillstack - 3D & Animation Setup](/hermes/skills/catalog/claudedesignskills-setup)
- [Sanyuan Skills - Production Agent Skills Suite Setup](/hermes/skills/catalog/sanyuan-skills-setup)
- [Sentimony Skills - Dev Workflow & Review Gates Setup](/hermes/skills/catalog/sentimony-skills-setup)
- [Ghost Security Skills - AppSec Agent Plugin Setup](/hermes/skills/catalog/ghostsecurity-skills-setup)
- [Some Claude Skills - 180+ Skill Collection Setup](/hermes/skills/catalog/some-claude-skills-setup)
- [Dify Skills - Official Dev Workflow Suite Setup](/hermes/skills/catalog/dify-skills-setup)
- [CodexSkills - Agent Orchestration Skills Setup](/hermes/skills/catalog/am-will-codex-skills-setup)
- [Agentation - Visual Feedback for Agents Setup](/hermes/skills/catalog/agentation-setup)
- [Journalism Agent Skills - Media Workflows Setup](/hermes/skills/catalog/claude-skills-journalism-setup)
- [BuilderOS - Product Builder Workflow Suite Setup](/hermes/skills/catalog/builder-os-setup)
- [Platform Design Skills - HIG & Material Setup](/hermes/skills/catalog/platform-design-skills-setup)
- [CloudBase Skills - Tencent Full-Stack Apps Setup](/hermes/skills/catalog/cloudbase-skills-setup)
- [ulpi Skills - Browse, SEO & Dev Utilities Setup](/hermes/skills/catalog/ulpi-io-skills-setup)
- [Srinitude Skills - Portable Agent Skills Setup](/hermes/skills/catalog/srinitude-skills-setup)
- [Antigravity Skill Vault - 300+ Skills Setup](/hermes/skills/catalog/antigravity-skill-vault-setup)
- [Mies - Design Taste Skill for Interfaces Setup](/hermes/skills/catalog/mies-setup)
- [Vibe Motion Skills - SVG & Motion Renders Setup](/hermes/skills/catalog/vibe-motion-skills-setup)
- [Vapi Skills - Voice AI Agent Building Setup](/hermes/skills/catalog/vapi-skills-setup)
- [Sergiodxa Agent Skills - Frontend Practice Setup](/hermes/skills/catalog/sergiodxa-agent-skills-setup)
- [Appllama Skills - Mobile App Design Patterns Setup](/hermes/skills/catalog/appllama-skills-setup)
- [Mastepanoski Skills - UX & AI Compliance Audits Setup](/hermes/skills/catalog/mastepanoski-skills-setup)
- [MagicPath Agent Skills - UI Component Workflow Setup](/hermes/skills/catalog/magicpath-agent-skills-setup)
- [EvoSkills - Scientific Research Skill Packs Setup](/hermes/skills/catalog/evoskills-setup)
- [Claude Code Extensions - Agents, Skills & Hooks Setup](/hermes/skills/catalog/nodnarbnitram-claude-code-extensions-setup)
- [Wayne Sutton Builder Skills - Convex App Development Setup](/hermes/skills/catalog/waynesutton-builder-skills-setup)
- [TestDino Playwright Skills - 79-Guide Testing Suite Setup](/hermes/skills/catalog/testdino-playwright-skill-setup)
- [GMGN Agent Skills - On-Chain Analytics and Trading Setup](/hermes/skills/catalog/gmgn-skills-setup)
- [Claude Trading Skills - 74-Skill Trading Workflow Setup](/hermes/skills/catalog/claude-trading-skills-setup)
- [ASO Skills - App Store Optimization Suite Setup](/hermes/skills/catalog/aso-skills-setup)
- [Agent Toolkit - 44 Skills for Coding Agents Setup](/hermes/skills/catalog/agent-toolkit-setup)
- [CLI Printing Press - Agent-Native CLI Generator Setup](/hermes/skills/catalog/cli-printing-press-setup)
- [Mapbox Agent Skills - Location Development Suite Setup](/hermes/skills/catalog/mapbox-agent-skills-setup)
- [ScrapeCreators Social Research Skills - Setup Guide](/hermes/skills/catalog/scrapecreators-social-research-setup)
- [AI Agent Skills - Creative and Platform Stack Setup](/hermes/skills/catalog/ai-agents-skills-setup)

- [Music Production Skills - Songwriting, Lyrics and Release](/hermes/skills/catalog/claude-ai-music-skills-setup) - bitwize-music-studio/claude-ai-music-skills, 14,649 combined, 63 listings, 681 stars, CC0-1.0, a concept-to-release album pipeline for Suno: concept planning, lyrics with prosody checks, style prompts, per-stem mastering, artwork and release prep, with 72 genre guides and an MCP server of 80+ tools
- [Engineering Agent Skills - Product, QA and Governance](/hermes/skills/catalog/magnus919-agent-skills-setup) - magnus919/agent-skills, 13,218 combined, 96 listings, 182 stars, MIT, a broad engineering library spanning software design, product and UX review, QA testing, observability and the governance questions multi-agent work raises
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup) - kalarislabs/research-agent-skills, 12,160 combined, 93 listings, 171 stars, NOASSERTION, a research co-scientist for general agents: literature search, hypothesis work, citation verification, statistical method choice, manuscript writing and reviewer rebuttals
- [MotherDuck Skills - Analytics Apps on DuckDB Data](/hermes/skills/catalog/motherduckdb-agent-skills-setup) - motherduckdb/agent-skills, 9,095 combined, 39 listings, 62 stars, no LICENSE file, official MotherDuck guidance for analytics apps on serverless DuckDB: connect and query, schema work, dives and dashboards, data pipelines and sharing
- [iPhone Duo Skills - Foldable iOS Dev Setup Guide](/hermes/skills/catalog/iphone-duo-skills-setup) - mirzaaghazadeh/iphone-duo-skills, 9,048 combined, 11 listings, 331 stars, NOASSERTION, eleven skills for Apple's first foldable iPhone: adaptive layouts, readiness checks, SwiftUI and Capacitor patterns, widget habits and release planning for the new form factor
- [Research-Claw Research Plugins - Academic Skills Setup Guide](/hermes/skills/catalog/wentorai-research-plugins-setup) - wentorai/research-plugins, 8,238 combined, 96 listings, 320 stars, MIT, a 400-plus-skill academic library for Research-Claw and any skills-protocol agent: scholarly database APIs, citation and DOI parsing, PRISMA reviews, fixed-effects regressions and paper writing
- [Flutter and Dart Skills - Architecture and Testing](/hermes/skills/catalog/dhruvanbhalara-skills-setup) - dhruvanbhalara/skills, 6,607 combined, 63 listings, 30 stars, MIT, 43 Flutter, Dart and GitHub workflow skills for professional mobile work: architecture decisions, unit and widget test authoring, analyser cleanup and review habits
- [Frontend Design Skills - UI Composition and UX Review](/hermes/skills/catalog/hueyexe-frontend-agent-skills-setup) - hueyexe/frontend-agent-skills, 6,111 combined, 9 listings, 25 stars, MIT, nine skills aimed at the look agents usually ship: visual composition, spacing and weight, landing and dashboard patterns, motion and a UX review pass that names what reads as machine-made
- [Bagisto Agent Skills - Official Ecommerce Platform Setup](/hermes/skills/catalog/bagisto-agent-skills-setup) - bagisto/agent-skills, 5,424 combined, 30 listings, 14 stars, no LICENSE file, the Bagisto team's own skills for its Laravel ecommerce platform: package and theme development, admin and storefront API work, coding standards and review
- [NestJS Skills - Seven Agent Skills for NestJS Setup](/hermes/skills/catalog/amirtaherkhani-nestjs-skills-setup) - amirtaherkhani/nestjs-skills, 3,602 combined, 7 listings, 26 stars, Apache-2.0, seven focused NestJS skills, each owning one engineering decision: architecture, object design, professional implementation, feature performance, audits and commit and PR messages
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup) - valyuai/skills, 3,406 combined, 1 listing, 25 stars, no LICENSE file, one skill that teaches an agent the Valyu API: real-time search across web, academic and financial sources, answer synthesis, URL content extraction and deep research runs
- [GoFrame Skills - Go Framework Development Setup](/hermes/skills/catalog/gogf-skills-setup) - gogf/skills, 3,376 combined, 1 listing, 83 stars, no LICENSE file, the GoFrame team's skill for accurate GoFrame v2 code: component documentation, conventions and runnable HTTP, gRPC, database and observability examples beside it
- [PMA Skills - Project Lifecycle and Code Review Setup](/hermes/skills/catalog/zzci-skills-setup) - zzci/skills, 3,368 combined, 16 listings, 2 stars, no LICENSE file, a complexity-tiered delivery lifecycle: plan, implement, review and ship, with language baselines for Go, Rust, Bun and the web and a code review path
- [Agile Delivery Skills - Sprint Planning and Delivery Setup](/hermes/skills/catalog/djalmajr-skills-setup) - djalmajr/skills, 3,298 combined, 61 listings, 4 stars, no LICENSE file, agile delivery management for agents from intake and roadmap through epics, stories, sprint planning, status and retrospective, with TDD and prototyping alongside

## Previously unlinked pages (added 2026-10-06)

Linked from this index so the pages are reachable by crawl.

### Skill setup guides

- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)
- [Agent Skill Creator - Skill Generation and Templating Setup](/hermes/skills/catalog/agent-skill-creator-setup)
- [Anthropic Cybersecurity Skills Setup Guide](/hermes/skills/catalog/anthropic-cybersecurity-skills-setup)
- [Chainlink Agent Skills Setup Guide](/hermes/skills/catalog/chainlink-agent-skills-setup)
- [ECC - Agent Harness Performance Optimization](/hermes/skills/catalog/ecc-agent-harness-setup)
- [Hermes Dojo - Self-Improvement System Setup Guide](/hermes/skills/catalog/hermes-dojo-setup)
- [Hermes Learns Manim - Math Animation Setup Guide](/hermes/skills/catalog/hermes-learns-manim-setup)
- [Hermes Nextcloud Integration Setup Guide](/hermes/skills/catalog/hermes-nextcloud-setup)
- [Hermes Plugins (42-evey) Setup Guide](/hermes/skills/catalog/hermes-plugins-42evey-setup)
- [MCP Client - MCP Client Operations Setup](/hermes/skills/catalog/mcp-client-setup)
- [Microsoft Workspace Skill Setup Guide](/hermes/skills/catalog/microsoft-workspace-skill-setup)
- [Obsidian Agent Skills - Markdown, Bases and Canvas](/hermes/skills/catalog/obsidian-skills-setup)
- [RunAPI CLI Skill Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/runapi-cli-skill-setup)
- [Skills.sh Sweep - August 10, 2026](/hermes/skills/catalog/skills-sweep-aug-10-2026)
- [Skills.sh Sweep - August 11, 2026](/hermes/skills/catalog/skills-sweep-aug-11-2026)
- [Skills.sh Sweep - August 12, 2026](/hermes/skills/catalog/skills-sweep-aug-12-2026)
- [agentiko-hermes - Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/agentiko-hermes-setup)
- [hermes-studio-dashboard - Setup Guide](/hermes/skills/catalog/hermes-studio-dashboard-setup)
- [html-ppt-hermes-cyber-terminal - Setup Guide](/hermes/skills/catalog/html-ppt-hermes-cyber-terminal-setup)
- [taste-skill - Setup Guide](/hermes/skills/catalog/taste-skill-setup)
- [web-quality-skills - Google-Grade Web Quality Audits](/hermes/skills/catalog/web-quality-skills-setup)
- [Dontbesilent dbskill - 35-Skill Business Toolkit Setup](/hermes/skills/catalog/dontbesilent-dbskill-setup)
- [Ponytail Skills - Lazy Senior Dev Coding Setup](/hermes/skills/catalog/ponytail-skills-setup)
- [Stripe Link CLI Skills - Agent Payments Setup](/hermes/skills/catalog/stripe-link-cli-setup)
- [Anatomy Skill - Isometric SVG Explainer Setup](/hermes/skills/catalog/anatomy-skill-setup)
- [SEO Skill - Search Console MCP for Agents Setup](/hermes/skills/catalog/iannuttall-seo-setup)
- [Binance Skills Hub - Crypto Trading Skills Setup](/hermes/skills/catalog/binance-skills-hub-setup)
- [Solana Mobile Skills - Android Wallet Dev Setup](/hermes/skills/catalog/solana-mobile-skills-setup)
- [Anthony Fu Skills - Vue, Vite and TS Tooling Setup](/hermes/skills/catalog/antfu-skills-setup)
- [shadcn Improve - Codebase Audit to Plan Setup](/hermes/skills/catalog/shadcn-improve-setup)
- [Hypit - AI Video Clone Production Setup](/hermes/skills/catalog/hypit-skills-setup)
- [Masseater Skills - Engineering Judgment Suite](/hermes/skills/catalog/masseater-skills-setup)
- [Ultracite - Zero-Config Lint Preset Setup](/hermes/skills/catalog/ultracite-skills-setup)
- [Waza - Engineering Habit Skills for Coding Agents](/hermes/skills/catalog/waza-skills-setup)
- [Diagram Design - Editorial HTML and SVG Diagrams](/hermes/skills/catalog/diagram-design-setup)
- [REA - Reverse Engineer Anything Skill Setup](/hermes/skills/catalog/rea-setup)

### New - October 26, 2026 Sweep (14 publisher guides)

- [Slavingia Skills - Minimalist Entrepreneur Business Suite](/hermes/skills/catalog/slavingia-skills-setup)
- [dbt Agent Skills - Official dbt Labs Analytics Suite Setup](/hermes/skills/catalog/dbt-agent-skills-setup)
- [Arize Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/arize-skills-setup)
- [Longbridge Skills - Brokerage Data and Trading Suite](/hermes/skills/catalog/longbridge-skills-setup)
- [Dynatrace for AI - Observability Skills Setup](/hermes/skills/catalog/dynatrace-for-ai-setup)
- [Nuxt Skills - Vue, Nuxt and NuxtHub Agent Setup](/hermes/skills/catalog/onmax-nuxt-skills-setup)
- [Swift iOS Skills - iOS 26 and SwiftUI Suite Setup](/hermes/skills/catalog/dpearson-swift-ios-skills-setup)
- [Brand Building Skills - Brand Strategy Suite Setup](/hermes/skills/catalog/arnabbagxd-brand-building-skills-setup)
- [Sales Skills - B2B Sales Playbook Suite Setup](/hermes/skills/catalog/louisblythe-sales-skills-setup)
- [Agent Research Skills - Academic Paper Suite Setup](/hermes/skills/catalog/lingzhi227-agent-research-skills-setup)
- [Nia Skill - Code and Docs Indexing Setup](/hermes/skills/catalog/nozomio-nia-skill-setup)
- [Recoup Skills - Music Label Agent Suite Setup](/hermes/skills/catalog/recoupable-skills-setup)
- [NotebookLM Skill - Archived Notebook Query Setup](/hermes/skills/catalog/notebooklm-skill-setup)
- [AI Labs Claude Skills - 27 Skill Business Suite Setup](/hermes/skills/catalog/ailabs-claude-skills-setup)

### New - October 26, 2026 Evening Sweep (8 publisher guides)

- [Yaklang Hack Skills - Offensive Security Toolkit Setup](/hermes/skills/catalog/hack-skills-setup)
- [Dev Event Organizer Skills - Conferences and Meetups Setup](/hermes/skills/catalog/dev-event-organizer-skills-setup)
- [Aaron Marketing Skills - Full Marketing Department Setup](/hermes/skills/catalog/aaron-marketing-skills-setup)
- [Markdown Viewer Skills - Diagrams, Charts and Cards Setup](/hermes/skills/catalog/markdown-viewer-skills-setup)
- [Reddit Research Skills - Market Research Setup Guide](/hermes/skills/catalog/reddit-research-skills-setup)
- [Indexion Skills - Source Code Exploration for Agents Setup](/hermes/skills/catalog/indexion-skills-setup)
- [Superagent Security Skills - Agent Security Audit Setup](/hermes/skills/catalog/superagent-skills-setup)
- [Darwin Skill - Autonomous Skill Optimization Setup](/hermes/skills/catalog/darwin-skill-setup)

### New - November 2, 2026 Morning Sweep (13 publisher guides)

Thirteen repository clusters surfaced by a widened 68-query topic probe, documented for **901,643 combined installs across 568 indexed listings**:

- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup) - gamedev-skills/awesome-gamedev-agent-skills, 581,262 combined, 78 listings, 6,525 stars, Apache-2.0, 77 game-dev skills across Godot, Unity, Unreal and Phaser, one directory per listing with a router skill that picks the stack
- [Syncfusion React UI Skills - Component Suite Setup](/hermes/skills/catalog/syncfusion-react-ui-skills-setup) - syncfusion/react-ui-components-skills, 42,927 combined, 62 listings, 3 stars, no LICENSE file, one skill per React component family for grid, scheduler, Gantt, charts and editors, with no LICENSE file and a commercial component licence running alongside the skill files
- [Karpathy Guidelines - Coding Discipline Skill](/hermes/skills/catalog/karpathy-guidelines-setup) - multica-ai/andrej-karpathy-skills, 43,921 combined, 1 listings, 228,252 stars, no LICENSE file, one skill carrying four coding principles drawn from Andrej Karpathy's observations on wrong assumptions, overcomplication and orthogonal edits, 228,253 stars and no LICENSE file while the README and plugin manifest both say MIT
- [SwiftUI Pro - Apple UI Development Skill](/hermes/skills/catalog/twostraws-swiftui-pro-setup) - twostraws/swiftui-agent-skill, 36,507 combined, 1 listings, 6,438 stars, MIT, Paul Hudson's single SwiftUI skill with reference files behind a router SKILL.md, MIT licensed and every sampled audit a Pass
- [Motion Graphics Skills - Launch Video Suite](/hermes/skills/catalog/motion-graphics-skills-setup) - charlie947/motion-graphics-skills, 28,476 combined, 15 listings, 524 stars, MIT, 13 rendered motion-graphics skills under HyperFrames with storyboard, kinetic type and 3D scene packs, 15 directories against 15 listings
- [Syncfusion Blazor UI Skills - Component Suite Setup](/hermes/skills/catalog/syncfusion-blazor-ui-skills-setup) - syncfusion/blazor-ui-components-skills, 23,778 combined, 66 listings, 4 stars, no LICENSE file, one skill per Blazor component family across Server, WebAssembly and Hybrid hosting, 69 directories against 66 listings and no LICENSE file
- [Microsoft Learn Agent Skills - Azure and .NET Docs](/hermes/skills/catalog/microsoftdocs-agent-skills-setup) - microsoftdocs/agent-skills, 39,644 combined, 198 listings, 804 stars, CC-BY-4.0, Microsoft's own curated catalogue of Azure service skills, 201 in-tree directories against 198 indexed listings, CC-BY-4.0 and every sampled verdict a Pass
- [Qodex AI Agent Skills - 81 Skill Starter Library](/hermes/skills/catalog/qodex-ai-agent-skills-setup) - qodex-ai/ai-agent-skills, 21,371 combined, 81 listings, 47 stars, no LICENSE file, 81 general-purpose agent skills spanning research, coding, content and business work, with no LICENSE file and a README carried over from the upstream Anthropic skills repository
- [Linear CLI - Issue Tracking from the Terminal](/hermes/skills/catalog/linear-cli-setup) - schpet/linear-cli, 19,086 combined, 2 listings, 1,033 stars, ISC, two skills over a Rust CLI for issue tracking from the terminal: list, start, link and close issues and open pull requests, ISC licensed
- [AntV Chart Visualization Skills - Data to Charts](/hermes/skills/catalog/antvis-chart-visualization-setup) - antvis/chart-visualization-skills, 18,128 combined, 13 listings, 524 stars, MIT, AntV grammar-of-graphics guidance for statistical and narrative charts, 13 listings against nine in-tree directories, one Snyk Warn in the sample
- [Encore Skills - Backend Service Development Setup](/hermes/skills/catalog/encore-skills-setup) - encoredev/skills, 16,784 combined, 40 listings, 30 stars, Apache-2.0, 38 skills for Encore.ts and Encore.go covering APIs, databases, queues and infrastructure from code, Apache-2.0 with two indexed listings that have no directory
- [Noiz AI Skills - Voice and Speech for Agents](/hermes/skills/catalog/noizai-skills-setup) - noizai/skills, 15,285 combined, 10 listings, 532 stars, no LICENSE file, ten voice skills over the Noiz AI API for text to speech, voice cloning and speech to text, no LICENSE file and a Snyk Warn on the single sampled listing
- [ElysiaJS Skill - Bun Web Framework Setup](/hermes/skills/catalog/elysiajs-skills-setup) - elysiajs/skills, 14,474 combined, 1 listings, 70 stars, no LICENSE file, one skill for Elysia on Bun covering routing, validation, plugins and Eden end-to-end types, no README and no LICENSE file in the repository

### New - November 1, 2026 Evening Sweep (8 publisher guides)

Eight repository clusters drained from the queue the morning fire left, documented for **47,624 combined installs across 135 indexed listings**:

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup) - melvynx/video-agent-skills, 7,837 combined, 24 listings, 86 stars, MIT, thirteen Claude Code skills for short-form video from script to publish: a week of scripts with hooks scored from 22 formulas, hook and outlier research, an editing skill shipping its own Node and ffmpeg render engine, voice-cloned translation and publishing, with two Gen Agent Trust Hub FAILs and a Snyk Warn in the sampled set
- [News Aggregator Skill - Multi-Source News Digest](/hermes/skills/catalog/news-aggregator-skill-setup) - cclank/news-aggregator-skill, 6,015 combined, 1 listing, 1,317 stars, no LICENSE file, one Python skill over 44+ RSS and community sources with OPML extension, Playwright deep fetch and Chinese briefing presets, where scripts/rss_parser.py fetches with TLS verification disabled and the Snyk Warn sits on the only listing
- [LlamaParse Skills - Document Parsing for Agents](/hermes/skills/catalog/llamaparse-agent-skills-setup) - run-llama/llamaparse-agent-skills, 5,979 combined, 4 listings, 85 stars, MIT, three LlamaIndex skills split by where parsing runs: local liteparse with no key, cloud LlamaParse behind LLAMA_CLOUD_API_KEY and agentic retrieval over a LlamaCloud Index v2, three directories against four listings with the fourth named as an index-only row
- [Vue Ecosystem Skills - Version-Aware Vue Context](/hermes/skills/catalog/vue-ecosystem-skills-setup) - skilld-dev/vue-ecosystem-skills, 5,930 combined, 35 listings, 184 stars, MIT, version-aware Vue ecosystem context rebuilt from each published package: Vue 3.6, Pinia, Vue Router, Reka UI, VueUse, Vuetify and TanStack, 20 rows at or above 104 installs, three directories unreachable by the plugin route and every sampled verdict a Pass
- [LLM Code Skills - Cross-Tool Documentation Pack](/hermes/skills/catalog/llm-code-setup) - itechmeat/llm-code, 5,960 combined, 49 listings, 24 stars, MIT, documentation-based skills that work across Copilot, Claude and Cursor from one agentskills.io folder: Vite, FastAPI, Bun, Mantine, Vitest, Kubernetes and more, 38 directories against 49 listings with 11 indexed names carrying no directory and three Snyk Warns in the sample
- [Qodo Skills - Code Review and Standards Suite](/hermes/skills/catalog/qodo-skills-setup) - qodo-ai/qodo-skills, 5,429 combined, 10 listings, 59 stars, MIT, the Qodo local review workflow as provider-neutral skills: setup, codebase wisdom, local review, PR review resolution and an opt-in standards package, 35 SKILL.md directories that are seven canonical skills plus four generated provider projections, Snyk Warns on the review and rules listings
- [Web AI Agent Skills - Browser AI APIs and WebMCP](/hermes/skills/catalog/web-ai-agent-skills-setup) - webmaxru/web-ai-agent-skills, 5,317 combined, 11 listings, 53 stars, no LICENSE file, browser AI APIs as skills: Prompt API, Language Detector, Translator, Writing Assistance, Proofreader, WebMCP and WebNN, each with a per-Chrome-milestone compatibility reference and a deterministic target scanner, four of the eleven listings being repository-maintenance skills
- [Tushare Finance Skill - China Market Data for Agents](/hermes/skills/catalog/tushare-finance-skill-setup) - stanleychanh/tushare-finance-skill-for-claude-code, 5,157 combined, 1 listing, 79 stars, MIT, master branch, one skill wrapping 220+ Tushare Pro interfaces for A-share, Hong Kong and US equities, funds, futures, bonds and macro data behind a TUSHARE_TOKEN, with a Socket FAIL on the single listing and a README that claims Apache-2.0 where the LICENSE file says MIT

### New - November 1, 2026 Morning Sweep (14 publisher guides)

Fourteen repository clusters drained from the standing queue, documented for **179,773 combined installs across 476 indexed listings**:

- [Syncfusion Angular UI Skills - Vendor Component Pack](/hermes/skills/catalog/syncfusion-angular-ui-skills-setup) - 17,636 combined installs across 61 listings; 0 stars; no LICENSE file; Syncfusion's Angular component skills: one skill per component family for grid, scheduler, Gantt, charts and editors, 65 SKILL.md directories against 61 listings, with the commercial component licence separate from the skill files
- [ChatGPT Skills - 12-Suite Deterministic Toolkit](/hermes/skills/catalog/chatgpt-skills-setup) - 16,721 combined installs across 106 listings; 126 stars; no LICENSE file; twelve shipped suites for OCR document processing, spreadsheets, file conversion and research work behind 106 indexed listing names, so most rows name capability with nothing to install
- [Huashu Skills - 22-Skill Content Production Pack](/hermes/skills/catalog/huashu-skills-setup) - 16,023 combined installs across 37 listings; 2147 stars; MIT; 22 Chinese-first content production skills for HTML-first design, markdown to PDF, social cards and video scripting, against 37 listings that include 15 older names for skills already covered
- [VectorBT Backtesting Skills - Quant Workflow Setup](/hermes/skills/catalog/vectorbt-backtesting-skills-setup) - 15,152 combined installs across 6 listings; 217 stars; no LICENSE file; six quant backtesting skills over vectorbt, from data loading and indicator setup through portfolio construction and walk-forward evaluation, one directory per listing
- [Slack Skills Plugin - MCP Plus Nine Slack Skills](/hermes/skills/catalog/slack-skills-plugin-setup) - 15,188 combined installs across 9 listings; 163 stars; MIT; official Slack package: a hosted Slack MCP server plus nine skills split between using Slack and building on it, with Snyk W012 on the two skills that fetch live docs at task time
- [QwenCloud AI Skills - Multimodal Suite Setup](/hermes/skills/catalog/qwencloud-ai-setup) - 15,120 combined installs across 10 listings; 44 stars; Apache-2.0; Qwen Cloud multimodal skills for vision, OCR, speech and image generation through the cloud API, ten directories behind ten listings
- [Full Stack Skills - 788-Skill Catalog for Agents](/hermes/skills/catalog/full-stack-skills-setup) - 14,932 combined installs across 102 listings; 718 stars; Apache-2.0; a navigation hub for 788 skill entries across 51 separately installable packages since the June 2026 split, so this repository is the directory rather than the install source
- [Supabase Pentest Skills - 24-Skill Audit Suite](/hermes/skills/catalog/supabase-pentest-skills-setup) - 13,050 combined installs across 25 listings; 73 stars; NOASSERTION; 24 Supabase security-audit skills led by RLS and auth checks, where the README read-only claim is qualified because one skill creates a test user and the evidence directory holds sampled rows
- [Startup OS Skills - Sales, Product and Video Pack](/hermes/skills/catalog/startup-os-skills-setup) - 12,860 combined installs across 53 listings; 53 stars; no LICENSE file; 54 startup operating skills across sales, product, marketing and video, one directory per listing plus one unindexed directory
- [AgentMail Skills - Agent Email Inbox Setup](/hermes/skills/catalog/agentmail-skills-setup) - 10,705 combined installs across 11 listings; 25 stars; no LICENSE file; AgentMail email skills for inbox provisioning, send and receive, MCP configuration and framework adapters, with two deprecated alias listings inflating the total and Snyk W011 on the two package-install skills
- [Awesome Android Agent Skills - Compose and Kotlin Setup](/hermes/skills/catalog/awesome-android-agent-skills-setup) - 9,948 combined installs across 18 listings; 998 stars; Apache-2.0; 17 Android skills under .github/skills covering Compose, coroutines, ViewModel, architecture, migration, testing and accessibility, plus an Agent.md that every agent reads implicitly
- [Shenzjd Skills - DevOps and AI Image Pack](/hermes/skills/catalog/shenzjd-skills-setup) - 7,887 combined installs across 16 listings; 4 stars; MIT; eight DevOps and AI image directories behind 16 listings, with a Snyk FAIL (E005) on the two skills that write executable workflow and hook files
- [Robust Skills - Architecture and Platform Suite](/hermes/skills/catalog/robust-skills-setup) - 7,780 combined installs across 12 listings; 61 stars; MIT; architecture and platform skills for DDD, hexagonal boundaries, contract-first APIs and state ownership, eleven directories plus one index-only listing
- [Awesome Finance Skills - Market Analysis Pack](/hermes/skills/catalog/awesome-finance-skills-setup) - 6,771 combined installs across 10 listings; 3094 stars; Apache-2.0; market analysis skills for news sentiment, alpha research and factor work, with Snyk W011 and W012 on the two skills that reach the network for live market data

### New - October 31, 2026 Evening Sweep (16 publisher guides)

Sixteen repository clusters drained from the same queue the morning fire worked, documented for **332,009 combined installs across 515 indexed listings**:

- [Awesome Codex Skills - Curated Codex Index](/hermes/skills/catalog/composio-awesome-codex-skills-setup) - 24,951 combined installs across 61 listings; 17,150 stars; no LICENSE file; 880 in-tree SKILL.md directories behind 61 listings, a curated index drawn from many publishers with a Snyk Warn on three sampled entries
- [CXUU Golang Skills - Go Engineering Suite](/hermes/skills/catalog/cxuu-golang-skills-setup) - 24,917 combined installs across 20 listings; 188 stars; Apache-2.0; Go skills covering concurrency, interfaces, testing and module layout, one directory per listing, with a Trust Hub Warn on the sampled go-interfaces skill
- [9arm Skills - Thai Dev Agent Suite](/hermes/skills/catalog/9arm-skills-setup) - 24,419 combined installs across 6 listings; 3,244 stars; no LICENSE file; six skills from a single practitioner portfolio led by scrutinize at 5,233 installs, one directory per listing
- [Neo4j Skills - Graph Database Agent Suite](/hermes/skills/catalog/neo4j-skills-setup) - 24,115 combined installs across 32 listings; 119 stars; MIT; thirty Neo4j skills across Cypher, modelling, imports, GraphRAG, five drivers, GDS, Aura, Kafka and Spark, plugin manifests for four harnesses, two listings with no directory, and a licence that reads MIT in the file but Apache-2.0 in the manifests
- [CC DevOps Skills - Kubernetes and IaC Suite](/hermes/skills/catalog/cc-devops-skills-setup) - 22,236 combined installs across 31 listings; 330 stars; Apache-2.0; 31 DevOps skills across Kubernetes, Terraform, CI and log tooling, where ansible-validator warns on Gen Agent Trust Hub, Socket and Snyk
- [Aaronontheweb Dotnet Skills - Akka.NET Suite](/hermes/skills/catalog/aaronontheweb-dotnet-skills-setup) - 21,954 combined installs across 40 listings; 1,244 stars; MIT; Akka.NET and .NET engineering skills against 39 directories, a separate repository from the official dotnet/skills suite already in the catalog, with one Snyk Warn in the sample
- [Gemini CLI Skills - Repository Workspace Pack](/hermes/skills/catalog/gemini-cli-skills-setup) - 21,729 combined installs across 19 listings; 108,637 stars; Apache-2.0; Google's own CLI monorepo where the listings sit under .gemini/skills and the packages builtins rather than a top-level skills tree, with two Snyk Warns in the sample
- [ast-grep Skill - Structural Code Search](/hermes/skills/catalog/ast-grep-agent-skill-setup) - 20,794 combined installs across 2 listings; 900 stars; no LICENSE file; two skills only, ast-grep at 18,303 and outline at 2,491, carrying 20,794 installs between them
- [Metabase Skills - BI and Dashboard Agent Suite](/hermes/skills/catalog/metabase-skills-setup) - 20,284 combined installs across 28 listings; 50,069 stars; NOASSERTION; skills split across resources/mcp/v2/skills and .claude/skills inside a 50,069-star analytics monorepo, five data-app listings with no directory, one Snyk Warn
- [Academic Writing Skills - Paper Workflow](/hermes/skills/catalog/academic-writing-skills-setup) - 18,655 combined installs across 11 listings; 528 stars; no LICENSE file; academic writing skills led by latex-paper-en at 5,973 installs, with one listing that has no directory
- [Modular Skills - Mojo and MAX Agent Suite](/hermes/skills/catalog/modular-skills-setup) - 18,312 combined installs across 12 listings; 207 stars; NOASSERTION; Mojo and MAX skills in eleven directories, where the GitHub licence field reads NOASSERTION over an Apache 2.0 file with LLVM exceptions
- [Guard Skills - Code Safety Review Pack](/hermes/skills/catalog/guard-skills-setup) - 18,122 combined installs across 5 listings; 1,301 stars; MIT; five guardrail review skills led by clean-code-guard at 4,746 installs, five listings against five directories and every sampled verdict a Pass
- [Catalyst by Zoho Skills - Serverless Suite](/hermes/skills/catalog/catalystbyzoho-agent-skills-setup) - 17,987 combined installs across 19 listings; 70 stars; Apache-2.0; Zoho Catalyst serverless skills covering functions, data store, auth and deployment, one directory per listing, with Warns on the 36-install tail listing
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup) - 17,978 combined installs across 33 listings; 2,230 stars; no LICENSE file; 45 SKILL.md directories under .claude/skills covering document work, UI styling, MCP building and code review, with one listing and one directory that do not pair
- [Awesome Ecommerce Skills - Commerce Index](/hermes/skills/catalog/awesome-ecommerce-skills-setup) - 17,780 combined installs across 178 listings; 60 stars; MIT; a flat install curve against 181 in-tree directories, where the top 20 sit at or above 144 installs and the leader reads 301
- [Layers Skills - Design System Agent Pack](/hermes/skills/catalog/layers-skills-setup) - 17,776 combined installs across 18 listings; 314 stars; MIT; nine design-system directories behind 18 listings, with nine bare-name listings at 1 to 2 installs that have no directory

### New - October 31, 2026 Morning Sweep (16 publisher guides)

Sixteen repository clusters from the queue the October 30 evening probe left behind, documented for **536,147 combined installs across 835 indexed listings**:

- [Jaganpro SF Skills - Salesforce Agent Suite](/hermes/skills/catalog/jaganpro-sf-skills-setup) - 43,852 combined installs across 46 listings; 424 stars; MIT; Apex, LWC, Flow, SOQL, metadata, deploy and Agentforce skills scored against fixed point budgets, where the repository is archived with a documented successor at forcedotcom/afv-library and nine indexed names have no directory
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup) - 41,307 combined installs across 6 listings; 7,670 stars; MIT; Six skills that strip generic AI tells from UI, copy, mobile layout and code comments, with a contrast checker script, a Hermes-aware installer and a Trust Hub Warn on the core skill the others reference
- [Browserbase Skills - Agent Browser Automation](/hermes/skills/catalog/browserbase-skills-setup) - 40,127 combined installs across 20 listings; 3,747 stars; no LICENSE file; the official Browserbase suite: sessions, fetch, search, tracing, UI testing and agent functions, where one sampled skill fails Gen Agent Trust Hub
- [JEO Skills - Presentation and Document Suite](/hermes/skills/catalog/jeo-skills-setup) - 37,915 combined installs across 112 listings; 53 stars; no LICENSE file; a 112-listing flat .agent-skills tree weighted toward presentations and office deliverables, where rtk fails Gen Agent Trust Hub and the guide leads with it
- [CCFA Skills - Academic Paper and Research Suite](/hermes/skills/catalog/ccfa-skills-setup) - 33,935 combined installs across 24 listings; 3,358 stars; MIT; academic paper work across 24 listings: literature search, LaTeX templates for 141 venues, reviewer simulation and rebuttal, with six indexed names that have no directory
- [TanStack Agent Skills - Query and Router Setup](/hermes/skills/catalog/deckardger-tanstack-agent-skills-setup) - 32,849 combined installs across 4 listings; 228 stars; MIT; TanStack Query, Router, Start and integration conventions as four skills, each with a rules folder of numbered documents, all sampled verdicts clean
- [Chris Banes Skills - Compose and Kotlin Suite](/hermes/skills/catalog/chrisbanes-skills-setup) - 32,776 combined installs across 35 listings; 1,133 stars; Apache-2.0; Compose, coroutines, Gradle and Kotlin Multiplatform skills from a Compose maintainer, 20 directories against 35 indexed names with a README migration table covering 13 of the gaps
- [Paul Berg Agent Skills - Solidity and Foundry](/hermes/skills/catalog/paulrberg-agent-skills-setup) - 32,742 combined installs across 97 listings; 104 stars; MIT; Solidity and Foundry engineering skills plus code polish, commit and dependency-bump tooling over 43 directories against 97 indexed listings
- [Maggy Skills - Android and Kotlin Agent Suite](/hermes/skills/catalog/maggy-skills-setup) - 32,037 combined installs across 73 listings; 710 stars; MIT; 73 Android and Kotlin skills with 25 slash commands, 13 hooks, 9 conditional rules and a Cortex MCP server, every indexed listing present in the tree
- [SAP Skills - BTP, CAP and ABAP Agent Suite](/hermes/skills/catalog/sap-skills-setup) - 31,778 combined installs across 45 listings; 482 stars; GPL-3.0; SAP BTP, CAP, ABAP and integration skills, 40 of them shipped as plugins with their own commands, agents and marketplace manifest
- [Tencent CloudBase Agent Skills - WeChat Dev](/hermes/skills/catalog/tencent-cloudbase-agent-skills-setup) - 30,797 combined installs across 37 listings; 80 stars; MIT; WeChat mini-program and CloudBase skills from Tencent, a separate repository from the cloudbase-skills guide already in the catalog, with one Snyk Fail inside the sample
- [OrchestKit - Orchestration and DevOps Skills](/hermes/skills/catalog/orchestkit-skills-setup) - 30,386 combined installs across 151 listings; 300 stars; MIT; 115 orchestration and delivery skills with 161 hooks, 36 agents and a build mirror of the same skill set, aimed at plan, deploy, review and release gates
- [Cypress AI Toolkit - E2E Testing Skills](/hermes/skills/catalog/cypress-ai-toolkit-setup) - 30,426 combined installs across 5 listings; 46 stars; MIT; the official Cypress end-to-end testing toolkit as five skills plus a streamable-http MCP endpoint, with Snyk Warns on the authoring and cloud skills
- [Asyraf Hussin Skills - Clean Code Suite](/hermes/skills/catalog/asyrafhussin-agent-skills-setup) - 29,010 combined installs across 24 listings; 95 stars; MIT; 24 engineering-standards skills, each with a rules folder and metadata, carrying no scripts and no hooks, with one Socket Warn in the sample
- [Tigris Data Skills - Object Storage for Agents](/hermes/skills/catalog/tigrisdata-skills-setup) - 28,128 combined installs across 19 listings; 2 stars; MIT; Tigris object storage as 19 skills, where all 18 directories are paired with a .zip distribution package and the sample carries one Socket Warn
- [Xiaohongshu Skills - RED Content Operations](/hermes/skills/catalog/xiaohongshu-skills-setup) - 28,082 combined installs across 137 listings; 515 stars; no LICENSE file; 137 RED content-operation skills in nine Chinese-named category folders, with three disagreeing counts between the README, the plugin manifest and the tree

### New - October 30, 2026 Evening Sweep (16 publisher guides)

Sixteen publisher clusters from a 68-query topic probe, the largest install weight this catalog has recorded for a single fire: **1,101,389 combined installs across 1,717 indexed listings**.

- [Text to CAD Skills - 3D Model and URDF Setup](/hermes/skills/catalog/text-to-cad-skills-setup) - 124,096 combined installs across 18 listings; 24,377 stars; MIT; text-to-CAD and URDF generation with a viewer and a robot-motion skill, six indexed listings with no directory at main
- [Context Engineering Kit - Prompt and MCP Setup](/hermes/skills/catalog/context-engineering-kit-setup) - 110,374 combined installs across 138 listings; 1,795 stars; GPL-3.0; prompt engineering, context engineering and agent workflow patterns across 204 SKILL.md files on a master branch
- [Science Skills - PubMed, arXiv and Lab Data Setup](/hermes/skills/catalog/science-skills-setup) - 87,871 combined installs across 42 listings; 3,363 stars; Apache-2.0; Google DeepMind science skills for literature search, genomics, structural biology and chemistry, every retrieval step delegated to bundled uv scripts
- [SecondSky Claude Skills - Backend and API Suite Setup](/hermes/skills/catalog/secondsky-claude-skills-setup) - 85,061 combined installs across 200 listings; 240 stars; MIT; the largest single-owner Claude skill collection in this batch, 187 SKILL.md files across 145 plugin directories
- [Adobe Skills - PDF, Document and Creative Suite Setup](/hermes/skills/catalog/adobe-skills-setup) - 76,451 combined installs across 137 listings; 318 stars; Apache-2.0; Adobe product skills for AEM, Creative Cloud, Commerce, Analytics and the document skills, 178 SKILL.md files in per-product plugins
- [Jwynia Agent Skills - Presentation and Writing Suite](/hermes/skills/catalog/jwynia-agent-skills-setup) - 65,356 combined installs across 119 listings; 180 stars; no LICENSE file at root; presentation design, writing and research skills from a single author, one directory for every indexed listing
- [ByteDance MediaKit CLI - Video Processing Setup](/hermes/skills/catalog/mediakit-cli-skills-setup) - 61,321 combined installs across 5 listings; 218 stars; MIT; ByteDance MediaKit as five skills over a CLI for audio, video, image and editing pipelines, all five inside 38 installs of each other
- [DeerFlow Skills - Deep Research Agent Setup](/hermes/skills/catalog/deer-flow-skills-setup) - 60,292 combined installs across 26 listings; 84,743 stars; MIT; the skills that ship inside the ByteDance deep research harness, most of them for working with the harness itself
- [LinkFox Skills - IP, Legal and Trade Data Setup](/hermes/skills/catalog/linkfox-skills-setup) - 58,424 combined installs across 200 listings; 115 stars; MIT; cross-border ecommerce and IP data skills for patents, trademarks, Amazon, Ozon and 1688, 270 SKILL.md files with Chinese descriptions throughout
- [Application Skills - SaaS Integration Suite Setup](/hermes/skills/catalog/application-skills-setup) - 57,985 combined installs across 200 listings; 270 stars; no LICENSE file at root; Membrane managed-integration skills, 3,074 flat directories of about 173 lines each, every one requiring a Membrane account
- [Patricio Skills - Full Stack Engineering Suite Setup](/hermes/skills/catalog/patricio-skills-setup) - 56,693 combined installs across 153 listings; 63 stars; MIT; 155 markdown skills in ten discipline folders from scaffolding through animation, API design, CI/CD, testing and AI engineering
- [Apollo GraphQL Skills - GraphQL and Rust Setup](/hermes/skills/catalog/apollographql-skills-setup) - 56,575 combined installs across 15 listings; 123 stars; MIT; official GraphQL skills for Apollo Client, Federation, Router, GraphOS and schema work, plus a general Rust style guide at the top of the install table
- [Patterns.dev Skills - UI and Rendering Patterns Setup](/hermes/skills/catalog/patterns-dev-skills-setup) - 53,715 combined installs across 58 listings; 258 stars; no LICENSE file at root; design and rendering pattern cards for JavaScript, React and Vue, one directory for every indexed listing, idle since April 2026
- [Scenario Labs Skills - Custom Model Training Setup](/hermes/skills/catalog/scenario-labs-skills-setup) - 53,338 combined installs across 173 listings; 1,284 stars; MIT; game and creative asset generation skills over the Scenario platform, 174 skill directories including a Blender expert and consistency tooling
- [Android Skills - Play Policy and App Quality Setup](/hermes/skills/catalog/android-skills-setup) - 48,501 combined installs across 35 listings; 10,111 stars; Apache-2.0; Google's official Android skills for Play policy, edge-to-edge, navigation, R8 and app quality, 36 SKILL.md files across 18 domain folders
- [Lev Nikolaevich Skills - DevOps and Delivery Setup](/hermes/skills/catalog/levnikolaevich-claude-code-skills-setup) - 45,336 combined installs across 198 listings; 585 stars; MIT; DevOps and delivery skills numbered ln-1xx to ln-8xx inside plugin suites, 41 SKILL.md files against 198 indexed listings
### New - October 30, 2026 Morning Sweep (19 publisher guides)

Nineteen repository-scoped clusters drained from the queue the October 29 evening probe left behind, for **345,882 combined installs across 264 indexed listings**:

- [Remotion Framework Skills - Programmatic Video Setup](/hermes/skills/catalog/remotion-framework-skills-setup) - 47,489 combined installs across 73 listings; 69,018 stars; NOASSERTION while LICENSE.md carries the two-tier Remotion License; the React video framework's own skill library: 13 public skills around a router plus 63 internal maintainer skills, 88 `SKILL.md` files in three layouts, and four indexed names with no directory at main
- [Auth0 Agent Skills - Identity and OAuth Setup](/hermes/skills/catalog/auth0-agent-skills-setup) - 28,077 combined installs across 47 listings; 55 stars; Apache-2.0; official Auth0 identity skill consolidated into a single skill and a 144-file reference set, against 47 indexed per-framework names that are the retired ones
- [Upstash Context7 - Versioned Library Docs Setup](/hermes/skills/catalog/upstash-context7-setup) - 25,472 combined installs across 8 listings; 63,945 stars; MIT; Context7 documentation retrieval as four skills over the cx7 CLI and the remote MCP endpoint, master branch, with three listings that have no directory in the tree
- [Svelte AI Tools - Official Svelte and SvelteKit Setup](/hermes/skills/catalog/svelte-ai-tools-setup) - 24,570 combined installs across 2 listings; 335 stars; MIT; the official Svelte MCP in two skills, `svelte-code-writer` and `svelte-core-bestpractices`, shipped across five harness layouts with a static autofixer CLI
- [Prisma Next Skills - Typed Database Access Setup](/hermes/skills/catalog/prisma-next-skills-setup) - 23,921 combined installs across 40 listings; 411 stars; Apache-2.0; Prisma Next as 13 published skills plus 18 contributor skills, with migration review, upgrade walkthroughs and per-transition codemods
- [Axiom Skills - Observability and Event Queries Setup](/hermes/skills/catalog/axiom-skills-setup) - 23,872 combined installs across 15 listings; 17 stars; MIT; official Axiom observability skills for APL queries, dashboards, alerting, SPL conversion and cost control, where v1.2.0 renamed the skills with an `axiom-` prefix
- [Lavish AXI - Agent Experience Interface Setup](/hermes/skills/catalog/lavish-axi-setup) - 23,474 combined installs across 3 listings; 4,358 stars; MIT; one agent-facing UI skill backed by a CLI: a design vocabulary, hook and plugin targets, and a publish path to a hosted page
- [Multi-Agent Review - Adversarial Code Review Setup](/hermes/skills/catalog/multi-agent-review-setup) - 19,509 combined installs across 1 listing; 82 stars; no licence file; a four-adversary review protocol with a synthesis pass that turns competing critiques of a spec or plan into one decision list
- [Pulumi Agent Skills - Infrastructure as Code Setup](/hermes/skills/catalog/pulumi-agent-skills-setup) - 16,370 combined installs across 17 listings; 78 stars; Apache-2.0; official Pulumi IaC skills in four plugin groups: authoring and ESC secrets, five migration converters for Terraform, CDK, CloudFormation, ARM and Bicep, provider maintenance and Neo handoff
- [components.build - UI Component Standards Setup](/hermes/skills/catalog/vercel-components-build-setup) - 14,813 combined installs across 1 listing; 802 stars; NOASSERTION while the LICENSE file is Apache-2.0 and the README says MIT; the components.build specification as a skill: 16 spec pages, 19 languages of translations and an accessibility reference set
- [Kapso Agent Skills - WhatsApp Business Setup](/hermes/skills/catalog/gokapso-agent-skills-setup) - 13,788 combined installs across 9 listings; 195 stars; no licence file; Kapso WhatsApp Business skills for integration, automation, calls and observability, master branch, with five indexed listings that have no directory
- [Dotneet Claude Code Marketplace - Plugin Collection Setup](/hermes/skills/catalog/dotneet-claude-code-marketplace-setup) - 12,917 combined installs across 10 listings; 3 stars; no licence file; a six-plugin marketplace for review, prompt improvement and agent session work, where `call-claude` fails Snyk and the guide leads with it
- [Swift Concurrency Skill - Structured Concurrency Setup](/hermes/skills/catalog/swift-concurrency-skill-setup) - 12,209 combined installs across 1 listing; 578 stars; MIT; twostraws' Swift 6 concurrency expert: tasks, actors and isolation, with 12 reference files covering hotspots, diagnostics and migration
- [Vectorize Hindsight Skills - Agent Memory Setup](/hermes/skills/catalog/vectorize-hindsight-skills-setup) - 11,470 combined installs across 15 listings; 56,373 stars; MIT; agent memory as 20 skills plus a first-class Hermes memory-provider plugin, with self-hosted and cloud deployment paths
- [Amazon Devices Agent Skills - Fire TV and Vega Setup](/hermes/skills/catalog/amazon-devices-agent-skills-setup) - 10,978 combined installs across 2 listings; 6 stars; MIT; Amazon's own Fire TV and Vega skills: a five-phase multi-TV migration with templates and a validation checklist, plus React Native TV UI rules
- [Vinta Django AI Plugins - Django and Celery Setup](/hermes/skills/catalog/vintasoftware-django-ai-plugins-setup) - 8,390 combined installs across 5 listings; 166 stars; no licence file; Django and Celery experts with safe-migration and reviewer skills from a Django consultancy, five skills over ten `SKILL.md` files
- [Vercel Chat SDK Skills - Chat Bot Development Setup](/hermes/skills/catalog/vercel-chat-sdk-skills-setup) - 6,118 combined installs across 3 listings; 2,434 stars; MIT; the Chat SDK and its adapter-writing workflow, with four byte-identical `SKILL.md` copies and a published agent-skills index
- [Better Icons - Icon Search Skill Setup](/hermes/skills/catalog/better-auth-better-icons-setup) - 6,047 combined installs across 1 listing; 1,445 stars; MIT; icon search and selection as one skill over a CLI with preferences, history and a library-wide naming convention
- [Google ADK Docs - Agent Development Kit Setup](/hermes/skills/catalog/google-adk-docs-setup) - 16,398 combined installs across 11 listings; 1,530 stars; Apache-2.0; Google's Agent Development Kit documentation as six skills covering the dev guide, cheatsheet, evaluation, deployment, streaming and observability, where the indexed names outrun the tree

### New - October 29, 2026 Evening Sweep (12 publisher guides)

Twelve publisher clusters found by a widened 47-query topic probe after the standing window (top row 295) and the trending board (600 entries, 77 sources, all covered) both came back empty, for **821,254 combined installs across 372 indexed listings**:

- [Elastic Agent Skills - Elasticsearch and Kibana Suite](/hermes/skills/catalog/elastic-agent-skills-setup) - 128,923 combined installs across 54 listings; 603 stars; Apache-2.0; the official Elastic suite where 62 in-tree files are 31 skills mirrored across two trees, and 23 indexed names were removed in v0.6.0 while still carrying install counts
- [claude-mem - Persistent Memory for Coding Agents Setup](/hermes/skills/catalog/claude-mem-setup) - 101,470 installs across 34 listings; 104,989 stars; Apache-2.0; session history compressed into a searchable memory store, with search, explore, plan and report skills on top of it
- [Claude Ads - Paid Media Skill Suite Setup](/hermes/skills/catalog/claude-ads-setup) - 98,745 installs across 34 listings; 10,586 stars; MIT; a conductor plus per-platform specialists for Meta, Google, TikTok, X, Amazon and Apple, with the Snyk warns on the skills that touch live ad accounts
- [AI Research Skills - 100-Skill ML Research Library Setup](/hermes/skills/catalog/ai-research-skills-setup) - 97,018 installs across 100 listings; 14,111 stars; MIT; 98 atomic ML research skills across eleven numbered topic directories, installed a category at a time by a CLI whose positional argument matches category ids
- [K2F - Document Generation Skills Setup](/hermes/skills/catalog/k2f-setup) - 62,502 installs across 42 listings; 3 stars; Apache-2.0; semantic JSON compiled into Word, PowerPoint, fillable PDF and IDML, with a schema, a template catalog and a pack verifier behind the core skill
- [Roblox Brain - Roblox Studio Development Skills Setup](/hermes/skills/catalog/roblox-brain-setup) - 61,628 installs across 37 listings; 143 stars; MIT; 29 Roblox Studio skills covering Luau, architecture, building, lighting, animation, GUI, economy, testing and publishing, with a FAIL on the testing listing the guide leads with
- [Bailian CLI - Alibaba Model Studio Agent Skills Setup](/hermes/skills/catalog/modelstudio-cli-setup) - 59,841 installs across 9 listings; 366 stars; Apache-2.0; Alibaba Cloud's own `bl` CLI taught by nine skills for generation, fine-tuning, managed agents, web search and knowledge bases, documented from INSTALL.md because the README carries no skills commands
- [Coralogix cx CLI - Observability Agent Skills Setup](/hermes/skills/catalog/coralogix-cx-cli-setup) - 58,206 installs across 32 listings; 233 stars; Apache-2.0; 19 end-user observability skills plus four contributor-only skills under `.claude/skills/` that must never be presented as product skills; master branch
- [Sent Plugin - Messaging and Verification Skills Setup](/hermes/skills/catalog/sent-plugin-setup) - 54,176 installs across 21 listings; 49 stars; MIT; SMS, WhatsApp and RCS messaging, compliance and migration in 84 files that are the same 21 skills across four adapter layouts, with a 27-tool remote MCP endpoint
- [Base44 Skills - AI App Builder Platform Suite Setup](/hermes/skills/catalog/base44-skills-setup) - 51,043 installs across 6 listings; 92 stars; MIT; SDK, CLI, remote dev, sandbox and production troubleshooting for the platform, on pre-release manifests with one plugin's skills dir shipped as a git symlink
- [SwiftUI Agent Skill - Apple UI Development Setup](/hermes/skills/catalog/avdlee-swiftui-agent-skill-setup) - 37,853 installs across 2 listings; 3,791 stars; MIT; the batch's only Production-tier guide, all verdicts Pass: one expert skill with 33 reference files and a checklist, plus an Apple docs rescan skill under a soft-deprecation rule
- [Slack CLI Skill - Agent-Driven Workspace Automation Setup](/hermes/skills/catalog/paymog-slack-cli-setup) - 9,849 installs across 1 listing; 0 stars; MIT; a Go CLI giving agents JSON reads and writes on a workspace without a resident MCP server, from the publisher behind the Groundcover and incident.io CLI guides

### New - October 29, 2026 Morning Sweep (10 publisher guides)

Ten publisher clusters documented from the queue the previous fire left behind, plus one find the trending board understated 66x, for **109,244 combined installs across 14 indexed listings**:

- [Transitions.dev Skills - CSS Motion Suite Setup](/hermes/skills/catalog/transitions-dev-setup) - 34,026 combined installs across 5 listings; 5,888 stars; crafted CSS transitions, a polish skill and a generation reveal, from a repository that is the product website as well as the skills; non-OSI licence
- [NotebookLM - Unofficial Gemini Notebook CLI and Skill Setup](/hermes/skills/catalog/notebooklm-py-setup) - 9,973 installs; 19,968 stars; MIT; an unofficial Python API and CLI for Google Gemini Notebook wrapped in one agent operating contract
- [PDF Converter (MinerU) - PDF to Markdown Skill Setup](/hermes/skills/catalog/pdf-converter-mineru-setup) - 9,620 installs; 55 stars; no licence file; a thin instruction file over the MinerU Open API CLI, and the weakest security profile in the batch with two auditor FAILs
- [Unlazy - Completion Gates and Depth Tree Setup](/hermes/skills/catalog/unlazy-setup) - 9,609 installs; 4,168 stars; MIT; a gate ledger with runnable CHECK and EXPECT pairs, approval bound to the exact command, and the Depth Tree decomposition
- [Groundcover CLI - Observability API Setup Guide](/hermes/skills/catalog/groundcover-cli-setup) - 9,602 installs; 1 star; MIT; a Go CLI plus a 512-line skill for Groundcover dashboards, monitors, logs, traces and Kubernetes queries, with a Gen Agent Trust Hub FAIL the guide leads with
- [incident.io CLI - Incident and On-Call API Setup](/hermes/skills/catalog/incidentio-cli-setup) - 9,298 installs; 0 stars; no licence file; 324 OpenAPI-generated commands and the batch's only Snyk FAIL, on credential handling
- [Elestio Skill - Managed DevOps Deployment Setup](/hermes/skills/catalog/elestio-skill-setup) - 7,467 installs; 1 star; no licence file; the vendor's own managed hosting skill with a 24-row CLI-to-MCP map and a Trust Hub FAIL on an infrastructure-granting file
- [Chrome DevTools AXI - Agent Browser CLI Setup](/hermes/skills/catalog/chrome-devtools-axi-setup) - 7,072 installs; 445 stars; MIT; a snapshot-first CLI over the Chrome DevTools Protocol with stale-reference checks and performance traces
- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup) - 7,056 installs; 3,250 stars; MIT; the agent writes and runs real Playwright programs, with dev-server detection and CDP attach, from a different publisher than the TestDino guide
- [Autopilot Skill - End-to-End Build Orchestration Setup](/hermes/skills/catalog/nick-vels-skills-setup) - 5,521 installs; 564 stars; MIT; a dictated idea through eight build stages to blind acceptance, and the only three-pass verdict set in the batch

### New - October 28, 2026 Evening Sweep (12 publisher guides)

- [Pilio Skills - Image and PDF Utility API Skills Setup](/hermes/skills/catalog/pilioai-skills-setup)
- [QianWen AI Skills - Alibaba Qwen Multimodal Suite Setup](/hermes/skills/catalog/qianwen-ai-setup)
- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)
- [Ejiro Agent Skills - Svelte, Vue, NestJS and Exa Setup](/hermes/skills/catalog/ejirocodes-agent-skills-setup)
- [Java Development Plugin - 12-Skill Java Engineering Setup](/hermes/skills/catalog/custom-plugin-java-setup)
- [Proactive Agent - WAL Memory and Compaction Recovery Setup](/hermes/skills/catalog/proactive-agent-setup)
- [Kami - PDF, PNG and Editable PPTX Layout Skill Setup](/hermes/skills/catalog/kami-setup)
- [ego lite - AI Agent Browser and ego-browser Skill Setup](/hermes/skills/catalog/ego-lite-setup)
- [Refero Design - Research-First UI Design Skill Setup](/hermes/skills/catalog/refero-design-setup)
- [OpenCode Workflows - Command and Agent Template Suite Setup](/hermes/skills/catalog/opencode-workflows-setup)
- [Fallow Skills - Codebase Intelligence for TS and JS Setup](/hermes/skills/catalog/fallow-rs-fallow-skills-setup)
- [Composio - SDK Monorepo and Agent Toolkit Setup Guide](/hermes/skills/catalog/composiohq-composio-setup)

### New - October 28, 2026 Morning Sweep (9 publisher guides)

- [Developer Kit - Java and TypeScript Skill Suite Setup](/hermes/skills/catalog/developer-kit-setup)
- [BMad Method Skills - Agile AI Development Suite Setup](/hermes/skills/catalog/bmad-method-setup)
- [PStack Skills - Engineering Discipline Suite Setup](/hermes/skills/catalog/pstack-setup)
- [PixiJS Skills - 2D WebGL and WebGPU Rendering Suite Setup](/hermes/skills/catalog/pixijs-skills-setup)
- [MSW AI Coding Plugins - MapleStory Worlds Suite Setup](/hermes/skills/catalog/msw-ai-coding-plugins-setup)
- [ClickHouse Agent Skills - Official Analytics Suite Setup](/hermes/skills/catalog/clickhouse-agent-skills-setup)
- [PriceWin Skills - Hotel Deal and Flight Search Setup](/hermes/skills/catalog/pricewin-skills-hub-setup)
- [365 Skills - Diagram, Research and Media Suite Setup](/hermes/skills/catalog/agents365-skills-setup)
- [OpenSEO - Self-Hosted SEO Platform, MCP and Skills Setup](/hermes/skills/catalog/open-seo-setup)

### New - October 27, 2026 Evening Sweep (9 publisher guides)

- [Capgo Skills - Capacitor Mobile Release Suite Setup](/hermes/skills/catalog/capgo-skills-setup)
- [Agent Skills - UI, Design and Shipping Suite Setup](/hermes/skills/catalog/mblode-agent-skills-setup)
- [Ship Shit Dev Skills - 14 Command Routers Setup](/hermes/skills/catalog/shipshitdev-skills-setup)
- [Sumsub Agent Skills - KYC and AML Platform Setup](/hermes/skills/catalog/sumsub-agent-skills-setup)
- [Qdrant Skills - Vector Search, Retrieval and Memory Setup](/hermes/skills/catalog/qdrant-skills-setup)
- [Customware Skills - Low-Code App Builder Suite Setup](/hermes/skills/catalog/customware-ai-skills-setup)
- [Liquid Skills - Shopify Theme Standards and A11y Setup](/hermes/skills/catalog/liquid-skills-setup)
- [Claude Code Next.js Skills - Next.js 16 and AI SDK Setup](/hermes/skills/catalog/claude-code-nextjs-skills-setup)
- [Melodic Software Claude Code Plugins - Marketplace Setup](/hermes/skills/catalog/melodic-claude-code-plugins-setup)

### New - October 27, 2026 Morning Sweep (5 publisher guides)

- [Anthropic Financial Services Skills - Deal Workflow Suite](/hermes/skills/catalog/anthropics-financial-services-setup)
- [Motion Design Skills - After Effects and Remotion Setup](/hermes/skills/catalog/motion-design-skills-setup)
- [Astronomer Agents - Airflow Data Engineering Setup](/hermes/skills/catalog/astronomer-agents-setup)
- [Deep Agents - Batteries-Included Agent Harness Setup](/hermes/skills/catalog/deepagents-setup)
- [Pydantic Skills - Logfire and Pydantic AI Suite Setup](/hermes/skills/catalog/pydantic-skills-setup)

### New - November 2, 2026 Evening Sweep (11 publisher guides)

- [Reverse Engineering Skills - Frida and IDA Setup](/hermes/skills/catalog/p4nda0s-reverse-skills-setup)
- [YouTube Skills - Transcript API Suite for Agents](/hermes/skills/catalog/youtube-skills-setup)
- [Lynx Agent Skills - DevTool and ReactLynx Setup](/hermes/skills/catalog/lynx-community-skills-setup)
- [Supabase Server Skill - Edge Function Auth Setup](/hermes/skills/catalog/supabase-server-skills-setup)
- [TikTok Video Skills - Short-Form Video Suite Setup](/hermes/skills/catalog/tiktok-video-skills-setup)
- [Infisical AI Skills - Secrets Management Setup](/hermes/skills/catalog/infisical-ai-skills-setup)
- [Stageshow - Faux Product UI Skill Setup](/hermes/skills/catalog/benjitaylor-skills-setup)
- [Semgrep Skills - Secure Code and Static Analysis](/hermes/skills/catalog/semgrep-skills-setup)
- [NotebookLM nblm Skill - Source-Grounded Answers](/hermes/skills/catalog/magicseek-nblm-setup)
- [Cline SDK Skill - Build AI Agents on @cline/sdk](/hermes/skills/catalog/cline-sdk-skill-setup)
- [Next.js Cache Architecture - Setup Guide](/hermes/skills/catalog/nextjs-cache-architecture-setup)

### New - November 3, 2026 Evening Sweep (13 publisher guides)

Thirteen repository clusters surfaced by a widened 172-query topic probe plus one trending board find, documented for **461,248 combined installs across 634 indexed listings**:

- [OpenMontage Video Production Skills - Setup Guide](/hermes/skills/catalog/openmontage-video-skills-setup) - published Nov 3 as calesthio/openmontage (101,840 combined installs, 90 listings); the publisher renamed to openmontageinc on Nov 9, so both entries now share one merged guide (28,932 combined installs across the 20 listings skills.sh serves, 78,868 stars, AGPL-3.0)
- [PostPlus Skills - Marketing Research and Publishing](/hermes/skills/catalog/postplus-skills-setup) - postplusai/postplus-skills, 46,456 combined, 82 listings, 27 stars, NOASSERTION, Marketing for agents: platform research, asset routing and campaign publishing across social channels
- [CC Blender Skill - 3D Production for Agents](/hermes/skills/catalog/cc-blender-skill-setup) - roble3/cc-blender-skill, 36,728 combined, 30 listings, 141 stars, MIT, Blender for agents: modeling, UV, materials, lighting, cameras, animation and export handled like a senior 3D artist
- [Oh My ClaudeCode - Agent Workflow Suite Setup](/hermes/skills/catalog/oh-my-claudecode-setup) - yeachan-heo/oh-my-claudecode, 36,471 combined, 98 listings, 40,550 stars, MIT, Agent orchestration: planning, parallel delegation, review, debugging and delivery skills for coding agents
- [Unreal Engine Skills - Game Dev Suite for Agents](/hermes/skills/catalog/unreal-engine-skills-setup) - quodsoler/unreal-engine-skills, 35,564 combined, 31 listings, 436 stars, MIT, Unreal Engine for agents: Blueprints, C++ gameplay, materials, animation and packaging guidance
- [Borghei Claude Skills - 385 Business Skill Library](/hermes/skills/catalog/borghei-claude-skills-setup) - borghei/claude-skills, 34,493 combined, 200 listings, 1,043 stars, NOASSERTION, Business operations for agents: pricing, churn, deal desk, partnerships, CRO and compliance audit skills
- [MiniMax CLI - Multimedia Generation for Agents](/hermes/skills/catalog/minimax-cli-setup) - minimax-ai/cli, 32,370 combined, 2 listings, 2,211 stars, no LICENSE file, Multimedia generation for agents: text, images, video and speech from the official MiniMax command line
- [Webflow Skills - Site Building for Agents Setup](/hermes/skills/catalog/webflow-skills-setup) - webflow/webflow-skills, 29,425 combined, 45 listings, 135 stars, MIT, Webflow for agents: CMS collections, components, accessibility audits and safe publishing through the Webflow MCP server
- [Stark AI Agent Skills - Engineering Workflow Kit](/hermes/skills/catalog/stark-ai-agent-skills-setup) - stark-ai-de/agent-skills, 29,204 combined, 15 listings, 8 stars, Apache-2.0, Engineering workflow for agents: PRDs, ADRs, repo maps, plan slicing, debugging and review-fix swarms
- [Coinbase Agentic Wallet - USDC Payments Skill](/hermes/skills/catalog/coinbase-agentic-wallet-setup) - coinbase/agentic-wallet-skills, 27,257 combined, 11 listings, 127 stars, MIT, Agent payments: sign in, read balances, send USDC and trade tokens through the Coinbase agentic wallet CLI
- [IART Web Animation Skills - GSAP and SVG Suite](/hermes/skills/catalog/iart-web-animation-skills-setup) - iart-ai/web-animation-skills, 26,178 combined, 9 listings, 76 stars, MIT, Web animation for agents: GSAP timelines, SVG and Lottie motion, micro-interactions and 60fps performance
- [HeyGen Skills - Avatar Video Production Setup](/hermes/skills/catalog/heygen-skills-setup) - heygen-com/skills, 20,185 combined, 15 listings, 538 stars, MIT, Avatar video for agents: creator avatars, scripted video generation and translation through the HeyGen v3 pipeline
- [Agent Desktop - Computer Use for Agents Setup](/hermes/skills/catalog/agent-desktop-setup) - vercel-labs/agent-desktop, 5,077 combined, 6 listings, 13,273 stars, Apache-2.0, Computer use for agents: see and drive macOS, Windows and Linux desktop apps through the OS accessibility tree

### New - November 3, 2026 Night Sweep (17 publisher guides)

- [Runpod Plugin - GPU Pod and Serverless Skill Setup](/hermes/skills/catalog/runpod-plugins-official-setup)
- [JSON Render - Generative UI Framework Setup](/hermes/skills/catalog/json-render-setup)
- [Turborepo Skill - Monorepo Build System Setup](/hermes/skills/catalog/turborepo-skill-setup)
- [LobeHub Skills - Agent Platform Engineering Setup](/hermes/skills/catalog/lobehub-skills-setup)
- [JS Mastery Skills - Agentic Development Workflow](/hermes/skills/catalog/jsmastery-skills-setup)
- [Agent Device - Mobile Device Control for Agents](/hermes/skills/catalog/agent-device-setup)
- [Game Dev Agentic Skills - Godot and Bevy Suite](/hermes/skills/catalog/game-dev-agentic-skills-setup)
- [Understand Anything - Code to Knowledge Graph Setup](/hermes/skills/catalog/understand-anything-setup)
- [React Doctor - React Codebase Diagnostics Setup](/hermes/skills/catalog/react-doctor-setup)
- [Hairyf Skills - Vue, Nuxt and Tooling Collection](/hermes/skills/catalog/hairyf-skills-setup)
- [MAD Agents Skills - Dart and Flutter Suite Setup](/hermes/skills/catalog/mad-agents-skills-setup)
- [Effective HTML - Artifact and Prototype Skills](/hermes/skills/catalog/effective-html-setup)
- [Tons of Skills - Agent Skills Marketplace Platform](/hermes/skills/catalog/tons-of-skills-marketplace-setup)
- [Linear Release - Release Tracking CLI Setup](/hermes/skills/catalog/linear-release-setup)
- [Software Mansion Skills - React Native Suite Setup](/hermes/skills/catalog/software-mansion-skills-setup)
- [Security Skills - Pentest and Compliance Suite](/hermes/skills/catalog/securityskills-setup)
- [Astral Plugins - Python uv, ruff and ty Setup](/hermes/skills/catalog/astral-sh-claude-code-plugins-setup)
- [Game Creator - Playable Intelligence Game Skills](/hermes/skills/catalog/game-creator-setup) - playableintelligence/game-creator, 31,774 combined, 31 listings, 355 stars, no LICENSE file, Game production for agents: ideation, core loop design, level and systems tuning, art direction and playtest loops
- [Drama Skills - AI Short Drama Production Suite](/hermes/skills/catalog/drama-skills-setup) - zenstory-ai/drama-skills, 23,558 combined, 12 listings, 3,764 stars, MIT, Short-form drama for agents: story beats, shot lists, character continuity and episode packaging for serialized AI video
- [R3F Skills - React Three Fiber for Agents](/hermes/skills/catalog/r3f-skills-setup) - enzed/r3f-skills, 23,479 combined, 11 listings, 133 stars, no LICENSE file, 3D on the web for agents: React Three Fiber scenes, materials, lighting, physics and performance budgets
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup) - lewislulu/html-ppt-skill, 21,226 combined, 1 listings, 8,974 stars, MIT, Presentations for agents: single-file HTML decks, layouts, typography and speaker notes generated from an outline
- [Genjutsu - Front-End Craft Skills for Agents](/hermes/skills/catalog/genjutsu-setup) - athevon/genjutsu, 18,070 combined, 20 listings, 741 stars, NOASSERTION, Front-end craft for agents: layout systems, motion, component polish and design review in one skill library
- [Brave Search Skills - Web Grounding for Agents](/hermes/skills/catalog/brave-search-skills-setup) - brave/brave-search-skills, 18,032 combined, 13 listings, 193 stars, MIT, Web search for agents: official Brave Search API skills for grounding, news, local and summarization workflows
- [AI Native Camp 2 - Builder Skills Collection](/hermes/skills/catalog/ai-native-camp-skills-setup) - ai-native-camp/camp-2, 16,606 combined, 12 listings, 19 stars, no LICENSE file, Builder curriculum for agents: AI-native product work, prototyping and shipping loops from the Camp 2 cohort
- [Agent Reference Skills - 174 Role Playbooks](/hermes/skills/catalog/agent-reference-skills-setup) - fandhe-ai/agent-reference-skills, 15,776 combined, 135 listings, 4 stars, no LICENSE file, Role playbooks for agents: 174 reference skills covering engineering, marketing, finance, ops and design functions
- [Khazix Skills - Agent Workflow Toolkit](/hermes/skills/catalog/khazix-skills-setup) - kkkkhazix/khazix-skills, 15,100 combined, 9 listings, 21,933 stars, MIT, Agent workflow for builders: planning, research, writing and delivery skills wired for Claude Code and Hermes
- [GEO SEO Claude - Generative Engine Optimisation](/hermes/skills/catalog/geo-seo-claude-setup) - zubair-trabzada/geo-seo-claude, 14,666 combined, 16 listings, 11,491 stars, MIT, AI search visibility: answer-engine optimization, AI citation auditing, schema and content restructuring for LLM discovery
- [Hyva AI Tools - Magento Front-End for Agents](/hermes/skills/catalog/hyva-ai-tools-setup) - hyva-themes/hyva-ai-tools, 13,964 combined, 13 listings, 85 stars, OSL-3.0, Magento storefronts for agents: Hyva theme conventions, Alpine and Tailwind patterns and checkout customization
- [Kotlin Agent Skills - JetBrains JVM Guidance](/hermes/skills/catalog/kotlin-agent-skills-setup) - kotlin/kotlin-agent-skills, 12,236 combined, 10 listings, 1,105 stars, Apache-2.0, Kotlin for agents: idiomatic coding standards, coroutines, Gradle build craft and migration guidance from JetBrains
- [Drawio Skills - Diagram Authoring for Agents](/hermes/skills/catalog/drawio-skills-setup) - bahayonghang/drawio-skills, 9,628 combined, 2 listings, 299 stars, MIT, Diagrams for agents: draw.io XML authoring, layout rules and export workflows for architecture and flow documents
- [DuckDB Skills - Local Analytics for Agents](/hermes/skills/catalog/duckdb-skills-setup) - duckdb/duckdb-skills, 9,377 combined, 9 listings, 616 stars, MIT, Local analytics for agents: DuckDB querying, file formats, extensions and analytical patterns over local data

### New - November 4, 2026 Evening Sweep (16 publisher guides)

- [Microsoft VS Code Skills - Editor Workflow Suite](/hermes/skills/catalog/microsoft-vscode-skills-setup) - microsoft/vscode, 28,011 combined, 13 listings, 194,645 stars, MIT, 
- [PyTorch Agent Skills - Contributor Workflow Suite](/hermes/skills/catalog/pytorch-agent-skills-setup) - pytorch/pytorch, 26,667 combined, 16 listings, 105,148 stars, NOASSERTION, 
- [Phaser Skills - HTML5 Game Development Suite](/hermes/skills/catalog/phaserjs-phaser-skills-setup) - phaserjs/phaser, 26,289 combined, 28 listings, 40,649 stars, MIT, 
- [AceDataCloud Skills - Hosted AI API Suite](/hermes/skills/catalog/acedatacloud-skills-setup) - acedatacloud/skills, 19,364 combined, 124 listings, 17 stars, NOASSERTION, 
- [Julius Brussee Skills - Agent Coding Drills](/hermes/skills/catalog/juliusbrussee-skills-setup) - juliusbrussee/skills, 18,811 combined, 9 listings, 175 stars, MIT, 
- [Laurigates Claude Plugins - Python and Ops Suite](/hermes/skills/catalog/laurigates-claude-plugins-setup) - laurigates/claude-plugins, 17,424 combined, 197 listings, 59 stars, MIT, 
- [Swift Concurrency Agent Skill - Swift 6 Setup](/hermes/skills/catalog/avdlee-swift-concurrency-setup) - avdlee/swift-concurrency-agent-skill, 17,351 combined, 1 listings, 1,702 stars, MIT, 
- [Circle Skills - USDC and Arc Payments Setup](/hermes/skills/catalog/circlefin-skills-setup) - circlefin/skills, 15,869 combined, 20 listings, 162 stars, Apache-2.0, 
- [Julianobarbosa Skills - Data and Editor Toolkit](/hermes/skills/catalog/julianobarbosa-claude-code-skills-setup) - julianobarbosa/claude-code-skills, 14,078 combined, 173 listings, 15 stars, MIT, 
- [21st.dev Skills - Registry and UI Build Setup](/hermes/skills/catalog/21st-dev-skill-setup) - 21st-dev/skill, 13,330 combined, 8 listings, 34 stars, Apache-2.0, 
- [Marswave Skills - Voice, TTS and Slides Setup](/hermes/skills/catalog/marswaveai-skills-setup) - marswaveai/skills, 12,967 combined, 20 listings, 82 stars, MIT, 
- [CronTap Skills - Scheduled Job Setup](/hermes/skills/catalog/crontap-skills-setup) - crontap/skills, 12,632 combined, 12 listings, 1 stars, MIT, 
- [Docker Agent Skills - Container Workflow Suite](/hermes/skills/catalog/docker-agent-skills-setup) - docker/skills, 12,666 combined, 12 listings, 615 stars, Apache-2.0, 
- [Appwrite Skills - Backend SDK Suite Setup](/hermes/skills/catalog/appwrite-skills-setup) - appwrite/skills, 11,600 combined, 11 listings, 29 stars, BSD-3-Clause, 
- [Superwall Skills - iOS Paywall Setup](/hermes/skills/catalog/superwall-skills-setup) - superwall/skills, 11,365 combined, 12 listings, 30 stars, MIT, 
- [Fal AI Community Skills - Media Generation Setup](/hermes/skills/catalog/fal-ai-community-skills-setup) - fal-ai-community/skills, 11,172 combined, 31 listings, 260 stars, no LICENSE file, 

### New - November 5, 2026 Morning Sweep (15 publisher guides)

- [Qt Agent Skills - QML, C++ and Figma Setup](/hermes/skills/catalog/qt-agent-skills-setup) - theqtcompanyrnd/agent-skills, 9,871 combined, 14 listings, 523 stars, NOASSERTION, Official Qt development suite: QML and C++ review, documentation generation, profiling, testing, CMake projects and Figma design handoff
- [next-safe-action Skills - Forms and Validation](/hermes/skills/catalog/next-safe-action-skills-setup) - next-safe-action/skills, 9,435 combined, 9 listings, 1 stars, no LICENSE file, Next.js server action layer: typed clients, form and hook integration, middleware, validation errors and Vitest coverage
- [Qiaomu OpenCLI Skills - Social Site CLI Setup](/hermes/skills/catalog/qiaomu-opencli-skills-setup) - joeseesun/qiaomu-opencli-skills, 9,424 combined, 7 listings, 998 stars, MIT, CLI-first website and desktop app control: reusable browser sessions, search routing and adapter generation
- [Exa Agent Skills - Neural Search API Setup](/hermes/skills/catalog/exa-labs-agent-skills-setup) - exa-labs/agent-skills, 9,481 combined, 5 listings, 65 stars, MIT, Search and research API suite: semantic web search, contents extraction, company research and ICP lead generation
- [Explainer Video Skills - Script to Render Setup](/hermes/skills/catalog/explainer-video-skills-setup) - iart-ai/explainer-video-skills, 9,615 combined, 5 listings, 81 stars, MIT, Motion graphics for agents: narrated explainers, animated diagrams, whiteboard and isometric scenes, and wrapped-style recaps
- [Effect Skills - TypeScript Effect System Setup](/hermes/skills/catalog/effect-ts-skills-setup) - effect-ts/skills, 9,189 combined, 2 listings, 114 stars, MIT, TypeScript effect-system guidance for agents: repository setup conventions and a bounded Effect v3 to v4 migration
- [Payload CMS Skills - Schema and Migration Setup](/hermes/skills/catalog/payloadcms-skills-setup) - payloadcms/skills, 9,058 combined, 2 listings, 172 stars, no LICENSE file, Payload CMS development guidance for agents: collections, fields, hooks, access control, queries and content migration
- [SASjs Skills - SAS and Analytics Pipeline Setup](/hermes/skills/catalog/sasjs-skills-setup) - sasjs/skills, 9,267 combined, 8 listings, 3 stars, MIT, SAS language and SASjs toolchain for agents: pure SAS, core macros, CLI, adapter, framework, lint, server and package management
- [Instagram Scraper Skill - Social Data Extraction](/hermes/skills/catalog/skillify-instagram-scraper-setup) - skillify-sh/skills, 7,997 combined, 1 listings, 0 stars, MIT, Public social media data extraction: Instagram profiles, posts, reels, comments, hashtags and mentions
- [Terraform Skill - IaC Testing and Modules Setup](/hermes/skills/catalog/terraform-skill-setup) - antonbabenko/terraform-skill, 7,835 combined, 1 listings, 2,443 stars, NOASSERTION, Infrastructure as code for agents: Terraform and OpenTofu testing, modules, state management and CI/CD
- [Sentimony Agentic Workflow - Spec to PR Setup](/hermes/skills/catalog/sentimony-agentic-workflow-setup) - sentimony/agentic-workflow, 8,863 combined, 11 listings, 4 stars, MIT, Spec-to-PR delivery workflow for coding agents: specify, plan, implement, verify, review and finalize
- [Margelo React Native Skills - Native Modules Setup](/hermes/skills/catalog/margelo-react-native-skills-setup) - margelo/react-native-skills, 7,670 combined, 9 listings, 179 stars, no LICENSE file, React Native native-module engineering for agents: Nitro modules, MMKV storage, VisionCamera, networking and Swift, Kotlin and C++ APIs
- [5dive Skills - Knowledge Compile and Dev Loop Setup](/hermes/skills/catalog/5dive-skills-setup) - 5dive-ai/skills, 7,291 combined, 17 listings, 1 stars, MIT, Agent runtime operations, knowledge compilation, research, review and loop authoring
- [Claude Office Skills - XLSX, DOCX and PPTX Setup](/hermes/skills/catalog/tfriedel-claude-office-skills-setup) - tfriedel/claude-office-skills, 7,002 combined, 4 listings, 849 stars, no LICENSE file, Office document workflows for agents: spreadsheet, word processor, presentation and PDF production
- [Rust Skills - 265 Rules Across 26 Categories](/hermes/skills/catalog/rust-skills-setup) - leonardomso/rust-skills, 6,765 combined, 1 listings, 670 stars, MIT, Rust engineering standards: ownership, error handling, async, unsafe, API design, performance and testing
### New - November 5, 2026 Evening Sweep (19 publisher guides)

- [Obsidian Visual Skills - Canvas, Excalidraw and Mermaid](/hermes/skills/catalog/axton-obsidian-visual-skills-setup) - axtonliu/axton-obsidian-visual-skills, 6,718 combined, 3 listings, 3,677 stars, MIT, Obsidian vault visuals for agents: canvas boards, Excalidraw sketches and Mermaid diagrams generated from a prompt
- [PracticalSwan Agent Skills - 253 Skill Library](/hermes/skills/catalog/practicalswan-agent-skills-setup) - practicalswan/agent-skills, 6,614 combined, 200 listings, 24 stars, MIT, Cross-client skill library: 253 skills shared across Claude Code, Codex and GitHub Copilot with host-aware routing
- [BMAD Labs Skills - Architecture and Delivery Toolkit](/hermes/skills/catalog/bmad-labs-skills-setup) - bmad-labs/skills, 6,558 combined, 74 listings, 19 stars, MIT, BMAD delivery for agents: architecture design, trade-off analysis, root-cause reports, release and multi-repo git work
- [Claude Code Java - Spring and JVM Review Suite](/hermes/skills/catalog/claude-code-java-setup) - decebals/claude-code-java, 6,495 combined, 18 listings, 770 stars, MIT, Java review infrastructure: Spring Boot patterns, JPA, concurrency and SOLID checks, Maven audits and migration guidance
- [PSKoett AI Skills - Self-Improving Agent Loops](/hermes/skills/catalog/pskoett-ai-skills-setup) - pskoett/pskoett-ai-skills, 6,493 combined, 25 listings, 328 stars, no LICENSE file, Self-improving agent loops: plan interviews, context surfing, eval creation and self-healing recovery
- [GPUI Kit - Rust Desktop UI Components for Agents](/hermes/skills/catalog/gpui-kit-setup) - longbridge/gpui-kit, 6,323 combined, 19 listings, 19,462 stars, no LICENSE file, Rust desktop UI for agents: GPUI component patterns and design guides for cross-platform applications
- [Bankr Skills - DeFi and Onchain Agent Toolkit](/hermes/skills/catalog/bankrbot-skills-setup) - bankrbot/skills, 6,157 combined, 123 listings, 1,209 stars, no LICENSE file, Onchain agent toolkit: DeFi monitoring, token distribution, prediction markets and wallet operations
- [Stream Agent Skills - Chat, Feeds and Video SDK](/hermes/skills/catalog/getstream-agent-skills-setup) - getstream/agent-skills, 5,989 combined, 12 listings, 21 stars, Apache-2.0, In-app chat and feeds for agents: Stream SDK scaffolding across React, React Native, Flutter, Swift, Unity and Unreal
- [Oracle Skills - Database, OCI and APEX Guidance](/hermes/skills/catalog/oracle-skills-setup) - oracle/skills, 5,978 combined, 7 listings, 914 stars, custom licence file, Oracle estate for agents: Database, OCI, APEX, Fusion applications and GraalVM with source-backed guidance
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup) - alchemyplatform/skills, 5,947 combined, 7 listings, 55 stars, MIT, Blockchain APIs for agents: Alchemy live queries, CLI and MCP wiring plus application-code integration
- [WPS Skills - Office Automation via MCP Tools](/hermes/skills/catalog/wps-skills-setup) - lc2panda/wps-skills, 5,916 combined, 4 listings, 685 stars, MIT, Document automation for agents: WPS Office Excel, Word and PPT control through 243 MCP tools
- [Playwriter - Agent Control of Your Own Chrome](/hermes/skills/catalog/playwriter-setup) - remorses/playwriter, 5,905 combined, 1 listings, 4,061 stars, MIT, Browser control for agents: Playwright snippets against your logged-in Chrome through a CLI or MCP server
- [Roblox Skills - Game Systems for Agents Setup](/hermes/skills/catalog/roblox-skills-setup) - sentinelcore/roblox-skills, 5,579 combined, 7 listings, 29 stars, no LICENSE file, Roblox development for agents: datastores, remote events, GUI, monetization and performance
- [BMAD Planning and Orchestrator - Claude Code Plugin](/hermes/skills/catalog/aj-geddes-claude-code-bmad-skills-setup) - aj-geddes/claude-code-bmad-skills, 5,524 combined, 5 listings, 493 stars, MIT, BMAD planning shipped as a Claude Code plugin: PRD, architecture, sprint planning and course correction
- [AvdLee Swift Testing Skill - XCTest Migration Setup](/hermes/skills/catalog/avdlee-swift-testing-agent-skill-setup) - avdlee/swift-testing-agent-skill, 5,422 combined, 1 listings, 479 stars, MIT, Swift Testing for agents: parameterized tests, traits and tags, async patterns and XCTest migration
- [Willem4130 Claude Code Skills - PowerPoint Designer](/hermes/skills/catalog/willem4130-claude-code-skills-setup) - willem4130/claude-code-skills, 5,382 combined, 1 listings, 9 stars, no LICENSE file, Slide design for agents: one elite PowerPoint designer skill covering layout, typography and templates
- [Hyperskills - Review, Research and Orchestration Skills](/hermes/skills/catalog/hyperskills-setup) - hyperb1iss/hyperskills, 5,348 combined, 28 listings, 36 stars, MIT, Agent craft: cross-model review, PR review, research, orchestration and terminal UI design
- [MemPalace - Local-First AI Memory for Agents](/hermes/skills/catalog/mempalace-setup) - mempalace/mempalace, 5,306 combined, 9 listings, 60,419 stars, MIT, Local-first agent memory: verbatim storage, pluggable backends, recall and task memory over a CLI
- [CodexThemes Skills - Theme Build and Install Setup](/hermes/skills/catalog/codexthemes-skills-setup) - codexthemes/skills, 5,154 combined, 6 listings, 7 stars, Apache-2.0, Codex desktop theming: create, find, install, switch and submit native-safe themes

### New - November 6, 2026 Morning Sweep (19 publisher guides)

- [Claude Plugin Marketplace - Azure and DevOps Packs](/hermes/skills/catalog/claude-plugin-marketplace-setup) - josiahsiegel/claude-plugin-marketplace, 41,688 combined, 200 listings, 59 stars, MIT, Azure, Azure DevOps, Databricks and language plugin packs for Claude Code
- [Dembrandt Skills - Design System Judgment for Agents](/hermes/skills/catalog/dembrandt-skills-setup) - dembrandt/dembrandt-skills, 38,341 combined, 45 listings, 184 stars, MIT, Design-system judgment: component families, colour tokens, elevation, forms and information architecture
- [Posit Skills - R, Quarto and Maintainer Workflows](/hermes/skills/catalog/posit-dev-skills-setup) - posit-dev/skills, 19,262 combined, 36 listings, 556 stars, MIT, R and Quarto work: package checks, CRAN release passes, alt text and maintainer replies
- [Apple Design Skill - HIG Review Across Frameworks](/hermes/skills/catalog/apple-design-skill-setup) - dickwu/apple-design-skill, 13,047 combined, 1 listings, 2,880 stars, no LICENSE file, Apple HIG review translated to Flutter, React Native, Tauri, Electron and native frameworks
- [Instagram Agent Skill - Thirteen Account Skills](/hermes/skills/catalog/instagram-agent-skill-setup) - jakeschincariol/instagram-agent-skill, 12,524 combined, 13 listings, 5,054 stars, MIT, Instagram operations: reel hooks, caption linting, carousels, DMs, replies and weekly planning
- [Motion Graphics Skills - B-roll and Explainer Video](/hermes/skills/catalog/barty-motion-graphics-setup) - barty-bart/motion-graphics, 12,248 combined, 6 listings, 1,086 stars, MIT, Video editing: motion B-roll from a transcript, object separation and three explainer cuts
- [AMD Skills - ROCm, Ryzen AI and Kernel Authoring](/hermes/skills/catalog/amd-skills-setup) - amd/skills, 11,896 combined, 18 listings, 481 stars, MIT, AMD hardware: ROCm setup, Ryzen AI local models, FlyDSL kernels and rocprofiler analysis
- [MLflow Skills - Tracing, Evaluation and LLMOps](/hermes/skills/catalog/mlflow-skills-setup) - mlflow/skills, 10,794 combined, 21 listings, 89 stars, Apache-2.0, LLMOps: MLflow tracing, evaluation, trace analysis and SageMaker deployment
- [Composio Skills - Tool Router and Trigger Patterns](/hermes/skills/catalog/composio-community-skills-setup) - composio-community/skills, 10,697 combined, 3 listings, 185 stars, MIT, Composio Tool Router sessions, authentication, framework integration and webhook triggers
- [LiveKit Agent Skills - Voice Agent Lifecycle](/hermes/skills/catalog/livekit-agent-skills-setup) - livekit/agent-skills, 7,898 combined, 9 listings, 74 stars, MIT, Voice agents: build, test, debug, operate and simulate LiveKit agents with docs lookup
- [SpriteCook Skills - Pixel Art and Game Assets](/hermes/skills/catalog/spritecook-skills-setup) - spritecook/skills, 7,401 combined, 10 listings, 54 stars, MIT, Game art: sprite and tileset generation, animation, UI kits and Godot import over MCP
- [Sonilo Skills - Music, SFX and Dubbing for Video](/hermes/skills/catalog/sonilo-skills-setup) - sonilo-ai/skills, 7,071 combined, 16 listings, 117 stars, MIT, Audio: licensed music scored to a finished video, sound effects, dubbing and ducking
- [Rebyte Skills - Template Setup and Deploy Skills](/hermes/skills/catalog/rebyte-skills-setup) - rebyteai-template/rebyte-skills, 6,971 combined, 50 listings, 18 stars, no LICENSE file, Starter templates: setup and deploy skills across Astro, FastAPI, Axum, Deno, Express and Next stacks
- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup) - belt-sh/cli, 6,657 combined, 1 listings, 7 stars, MIT, Agent command line for hosted apps, skill search and publishing, and MCP server calls
- [AI Design Skills - Landing Pages and Figma](/hermes/skills/catalog/elayadesign-ai-design-skills-setup) - elayadesign/ai-design-skills, 5,289 combined, 3 listings, 14,497 stars, MIT, Landing pages from intake to visual system, and structured Figma files with variables
- [WebGL Animation Skills - Three.js and Shaders](/hermes/skills/catalog/iart-webgl-animation-skills-setup) - iart-ai/webgl-animation-skills, 5,279 combined, 3 listings, 51 stars, MIT, Three.js animation, GLSL shaders and GPU particle systems with render troubleshooting
- [Data Animation Skills - Charts That Move](/hermes/skills/catalog/iart-data-animation-skills-setup) - iart-ai/data-animation-skills, 5,125 combined, 3 listings, 17 stars, MIT, Animated charts, bar chart races, count-up tickers and presentation cuts from a CSV
- [Codex PPT Skill - Image-Based Slide Decks](/hermes/skills/catalog/codex-ppt-skill-setup) - ningzimu/codex-ppt-skill, 5,121 combined, 1 listings, 7,677 stars, MIT, Image-based PowerPoint decks produced with GPT-Image through one skill
- [Svelte Skills Kit - Runes, Data Flow and Deployment](/hermes/skills/catalog/svelte-skills-kit-setup) - spences10/svelte-skills-kit, 5,040 combined, 11 listings, 94 stars, no LICENSE file, SvelteKit: runes, template directives, data flow, remote functions, styling and deployment

### New - November 6, 2026 Evening Sweep (16 publisher guides)

- [Cognite Builder Skills - Industrial Flows Apps](/hermes/skills/catalog/cognite-builder-skills-setup) - cognitedata/builder-skills, 45,575 combined, 38 listings, 6 stars, Apache-2.0, Industrial data apps for agents: Flows app scaffolding, Atlas MCP connections, CDF functions and code-quality passes
- [Fandhe Agent CLI Skills - Commit and PR Workflows](/hermes/skills/catalog/fandhe-agent-cli-skills-setup) - fandhe-ai/agent-cli-skills, 37,965 combined, 32 listings, 2 stars, no LICENSE file, CLI workflows for agents: Conventional Commits, PR creation, issue triage, review passes and skill authoring
- [Paseo Skills - A Fleet of Coding Agents](/hermes/skills/catalog/paseo-orchestration-skills-setup) - getpaseo/paseo, 32,407 combined, 14 listings, 23,334 stars, Apache-2.0, Multi-agent orchestration for agents: advisor and committee modes, handoffs, provider switching and release workflows
- [Guizang PPT Skill - Editorial HTML Slide Decks](/hermes/skills/catalog/guizang-ppt-skill-setup) - op7418/guizang-ppt-skill, 28,412 combined, 1 listings, 29,395 stars, custom licence file, HTML decks for agents: magazine and Swiss layouts, image prompts, social covers and a low-power presentation runtime
- [ZSXQ Skill - Community Operations for Agents](/hermes/skills/catalog/zsxq-skill-setup) - unnoo/zsxq-skill, 25,175 combined, 6 listings, 323 stars, MIT, Chinese community operations for agents: comment sweeps, digests, scheduled posts, paid renewals and content search
- [Spec Kit Skills - Specify, Plan, Implement](/hermes/skills/catalog/speckit-agent-skills-setup) - dceoy/speckit-agent-skills, 23,609 combined, 12 listings, 170 stars, custom licence file, Spec-driven development for agents: constitution, specify, clarify, plan, tasks, implement, analyze and converge passes
- [Claude Scholar - Research Pipeline for Agents](/hermes/skills/catalog/claude-scholar-setup) - galaxy-dawn/claude-scholar, 19,910 combined, 57 listings, 6,006 stars, MIT, Academic research for agents: ideation, literature review, citation verification, experiments, paper writing and rebuttals
- [PUA Skill - Drive and Pushback for Agents](/hermes/skills/catalog/pua-agent-drive-setup) - tanweai/pua, 19,212 combined, 34 listings, 19,812 stars, no LICENSE file, Agent behaviour for agents: a review persona that forces root-cause work, evidence and pushback instead of partial answers
- [daisyUI Skills - Tailwind Component Tokens](/hermes/skills/catalog/daisyui-skills-setup) - saadeghi/daisyui, 12,998 combined, 5 listings, 42,764 stars, MIT, daisyUI for agents: install, config, theme colours and component usage from the 42K-star Tailwind component library
- [Story Skills - End-to-End Fiction Writing](/hermes/skills/catalog/story-skills-setup) - danjdewhurst/story-skills, 11,914 combined, 24 listings, 394 stars, MIT, Fiction writing for agents: discovery drafting, character management, chapter craft, editorial review and adaptation passes
- [Rstack Skills - Rspack Ecosystem Maintenance](/hermes/skills/catalog/rstack-agent-skills-setup) - rstackjs/agent-skills, 11,707 combined, 24 listings, 98 stars, MIT, Rspack ecosystem work for agents: docs writing, release notes, PR creation, CI debugging and repo maintenance passes
- [AI Evals Skills - Product-Specific Evaluations](/hermes/skills/catalog/ai-evals-skills-setup) - ai-evals-course/evals-skills, 9,483 combined, 11 listings, 1,716 stars, Apache-2.0, Evaluation work for agents: eval audits, error discovery, synthetic data, RAG evaluation and evaluator validation
- [ASD-STE100 Skill - Simplified Technical English](/hermes/skills/catalog/asd-ste100-skill-setup) - danyuchn/asd-ste100-skill, 9,357 combined, 2 listings, 6,166 stars, MIT, Controlled English for agents: rewrites dense output into ASD-STE100 Simplified Technical English so steps cannot be misread
- [Tiangong Skills - Data Fetch and Report Utilities](/hermes/skills/catalog/tiangong-agent-skills-setup) - tiangong-ai/agent-skills, 9,130 combined, 62 listings, 11 stars, MIT, Research utilities for agents: RSS and paper fetching, image conversion, environmental data and recurring summary jobs
- [Dodo Payments Skills - Billing and Checkout](/hermes/skills/catalog/dodopayments-skills-setup) - dodopayments/skills, 9,036 combined, 18 listings, 13 stars, MIT, Payments for agents: checkout, subscriptions, credit billing, discounts, customer management and MCP usage patterns
- [ADHD Skill - Divergent Thinking for Agents](/hermes/skills/catalog/adhd-skill-setup) - uditakhourii/adhd, 7,589 combined, 1 listings, 4,509 stars, MIT, Creative reasoning for agents: tree-of-thought fan-out under fixed cognitive frames, scoring, pruning and deepening

### New - November 7, 2026 Morning Sweep (13 publisher guides)

- [Astro Skills - Island Architecture for Agents](/hermes/skills/catalog/astrolicious-astro-setup) - astrolicious/agent-skills, 18,959 combined, 1 listings, 13 stars, no LICENSE file, Astro work for agents: island architecture, content collections, view transitions and static deployment checks
- [Graphite Skills - Stacked Pull Requests for Agents](/hermes/skills/catalog/graphite-agent-skills-setup) - withgraphite/agent-skills, 9,989 combined, 1 listings, 7 stars, no LICENSE file, Stacked pull requests for agents: branch creation, stack restacking, review submission and trunk sync through the Graphite CLI
- [Korean Skills - Hangul Writing and Style Checks](/hermes/skills/catalog/korean-skills-setup) - daleseo/korean-skills, 8,457 combined, 3 listings, 250 stars, MIT, Korean writing for agents: grammar correction, style-guide enforcement and human-sounding Korean prose
- [ModelStudio Skills - Alibaba Video and Data Tools](/hermes/skills/catalog/modelstudio-skills-setup) - modelstudioai/skills, 7,703 combined, 13 listings, 59 stars, Apache-2.0, Alibaba Cloud Model Studio for agents: video generation pipelines, model selection, training jobs and documentation lookup
- [10x CLI Skills - Course Content for Agents](/hermes/skills/catalog/10x-cli-skills-setup) - przeprogramowani/10x-cli, 6,668 combined, 3 listings, 87 stars, no LICENSE file, Skill distribution for agents: fetch, verify and apply course skills, prompts and configs into a workspace with one CLI
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup) - supatest-ai/alan-skills, 6,365 combined, 6 listings, 0 stars, Apache-2.0, Delivery workflow for agents: implementation planning, feature testing and pull-request review passes from a software factory agent
- [HVE Core - Microsoft Agentic SDLC Framework](/hermes/skills/catalog/hve-core-setup) - microsoft/hve-core, 5,822 combined, 107 listings, 1,606 stars, MIT, Agentic SDLC for agents: context management, artefact authoring, code review, data science and MLOps instruction packs
- [Unslop - De-AI Writing Skill for Agents](/hermes/skills/catalog/unslop-setup) - theclaymethod/unslop, 5,624 combined, 1 listings, 982 stars, no LICENSE file, Editing for agents: flags formulaic AI tells, rebuilds drafts under preservation gates and mimics a taught voice
- [pg-aiguide - Postgres Skills from Timescale](/hermes/skills/catalog/pg-aiguide-setup) - timescale/pg-aiguide, 5,562 combined, 12 listings, 1,885 stars, Apache-2.0, Postgres expertise for agents: schema design, vector and hybrid search, migrations and TimescaleDB hypertables
- [DingTalk Skills - Enterprise Messaging for Agents](/hermes/skills/catalog/dingtalk-skills-setup) - breath57/dingtalk-skills, 5,476 combined, 10 listings, 101 stars, no LICENSE file, DingTalk operations for agents: documents, knowledge base, AI tables, group messages, calendars, to-dos and contacts over curl
- [React Router Skills - Data and Framework Modes](/hermes/skills/catalog/react-router-agent-skills-setup) - remix-run/agent-skills, 5,250 combined, 3 listings, 134 stars, MIT, React Router guidance for agents: framework, data and declarative modes with routes, loaders, actions and type safety
- [CC Godot - Game Development Plugin for Agents](/hermes/skills/catalog/cc-godot-setup) - zate/cc-godot, 5,217 combined, 4 listings, 19 stars, no LICENSE file, Godot game development for agents: project setup, GDScript development, debugging and rendering optimisation
- [Julianromli Skills - Frontend and Product Craft](/hermes/skills/catalog/julianromli-ai-skills-setup) - julianromli/ai-skills, 5,054 combined, 43 listings, 214 stars, no LICENSE file, Frontend craft for agents: design engineering, motion, landing-page cloning, Convex data patterns and deployment to Vercel

### New - November 7, 2026 Evening Sweep (13 publisher guides)

- [Useful AI Prompts - 260 Skill Prompt Library Setup](/hermes/skills/catalog/useful-ai-prompts-setup) - aj-geddes/useful-ai-prompts, 128,658 combined, 200 listings, 378 stars, MIT, 260+ skills of production-ready prompts and code patterns.
- [Claude Blog - AI Blog Writing and SEO Plugin Setup](/hermes/skills/catalog/claude-blog-setup) - agricidaniel/claude-blog, 79,486 combined, 33 listings, 2,672 stars, MIT, 32 blog skills for research, writing, SEO and GEO.
- [Axiom Swift Skills - Apple Platform Skill Suite Setup](/hermes/skills/catalog/axiom-swift-skills-setup) - charleswiltgen/axiom, 64,084 combined, 200 listings, 1,253 stars, MIT, Apple platform skills for Swift 6, SwiftUI, Xcode and data.
- [AI Engineering from Scratch - Course Tutor Skills Setup](/hermes/skills/catalog/ai-engineering-from-scratch-setup) - rohitg00/ai-engineering-from-scratch, 47,043 combined, 28 listings, 77,600 stars, MIT, skills that tutor a 542-lesson AI curriculum.
- [OpenClaudia Skills - 78-Skill Marketing Toolkit Setup](/hermes/skills/catalog/openclaudia-skills-setup) - openclaudia/openclaudia-skills, 33,390 combined, 82 listings, 731 stars, MIT, 78 marketing skills for SEO, ads, email and social.
- [UI Craft - Design Engineering System Setup](/hermes/skills/catalog/ui-craft-setup) - educlopez/ui-craft, 23,168 combined, 32 listings, 441 stars, MIT, anti-slop UI rules, design review and a design memory for agents.
- [Universal Modder - AI Game Modding Skills Setup](/hermes/skills/catalog/universal-modder-setup) - rehan-remade/universal-modder, 20,760 combined, 13 listings, 9,510 stars, MIT, skills that take an agent from game recon to a published mod.
- [Cyrus - Agent Orchestration Setup Skills](/hermes/skills/catalog/cyrus-agent-skills-setup) - cyrusagents/cyrus, 18,195 combined, 19 listings, 888 stars, Apache-2.0, setup and workflow skills for the Cyrus issue-to-pull-request agent.
- [Uniswap AI - DeFi Integration Skills Setup](/hermes/skills/catalog/uniswap-ai-skills-setup) - uniswap/uniswap-ai, 15,296 combined, 19 listings, 236 stars, MIT, swap, liquidity, v4 hook and trading bot skills for Uniswap work.
- [Tesseract Video Skills - Agent Creative Suite Setup](/hermes/skills/catalog/tesseract-video-skills-setup) - mirage-hq/tesseract, 13,051 combined, 5 listings, 285 stars, custom licence file, video editing, motion graphics, 3D and design skills for agents.
- [Claude Cortex - Multi-Model Development Orchestration](/hermes/skills/catalog/claude-cortex-setup) - nickcrew/claude-cortex, 11,752 combined, 150 listings, 66 stars, MIT, engineering skills behind a multi-model review loop.
- [PM Prompt Skills - Product Management Suite Setup](/hermes/skills/catalog/claude-plugin-product-management-setup) - pmprompt/claude-plugin-product-management, 10,352 combined, 30 listings, 57 stars, MIT, PM skills for PRDs, prioritisation and strategy.
- [AI Native Camp 1 - Korean Claude Code Curriculum](/hermes/skills/catalog/ai-native-camp-bootcamp-setup) - ai-native-camp/camp-1, 10,140 combined, 9 listings, 242 stars, no LICENSE file, a Korean 7-day Claude Code camp shipped as skills.

### New - November 8, 2026 Morning Sweep (12 publisher guides)

- [React Email Skill - Template Authoring for Agents](/hermes/skills/catalog/react-email-skill-setup) - resend/react-email, 9,922 combined, 1 listings, 19,916 stars, MIT via LICENSE.md, `canary` branch, react Email components, local preview workflow and sending through Resend
- [Angular Framework Skills - Official Repo Agent Guides](/hermes/skills/catalog/angular-framework-agent-skills-setup) - angular/angular, 9,733 combined, 7 listings, 101,466 stars, MIT, framework conventions, signals and forms references, compiler and CLI guidance plus PR review standards
- [Fernando Skills - Spec-Driven Development for Agents](/hermes/skills/catalog/fernando-skills-setup) - klerith/fernando-skills, 9,073 combined, 3 listings, 372 stars, MIT, write the spec first, implement against it, and keep code and intent in sync
- [Actionbook - Research Behind Logins and Paywalls](/hermes/skills/catalog/actionbook-skills-setup) - actionbook/actionbook, 8,945 combined, 11 listings, 1,626 stars, Apache-2.0 LICENSE at the repo root, web actions, extraction, deep research and article export across paywalled sources
- [COSS Skills - One API for Email, SMS and Inboxes](/hermes/skills/catalog/coss-skills-setup) - cosscom/coss, 8,273 combined, 2 listings, 5 stars, MIT plugin inside an AGPL-3.0 monorepo, email, SMS, agent inboxes, scheduling and webhooks behind one SDK and one API key
- [Email Best Practices Skill - Deliverability for Agents](/hermes/skills/catalog/email-best-practices-skill-setup) - resend/email-best-practices, 8,225 combined, 1 listings, 147 stars, no licence file in the repo root, `main` branch, sender authentication, list hygiene, sending patterns and rendering rules for transactional email
- [Sepia - De-AI Writing Skills for Any Agent](/hermes/skills/catalog/sepia-writing-skills-setup) - nanako0129/sepia, 7,322 combined, 6 listings, 3,687 stars, MIT, narrative structure, de-AI rewriting, review passes and Hemingway-style compression
- [shadcn-svelte Skill - Svelte UI Components for Agents](/hermes/skills/catalog/shadcn-svelte-skill-setup) - huntabyte/shadcn-svelte, 7,148 combined, 1 listings, 9,247 stars, MIT, shadcn-svelte component copy-in, Tailwind styling and accessible Svelte 5 patterns
- [Interface Skills - Animation and UI Craft for Agents](/hermes/skills/catalog/raphaelsalaja-skills-setup) - raphaelsalaja/skills, 6,201 combined, 42 listings, 62 stars, MIT, animation principles, motion tokens, layout, colour, icons and UI audit playbooks
- [Eval Skills - AI Evaluation Workflows for Agents](/hermes/skills/catalog/hamelsmu-evals-skills-setup) - hamelsmu/evals-skills, 6,048 combined, 7 listings, 1,674 stars, MIT with a LICENSE file in the repo root, error analysis, judge prompts, RAG evals, synthetic data and human review interfaces
- [Arize Phoenix Skills - LLM Observability for Agents](/hermes/skills/catalog/arize-phoenix-skills-setup) - arize-ai/phoenix, 5,516 combined, 8 listings, 12,201 stars, Elastic License 2.0 at the repo root, tracing, evals, error analysis and CLI workflows on the open-source Phoenix server
- [ImageGen Skills - Design Images for Coding Agents](/hermes/skills/catalog/imagegen-skills-setup) - leonxlnx/imagegen-skills, 5,046 combined, 4 listings, 72 stars, MIT LICENSE at the repo root, website comps, mobile screens, brand kits and an image-to-code handoff pipeline

### New - November 8, 2026 Evening Sweep (6 publisher guides)

- [Brag - Launch Video Skill for Agents](/hermes/skills/catalog/brag-launch-video-setup) - latent-spaces/brag, 36,286 combined, 2 listings, 20,778 stars, MIT, launch videos for a finished project: story plan, Hyperframes render, music and share copy
- [AGI Pro Trading Skills - 68 Quant and DeFi Skills](/hermes/skills/catalog/agiprolabs-trading-skills-setup) - agiprolabs/claude-trading-skills, 33,316 combined, 68 listings, 515 stars, MIT via LICENSE.md, trading research: market data, on-chain analytics, backtesting, risk and tax reporting
- [Education Agent Skills - 165 Teaching Skills](/hermes/skills/catalog/education-agent-skills-setup) - garethmanning/education-agent-skills, 20,064 combined, 149 listings, 966 stars, CC BY-SA 4.0 per the README, lesson planning, assessment, curriculum design and student study support
- [Cybersecurity Skills - 42 Audit and Pentest Skills](/hermes/skills/catalog/briiirussell-cybersecurity-skills-setup) - briiirussell/cybersecurity-skills, 13,252 combined, 42 listings, 513 stars, MIT, OWASP and cloud audits, dependency review, incident triage, forensics and compliance mapping
- [Episodic Memory - Semantic Search for Coding Agents](/hermes/skills/catalog/episodic-memory-setup) - obra/episodic-memory, 9,225 combined, 1 listings, 499 stars, MIT, semantic search over past coding conversations so an agent can recall the why, not just the what
- [Temporal Developer Skill - Durable Execution](/hermes/skills/catalog/temporal-developer-skill-setup) - temporalio/skill-temporal-developer, 5,014 combined, 1 listings, 236 stars, MIT, durable execution across eight SDK languages: workflows, activities, retries, versioning and workers

### New - November 9, 2026 Morning Sweep (12 publisher guides)

- [OpenMontage Video Production Skills - Setup Guide](/hermes/skills/catalog/openmontage-video-skills-setup) - openmontageinc/openmontage, 28,932 combined, 20 listings, 78,868 stars, AGPL-3.0, Video production: agentic pipelines for research, scripting, asset generation, editing and rendering
- [Prisma Labs Apple Skills - iOS 26 and SwiftUI Setup](/hermes/skills/catalog/prisma-labs-apple-skills-setup) - prisma-labs-dev/apple-skills, 13,416 combined, 20 listings, 357 stars, MIT, Apple platform engineering: iOS 26 APIs, SwiftUI, UIKit, Liquid Glass, HealthKit, StoreKit, XCTest and App Store metadata
- [OpenReview Next.js Skills - Vercel Engineering Suite](/hermes/skills/catalog/openreview-next-skills-setup) - vercel-labs/openreview, 11,021 combined, 7 listings, 1,705 stars, no LICENSE file, Frontend and web: Next.js conventions, Cache Components, framework upgrades, React and React Native performance, UI review
- [UX UI Agent Skills - Design Gates for Coding Agents](/hermes/skills/catalog/ux-ui-agent-skills-setup) - plugin87/ux-ui-agent-skills, 10,384 combined, 20 listings, 3,145 stars, MIT, Design systems and UI quality: token architecture, component specs, accessibility audits and design QA gates for coding agents across 16 framework adapters
- [AI Agent Skills - Skill Package Manager and Library](/hermes/skills/catalog/ai-agent-skills-setup) - moizibnyousaf/ai-agent-skills, 8,012 combined, 20 listings, 1,156 stars, MIT, Skill packaging and library management: a universal installer, CLI and TUI for building a curated skills library across 12 or more agent runtimes
- [EmDash CMS Skills - Astro CMS Agent Suite](/hermes/skills/catalog/emdash-cms-skills-setup) - emdash-cms/skills, 6,804 combined, 6 listings, 13 stars, MIT, CMS and content: EmDash on Astro, schema and seeds, plugin authoring, CLI operations, upgrades and WordPress migrations
- [Designlang Skill - Extract Any Site's Design System](/hermes/skills/catalog/design-extract-skill-setup) - manavarya09/design-extract, 3,334 combined, 1 listings, 4,969 stars, MIT, Design systems and tokens: reading a live site's palette, type scale, spacing, shadow, radius, motion and component patterns into DTCG tokens, Tailwind, Figma variables and CSS
- [Startup Validation Skills - Design, Pitch and Positioning](/hermes/skills/catalog/startup-validation-skills-setup) - ferdinandobons/startup-skill, 3,272 combined, 4 listings, 1,269 stars, MIT, Business and fundraising: startup validation, market research, competitive intelligence, positioning, pitch construction and a 30-day plan
- [Dash0 OpenTelemetry Skills - Setup Guide](/hermes/skills/catalog/dash0-otel-skills-setup) - dash0hq/agent-skills, 3,057 combined, 4 listings, 99 stars, Apache-2.0, Observability: OpenTelemetry instrumentation, semantic conventions, Collector pipelines and OTTL transformations
- [PostHog Instrumentation Skill - Analytics and Feature Flags](/hermes/skills/catalog/posthog-instrumentation-skill-setup) - posthog/posthog-for-claude, 2,219 combined, 1 listings, 13 stars, no LICENSE file, Product analytics and instrumentation: event capture, user identification, feature flags and HogQL queries inside an existing codebase
- [Sosumi AI - Apple Docs as Markdown Skill](/hermes/skills/catalog/sosumi-ai-skill-setup) - nshipster/sosumi.ai, 2,206 combined, 1 listings, 483 stars, MIT, Apple platform documentation access: a hosted DocC renderer, an MCP server, a CLI and one agent skill that ties them together
- [Context7 Skill - Documentation Lookup via REST](/hermes/skills/catalog/context7-skill-setup) - netresearch/context7-skill, 2,112 combined, 1 listings, 87 stars, NOASSERTION, Documentation retrieval: a REST API wrapper that fetches current library docs and API references without an MCP server occupying the context window

### New - November 9, 2026 Evening Sweep (12 publisher guides)

- [ToolUniverse Science Skills - 242 Tools for Agents](/hermes/skills/catalog/tooluniverse-science-skills-setup) - mims-harvard/tooluniverse, 10,545 combined, 20 listings, 1,780 stars, Apache-2.0, Scientific research: biomedical and chemistry tooling, literature review, sequence retrieval and clinical guideline lookup
- [PostHog Skills - 293 Product Analytics Agent Skills](/hermes/skills/catalog/posthog-analytics-skills-setup) - posthog/skills, 10,120 combined, 20 listings, 79 stars, MIT, Product analytics: instrumentation, session replay, feature flags, experiments, data warehouse and HogQL
- [Octagon Finance Skills - Market Data and Analyst Workflows](/hermes/skills/catalog/octagon-finance-skills-setup) - octagonai/skills, 7,199 combined, 20 listings, 130 stars, MIT, Financial markets: quotes, filings, earnings, analyst reports and portfolio research workflows
- [n8n Engineering Skills - Repository Workflows for Agents](/hermes/skills/catalog/n8n-engineering-skills-setup) - n8n-io/n8n, 6,336 combined, 20 listings, 209,960 stars, NOASSERTION, Repository engineering: contribution conventions, PR creation, bug reproduction, content design and review workflows
- [Agentic QE Skills - Test Automation and Quality Engineering](/hermes/skills/catalog/agentic-qe-skills-setup) - proffesor-for-testing/agentic-qe, 5,949 combined, 20 listings, 524 stars, MIT, Quality engineering: test strategy, API and load testing, coverage analysis, defect triage and release gates
- [Twilio Agent Skills - SMS, Voice and Messaging APIs](/hermes/skills/catalog/twilio-agent-skills-setup) - twilio/ai, 5,524 combined, 20 listings, 40 stars, MIT, Communications: SMS, WhatsApp, voice, email and conversation APIs for customer messaging
- [Google Ads Skills - Paid Search Playbooks for Agents](/hermes/skills/catalog/google-ads-skills-setup) - eliasmalmsandberg/google-ads-skills, 4,900 combined, 20 listings, 14 stars, MIT, Paid media: Google Ads account structure, bidding, ad copy, keyword and search term analysis
- [NotFair Plugin - Meta Ads Audit and Automation Skills](/hermes/skills/catalog/notfair-meta-ads-skills-setup) - nowork-studio/notfair-plugin, 4,378 combined, 20 listings, 4,133 stars, MIT, Paid social: Meta Ads auditing, campaign structure, creative testing and ad account diagnostics
- [HyperFX Marketing Skills - Paid Media and Audience Playbooks](/hermes/skills/catalog/hyperfx-marketing-skills-setup) - hyperfx-ai/marketing-skills, 4,193 combined, 20 listings, 112 stars, MIT, Growth marketing: audience research, ad library analysis, campaign planning and creative briefs
- [Zapier Agent Skills - Automation and App Actions](/hermes/skills/catalog/zapier-skills-setup) - zapier/agent-skills, 3,087 combined, 7 listings, 24 stars, MIT, Workflow automation: Zapier app actions, trigger design, workflow diagnostics and cross-app data flow
- [Neon Postgres Skills - Database Design and Performance](/hermes/skills/catalog/neon-postgres-skills-setup) - neondatabase/postgres-skills, 2,481 combined, 2 listings, 55 stars, Apache-2.0, Databases: Postgres schema design, indexing, query performance and connection handling
- [Local SEO Skills - Local Search Playbooks for Agents](/hermes/skills/catalog/local-seo-skills-setup) - garrettjsmith/localseoskills, 2,204 combined, 20 listings, 147 stars, MIT, Local search: Google Business Profile, local citations, reviews, service pages and local rank tracking

### New - November 10, 2026 Morning Sweep (6 publisher guides)

- [RevenueCat AI Toolkit - In-App Purchase Setup](/hermes/skills/catalog/revenuecat-ai-toolkit-setup) - revenuecat/ai-toolkit, 17,555 combined, 20 listings, 79 stars, MIT, Mobile monetization: in-app purchases, paywalls, entitlements and subscription analytics through the RevenueCat MCP server
- [Alibaba Cloud Core Skills - Model Studio Setup](/hermes/skills/catalog/alicloud-core-skills-setup) - cinience/alicloud-skills, 6,261 combined, 20 listings, 397 stars, MIT, Cloud platform: Model Studio and DashScope models, OSS, ECS, log service, key management and API discovery
- [CCXT Skills - Unified Crypto Exchange API Setup](/hermes/skills/catalog/ccxt-setup) - ccxt/ccxt, 4,794 combined, 12 listings, 44846 stars, MIT, Market data and trading: exchange APIs, WebSocket streams, order execution and the official CCXT MCP server
- [DDC Construction Skills - BIM and Cost Takeoff Setup](/hermes/skills/catalog/ddc-construction-skills-setup) - datadrivenconstruction/ddc_skills_for_ai_agents_in_construction, 4,538 combined, 20 listings, 402 stars, MIT, Construction operations: BIM analysis, CAD and IFC conversion, quantity takeoff, cost estimation and document control
- [Novu Skills - Multi-Channel Notification Setup](/hermes/skills/catalog/novu-skills-setup) - novuhq/skills, 3,299 combined, 9 listings, 4 stars, MIT, Notifications: workflow design, multi-channel delivery, in-app inbox, subscriber and preference management
- [Supply Chain Skills - Operations Research Setup](/hermes/skills/catalog/awesome-supply-chain-skills-setup) - kishorkukreja/awesome-supply-chain, 2,137 combined, 20 listings, 96 stars, MIT, Supply chain and operations research: inventory, procurement, forecasting, routing, warehouse and vertical playbooks

### New - November 10, 2026 Evening Sweep (6 publisher guides)

- [Embedded Skills - Firmware and Debugger Setup](/hermes/skills/catalog/embeddedskills-setup) - zhinkgit/embeddedskills, 8,222 combined, 12 listings, 793 stars, MIT, Embedded systems: Keil and GCC builds, J-Link and OpenOCD flashing, serial, CAN and network debugging, all 12 skill bodies written in Chinese
- [Flutter AI Rules - Dart and Firebase Setup](/hermes/skills/catalog/flutter-ai-rules-setup) - evanca/flutter-ai-rules, 8,083 combined, 37 listings, 670 stars, MIT, Flutter development: state management, architecture, testing, accessibility and 16 Firebase service skills
- [Sanity Context Skills - Structured Content Setup](/hermes/skills/catalog/sanity-context-setup) - sanity-io/context, 3,479 combined, 4 listings, 7 stars, no LICENSE file, Structured content: agent context construction, prompt shaping and GROQ queries over Sanity Content Lake
- [Self-Learning Skill - Agent Improvement Setup](/hermes/skills/catalog/self-learning-skill-setup) - philschmid/self-learning-skill, 3,432 combined, 1 listings, 97 stars, Apache-2.0, Agent self-improvement: researching a new library on the web into a reusable SKILL.md with four anti-fabrication rules
- [draw.io MCP - Diagram Authoring Setup](/hermes/skills/catalog/drawio-mcp-setup) - jgraph/drawio-mcp, 3,421 combined, 1 listings, 5,809 stars, Apache-2.0, Diagramming: the official draw.io MCP server and the drawio skill for .drawio files, ELK layout and PNG, SVG and PDF export
- [UX Writing Skill - Interface Copy Setup](/hermes/skills/catalog/ux-writing-skill-setup) - content-designer/ux-writing-skill, 3,063 combined, 1 listings, 262 stars, MIT, Product copy: interface microcopy, error and empty states, accessibility rules and design-system voice enforcement

### New - November 11, 2026 Morning Sweep (7 publisher guides)

- [Anthropic Healthcare Skills - Clinical Workflow Suite Setup](/hermes/skills/catalog/anthropic-healthcare-skills-setup) - anthropics/healthcare, 2,256 combined, 10 listings, 443 stars, no LICENSE file, Healthcare operations: clinical data extraction, coding, claims review, FHIR integration and contract questions, with seven connected MCP servers
- [Apple Skills - iOS and macOS Development Suite Setup](/hermes/skills/catalog/apple-skills-setup) - rshankras/claude-code-apple-skills, 13,116 combined, 96 listings, 882 stars, MIT, Apple platform: 165 skills across 23 categories covering iOS, macOS, watchOS, visionOS, App Store optimization and release review
- [Agent Stuff - Agent Skill Toolkit for Builders](/hermes/skills/catalog/agent-stuff-setup) - mitsuhiko/agent-stuff, 5,538 combined, 21 listings, 3,212 stars, Apache-2.0, Builder utilities: OpenSCAD modelling, Chrome DevTools browser control, headless Ghidra, tmux session control and gh workflows
- [Claude Patent Creator - USPTO Patent Drafting Setup](/hermes/skills/catalog/claude-patent-creator-setup) - robthepcguy/claude-patent-creator, 2,710 combined, 17 listings, 211 stars, MIT, Intellectual property: hybrid RAG over MPEP, 35 USC and 37 CFR, prior-art search across patents and papers, 112(a) and 112(b) checks
- [GRC Skills - Governance, Risk and Compliance Suite](/hermes/skills/catalog/grc-skills-setup) - sushegaad/claude-skills-governance-risk-and-compliance, 9,363 combined, 36 listings, 1,060 stars, MIT, Compliance: one skill per framework across ISO 27001, SOC 2, FedRAMP, GDPR, HIPAA, EU AI Act, NIST 800-53 and 28 more
- [KiCad Happy - Electronics Design Review Skills Setup](/hermes/skills/catalog/kicad-happy-setup) - aklofas/kicad-happy, 8,216 combined, 12 listings, 1,644 stars, MIT, Hardware design: schematic and layout parsing, power tree computation, ESD audits, EMC pre-checks, SPICE and distributor sourcing
- [MATLAB Agentic Toolkit - Engineering Agent Skills Setup](/hermes/skills/catalog/matlab-agentic-toolkit-setup) - matlab/matlab-agentic-toolkit, 6,814 combined, 96 listings, 1,290 stars, NOASSERTION, Engineering and scientific computing: 158 skills that drive the MATLAB MCP server so an agent runs code instead of guessing toolbox signatures

### New - November 11, 2026 Evening Sweep (7 publisher guides)

- [Microsoft Aspire Skills - .NET AppHost Agent Setup](/hermes/skills/catalog/aspire-skills-setup) - microsoft/aspire-skills, 8,474 combined, 8 listings, 94 stars, MIT, .NET distributed apps: AppHost routing, local orchestration, telemetry reads, publish and deploy targets, terminal automation and a Project v2 migration path
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup) - BrianRWagner/ai-marketing-claude-code-skills, 10,449 combined, 24 listings, 455 stars, no LICENSE file, Marketing operations: positioning, cold outreach, content systems, de-AI rewriting, LinkedIn and X voice and an AI search visibility audit
- [Baoyu Design - Local Artifact Editors for Agents](/hermes/skills/catalog/baoyu-design-setup) - jimliu/baoyu-design, 16,167 combined, 10 listings, 6,382 stars, NOASSERTION, Design artifacts: local slide decks, design canvases and systems, data dashboards, chart guidance, motion films and whiteboards, each opened in its own editor
- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup) - awesome-skills/code-review-skill, 5,093 combined, 2 listings, 2,249 stars, MIT, Engineering quality: a four-phase review process over 21,000 lines of per-language guidance with six severity labels and security checklists
- [YouTube Clipper - AI Chaptering and Bilingual Cuts](/hermes/skills/catalog/youtube-clipper-skill-setup) - op7418/youtube-clipper-skill, 4,415 combined, 1 listing, 2,307 stars, MIT, Video repurposing: semantic chapter detection, frame-accurate cuts, batch bilingual subtitles burned into the video and platform copy
- [Tinybird Agent Skills - Analytics Platform Setup](/hermes/skills/catalog/tinybird-agent-skills-setup) - tinybirdco/tinybird-agent-skills, 4,743 combined, 4 listings, 21 stars, no LICENSE file, Real-time analytics: 18 project rules for datasources, pipes and endpoints, the tb CLI surface and the TypeScript and Python SDKs
- [Apify Awesome Skills - Lead and Market Intelligence](/hermes/skills/catalog/apify-awesome-skills-setup) - apify/awesome-skills, 4,199 combined, 39 listings, 294 stars, Apache-2.0, Market and lead intelligence: e-commerce pricing, verified email lists, ad research, AI answer visibility tracking, jobs and OSINT

### New - November 12, 2026 Morning Sweep (6 publisher guides)

- [Glebis Claude Skills - Solopreneur Skill Library](/hermes/skills/catalog/glebis-claude-skills-setup) - glebis/claude-skills, 14,683 combined, 96 listings, 413 stars, MIT, Solopreneur operations: research runs, meeting transcripts, PDF and deck production, image and voice generation and personal analytics
- [Pawbytes Skill Suites - Marketing and Creative Agents](/hermes/skills/catalog/pawbytes-skill-suites-setup) - pawbytes/skill-suites, 10,105 combined, 76 listings, 118 stars, MIT, Marketing and creative operations: SOSTAC planning, social and content production, video repurposing, product development and webinar production
- [Asgard Skills - 301 Business Methodology Skills](/hermes/skills/catalog/asgard-skills-setup) - asgard-ai-platform/skills, 4,981 combined, 96 listings, 245 stars, MIT, Business method libraries: 301 Chinese-language skills across theory models, algorithms, frameworks, economics, operations and Taiwan market practice
- [Privacy and Data Protection Skills - 282 Procedures](/hermes/skills/catalog/privacy-data-protection-skills-setup) - mukul975/privacy-data-protection-skills, 4,267 combined, 96 listings, 336 stars, Apache-2.0, Privacy compliance: GDPR, EU AI Act, ePrivacy, CCPA, HIPAA, LGPD, PIPL and DPDP procedures with audit and DPIA workflows
- [Looker Skills - Official LookML Development Suite](/hermes/skills/catalog/looker-skills-setup) - looker-open-source/looker-skills, 3,277 combined, 26 listings, 47 stars, Apache-2.0, Business intelligence: LookML views, models, explores, fields, tests and access grants plus a seven-step onboarding pipeline
- [Dataverse Skills - Microsoft CRM and ERP Agent Setup](/hermes/skills/catalog/dataverse-skills-setup) - microsoft/Dataverse-skills, 3,100 combined, 11 listings, 257 stars, MIT, Microsoft data platform: Dataverse schema, queries, records, solutions, security and admin skills plus Dynamics 365 Finance and Operations

### New - November 12, 2026 Evening Sweep (6 publisher guides)

- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup) - seb1n/awesome-ai-agent-skills, 13,145 combined, 96 listings, 252 stars, MIT, Agent engineering and operator skills: 103 self-contained workflows across 21 categories, led by agent evaluation, observability, human approval, MCP server building and prompt-injection defense
- [Freelance Motion Skills - Brief, Price, Deliver Setup](/hermes/skills/catalog/freelance-motion-skills-setup) - iart-ai/freelance-motion-skills, 4,792 combined, 5 listings, 7 stars, MIT, Motion design business operations: creative briefs, day-rate quotes, revision caps, platform delivery specs and brand motion guidelines
- [Claude for Financial Services CN - A-Share Analyst Suite](/hermes/skills/catalog/claude-for-financial-services-cn-setup) - jwangkun/claude-for-financial-services-cn, 4,610 combined, 59 listings, 890 stars, Apache-2.0, A-share equity research: Wind, iFind and AkShare data access, DCF and three-statement models, comps, sector reports, earnings notes and due diligence checklists
- [AI Business Skills - 147-Skill Marketing Team for Agents](/hermes/skills/catalog/ai-business-skills-setup) - minhnv0807/ai-business-skills, 4,442 combined, 96 listings, 669 stars, MIT, Marketing operations: a context file written once, six agent roles and 147 skills across planning, briefs, content, paid ads, email, referral and reverse-KPI budgeting
- [60s Skills - Chinese News, Weather and Trends](/hermes/skills/catalog/60s-skills-setup) - vikiboss/60s-skills, 3,742 combined, 7 listings, 48 stars, MIT, Live Chinese data feeds: hot-search boards from Weibo, Zhihu, Baidu, Douyin, Toutiao and Bilibili, weather, daily news, media charts, utilities and reference data
- [Codex Claude Academic Skills - Chinese Research Suite](/hermes/skills/catalog/codex-claude-academic-skills-setup) - zlanqing/codex-claude-academic-skills, 3,272 combined, 24 listings, 5,928 stars, MIT, Academic work: Chinese-first paper writing and rebuttals, Word and PowerPoint research artefacts, and a MATLAB and Python toolkit with 21 nested reference skills


### New - November 13, 2026 Morning Sweep (13 publisher guides)

- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup) - gasserane/personal-skills, 22,154 combined, 52 listings, 3 stars, no LICENSE file, Monitoring, evaluation and research operations for one senior specialist: evidence synthesis, literature review, decision memos, daily briefs, instrument and indicator design, theory of change and a meta layer that grades the system's own output
- [Open Accountant Skills - Bookkeeping and Tax Setup](/hermes/skills/catalog/openaccountant-skills-setup) - openaccountant/skills, 21,037 combined, 44 listings, 120 stars, MIT, Bookkeeping and personal finance: bank sync, month end close, cash flow forecast, invoice aging, runway, Stripe and PayPal imports, tax prep and a per-agent install matrix across thirteen tools
- [Syncfusion WPF UI Skills - Desktop Components Setup](/hermes/skills/catalog/syncfusion-wpf-ui-skills-setup) - syncfusion/wpf-ui-components-skills, 15,781 combined, 96 listings, 5 stars, no LICENSE file, Desktop .NET UI components: one skill per Syncfusion WPF control with official APIs, Windows 11 and Fluent theming, RTL and accessibility guidance, completing the React, Blazor and Angular family already in this catalog
- [Startup Founder Skills - 50 Founder Tasks Setup](/hermes/skills/catalog/startup-founder-skills-setup) - shawnpang/startup-founder-skills, 10,905 combined, 50 listings, 384 stars, MIT, Founder operating tasks: pitch decks, terms of service, privacy policy, landing pages, cold outreach, fundraising, market research, review mining, job descriptions and SOC 2 preparation
- [Gingiris Skills - SEO, GEO and Growth Ops Setup](/hermes/skills/catalog/gingiris-skills-setup) - gingiris-1031/gingiris-skills, 9,614 combined, 64 listings, 91 stars, MIT, Growth operations: a router plus SEO and GEO patrol, citation tracking across four AI assistants, backlinks, Product Hunt launches, B2B lifecycle growth, app store optimisation and open-source marketing across a four-language README
- [Open SDD Skills - Spec-Driven Development Setup](/hermes/skills/catalog/open-skilled-sdd-setup) - forztf/open-skilled-sdd, 9,566 combined, 16 listings, 10 stars, no LICENSE file, Spec-driven development: the OpenSpec skill family for proposal creation in English and Chinese, implementation, context loading and archiving, as an open workflow the operator can inspect rather than a hidden system prompt
- [Market Data Skills - Trading and Fundamentals Setup](/hermes/skills/catalog/gauss314-market-data-skills-setup) - gauss314/skills, 8,490 combined, 32 listings, 253 stars, MIT, Market data for agents: FRED macro, Yahoo Finance, SEC filings, Alpha Vantage, Finnhub, Finviz and eleven other sources with a per-skill cost and API key table, built for the UCEMA AI course
- [Data Analytics Skills - 31-Skill Analyst Suite Setup](/hermes/skills/catalog/data-analytics-skills-setup) - nimrodfisher/data-analytics-skills, 7,984 combined, 31 listings, 530 stars, MIT, Analyst workflow: data quality audits, time series analysis, metric reconciliation, funnel analysis, dashboard specification and executive summaries in six numbered category folders
- [SEO Skills - 30 Workflow SEO Suite Setup](/hermes/skills/catalog/illyism-seo-skills-setup) - illyism/seo-skills, 7,845 combined, 32 listings, 1,186 stars, no LICENSE file (MIT badge in the README), SEO output workflows: daily repo SEO autopilot, Ahrefs and DataForSEO SERP gaps, comparison pages, de-slopped MDX for AI search, citation tracking and backlink building
- [Microsoft Security Skills - Defender and Intune Setup](/hermes/skills/catalog/microsoft-security-skills-setup) - vinayaklatthe/microsoft-security-skills, 6,476 combined, 88 listings, 180 stars, MIT, Microsoft security surfaces: threat modelling, API security design, security architecture, Intune device management, Defender for Endpoint, Office 365 and APIs and Entra ID governance
- [Make Platform Skills - Make.com Automation Setup](/hermes/skills/catalog/make-platform-skills-setup) - qfeius/make-platform-skills, 4,749 combined, 18 listings, 0 stars, AGPL-3.0, Make.com automation: the makecli resource manager, makedsl YAML generation, document recognition for invoices and receipts, and the make-app runtime family for auth, filters, permissions and observability
- [Wispbit Skills - Code Review Standards Setup](/hermes/skills/catalog/wispbit-skills-setup) - wispbit-ai/skills, 3,590 combined, 5 listings, 9 stars, no LICENSE file, Code review standards: opinionated rule sets for Python, Rust, GraphQL, PostgreSQL and SQLAlchemy with Alembic, each rule carrying why, when, when-not and correct and incorrect patterns
- [Geoffjay Claude Plugins - Language and Ops Setup](/hermes/skills/catalog/geoffjay-claude-plugins-setup) - geoffjay/claude-plugins, 3,515 combined, 25 listings, 8 stars, MIT, Language plugins: Go concurrency and patterns, Rust CLI packaging, Sinatra and Rack security, Tokio concurrency, advanced Git recovery plus two repo maintenance skills

### New - November 13, 2026 Evening Sweep (12 publisher guides)

- [DotNet Claude Kit - .NET 10 Engineering Setup](/hermes/skills/catalog/codewithmukesh-dotnet-claude-kit-setup) - codewithmukesh/dotnet-claude-kit, 176,295 combined, 65 listings, 833 stars, MIT, .NET 10 and C# 14 engineering for Claude Code: 52 skills, 11 agents, 17 slash commands and a Roslyn MCP server that answers navigation questions in bounded token counts
- [Plinth - Java Enterprise SDLC Toolkit Setup](/hermes/skills/catalog/jabrena-plinth-setup) - jabrena/plinth, 31,263 combined, 96 listings, 462 stars, Apache-2.0, Java enterprise SDLC as numbered skill families: Maven, Java core and design, Spring Boot, Quarkus, Micronaut, technologies and EU regulations, driven by an issue-to-close command pipeline
- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup) - gracefullight/stock-checker, 28,638 combined, 69 listings, 49 stars, no LICENSE file, Yahoo Finance ticker analysis, portfolio tracking and strategy backtesting bundled with an unrelated oma-* agent framework in the same tree
- [Claude Bughunter - Red Team Skill Bundle Setup](/hermes/skills/catalog/elementalsouls-claude-bughunter-setup) - elementalsouls/claude-bughunter, 25,418 combined, 83 listings, 5,763 stars, MIT, external red-team and bug bounty tradecraft: 83 skills built from 681 disclosed-report patterns across 24 vulnerability classes, with the Snyk Fail on the auth-bypass skill led rather than buried
- [AWS Skills - CDK, Serverless and Cost Ops Setup](/hermes/skills/catalog/zxkane-aws-skills-setup) - zxkane/aws-skills, 4,620 combined, 6 listings, 378 stars, MIT, AWS as Claude Code plugins: CDK and SST infrastructure as code, serverless event-driven architecture, cost operations and Bedrock AgentCore, each plugin carrying its own MCP server
- [EventCatalog Skills - Architecture Docs for Agents](/hermes/skills/catalog/event-catalog-skills-setup) - event-catalog/skills, 3,955 combined, 6 listings, 16 stars, MIT, architecture documentation that lives in the repository: code to catalog, C4 models, business flows, custom pages and fitness functions that fail CI when the architecture drifts
- [LinkedIn Skills - 13-Skill Content Engine Setup](/hermes/skills/catalog/sergebulaev-linkedin-skills-setup) - sergebulaev/linkedin-skills, 3,815 combined, 13 listings, 5,905 stars, MIT, LinkedIn content engine: drafting with 20 hook formulas, humanizing, profile audits, content plans, comment sweeps and an approval gate before anything publishes
- [Day1Global Finance Skills - 5-Skill Market Setup](/hermes/skills/catalog/star23-day1global-skills-setup) - star23/day1global-skills, 2,970 combined, 5 listings, 1,064 stars, MIT, finance frameworks rather than data feeds: value investing scoring, market sentiment, macro liquidity, tech earnings deep dives and a Bitcoin cycle model, with the not-investment-advice line kept
- [Israeli Tax and Finance Skills - 50-Skill Setup](/hermes/skills/catalog/skills-il-tax-and-finance-setup) - skills-il/tax-and-finance, 2,426 combined, 50 listings, 39 stars, MIT, Israeli money operations: VAT reports, invoicing, payroll, pension, arnona appeals, withholding and six local payment gateways, most carrying their own not-tax-advice scope
- [BibiGPT Skill - Video Summary for Agents Setup](/hermes/skills/catalog/jimmylv-bibigpt-skill-setup) - jimmylv/bibigpt-skill, 2,129 combined, 4 listings, 141 stars, MIT, video and audio summarization through a hosted MCP service: transcripts, chapter breakdowns, slide OCR and a saved library, with all four sampled skills failing the trust auditor and the data leaving the machine
- [Giulioco Skills - Social Growth and Sales Setup](/hermes/skills/catalog/giulioco-skills-setup) - giulioco/skills, 2,121 combined, 8 listings, 11 stars, Apache-2.0, growth coaches and book-grounded playbooks: short-form video growth, viral app growth engineering, sales coaching, storytelling rewrites and image prompt engineering
- [Creator Marketing Skills - 34-Skill Program Setup](/hermes/skills/catalog/archive-dot-com-creator-marketing-skills-setup) - archive-dot-com/creator-marketing-skills, 2,067 combined, 34 listings, 22 stars, no LICENSE file, creator program operations: briefs, concept generation, creator vetting, outreach sequences, FTC disclosure checks and campaign ROI reporting around one shared brand context file

### New - November 14, 2026 Morning Sweep (14 publisher guides)

- [Obsidian Agent Skills - Markdown, Bases and Canvas](/hermes/skills/catalog/obsidian-skills-setup) - obsidianmd/obsidian-skills, 428,048 combined, 7 listings, 52,390 stars, MIT, the official Obsidian skills repointed from the retired kepano owner: Obsidian Flavored Markdown, Bases, JSON Canvas, the Obsidian CLI, Defuddle extraction, Knap templates and headless sync
- [Reverse Skill - Security Research Router Pack](/hermes/skills/catalog/reverse-skill-setup) - zhaoxuya520/reverse-skill, 65,070 combined, 88 listings, 44,635 stars, MIT, offensive-security routing: a 44-route router that gates every engagement on an authorization and scope file before any target action, with four of six sampled skills failing the trust auditor stated up front
- [Plannotator - Plan and Review Workspace Setup](/hermes/skills/catalog/plannotator-setup) - backnotprop/plannotator, 44,929 combined, 12 listings, 10,650 stars, Apache-2.0, human-in-the-loop planning: a browser review surface where plans, goals, code and annotations come back to the agent as its next turn
- [AnySearch - Real-Time Search Engine Skill](/hermes/skills/catalog/anysearch-skill-setup) - anysearch-ai/anysearch-skill, 38,665 combined, 1 listings, 6,889 stars, Apache-2.0, live web grounding in one skill: general and vertical search, batch search and markdown page extraction, with an optional API key for higher rate limits
- [Arcmira MCP - YouTube Research for Agents](/hermes/skills/catalog/arcmira-mcp-setup) - arcmira/mcp, 33,811 combined, 11 listings, 35 stars, Apache-2.0, YouTube and podcast transcript research through a remote MCP server: exact quotes, speaker attribution, sponsor research and brand mention monitoring, metered against plan credits
- [Umbraco Backoffice Skills - CMS Extension Setup](/hermes/skills/catalog/umbraco-backoffice-skills-setup) - umbraco/umbraco-cms-backoffice-skills, 31,007 combined, 78 listings, 27 stars, no LICENSE file, Umbraco backoffice extension development from the Umbraco org: dashboards, sections, workspaces, property editors, Tiptap rich text, auth providers and a full testing pyramid, versioned per Umbraco major
- [App Store Screenshots - Store Assets Skill](/hermes/skills/catalog/app-store-screenshots-setup) - parthjadhav/app-store-screenshots, 16,069 combined, 1 listings, 7,933 stars, MIT, store screenshot production: scaffolds a local Next.js editor with device frames, inspector controls and one-click export bundles at App Store and Play Store sizes, no external image provider
- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup) - el4cteo/blender-skills, 12,176 combined, 28 listings, 1,087 stars, MIT, the 3D pipeline as agent skills: modeling, UVs, PBR materials, bakes, rigging, animation, grooming, environments, optimization, export and render QA for Blender 5.2 LTS and later
- [Dagster Skills - Data Orchestration Setup](/hermes/skills/catalog/dagster-skills-setup) - dagster-io/skills, 11,064 combined, 7 listings, 218 stars, Apache-2.0, Dagster's own skills plus the Dagster+ MCP server: author pipelines with the dg CLI and asset patterns, then read run logs and Insights against a live deployment, with the index-outruns-tree drift carried in the page
- [NetSuite SuiteCloud - ERP Development Skills](/hermes/skills/catalog/netsuite-suitecloud-sdk-setup) - oracle/netsuite-suitecloud-sdk, 8,165 combined, 11 listings, 383 stars, UPL-1.0, Oracle NetSuite customisation: SuiteScript records and upgrade guides, SDF roles and permissions, project documentation, UIF single-page apps and OWASP secure coding, inside a full 2,284-file SDK
- [Magento 2 Agent Skills - Adobe Commerce Suite](/hermes/skills/catalog/magento2-agent-skills-setup) - maxnorm/magento2-agent-skills, 7,538 combined, 30 listings, 32 stars, MIT, Magento and Adobe Commerce domain skills: Hyva specialists, module development, code review, performance analysis, frontend and XML layout work, last pushed ten months before this snapshot
- [Scrapling - Web Scraping Framework Skill](/hermes/skills/catalog/scrapling-setup) - d4vinci/scrapling, 6,733 combined, 1 listings, 102,654 stars, BSD-3-Clause, one indexed skill that teaches the agent Scrapling's HTTP, stealth browser, session and spider APIs, with the anti-bot claims left as the framework's own README claims
- [Bootstrap Agent Skills - Framework Guidance](/hermes/skills/catalog/bootstrap-agent-skills-setup) - twbs/bootstrap, 6,467 combined, 12 listings, 175,057 stars, MIT, the official Bootstrap repo now ships skills for Bootstrap 6: colour system, components and their JavaScript, the utility API, Vite, npm, Parcel and Webpack builds and both v5 and v4 migration paths
- [WooCommerce Agent Skills - Store Development](/hermes/skills/catalog/woocommerce-agent-skills-setup) - woocommerce/woocommerce, 6,189 combined, 12 listings, 10,599 stars, GPL-2.0, WooCommerce monorepo skills on the trunk branch: backend development conventions, code review, performance, the dev cycle, copy guidelines and Store API route work
- [Uncodixfy - Anti AI UI Pattern Skill](/hermes/skills/catalog/uncodixfy-setup) - cyxzdev/uncodixfy, 5,677 combined, 1 listings, 2,683 stars, MIT, a negative rule set rather than a design system: it names the floating cards, gradient dashboards, glass panels and decorative labels an agent falls back to and gives the plain implementation for each

### New - November 18, 2026 Morning Sweep (12 publisher guides)

- [Beagle Skills - Agent Skill Marketplace Setup](/hermes/skills/catalog/beagle-setup) - existential-birds/beagle, 20,079 combined, 96 listings, 88 stars, Apache-2.0, framework-aware review and build skills for React Flow, Python, LangGraph, Tailwind v4, FastAPI and Vitest, with one docling listing that carries installs but no directory in the current tree
- [Han Skills - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/han-setup) - thebushidocollective/han, 15,036 combined, 96 listings, 201 stars, NOASSERTION, a Claude Code plugin marketplace of 340 plugins with stack detection and validation hooks, led by Android Jetpack Compose, FastAPI async patterns and atomic design fundamentals
- [REA Skill - Reverse Engineer Anything Suite Setup](/hermes/skills/catalog/rea-skill-setup) - smartworldarafath/rea_skill, 7,903 combined, 96 listings, 28 stars, MIT, reverse engineering across native, managed, Electron and firmware targets: code recovery, API protocol recovery, binary disassembly and website security audits, with four Fail cells stated up front
- [Roblox Game Dev Skills - Claude Code Suite Setup](/hermes/skills/catalog/roblox-game-skills-setup) - ashexplained/roblox-skills, 7,791 combined, 40 listings, 63 stars, MIT, 34 Roblox skills covering world and level design, game UX, Luau architecture, combat systems, economy balancing, creator store security and live ops
- [Product Skills - UX Design & Product Management Setup](/hermes/skills/catalog/product-skills-setup) - uxcel-lab/product-skills, 7,762 combined, 59 listings, 42 stars, MIT, UX audit and product management skills built from the Uxcel learning library, led by heuristics audits, design review, dashboard and form patterns and accessibility
- [Rails Skills - Ruby on Rails Agent Suite Setup](/hermes/skills/catalog/rails-skills-setup) - thinkoodle/rails-skills, 7,619 combined, 35 listings, 7 stars, no LICENSE file, opinionated Ruby on Rails conventions across minitest, security, Stimulus, Turbo, migrations, routing and Active Record, with the licence unstated on the `master` branch
- [AgentKit Samples - Volcengine AgentKit Suite Setup](/hermes/skills/catalog/agentkit-samples-setup) - bytedance/agentkit-samples, 6,363 combined, 96 listings, 492 stars, Apache-2.0, ByteDance official samples for the Volcengine AgentKit platform: web search, Seedream image generation, Seedance video generation, text to speech, music and PDF parsing
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup) - owasp/secure-agent-playbook, 5,835 combined, 19 listings, 227 stars, NOASSERTION, the OWASP Secure Agent Playbook as skills: web, API, code and infrastructure security review, secrets scan, SCA audit, prompt-injection tests and an MCP server review
- [Craig Hewitt Skills - Founder, Sales and Creator Setup](/hermes/skills/catalog/craighewitt-skills-setup) - thecraighewitt/skills, 5,765 combined, 64 listings, 175 stars, MIT, 47 skills for founders, sales teams and creators across CEO, Sales, YouTube and General: discovery and cold calls, proposal pricing, retention editing and thumbnail design
- [SurrealDB Agent Skills - Official Database Skills Setup](/hermes/skills/catalog/surrealdb-skills-setup) - surrealdb/agent-skills, 4,947 combined, 10 listings, 28 stars, MIT, the official SurrealDB suite: SurrealQL authoring and performance, vector search, functions, Python and JavaScript SDKs and the CLI, with the whole roster in one table
- [Splunk Agent Skills - Splunk Operations Suite Setup](/hermes/skills/catalog/splunk-agent-skills-setup) - splunk/splunk-agent-skills, 4,650 combined, 32 listings, 69 stars, Apache-2.0, Splunk open source skills for search, dashboard conversion, field extraction and CIM mapping and search performance, mostly advisory and evidence-bounded
- [Creative Strategy Skills - Paid Social Ads Suite Setup](/hermes/skills/catalog/creative-strategy-skills-setup) - motion-team/creative-strategy-skills, 4,416 combined, 8 listings, 200 stars, MIT, paid social creative strategy from Motion: a strategy engine, hooks and hook tactics, creative mechanics, visual formats, brand intake and a review audit

### New - November 18, 2026 Evening Sweep (12 publisher guides)

- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup) - donchitos/claude-code-game-studios, 49,825 combined, 79 listings, 40,093 stars, MIT, a game studio in Claude Code: 49 agent roles across creative direction, production and engine work, plus brief, prototype and review skills for browser, Godot, Unity and Unreal projects
- [Matt Pocock Skills - Engineering Workflows Setup](/hermes/skills/catalog/timschoch-mattpocock-skills-setup) - timschoch/mattpocock-skills, 20,006 combined, 52 listings, 0 stars, MIT, a fork of Matt Pocock's TypeScript and AI-engineering skills: code review, TDD, domain modeling and ticket-driven workflows, with user-invoked and model-invoked sets
- [Oakoss Agent Skills - Curated Web Dev Skills Setup](/hermes/skills/catalog/oakoss-agent-skills-setup) - oakoss/agent-skills, 15,684 combined, 96 listings, 25 stars, no LICENSE file, hand-written web stack skills against official docs: TanStack, React, Tailwind, shadcn/ui, Playwright, Vitest, Zod and Drizzle, plus security, DevOps and deployment
- [React Frontend Skills - PyModel Suite Setup](/hermes/skills/catalog/pymodel-react-frontend-skills-setup) - pymodel/react-frontend-skills, 10,506 combined, 18 listings, 43 stars, MIT, 18 React ecosystem skills with progressive-disclosure reference files: React 19, Next.js 16, TypeScript, Tailwind v4, Vitest, MSW, TanStack Query and Zod, plus a version-check CLI
- [Infrasity Dev GTM Skills - SEO, GEO and Marketing Setup](/hermes/skills/catalog/infrasity-dev-gtm-skills-setup) - infrasity-labs/dev-gtm-claude-skills, 10,155 combined, 96 listings, 172 stars, MIT, developer marketing for docs AI systems cite: llms.txt and docs-quality audits, GEO, SEO, content strategy, pricing and cold email, with stdlib-only Python tooling
- [Daniel Miessler LifeOS - Life Operating System Setup](/hermes/skills/catalog/danielmiessler-lifeos-setup) - danielmiessler/lifeos, 8,127 combined, 90 listings, 19,939 stars, MIT, Daniel Miessler's personal AI harness: 90 indexed skills across research, OSINT, security, writing, art and publishing, plus routing and self-improvement scaffolding
- [Cofoundy Brand Skills - Naming and Brand Identity Setup](/hermes/skills/catalog/cofoundy-brand-skills-setup) - cofoundy/brand-skills, 7,191 combined, 17 listings, 80 stars, NOASSERTION, naming through brand book in one pipeline: context, naming, positioning, voice, messaging and guidelines written to a versioned brand package instead of a chat log
- [Shiplight Agent Skills - Test Automation Review Setup](/hermes/skills/catalog/shiplightai-agent-skills-setup) - shiplightai/agent-skills, 7,041 combined, 19 listings, 2 stars, MIT, browser verification and YAML end-to-end testing for agents, with eight domain reviews behind one orchestrator; archived repository and a required MCP subscription
- [Ootto Content Skills - Instagram Reels Factory Setup](/hermes/skills/catalog/ootto-content-skills-setup) - ootto-ai/claude-content-skills, 6,986 combined, 55 listings, 514 stars, MIT, an Instagram content factory as pastable prompts: viral reel analysis, hook writing, scripting, shot lists, captions and comment-to-lead handling
- [Zebbern Claude Code Guide - Usage and Pentest Skills Setup](/hermes/skills/catalog/zebbern-claude-code-guide-setup) - zebbern/claude-code-guide, 6,009 combined, 87 listings, 4,716 stars, MIT, a long written Claude Code usage guide alongside developer skills and a large authorised-pentest playbook set that supplies most of its installs
- [Enonic Agent Skills - Enonic XP Development Setup](/hermes/skills/catalog/enonic-agent-skills-setup) - webmaxru/enonic-agent-skills, 5,933 combined, 16 listings, 0 stars, no LICENSE file, Enonic XP and Next.XP development for agents: content type schemas, Guillotine GraphQL queries, controllers, events, webhooks and the Enonic CLI
- [iArt Ad Video Skills - Ad Creative and Launch Films Setup](/hermes/skills/catalog/iart-ad-video-skills-setup) - iart-ai/ad-video-skills, 5,647 combined, 3 listings, 23 stars, MIT, three motion-graphics skills that turn a prompt or a CSV into ad variants, launch films and animated testimonial clips across placement aspects

### New - November 17, 2026 Evening Sweep (13 publisher guides)

- [Specsfy Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/specsfy-setup) - promovaweb/specsfy, 21,220 combined, 66 listings, 90 stars, AGPL-3.0, a spec-driven development suite that runs a numbered pipeline from inbox capture to tested implementation, with per-stack specialists and a CLI that enforces each gate
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup) - haowjy/creative-writing-skills, 19,508 combined, 58 listings, 593 stars, Apache-2.0, fiction skills that keep an author voice: a muse partner, seven specialist agents for drafting, critique and continuity, and a plugin layout for Claude Code, Cursor and OpenCode
- [Claude Plugins (Bankr) - Web3 Development Toolkit](/hermes/skills/catalog/claude-plugins-setup) - bankrbot/claude-plugins, 14,547 combined, 40 listings, 88 stars, MIT, three Claude Code plugins over Bankr multi-chain DeFi API: conversational trading, developer SDK patterns and x402 micropayments, with no third-party security verdict on any listing
- [Teneo Skills - Onchain Agent Network Setup](/hermes/skills/catalog/teneo-skills-setup) - teneoprotocolai/teneo-skills, 11,108 combined, 27 listings, 35 stars, no LICENSE file, one CLI skill plus a directory of auto-generated agent skills for swaps, social scraping and product search, paid in USDC and auto-signed, from a repository that ships no LICENSE file
- [Flutter Skills - Reusable Flutter Engineering Skills](/hermes/skills/catalog/flutter-skills-setup) - zakariaf/flutter-skills, 8,430 combined, 38 listings, 69 stars, MIT, 40 Flutter and Dart rulesets covering Riverpod 3.x state, testing, persistence, i18n and RTL, accessibility and performance, written to load one at a time
- [Walden - Spec-Driven Development with Executable Proofs](/hermes/skills/catalog/walden-setup) - andrearaponi/walden, 8,034 combined, 3 listings, 62 stars, Apache-2.0, a deterministic Go CLI that proves code meets its spec through reviewed documents, executable proofs, freshness fingerprints and a release gate for CI
- [AI Design Components - Full-Stack Skill Suite Setup](/hermes/skills/catalog/ai-design-components-setup) - ancoleman/ai-design-components, 7,062 combined, 76 listings, 533 stars, MIT, 76 skills across frontend, backend, infrastructure, security, data and FinOps grouped into 19 plugins, with both scanner failures landing on backend skills
- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup) - gohypergiant/agent-skills, 6,683 combined, 46 listings, 25 stars, Apache-2.0, the accelint-prefixed family from GoHypergiant: TypeScript, React, Next.js, testing, security and README writing, plus four third-party skills it uses internally
- [OpenCode Skills - Interface Design and Review Suite Setup](/hermes/skills/catalog/opencode-skills-setup) - osmontero/opencode-skills, 5,739 combined, 35 listings, 18 stars, MIT, interface design and review skills for the OpenCode ecosystem, led by frontend interfaces, user experience, quality review and accessibility
- [Loopy - Agent Loop Library Setup](/hermes/skills/catalog/loopy-setup) - forward-future/loopy, 5,612 combined, 2 listings, 3,249 stars, MIT, an installable guide to a public catalog of agent loops, for finding, auditing, repairing, running and publishing repeatable workflows
- [PM Claude Skills - Product Management Skill Library](/hermes/skills/catalog/pm-claude-skills-setup) - mohitagw15856/pm-claude-skills, 5,402 combined, 96 listings, 1,572 stars, MIT, a plain-markdown library of professional deliverables, PRDs, postmortems, SOPs, lesson plans and interview prep, with 96 of a much larger tree indexed
- [Geo-Sleuth - Photo Geolocation for Agents](/hermes/skills/catalog/geo-sleuth-setup) - oldcircle/geo-sleuth, 4,877 combined, 1 listing, 7,225 stars, MIT, one skill that finds where a photo was taken from OpenStreetMap geometry, elevation skylines, satellite tiles and street view, and shows the command behind every conclusion
- [Materials Simulation Skills - Numerical Methods and HPC](/hermes/skills/catalog/materials-simulation-skills-setup) - heshamfs/materials-simulation-skills, 4,765 combined, 24 listings, 94 stars, Apache-2.0, 24 numerical and workflow skills for computational materials science: stability, solvers, meshing, convergence, verification and validation, and HPC

### New - November 17, 2026 Morning Sweep (10 publisher guides)

- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup) - wanshuiyin/auto-claude-code-research-in-sleep, 44,004 combined, 88 listings, 19,359 stars, MIT, a markdown-only research suite walking the whole paper lifecycle from arXiv, Semantic Scholar and OpenAlex search through idea discovery, cross-model review loops and submission-ready PDFs
- [ComfyUI Expert Skills - Video Production Setup](/hermes/skills/catalog/comfyui-expert-setup) - mckruz/comfyui-expert, 13,445 combined, 15 listings, 94 stars, MIT, an archived Claude Code orchestrator for ComfyUI video production: workflow JSON, prompt engineering, character generation, video and voice synthesis, LoRA training and publishing
- [Lyndonkl Skills - Knowledge Work Library Setup](/hermes/skills/catalog/lyndonkl-skills-setup) - lyndonkl/claude, 12,850 combined, 96 listings, 199 stars, no LICENSE file, 271 skills and 85 orchestrating agents over decision frameworks, forecasting, scientific writing, data visualization, GraphRAG and corporate finance
- [Founder Playbook Skills - Business Book Frameworks](/hermes/skills/catalog/founder-playbook-setup) - getagentseal/founder-playbook, 12,645 combined, 16 listings, 801 stars, MIT, 15 business books distilled into 16 skills with decision trees and templates, from The Mom Test and Lean Startup to SPIN Selling and Influence
- [Claude-Red Skills - Offensive Security Library Setup](/hermes/skills/catalog/claude-red-setup) - snailsploit/claude-red, 11,871 combined, 51 listings, 11,165 stars, MIT, 78 offensive-security skills across 23 categories for authorized red-team work, with failures on all three scanners stated up front
- [Oh My OpenAgent Skills - OmO Agent Workflow Suite](/hermes/skills/catalog/oh-my-openagent-setup) - code-yeongyu/oh-my-openagent, 11,102 combined, 44 listings, 70,963 stars, NOASSERTION, the developer workflow behind the OmO harness: read-only GitHub triage, PR lifecycle, a 12-agent release gate, adversarial planning and dead-code removal
- [Karpathy LLM Wiki - Knowledge Base Skill Setup](/hermes/skills/catalog/karpathy-llm-wiki-setup) - astro-han/karpathy-llm-wiki, 8,772 combined, 1 listing, 2,761 stars, MIT, one skill that ingests sources into raw/, compiles durable wiki pages, answers with citations and lints the wiki, with a Snyk Fail stated
- [Claude Skills Marketplace - Engineering Workflow Setup](/hermes/skills/catalog/claude-skills-marketplace-setup) - mhattingpete/claude-skills-marketplace, 6,330 combined, 18 listings, 695 stars, Apache-2.0, four Claude Code plugins for git automation, test fixing, refactoring and HTML visual documentation
- [Video Use - Edit Videos With Coding Agents](/hermes/skills/catalog/video-use-setup) - browser-use/video-use, 6,239 combined, 2 listings, 31,176 stars, MIT, conversational video editing from a transcript and on-demand visual composites instead of frame viewing, plus Manim animation rendering
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup) - anycap-ai/anycap, 5,781 combined, 9 listings, 51 stars, MIT, a capability runtime exposed as one CLI, skill and local MCP server over media production, deep research, AI tool SEO, social meme workflows and blog production

### New - November 16, 2026 Evening Sweep (10 publisher guides)

- [Superpowers Symfony - 44 Symfony Skills for Coding Agents](/hermes/skills/catalog/superpowers-symfony-setup) - dev-toolings/superpowers-symfony, 28,628 combined, 88 listings, 234 stars, MIT, a Claude Code plugin and plain Markdown library for Symfony 7.4 LTS and 8.x: Doctrine ORM 3, API Platform, TDD with PHPUnit, Messenger, security and DDD, with a version probe that prints the commands the project actually runs
- [Groove - Compound Engineering Workflow](/hermes/skills/catalog/groove-setup) - andreadellacorte/groove, 24,171 combined, 54 listings, 6 stars, MIT, one /groove router dispatching to daily, work, task, memory and admin handlers, with advisory Markdown hooks plus native hooks for Claude Code and Cursor, and memory that rolls up daily, weekly and monthly
- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup) - c3sc0-v4113/scaffold, 21,659 combined, 5 listings, 3 stars, MIT, a CLI that generates Next.js, Astro, Vite and React Router apps and drops four governance skills into each one: shadcn boundaries, decision docs, server-first architecture and the project's own quality scripts
- [System Design Skills - Reasoning-Driven Architecture](/hermes/skills/catalog/system-design-skills-setup) - proyecto26/system-design-skills, 9,078 combined, 22 listings, 134 stars, MIT, an orchestrator running clarify, estimate, design, trade-offs and stress-test, routing into 20 building blocks plus a diagram engine and scoring the design doc it writes
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup) - alterlab-ieu/alterlab-academic-skills, 6,796 combined, 96 listings, 87 stars, MIT, 241 evaluated academic skills across 18 research domains, each shipping an executable eval: citation verification, a research to write to review pipeline and seven multi-agent workflows
- [Jackin Dev Skills - Spec-Driven Workflow Orchestration](/hermes/skills/catalog/jackin-dev-setup) - jackin-project/jackin-dev, 6,453 combined, 19 listings, 3 stars, Apache-2.0, eleven manual-only skills walking a change from roadmap proposal through PR, pre-merge gate, squash-merge and release, each naming the governing repository rule instead of copying it
- [Meshy 3D Agent - Text-to-3D Generation and Print Setup](/hermes/skills/catalog/meshy-3d-agent-setup) - meshy-dev/meshy-3d-agent, 6,379 combined, 4 listings, 111 stars, MIT, two skills over the Meshy CLI: text and image to 3D generation, texturing, remeshing and rigging, plus printability analysis, part splitting and slicer handoff for physical output
- [WorkOS Skills - AuthKit, SSO, and Reference Router](/hermes/skills/catalog/workos-skills-setup) - workos/skills, 4,882 combined, 45 listings, 46 stars, MIT, a two-skill router over AuthKit, SSO, Directory Sync, RBAC, MFA and Vault references, with four of 24 sampled skills failing a scanner stated up front
- [GitBook Skills - Docs Authoring, Review, and OpenAPI Setup](/hermes/skills/catalog/gitbook-skills-setup) - gitbookio/gitbook-skills, 4,351 combined, 6 listings, 27 stars, MIT, write docs, configure a site, publish OpenAPI, and run a create plus review change-request loop over the REST API, from GitBook's own repository
- [LinkedIn Agent Skills - Run a LinkedIn Account](/hermes/skills/catalog/linkedin-agent-skill-setup) - jakeschincariol/linkedin-agent-skill, 4,066 combined, 11 listings, 3,651 stars, MIT, eleven skills that run a LinkedIn account: posts from 21 hook formulas, comments, replies, a 100-point profile audit, a weekly plan and a humanizer that strips the machine fingerprint first

### New - November 16, 2026 Morning Sweep (14 publisher guides)

- [Blender Skills - MCP Production Pipeline](/hermes/skills/catalog/blender-skills-setup) - arjun988/blender-skills, 50,725 combined, 93 listings, 3,835 stars, MIT, 94 specialist Blender skills that drive a live Blender session over MCP, from blockout and rigging to simulation and engine export
- [Basilic Skills - Slash Playbooks for Coding Agents](/hermes/skills/catalog/basilic-skills-setup) - blockmatic-icebox/basilic-skills, 36,217 combined, 96 listings, 1 stars, no LICENSE file, slash-command coding playbooks from /w-plan through /w-ship, installed as one workflow unit with nested /w-* steps
- [Pedro Nauck Skills - Curated Agent Skill Library](/hermes/skills/catalog/pedronauck-skills-setup) - pedronauck/skills, 32,017 combined, 96 listings, 655 stars, MIT, Pedro Nauck's curated library: React 19 and Tailwind v4 frontend skills, QA dogfooding, marketing and business workflows
- [Tauri Skills - Desktop and Mobile App Development](/hermes/skills/catalog/tauri-skills-setup) - full-stack-skills/tauri-skills, 31,071 combined, 56 listings, 30 stars, Apache-2.0, 52 Tauri v2 skills covering IPC, capabilities, plugins, builds and distribution for desktop and mobile apps
- [Roblox Agent Skills - Production Roblox Skill Suite](/hermes/skills/catalog/roblox-agent-skills-setup) - el4cteo/roblox-skills, 25,473 combined, 23 listings, 118 stars, MIT, a third independent Roblox publisher, weighted to production systems: analytics and live-ops, architecture, data stores, monetization
- [GrepAI Skills - Semantic Code Search and Call Graphs](/hermes/skills/catalog/grepai-skills-setup) - yoanbernabeu/grepai-skills, 19,366 combined, 27 listings, 20 stars, MIT, 27 skills over GrepAI semantic code search: local embeddings, indexing, meaning-based search and call-graph tracing
- [Syncfusion MAUI UI Skills - Component Suite Setup](/hermes/skills/catalog/syncfusion-maui-skills-setup) - syncfusion/maui-ui-components-skills, 16,766 combined, 81 listings, 62 stars, no LICENSE file, one skill per Syncfusion .NET MAUI control family, with per-control references, migration notes and theming
- [Spark CLI Skills - Email, Calendar and Meetings for Agents](/hermes/skills/catalog/spark-cli-skills-setup) - readdle/spark-cli-skills, 11,880 combined, 34 listings, 157 stars, MIT, Readdle's Spark CLI skills: one command reference, single-task recipes and long-running personas for email plus calendar
- [Spree Agent Skills - Spree 6 Commerce Skill Suite](/hermes/skills/catalog/spree-agent-skills-setup) - spree/agent-skills, 10,079 combined, 42 listings, 10 stars, MIT, 39 Spree 6 commerce skills across catalog, checkout, payments and fulfillment, plus a subagent, hooks and MCP server
- [Webhook Skills - Provider Webhook Receivers and Verification](/hermes/skills/catalog/webhook-skills-setup) - hookdeck/webhook-skills, 10,021 combined, 96 listings, 102 stars, MIT, provider webhook receivers with signature verification and runnable Express, Next.js and FastAPI handlers
- [Three.js Skills - 3D Graphics Toolkit for Agents](/hermes/skills/catalog/threejs-skills-setup) - full-stack-skills/threejs-skills, 9,207 combined, 22 listings, 12 stars, Apache-2.0, 18 Three.js skills for scenes, materials, animation and post-processing, with four OpenSpec workflow skills alongside
- [Founder Skills - Validate Your Business Before Launch](/hermes/skills/catalog/founder-skill-setup) - jakeschincariol/founder-skill, 7,893 combined, 11 listings, 3,840 stars, MIT, eleven skills that test a business before launch: a three-lens board, a marketing director, a CFO and a 100-buyer panel
- [Screenwriting Skills - Screenwriting and Dramaturgy Suite](/hermes/skills/catalog/screenwriting-skills-setup) - jtydhr88/screenwriting-skills, 7,716 combined, 26 listings, 2,091 stars, MIT, 26 dramaturgy skills distilled from 47 craft books and 23 script volumes, Chinese bodies with English term mapping
- [Koru Works Skills - Document-Driven Coding Workflow](/hermes/skills/catalog/koruworks-skills-setup) - koruworks/skills, 4,451 combined, 26 listings, 0 stars, MIT, 26 document-driven dev skills from shape and plan to execute, accept and handoff, built around one-plain-question decisions

### New - November 15, 2026 Evening Sweep (9 publisher guides)

- [Pwguler Skills - Triple Debt Engineering Suite](/hermes/skills/catalog/pwguler-skills-setup) - pwguler/skills, 15,161 combined, 47 listings, 10 stars, MIT, one loop against technical, cognitive and intent debt: drill, implement, verify, land, with 24 principles folded into the step that needs them
- [Pandoscope Skills - Agentic Engineering Library](/hermes/skills/catalog/pandoscope-skills-setup) - pandoscope/skills, 14,554 combined, 14 listings, 1 stars, MIT, original and derived skills in one canonical repo, from caveman-compressed review through TDD, domain modeling, ADRs and ticket slicing, with a Trust Hub Fail on grilling stated up front
- [YouTube Agent Skills - Eleven Channel Skills](/hermes/skills/catalog/youtube-agent-skills-setup) - jakeschincariol/youtube-agent-skill, 12,226 combined, 11 listings, 6,060 stars, MIT, eleven skills that run a channel without publishing anything: 21 hook formulas, title and thumbnail linting as one pairing, retention reads, an edit decision list and Shorts discovery
- [Learn AI Basics - Devpost Learner Curriculum](/hermes/skills/catalog/learn-ai-basics-setup) - challengepost/learn-ai-basics, 11,061 combined, 9 listings, 84 stars, MIT, the Devpost Learn hackathon curriculum as six skills from 1-start to 6-ship, where the agent interviews and organizes and the learner supplies every decision
- [GitLab CLI Skills - glab Command Reference](/hermes/skills/catalog/gitlab-cli-skills-setup) - vince-winkintel/gitlab-cli-skills, 7,673 combined, 53 listings, 51 stars, MIT, one routing skill plus 52 glab command skills covering merge requests, CI, runners, the API, registries, keys and releases, written for agents rather than for humans
- [Reelary Skills - Local Footage Search for Agents](/hermes/skills/catalog/reelary-skills-setup) - reelary/skills, 6,787 combined, 6 listings, 1 stars, no LICENSE file, six skills over the Reelary desktop app: index local footage, find shots by meaning or quote, build B-roll, rough cuts, verticals and NLE exports, with nothing leaving the machine
- [Oil UI - Interface Design Skill for Agents](/hermes/skills/catalog/oil-ui-setup) - oil-oil/oil-ui, 4,724 combined, 1 listing, 3,422 stars, MIT, one design skill that recommends a single direction or explores three genuinely distinct ones, then checks the real screen in two viewports, with a Socket Warn and the paid Pro edition noted
- [Vibe Security - Security Audit for Vibe-Coded](/hermes/skills/catalog/vibe-security-skill-setup) - raroque/vibe-security-skill, 3,869 combined, 1 listing, 1,235 stars, MIT, a stack-aware security audit that loads only the references the project needs: Supabase row-level security, Stripe payment flows, React Native bundle secrets
- [Solid Skills - SOLID and TDD Coding Standards](/hermes/skills/catalog/solid-skills-setup) - ramziddin/solid-skills, 3,673 combined, 1 listing, 634 stars, no LICENSE file, one skill carrying nine reference files, SOLID and TDD through clean code, code smells, design patterns and clean architecture, aimed at TypeScript and NestJS

### New - November 14, 2026 Evening Sweep (16 publisher guides)

- [Replicate Skills - Model Discovery and Inference](/hermes/skills/catalog/replicate-skills-setup) - replicate/skills, 17,693 combined, 8 listings, 148 stars, Apache-2.0, the full model loop as seven skills: find, compare and run Replicate models, package custom ones with Cog, publish them, and the prompt structure for image and video models
- [Text-to-Lottie - Animation Generation Setup](/hermes/skills/catalog/text-to-lottie-setup) - diffusionstudio/lottie, 11,490 combined, 1 listing, 5,752 stars, MIT, Lottie animation authoring verified in a local Skia Skottie player, with 18 reference recipes from logos and lower thirds to data and stat charts
- [gh-axi - Token-Efficient GitHub CLI for Agents](/hermes/skills/catalog/gh-axi-setup) - kunchenguid/gh-axi, 9,858 combined, 1 listing, 367 stars, MIT, a thin skill over a token-efficient GitHub CLI wrapper: structured output, next-step hints, typed errors and the author's own 17-task benchmark, with two agents reading it as devops metadata
- [SwiftData Pro - Swift Data Modeling Skill Setup](/hermes/skills/catalog/swiftdata-pro-setup) - twostraws/swiftdata-agent-skill, 9,797 combined, 1 listing, 471 stars, MIT, Paul Hudson's SwiftData review skill: a router SKILL.md and five references covering core rules, predicates, CloudKit, indexing and class inheritance
- [Home Assistant Skills - Automation Setup Guide](/hermes/skills/catalog/home-assistant-skills-setup) - homeassistant-ai/skills, 9,310 combined, 1 listing, 978 stars, MIT, Home Assistant as an anti-pattern table plus fifteen references and 31 eval cases, built around native triggers over templates and renames that silently break dashboards
- [Wix Skills - Site, App and Design System Setup](/hermes/skills/catalog/wix-skills-setup) - wix/skills, 8,802 combined, 37 listings, 40 stars, MIT, Wix app extensions, headless storefronts, REST business-solution recipes and the Design System reference, with 17 indexed names that have no directory in the tree and an experimental warning at the top
- [Frappe Skills - ERP Development and Review](/hermes/skills/catalog/frappe-skills-setup) - frappe/skills, 7,333 combined, 11 listings, 168 stars, no LICENSE file, the Frappe and ERPNext delivery pipeline: bench development with Pilot, two review passes, a multi-agent app audit, merge-ready shipping and GitHub security advisories
- [Manim Skills - Math Animation for Agents](/hermes/skills/catalog/manim-skills-setup) - adithya-s-k/manim_skill, 7,007 combined, 2 listings, 1,317 stars, MIT, Manim Community Edition and ManimGL kept explicitly apart, because code written for one does not run on the other
- [Amplicode Spring Skills - Spring Boot Agent Suite](/hermes/skills/catalog/amplicode-spring-skills-setup) - amplicode/spring-skills, 6,451 combined, 16 listings, 138 stars, no LICENSE file, 16 Spring Boot skills that explore a project before changing it, then run the project's tests, coverage and mutation testing
- [Inertia Rails Skills - Inertia.js for Rails Setup](/hermes/skills/catalog/inertia-rails-skills-setup) - inertia-rails/skills, 4,461 combined, 11 listings, 71 stars, MIT, Inertia.js anti-pattern corrections for Rails: inertia_location over redirect_to, Form over third-party libraries, InertiaConfig over SharedProps, with shadcn for React, Vue and Svelte
- [Honeycomb Agent Skill - Observability Setup](/hermes/skills/catalog/honeycomb-agent-skill-setup) - honeycombio/agent-skill, 4,105 combined, 8 listings, 28 stars, MIT, Honeycomb observability as nine skills plus two agents: OpenTelemetry instrumentation, GenAI tracing, query patterns, SLOs and a production investigation workflow over the Honeycomb MCP server
- [Microsoft Fabric Skills - Power BI Agent Suite](/hermes/skills/catalog/microsoft-fabric-skills-setup) - microsoft/skills-for-fabric, 3,559 combined, 17 listings, 1,355 stars, MIT, Microsoft's own Fabric and Power BI skills: semantic model authoring, report planning, design and management, medallion architecture, cost estimation, Databricks migration and Fabric IQ
- [Streamlit Agent Skills - Data App Development](/hermes/skills/catalog/streamlit-agent-skills-setup) - streamlit/agent-skills, 3,499 combined, 1 listing, 227 stars, Apache-2.0, a meta-skill that resolves whichever Streamlit is installed and loads the skills bundled inside the pip package, with the deprecation of this repository led up front
- [Laravel Boost - Laravel AI Development Setup](/hermes/skills/catalog/laravel-boost-setup) - laravel/boost, 3,261 combined, 3 listings, 3,691 stars, MIT, Laravel's own Composer package: version-matched skills for Laravel, Pennant, Tailwind 3 and 4 and cloud deploys, installed into the application alongside MCP tooling
- [Basecamp Skills - 37signals Product Automation](/hermes/skills/catalog/basecamp-skills-setup) - basecamp/skills, 3,158 combined, 9 listings, 87 stars, no LICENSE file, 37signals product skills over the Basecamp, HEY and Fizzy CLIs, with the missing HEY skill, the unpublished Fizzy skill and a Snyk Fail on the doctor skill all stated rather than buried
- [Deno Skills - Official Deno Development Suite](/hermes/skills/catalog/deno-skills-setup) - denoland/skills, 2,821 combined, 8 listings, 103 stars, MIT, official Deno skills for permissions, Deploy, Fresh frontends, sandboxes and Node migration, with three merged skill names still carried by the install index
- [Boristane Agent Skills - Wide Event Logging Setup](/hermes/skills/catalog/boristane-agent-skills-setup) - boristane/agent-skills, 4,998 combined, 1 listing, 128 stars, no licence file, wide events as the logging model: one context object per request, high-cardinality fields, structured logs an agent can query instead of guess at
- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup) - adjfks/corner-skills, 4,909 combined, 4 listings, 5 stars, no licence file, Xiaohongshu note writing plus three developer aids: stdio MCP debugging in VS Code, a multi-agent code review council and a debug mode
- [Juliobsz Skills - Award-Caliber Websites and Jury Review](/hermes/skills/catalog/juliobsz-skills-setup) - juliobsz/skills, 4,906 combined, 2 listings, 1,375 stars, MIT licence, two skills that build award-caliber sites and then judge them the way an award jury would, with a browser check before handover
- [Sylphx AI Skills - Agent Methodology Standards Setup](/hermes/skills/catalog/sylphxai-skills-setup) - sylphxai/skills, 4,841 combined, 95 listings, 1 star, MIT licence, agent methodology standards: SaaS pricing review, interface craft, refund flows, payment readiness and market research synthesis
- [Prompt Master - AI Prompt Engineering Skill Setup](/hermes/skills/catalog/nidhinjs-prompt-master-setup) - nidhinjs/prompt-master, 4,797 combined, 1 listing, 16,140 stars, MIT licence, one skill that rewrites a rough request into an accurate prompt for any AI tool, with context and memory carried forward
- [Bevibing Tutor Skills - Obsidian Study Vault and Quiz Setup](/hermes/skills/catalog/bevibing-tutor-skills-setup) - bevibing/tutor-skills, 4,795 combined, 2 listings, 1,413 stars, MIT licence, turns PDFs, docs and codebases into an Obsidian study vault with spaced-repetition quizzes and per-chapter notes
- [Colosseum Copilot - Crypto Startup Research Setup](/hermes/skills/catalog/colosseumorg-copilot-setup) - colosseumorg/colosseum-copilot, 4,508 combined, 1 listing, 15 stars, no licence file, crypto startup research over the Colosseum corpus: ecosystem mapping, grant and hackathon history, and competitor moves
- [Lawve AI Legal Skills - Curated Agent Skills for Legal Work](/hermes/skills/catalog/lawve-ai-awesome-legal-skills-setup) - lawve-ai/awesome-legal-skills, 4,399 combined, 96 listings, 964 stars, NOASSERTION licence field, 281 curated legal skill directories across contract review, privacy, mediation, sanctions and jurisdiction-specific analysis
- [Oldwinter Skills - Personal Agent Skills and Loop Kit Setup](/hermes/skills/catalog/oldwinter-skills-setup) - oldwinter/skills, 4,313 combined, 96 listings, 11 stars, MIT licence, a personal working set of Chinese-language coding-agent skills with a loop kit for nightly review and triage
- [Cuellar Design Skills - UX and Design Skills Setup](/hermes/skills/catalog/cuellarfr-design-skills-setup) - cuellarfr/design-skills, 4,309 combined, 12 listings, 127 stars, MIT licence, ten UX skills from research and journey mapping to critique, accessibility audit and design elevation
- [ImageKit Developer Skills - MCP and Agent Skills Setup](/hermes/skills/catalog/imagekit-developer-skills-setup) - imagekit-developer/skills, 4,024 combined, 9 listings, 2 stars, MIT licence, official ImageKit tooling: eight skills paired with three hosted MCP servers for uploads, transformations and asset search
- [Stellarlink MyClaude - Multi-Agent Orchestration Setup](/hermes/skills/catalog/stellarlinkco-myclaude-setup) - stellarlinkco/myclaude, 3,972 combined, 13 listings, 2,751 stars, AGPL-3.0 licence, multi-agent orchestration across Claude Code, Codex, Gemini and OpenCode with requirement, test-case and prototype generators
- [SAP AI Skills Library - Enterprise Agent Skills Setup](/hermes/skills/catalog/sap-ai-skills-library-setup) - sap/ai-skills-library, 3,802 combined, 16 listings, 152 stars, Apache-2.0 licence, SAP enterprise skills: Fiori guidelines, AI Core lifecycle, Generative AI Hub models and clean-core extensibility
- [Trussary Vietnamese Language - Professional Copy Setup](/hermes/skills/catalog/trussary-vietnamese-language-setup) - trussary/vietnamese-language-skill, 1,013 combined, 5 listings, 106 stars, MIT licence, five Vietnamese copywriting skills for tech, landing pages, business comms, education and finance

### New - November 24, 2026 Evening Sweep (14 publisher guides)

- [UI Design Skills - Design System Constraints Setup](/hermes/skills/catalog/ihlamury-design-skills-setup) - ihlamury/design-skills, 25,329 combined, 87 listings, 108 stars, no LICENSE file, 87 opinionated UI constraint skills, one per well-known product, encoding that product colours, typography, spacing and component rules
- [ilteoood Harness - Agent Skills and Provisioning Setup](/hermes/skills/catalog/ilteoood-harness-setup) - ilteoood/harness, 19,226 combined, 44 listings, 2 stars, no LICENSE file, 44 agent skills grouped by project category plus machine-provisioning scripts, synced from upstream collections including awesome-copilot
- [Render Agent Skills - Official Render Collection Setup](/hermes/skills/catalog/render-skills-setup) - render-oss/skills, 10,700 combined, 22 listings, 107 stars, MIT licence, Render's official 22 skills for deploying, operating and debugging apps on Render: web services, Postgres, cron jobs, blueprints, MCP and networking
- [Pipa Skills - Service Business Operations Setup](/hermes/skills/catalog/pipa-skills-setup) - lunchpaillola/pipa-skills, 8,787 combined, 67 listings, 3 stars, MIT licence, service-business operations skills covering opportunities, scope, delivery coordination, getting paid, client retention and process improvement
- [MuleSoft DX Skills - Anypoint Integration Setup](/hermes/skills/catalog/mulesoft-dx-setup) - mulesoft/mulesoft-dx, 8,731 combined, 56 listings, 16 stars, Apache-2.0 licence, MuleSoft's Anypoint developer-experience repository with skills for Mule app development, PDK policies, Omni Gateway and API specifications
- [WeChat Skyline Skills - Mini Program Rendering Setup](/hermes/skills/catalog/wechat-skyline-skills-setup) - wechat-miniprogram/skyline-skills, 7,559 combined, 7 listings, 57 stars, MIT licence, WeChat's official Skyline skills: components, JSON config, WXSS, worklets, routing and scroll APIs for Mini Program rendering
- [cmux Skills - Ghostty-Based macOS Terminal Setup](/hermes/skills/catalog/manaflow-cmux-skills-setup) - manaflow-ai/cmux-skills, 6,624 combined, 12 listings, 40 stars, MIT licence, skills for cmux, a Ghostty-based macOS terminal with vertical tabs built for agents: CLI, browser, workspace and sidebar building
- [COG Second Brain - Self-Evolving Knowledge Setup](/hermes/skills/catalog/cog-second-brain-setup) - huytieu/cog-second-brain, 6,013 combined, 41 listings, 1,518 stars, MIT licence, a self-evolving Markdown second brain with braindump capture, daily briefs, weekly check-ins and agent workers under version control
- [Zeabur Agent Skills - CLI Operations and Deployment Setup](/hermes/skills/catalog/zeabur-agent-skills-setup) - zeabur/agent-skills, 5,373 combined, 36 listings, 38 stars, no LICENSE file, 36 skills for operating the Zeabur cloud from the CLI: deploys, services, environment variables, dedicated servers, domains and templates
- [Linegel Three.js Skills - WebGPU/TSL Suite Setup](/hermes/skills/catalog/linegel-threejs-skills-setup) - linegel/threejs-complete-set-of-skill, 4,763 combined, 29 listings, 14 stars, ISC licence, Three.js r185 WebGPU and TSL skills: procedural geometry, materials, buildings, vegetation, rendering systems and visual validation
- [Framer Motion Skills - React Animation Suite Setup](/hermes/skills/catalog/framer-motion-skills-setup) - c-jeril/framer-motion-skills, 4,701 combined, 5 listings, 11 stars, MIT licence, Framer Motion skills for React: integration, animation variants, scroll-linked animation, gestures and shared layout transitions
- [Saleor Agent Skills - Ecommerce Development Setup](/hermes/skills/catalog/saleor-agent-skills-setup) - saleor/agent-skills, 3,905 combined, 5 listings, 2 stars, NOASSERTION licence field, framework-agnostic ecommerce skills for Saleor: storefront and app building, core GraphQL work and rules for agents
- [Figma Console MCP Skills - Design Systems and A11y Setup](/hermes/skills/catalog/figma-console-mcp-skills-setup) - southleft/figma-console-mcp-skills, 3,368 combined, 23 listings, 101 stars, MIT licence, Figma Console MCP capabilities repackaged as skills: design-system inventory, token export, lint, component docs and accessibility scans
- [Flux CD Agent Skills - GitOps Engineering Setup](/hermes/skills/catalog/fluxcd-agent-skills-setup) - fluxcd/agent-skills, 3,333 combined, 7 listings, 245 stars, Apache-2.0 licence, the Flux CD maintainers' GitOps skills: knowledge and manifest generation, cluster debugging, repository audits and a maintainer lane

### New - November 24, 2026 Morning Sweep (16 publisher guides)

- [Rheinmir Overstack - Vietnamese Agent Harness Setup](/hermes/skills/catalog/rheinmir-skills-setup) - rheinmir/setup, 16,840 combined, 95 listings, 10 stars, MIT licence, a Vietnamese personal agent harness: onboarding, propose and plan loops, a verification gate before every commit, docs site generation and an overstack pack family for browser, CTI and desktop work
- [TestMu AI Skills - Test Automation Agent Suite Setup](/hermes/skills/catalog/lambdatest-skills-setup) - lambdatest/agent-skills, 12,988 combined, 90 listings, 395 stars, MIT licence, TestMu AI (formerly LambdaTest) test automation skills: Appium, Selenium, Cucumber, Playwright, Puppeteer, XCUITest, Robot Framework, API and performance testing
- [Eve Skillpacks - Eve Horizon Platform Skills Setup](/hermes/skills/catalog/eve-skillpacks-setup) - incept5/eve-skillpacks, 7,878 combined, 27 listings, 0 stars, MIT licence, the Eve Horizon platform as installable skillpacks: platform index, CLI primitives, manifest authoring, bootstrap, auth and secrets and browser testing
- [Awesome QA Skills - Bilingual QA Testing Suite Setup](/hermes/skills/catalog/awesome-qa-skills-setup) - naodeng/awesome-qa-skills, 7,738 combined, 96 listings, 322 stars, NOASSERTION licence field, bilingual QA skills for Chinese and English teams: test case writing, requirements analysis, functional, API, automation, performance and security testing and test reporting
- [Novel Writer Skills - Chinese Fiction Writing Suite Setup](/hermes/skills/catalog/novel-writer-skills-setup) - wordflowlab/novel-writer-skills, 7,723 combined, 13 listings, 274 stars, MIT licence, Chinese long-form fiction writing: outline and setting generation, chapter continuation, consistency checking, style control and slash commands for each stage
- [Claude Obsidian - Self-Organizing Second Brain Setup](/hermes/skills/catalog/claude-obsidian-setup) - agricidaniel/claude-obsidian, 7,281 combined, 15 listings, 16728 stars, MIT licence, a self-organizing Obsidian vault an agent reads, links and files into a connected Markdown knowledge graph, built on the Karpathy LLM wiki pattern
- [Darkmatter Skills - Team Skill Catalog Setup](/hermes/skills/catalog/darkmatter-skills-setup) - darkmatter/skills, 4,885 combined, 31 listings, 0 stars, no LICENSE file, a team skill catalogue spanning TypeScript toolchain setup, repo onboarding, Alchemy and Effect patterns, shadcn registry work, TDD and UI review
- [Next.js 16 Agent Skills - Migration and Framework Setup](/hermes/skills/catalog/nextjs16-agent-skills-setup) - gocallum/nextjs16-agent-skills, 4,662 combined, 8 listings, 23 stars, no LICENSE file, Next.js 16 migration, Prisma 7, AI SDK v6, Clerk, Resend, Stripe, shadcn and Vercel deployment skills for coding agents
- [FuDesign2008 Open Skills - Jira, Git and Workflow Setup](/hermes/skills/catalog/fudesign-open-skills-setup) - fudesign2008/open-skills, 4,559 combined, 87 listings, 6 stars, MIT licence, a working developer operations library: Jira fix and solve workflows, git and PR review, release finishing, browser and runtime debugging, review loops and multi-agent debate
- [Research Paper Lifecycle Skills - Academic Writing Setup](/hermes/skills/catalog/research-paper-lifecycle-setup) - shaishavmaisuria/research-paper-lifecycle-skills, 4,454 combined, 42 listings, 63 stars, Apache-2.0 licence, 42 skills across the research paper lifecycle: literature review, paper discovery, writing, figure production, result verification and submission
- [Awesome Security Skills - SecLists Testing Toolkit Setup](/hermes/skills/catalog/awesome-skills-security-setup) - eyadkelleh/awesome-skills-security, 4,436 combined, 7 listings, 415 stars, no LICENSE file, an offensive-security toolkit for authorized testing: SecLists wordlists, webshell and payload collections, LLM testing and pentest support skills
- [UI/UX Agent Skill System - Vendor-Neutral Skill Suite Setup](/hermes/skills/catalog/ui-ux-agent-skill-system-setup) - sergekostenchuk/ui-ux-agent-skill-system, 4,379 combined, 68 listings, 37 stars, Apache-2.0 licence, a vendor-neutral UI/UX skill system for Codex and Claude: UX audits, product architecture for LLM interfaces, web app UI patterns, marketing site work and AI slop detection
- [AWS Agent Plugins - Official AWS Plugin Suite Setup](/hermes/skills/catalog/aws-agent-plugins-setup) - awslabs/agent-plugins, 4,280 combined, 36 listings, 949 stars, Apache-2.0 licence, AWS official agent plugins covering cost and billing analysis, database and dataset transformation, SageMaker and HyperPod operations and AWS documentation search
- [AWS Well-Architected Skills - Review and Steering Setup](/hermes/skills/catalog/aws-well-architected-skills-setup) - aws-samples/sample-well-architected-skills-and-steering, 3,936 combined, 15 listings, 282 stars, MIT-0 licence, Well-Architected review skills and steering documents that teach coding agents AWS review practice, using the Well-Architected Framework as the rubric
- [Manager Skills - Engineering Management Suite Setup](/hermes/skills/catalog/manager-skills-setup) - manager-dot-dev/manager-skills, 3,933 combined, 27 listings, 122 stars, MIT licence, engineering management skills: 1:1s, feedback, hiring loops, roadmap planning, team health and a manager-facing communications layer
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup) - khasky/awesome-agent-skills, 3,827 combined, 73 listings, 40 stars, MIT licence, code review, debugging, architecture audit and security skills for coding agents, including a code cleanup pass and a repo-level audit

### New - November 23, 2026 Morning Sweep (14 publisher guides)

- [Claude Code Thinking Skills - Mental Models Setup](/hermes/skills/catalog/cc-thinking-skills-setup) - tjboudreaux/cc-thinking-skills, 21,137 combined, 39 listings, 1762 stars, MIT, 28 eval-informed mental models and critical-thinking skills with a router, pre-mortem, red-team and first-principles frame
- [Okou Skills - Integration and Automation Skills Setup](/hermes/skills/catalog/okou-skills-setup) - okou-ai/okou-skills, 16,328 combined, 96 listings, 81 stars, no LICENSE file, API and SaaS connector skills for Hacker News, Cloudflare Tunnel, Google Sheets and Strava, plus office document and business-skill index bundles
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup) - tikalk/adlc-team-skills, 13,914 combined, 65 listings, 146 stars, MIT, Agent Development Life Cycle for teams: session boot, decision records, factory mission and review pipeline, evals and team memory
- [Letta Skills - Shared Agent Knowledge Base Setup](/hermes/skills/catalog/letta-agent-skills-setup) - letta-ai/skills, 8,594 combined, 94 listings, 157 stars, NOASSERTION, Stateful agent skills for Letta: agent development, memory blocks, fleet management, tool servers and the Conversations API
- [DFINITY ICP Skills - Agent Development Setup](/hermes/skills/catalog/dfinity-icp-skills-setup) - dfinity/icskills, 8,377 combined, 58 listings, 40 stars, Apache-2.0, Internet Computer development skills: canisters, Candid, Motoko and Rust, vetKeys, asset canisters and ICP ledger work
- [Runway Dev Skills - AI Media Generation Setup](/hermes/skills/catalog/runway-agent-skills-setup) - runwayml/skills, 7,889 combined, 38 listings, 76 stars, MIT, Runway generative video and image API skills: model selection, image-to-video, character performance and asset workflows
- [Elastic Integration Skills - Agent Workflows Setup](/hermes/skills/catalog/elastic-integration-skills-setup) - elastic/integration-skills, 7,348 combined, 15 listings, 18 stars, Apache-2.0, Elasticsearch and Kibana integration skills for agents: search, index management, observability and security analytics
- [HumanizerAI - AI Detection and Humanization Skills Setup](/hermes/skills/catalog/humanizerai-agent-skills-setup) - humanizerai/agent-skills, 7,334 combined, 7 listings, 58 stars, MIT, Text humanizing and AI-detection workflows, including a humanizer umbrella skill at 4,149 installs
- [MedSci Skills - Medical Research Agent Skills Setup](/hermes/skills/catalog/medsci-skills-setup) - aperivue/medsci-skills, 6,888 combined, 62 listings, 397 stars, MIT, Clinical research skills: reporting-guideline audits, meta-analysis, statistics, figures, reference verification and de-identification
- [Open UX Tools - SAP Fiori Agent Skills Setup](/hermes/skills/catalog/sap-open-ux-tools-setup) - sap/open-ux-tools, 5,591 combined, 15 listings, 161 stars, Apache-2.0, SAP Fiori and open UX tooling skills: UI5 guidance, design review and coding-agent plugin packaging
- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup) - automattic/agent-skills, 5,344 combined, 13 listings, 211 stars, no LICENSE file (archived), WordPress development skills from Automattic: plugin and block development, WP-CLI, REST API and design system, archived after the move to WordPress/agent-skills
- [Sinch Agent Skills - Communication APIs Setup](/hermes/skills/catalog/sinch-agent-skills-setup) - sinch/skills, 5,273 combined, 28 listings, 11 stars, Apache-2.0, Sinch communications API skills: SMS, WhatsApp, RCS, voice and conversation messaging
- [MapLibre Agent Skills - Mapping Code Guidance Setup](/hermes/skills/catalog/maplibre-agent-skills-setup) - maplibre/maplibre-agent-skills, 5,179 combined, 13 listings, 165 stars, MIT, MapLibre GL mapping skills: map setup, style authoring, terrain, 3D and migration from Mapbox
- [CockroachDB Agent Skills - Operational Database Setup](/hermes/skills/catalog/cockroachdb-agent-skills-setup) - cockroachlabs/cockroachdb-skills, 4,318 combined, 34 listings, 24 stars, Apache-2.0, CockroachDB operations skills: schema design, distributed queries, backups, changefeeds and compliance benchmarks

### New - November 22, 2026 Morning Sweep (12 publisher guides)

- [Microsoft Power Platform Skills - Setup Guide](/hermes/skills/catalog/microsoft-power-platform-skills-setup) - microsoft/power-platform-skills, 19,053 combined, 96 listings, 1,169 stars, MIT, Microsoft's official plugin marketplace for GitHub Copilot and other agents: canvas, code, model, mobile and Power Pages apps plus Power Automate flows, Dataverse tables and deployment pipelines
- [Wshaddix .NET Skills - Developer Suite Setup](/hermes/skills/catalog/wshaddix-dotnet-skills-setup) - wshaddix/dotnet-skills, 13,465 combined, 96 listings, 92 stars, no LICENSE file, a .NET developer plugin with skills and specialist subagents across C#, ASP.NET Core, Blazor, EF Core, testing and cloud-native work
- [Mysten Labs Skills - Sui Move Development Setup](/hermes/skills/catalog/mystenlabs-skills-setup) - mystenlabs/skills, 12,894 combined, 33 listings, 25 stars, Apache-2.0 licence, Sui and Move development skills from Mysten Labs: object model, project layout, testing and publishing for the Sui blockchain
- [aiBTC Skills - Bitcoin, Stacks and DeFi Setup](/hermes/skills/catalog/aibtcdev-skills-setup) - aibtcdev/skills, 11,729 combined, 96 listings, 11 stars, no LICENSE file, Bitcoin, Stacks and DeFi operations converted from the aibtc MCP server: wallets, signing, sBTC, identity and x402 payments, with funds-moving caveats led up front
- [Syncfusion WinForms Skills - UI Component Suite Setup](/hermes/skills/catalog/syncfusion-winforms-skills-setup) - syncfusion/winforms-ui-components-skills, 8,354 combined, 96 listings, 3 stars, no LICENSE file, one skill per Syncfusion WinForms control family with official APIs, per-control references, code examples and Win 11 theming guidance
- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup) - nextstage-brasil/skills, 7,843 combined, 96 listings, 0 stars, Apache-2.0 licence, agent-agnostic spec-driven development, GitLab integration, code quality, testing and brownfield onboarding with AGENTS.md session boot
- [Agents Inc Skills - Atomic Skills Marketplace Setup](/hermes/skills/catalog/agents-inc-skills-setup) - agents-inc/skills, 6,735 combined, 96 listings, 27 stars, MIT licence, 230+ atomic skills that feed an agent composition framework compiling specialised subagents for Claude Code
- [CNKI Skills - Academic Search, Download & Zotero Setup](/hermes/skills/catalog/cookjohn-cnki-skills-setup) - cookjohn/cnki-skills, 6,254 combined, 10 listings, 1,092 stars, no LICENSE file, CNKI academic search, journal browsing and PDF download with Zotero export, driven through the Chrome DevTools MCP
- [Scientific Skills - Literature Search Suite Setup](/hermes/skills/catalog/yorkeccak-scientific-skills-setup) - yorkeccak/scientific-skills, 5,059 combined, 13 listings, 64 stars, MIT licence, natural-language literature search over PubMed, arXiv, ChEMBL, DrugBank, bioRxiv, medRxiv and clinical trials, with no API parameters to parse
- [Apifox CLI Skills - API Design and Test Automation Setup](/hermes/skills/catalog/apifox-cli-skills-setup) - apifox/apifox-cli-skills, 4,654 combined, 8 listings, 20 stars, no LICENSE file, Apifox API project management, test scenarios, imports and exports and branch collaboration through the Apifox CLI
- [DefiLlama Skills - DeFi Analytics Setup](/hermes/skills/catalog/defillama-skills-setup) - defillama/defillama-skills, 4,476 combined, 11 listings, 38 stars, no LICENSE file, DeFi analytics over the DefiLlama MCP: yield strategies, protocol deep dives, chain coverage, flows and risk assessment
- [NocoBase Skills - No-Code Platform Suite Setup](/hermes/skills/catalog/nocobase-skills-setup) - nocobase/skills, 3,991 combined, 26 listings, 54 stars, no LICENSE file, model data, build UI, manage ACLs, workflows, plugins and environments inside a NocoBase instance, still marked draft by the publisher

### New - November 21, 2026 Evening Sweep (12 publisher guides)

- [Revnu Plugin - Go-to-Market Agent Suite Setup](/hermes/skills/catalog/revnu-plugin-setup) - revnu-app/revnu-plugin, 52,073 combined, 22 listings, 3 stars, MIT licence, a go-to-market plugin for coding agents: find buyers, run cold email and LinkedIn outreach, buy ads, and get found in Google and AI answers through GEO and AEO audit skills
- [Kanon Repo - PR & Code Review Skills Setup](/hermes/skills/catalog/kanon-repo-setup) - gjkim42/kanon-repo, 26,320 combined, 10 listings, 0 stars, no LICENSE file, a pull-request workflow suite: full review pass, API review checklist, addressing reviewer comments without derailing, and a finish-PR routine
- [Open Artifact - Agent-Native Artifacts Suite Setup](/hermes/skills/catalog/open-artifact-setup) - jimliu/open-artifact, 16,807 combined, 20 listings, 223 stars, Apache-2.0 licence, model-agnostic artifacts saved as local plain files: slides, dashboards, design systems, whiteboards, docs and motion, editable and exportable by the agent
- [Claude Marketing - Full Marketing Department Skills Setup](/hermes/skills/catalog/claude-marketing-setup) - thatrebeccarae/claude-marketing, 7,464 combined, 57 listings, 209 stars, MIT licence, a marketing department as skills: Facebook and Google Ads, Tag Manager, Looker Studio reporting, Klaviyo analysis, wasted-spend audits and copywriting frameworks
- [Boring Marketing Skills - Marketing Operator Suite Setup](/hermes/skills/catalog/boring-marketing-skills-setup) - boringmarketer/boring-marketing-skills, 6,406 combined, 32 listings, 782 stars, MIT licence, marketing operator work in one suite: competitive intel, positioning angles, audience research, AI search, Google Business Profile, direct-response copy and local client finding
- [VoiceStudio Skills - Local Voice Platform Setup](/hermes/skills/catalog/voicestudio-setup) - debpalash/voicestudio, 5,697 combined, 6 listings, 116,057 stars, AGPL-3.0 licence, agent access to an open-source local voice studio: speech generation with saved or designed voices, transcription, dubbing automation through its REST API and MCP server
- [TinyFish Cookbook - Web Agent Recipe Suite Setup](/hermes/skills/catalog/tinyfish-cookbook-setup) - tinyfish-io/tinyfish-cookbook, 4,510 combined, 26 listings, 2,334 stars, MIT licence, web-agent recipes led by the use-tinyfish entry skill, plus competitor monitoring, package comparison, self-improvement and job-market research workflows
- [EthSkills - Ethereum Knowledge Base for Agents Setup](/hermes/skills/catalog/ethskills-setup) - austintgriffith/ethskills, 3,304 combined, 26 listings, 305 stars, no LICENSE file, the missing knowledge between an agent and production Ethereum: standards, security, gas, L2s, wallets, indexing, testing and frontend UX for onchain work
- [MobileBuildMCP - iOS and macOS Build Suite Setup](/hermes/skills/catalog/mobilebuildmcp-setup) - getsentry/mobilebuildmcp, 2,777 combined, 24 listings, 6,596 stars, MIT licence, an MCP server and CLI that builds, runs and tests iOS and macOS projects from an agent, with review skills for tool contracts, runtime boundaries and snapshot fixtures
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup) - kv0906/cc-skills, 2,271 combined, 32 listings, 52 stars, no LICENSE file, a Claude Code skill collection led by a premium frontend design skill, with SVG art, Excalidraw diagrams, planning-with-files and brainstorming passes
- [SDK Generation Skills - Speakeasy Agent Suite Setup](/hermes/skills/catalog/sdk-generation-skills-setup) - speakeasy-api/sdk-generation-skills, 1,482 combined, 26 listings, 18 stars, Apache-2.0 licence, SDK generation and OpenAPI tooling: spec authoring, extracting specs from code, overlays, MCP server generation and multi-target SDK orchestration with the Speakeasy CLI
- [Handsomestwei Patent Skills - Chinese Patent Suite Setup](/hermes/skills/catalog/patent-disclosure-skill-setup) - handsomestwei/patent-disclosure-skill, 1,387 combined, 10 listings, 13,722 stars, MIT licence, a Chinese-language patent suite: patent point mining, disclosure drafting for invention, utility and design patents, patent reading and office-action replies

### New - November 21, 2026 Morning Sweep (16 publisher guides)

- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup) - open-gsd/gsd-core, 41,394 combined, 72 listings, 11,745 stars, MIT licence, a spec-driven development workflow for coding agents: discuss, plan, execute and verify phases, code review, progress tracking and a state file that keeps each milestone honest
- [LLMQuant Skills - Quantitative Finance Workflows](/hermes/skills/catalog/llmquant-skills-setup) - llmquant/skills, 9,393 combined, 18 listings, 248 stars, MIT licence, quantitative finance workflows for agents: options pricing, portfolio construction, backtesting and market data handling
- [Gate Skills - Crypto Exchange & DEX Agent Suite Setup](/hermes/skills/catalog/gate-skills-setup) - gate/gate-skills, 8,962 combined, 85 listings, 50 stars, no LICENSE file, Gate exchange and DEX skills: spot, futures and market analysis, order and account queries, info research and an MCP installer, with 5 Fail cells in the sampled verdicts
- [SciAgent Skills - Bioinformatics & Life Science Suite Setup](/hermes/skills/catalog/jaechang-hits-sciagent-skills-setup) - jaechang-hits/sciagent-skills, 7,451 combined, 96 listings, 395 stars, NOASSERTION licence field, bioinformatics and life-science research skills across biostatistics, mass spectrometry, sequencing pipelines and peer-review methodology
- [OpenRouter Skills - Model Routing and Agent Tooling](/hermes/skills/catalog/openrouter-skills-setup) - openrouterteam/skills, 7,321 combined, 19 listings, 327 stars, no LICENSE file, OpenRouter API tooling: model listing and routing, OAuth, benchmark comparisons and app scaffolding
- [Google Play CLI Skills - Android Release Automation Setup](/hermes/skills/catalog/tamtom-gplay-cli-skills-setup) - tamtom/gplay-cli-skills, 6,998 combined, 19 listings, 53 stars, MIT licence, Google Play release automation through the gplay CLI: Gradle signing and packaging, track uploads, store metadata sync and screenshot automation
- [Mobbin Skills - UI Reference Research Setup](/hermes/skills/catalog/mobbin-skills-setup) - mobbin/skills, 6,380 combined, 5 listings, 75 stars, MIT licence, UI reference research from the Mobbin screen library: pattern search, user flows and design best practices, on a paid subscription
- [User Interface Wiki - UI/UX Review Skills Setup](/hermes/skills/catalog/userinterface-wiki-setup) - raphaelsalaja/userinterface-wiki, 6,054 combined, 16 listings, 958 stars, MIT licence, a user-interface and UX rule wiki as skills: layout, motion and interaction guidance plus a design review that names what reads as machine-made
- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup) - wyattblue/auto-editor, 6,003 combined, 5 listings, 6,038 stars, Unlicense, video and audio cutting from the command line: silence and motion detection, timeline cuts, zoom effects and export settings an agent can drive
- [Kinetic Typography Skills - Animated Text for Agents](/hermes/skills/catalog/kinetic-typography-skills-setup) - iart-ai/kinetic-typography-skills, 4,944 combined, 1 listings, 34 stars, MIT licence, animated headline and lyric-video recipes across CSS, GSAP SplitText, Framer Motion and Remotion, with per-frame inspection helpers
- [BingX API Skills - Crypto Exchange Trading Setup](/hermes/skills/catalog/bingx-api-skills-setup) - bingx-api/api-ai-skills, 4,429 combined, 29 listings, 19 stars, no LICENSE file, BingX exchange API skills: market data, spot and swap trading, account queries and position work, with 3 Fail cells in the sampled verdicts
- [Namespace Agent Skills - Remote Devboxes Setup](/hermes/skills/catalog/namespacelabs-agent-skills-setup) - namespacelabs/agent-skills, 3,239 combined, 1 listings, 2 stars, Apache-2.0 licence, remote development devboxes an agent can create, start and run commands in, with the namespace CLI documented end to end
- [Cloudinary Skills - Media API for Agents](/hermes/skills/catalog/cloudinary-dev-skills-setup) - cloudinary-devs/skills, 3,094 combined, 6 listings, 13 stars, no LICENSE file, the Cloudinary media API for agents: upload, transformation, delivery and platform documentation, with MIT declared per skill file
- [Caido Skills - Interception Proxy Security Setup](/hermes/skills/catalog/caido-skills-setup) - caido/skills, 2,874 combined, 1 listings, 296 stars, MIT licence, interception-proxy workflows for authorised security testing: request capture, replay, findings documentation and a project-scoped MCP bridge
- [Canva Skills - Design Workflows for Agents](/hermes/skills/catalog/canva-sdks-skills-setup) - canva-sdks/canva-skills, 2,784 combined, 15 listings, 168 stars, Apache-2.0 licence, Canva design skills: resize one campaign across channels, edit designs, run brand checks, bulk-create from a spreadsheet and implement review feedback
- [Instagram Skills - Content and Growth Setup](/hermes/skills/catalog/sergebulaev-instagram-skills-setup) - sergebulaev/instagram-skills, 2,432 combined, 10 listings, 890 stars, MIT licence, Instagram content and growth: hook formulas, caption writing, carousel and reel planning, profile audits, with posting automation through Publora

### New - November 20, 2026 Evening Sweep (12 publisher guides)

- [Farmage OpenCode Skills - 67 AI Skills Setup Guide](/hermes/skills/catalog/farmage-opencode-skills-setup) - farmage/opencode-skills, 21,497 combined, 67 listings, 247 stars, MIT licence, an OpenCode adaptation of jeffallan Claude Skills: 67 skills plus 9 workflow commands across languages, frameworks, infrastructure, architecture and quality, each with on-demand reference files
- [Casper Marketplace - Workflow Skills Setup Guide](/hermes/skills/catalog/casper-studios-casper-marketplace-setup) - casper-studios/casper-marketplace, 10,292 combined, 54 listings, 14 stars, MPL-2.0 licence, a Claude Code marketplace of 54 indexed skills covering workspace and CRM integrations, scrapers, data analysis, PR workflows and repository upkeep, with 2 Fail cells in the sampled verdicts
- [Droid Tings - Agent Skills and Droids Setup Guide](/hermes/skills/catalog/ovachiever-droid-tings-setup) - ovachiever/droid-tings, 8,362 combined, 96 listings, 56 stars, NOASSERTION licence field, 100+ custom Droids and 300+ skills for Factory Droid: security audit, React and Next.js building, Cloudflare services, scientific writing and data tooling
- [Jorge Alves Agent Skills - Security Setup Guide](/hermes/skills/catalog/jorgealves-agent-skills-setup) - jorgealves/agent_skills, 7,669 combined, 38 listings, 2 stars, GPL-3.0 licence, compliance and security skills led by GDPR and CCPA auditing, PII sanitising, prompt-injection scanning, HIPAA guarding and license review, plus Python engineering helpers
- [Dot Claude - Claude Code Skills Setup Guide](/hermes/skills/catalog/samhvw8-dot-claude-setup) - samhvw8/dot-claude, 6,182 combined, 40 listings, 12 stars, no LICENSE file, a personal Claude Code configuration as skills: a large UI design system, planning and CLAUDE.md authoring, Next.js turborepo work, media processing and Office document generation
- [Rust Skills - Rust Engineering Skills Setup Guide](/hermes/skills/catalog/full-stack-skills-rust-skills-setup) - full-stack-skills/rust-skills, 4,893 combined, 35 listings, 16 stars, Apache-2.0 licence, Rust engineering across testing, performance, clippy style, concurrency, cargo and workspace layout, API design, unsafe and FFI, observability and Java-to-Rust migration
- [ZenStack Skills - TypeScript Database Toolkit Setup Guide](/hermes/skills/catalog/zenstackhq-skills-setup) - zenstackhq/skills, 4,685 combined, 9 listings, 3 stars, MIT licence, nine skills for ZenStack on top of Prisma: ZModel schema modeling, access control, querying, automatic CRUD services, migrations from Prisma or v2 and plugin development
- [Vibe Building Skills - Design and Marketing Setup Guide](/hermes/skills/catalog/sanky369-vibe-building-skills-setup) - sanky369/vibe-building-skills, 4,518 combined, 40 listings, 39 stars, MIT licence, design, brand and marketing skills for SaaS builders: social graphics, direct-response copy, typography and colour systems, product video and brand assets
- [CC Polymath - Atomic Skills Discovery Setup Guide](/hermes/skills/catalog/rand-cc-polymath-setup) - rand/cc-polymath, 4,294 combined, 46 listings, 193 stars, MIT licence, an atomic-skill index for Claude Code where 46 small discovery skills route an agent to deeper references, led by anti-slop design plus frontend, research, maths and database gateways
- [Sumi - UX/UI Design Intelligence Skills Setup Guide](/hermes/skills/catalog/phazurlabs-sumi-setup) - phazurlabs/sumi, 4,030 combined, 47 listings, 59 stars, Apache-2.0 licence, Sumi design intelligence: desktop app design, cognitive psychology for UX, component patterns, Figma workflows, design tokens, typography pairing and an anti-slop engine
- [Hanoi Rainbow - Spec-Driven Engineering Skills Setup Guide](/hermes/skills/catalog/dauquangthanh-hanoi-rainbow-setup) - dauquangthanh/hanoi-rainbow, 3,004 combined, 41 listings, 18 stars, MIT licence, enterprise engineering workflows: frontend UI and design review, Keycloak administration, cloud platforms, and migration analysers for COBOL, RPG, PL/I and JCL estates
- [WebPerf Snippets - Web Performance Skills Setup Guide](/hermes/skills/catalog/nucliweb-webperf-snippets-setup) - nucliweb/webperf-snippets, 1,654 combined, 6 listings, 1,457 stars, MIT licence, tested JavaScript snippets an agent runs to measure Core Web Vitals, loading, media, interaction and resource-hint performance, with 5 Fail cells in the sampled verdicts

### New - November 20, 2026 Morning Sweep (11 publisher guides)

- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup) - aladicf/better-web-ui, 21,408 combined, 33 listings, 53 stars, NOASSERTION licence field, 33 web UI skills that give coding agents design judgment for hierarchy, colour, motion and review across React, Next.js, Vue, Svelte, Astro and plain HTML
- [BAMA - Build Any Mac App - Setup Guide](/hermes/skills/catalog/bama-setup) - daveebbelaar/bama, 20,910 combined, 21 listings, 1,917 stars, MIT licence, 21 skills that take a native macOS app from idea to the Dock with Swift and SwiftUI, including a rebuild-a-reference-app pipeline with screenshot verification
- [Newsjack Skills - Setup Guide](/hermes/skills/catalog/newsjack-setup) - elvisun/newsjack, 16,097 combined, 34 listings, 1,702 stars, MIT licence, open PR skills plus a CLI covering newsjacking detection, angles and pitches, positioning and PR calendar, and getting facts into AI answers
- [Canghe Skills - AI Content Generation Suite Setup](/hermes/skills/catalog/canghe-skills-setup) - freestylefly/canghe-skills, 15,620 combined, 30 listings, 474 stars, no LICENSE file (README states MIT), Chinese-first content suite for image, video and comic generation, article and deck visuals, and publishing to WeChat, Xiaohongshu, Douyin and X
- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup) - dhruvjainin/absolute, 15,314 combined, 96 listings, 225 stars, MIT licence, 11 skills forming a development workflow engine: setup interview, a daily think-spec-plan-build-polish-document loop and a five-skill engineering health family
- [Full Stack Recipes - Full-Stack Web & AI App Setup Guide](/hermes/skills/catalog/fullstackrecipes-setup) - andrelandgraf/fullstackrecipes, 13,242 combined, 77 listings, 23 stars, no LICENSE file, a Shadcn registry of atomic full-stack recipes over Next.js, AI SDK v6, Drizzle, Bun and Neon, each with a Markdown twin an agent can fetch
- [Hairline Skills - Isometric Line Figure Setup](/hermes/skills/catalog/hairline-setup) - lucasmarkes/hairline, 11,471 combined, 2 listings, 4,034 stars, MIT licence, 33 isometric line figures that answer the pointer for React and any DOM, plus two skills that create a figure from an idea or rebuild an SVG as one
- [Transilience Community Tools - Security Skills Setup](/hermes/skills/catalog/communitytools-setup) - transilienceai/communitytools, 10,809 combined, 75 listings, 630 stars, MIT licence, Claude Code security testing suite covering recon to reporting with OWASP Top 10 and LLM Top 10 coverage, CVSS 4.0 reports and 160+ reference files, for authorised work only
- [OpenFang Skills - Agent Operating System Setup Guide](/hermes/skills/catalog/openfang-setup) - rightnow-ai/openfang, 9,482 combined, 70 listings, 18,270 stars, Apache-2.0 metadata, repo ships both Apache-2.0 and MIT, 60 bundled domain skills and autonomous Hands compiled into a Rust agent operating system, readable as SKILL.md and compatible with ClawHub
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup) - simota/agent-skills, 8,385 combined, 95 listings, 102 stars, MIT licence, 90 specialist agents with Nexus hub-spoke routing, 49 Recipes and 11 Skill Packs for Claude Code, Codex CLI and Antigravity CLI
- [Accessibility Agents - WCAG 2.2 AA Review Suite Setup](/hermes/skills/catalog/community-access-accessibility-setup) - community-access/accessibility-agents, 7,868 combined, 96 listings, 451 stars, MIT licence, WCAG 2.2 AA enforcement for agentic coding: six entry skills dispatching 113 total skills across web, document and markdown review, plus scanners and an edit gate
### New - November 23, 2026 Evening Sweep (14 publisher guides)

- [Three.js Skills (Cesartevisual) - 3D Web Suite Setup](/hermes/skills/catalog/threejs-cesartevisual-setup) - cesartevisual/threejs-skills, 18,597 combined, 24 listings, 28 stars, MIT licence, 24 Three.js skills for agents covering scene hierarchy, lighting, materials, shaders, animation, physics, asset loading, R3F, WebGPU, testing and delivery, with every sampled verdict passing
- [Philtz JP Skills - Japanese Business Dev Suite Setup](/hermes/skills/catalog/philtzjp-skills-setup) - philtzjp/skills, 12,225 combined, 23 listings, 2 stars, MIT licence, a Japanese-language canon of engineering and business skills used inside one organisation: API design, database and data migration work, analytics, testing and specification writing
- [AI Design Skills - Agentic Product Design Suite Setup](/hermes/skills/catalog/owl-listener-ai-design-setup) - owl-listener/ai-design-skills, 10,890 combined, 44 listings, 212 stars, MIT licence, design skills for AI products: system-prompt structure, guardrail design, constraint specification, generative UI and conversation patterns
- [Skill MCP Claude - Frontend Skills and Manager Setup](/hermes/skills/catalog/skill-mcp-claude-setup) - bbeierle12/skill-mcp-claude, 7,637 combined, 77 listings, 9 stars, MIT licence, a Flask interface for managing Claude MCP skills whose indexed listings are frontend and animation skill files: GSAP, scroll-driven motion, shader effects and D3 visualisation
- [Qinyan Academic Skills - Research Library Setup](/hermes/skills/catalog/qinyan-academic-setup) - leonchaox/qinyan-academic-skills, 7,528 combined, 96 listings, 1,065 stars, MIT licence, a multilingual academic research library: literature discovery, scientific writing, grant proposals, bioinformatics, drug discovery and clinical research
- [Meitu Skills - AI Image and Video Suite Setup](/hermes/skills/catalog/meitu-skills-setup) - meitu/meitu-skills, 7,200 combined, 56 listings, 37 stars, MIT licence, Meitu's hosted AI media capabilities for agents: beauty retouching, ID photos, poster generation and image editing through the Meitu account API
- [PlayCanvas Skills - 3D Web Engine Setup](/hermes/skills/catalog/playcanvas-skills-setup) - playcanvas/skills, 6,550 combined, 18 listings, 43 stars, MIT licence, reusable skills for agents working on PlayCanvas projects: GLB inspection, app building, engine conventions and game state
- [WeChat Pay Skills - Chinese Payments Setup](/hermes/skills/catalog/wechatpay-skills-setup) - wechatpay-apiv3/wechatpay-skills, 6,262 combined, 7 listings, 379 stars, MIT licence, WeChat Pay integration skills covering payment and product APIs, signature and key handling, idempotency and a pre-launch review of a payment module
- [OpenAI Plugins - Codex Plugin Examples Setup](/hermes/skills/catalog/openai-plugins-setup) - openai/plugins, 6,211 combined, 52 listings, 8,294 stars, no LICENSE file, OpenAI's own plugin examples repository for Codex and other agent hosts, indexed as individual plugin reading and debugging skills
- [Agentara Skills - AI Builder Skill Suite Setup](/hermes/skills/catalog/agentara-skills-setup) - agentara/skills, 5,666 combined, 24 listings, 635 stars, MIT licence, original engineering and builder skills led by feature development loops, code review against Google's engineering practices, small-PR splitting and review-feedback handling
- [Yuyile Skills - AI Content Creator Skill Suite Setup](/hermes/skills/catalog/ttfake92-skills-setup) - ttfake92-lab/skills, 5,022 combined, 13 listings, 341 stars, no LICENSE file, AI content creator skills for prompts, images and short video, with the README stating MIT while no licence file ships
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup) - robsonrung/rar-skills, 4,834 combined, 96 listings, 2 stars, MIT licence, a lifecycle skill library for agents: brainstorm, interview, PRD, task split, implement and review with design and security gates plus architecture lenses
- [Tuist Agent Skills - Xcode Project Generation Suite Setup](/hermes/skills/catalog/tuist-agent-skills-setup) - tuist/agent-skills, 4,495 combined, 12 listings, 35 stars, MIT licence, Tuist skills for Swift projects: generating projects from manifests, migrating from Xcode projects, module and cache work and debugging generated projects
- [Supermemory Skills - Agent Memory API Suite Setup](/hermes/skills/catalog/supermemory-skills-setup) - supermemoryai/skills, 4,422 combined, 3 listings, 117 stars, no LICENSE file, agent memory skills over the Supermemory API plus a CLI and an SVG animation skill, sourced from the package README because the repository ships no root README

### New - November 27, 2026 Morning Sweep (12 publisher guides)

- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup) - claude-office-skills/skills, 577,292 combined, 96 listings, 597 stars, MIT licence, ninety-six office-work skills for agents: slides (HTML and PowerPoint), Excel automation, PDF extraction and OCR, Word and spreadsheet manipulation, resumes, contracts, proposals, invoices and 39 Office MCP tools
- [Expo Skills - React Native App Development Suite](/hermes/skills/catalog/expo-skills-setup) - expo/skills, 1,227,285 combined, 41 listings, 4,248 stars, MIT licence, the official Expo suite for React Native work: development clients, native UI on SwiftUI and Jetpack Compose, Expo Router and API routes, data fetching, EAS builds, updates, hosting and SDK upgrades
- [Turso Skills - SQLite-Compatible Database Engineering](/hermes/skills/catalog/turso-setup) - tursodatabase/turso, 13,432 combined, 14 listings, 25,383 stars, MIT licence, engineering skills from the Turso team for its SQLite-compatible database: correctness rules, the storage format and B-tree internals, MVCC and transaction handling, async IO, written for agents contributing to the engine
- [Lemo OpusCar - Film Style Toolbox for Coding Agents](/hermes/skills/catalog/lemo-opuscar-setup) - lemomo-ai/lemo-opuscar, 5,901 combined, 1 listings, 21,810 stars, NOASSERTION licence field, ninety-nine film styles written as code for coding agents, each a self-contained scene the agent can adapt, plus a template for adding your own
- [Logo Design Skill - Brand Mark Generation Framework](/hermes/skills/catalog/logo-design-skill-setup) - kaankiziltug/logo-design-skill, 3,877 combined, 1 listings, 7,915 stars, MIT licence, an end-to-end logo workflow for agents: discovery and brief, concept generation, mark selection, vector construction and usage rules
- [iart JavaScript Animation Skills - Code-Drawn Motion](/hermes/skills/catalog/iart-javascript-animation-skills-setup) - iart-ai/javascript-animation-skills, 3,557 combined, 2 listings, 85 stars, MIT licence, code-drawn animation for agents: every frame rendered in JavaScript with no image assets or API keys, and a soundtrack skill synthesising the audio in the same page
- [Elite Long-Term Memory - WAL Protocol Agent Memory](/hermes/skills/catalog/elite-longterm-memory-setup) - nextfrontierbuilds/elite-longterm-memory, 2,396 combined, 1 listings, 16 stars, no LICENSE file, an agent memory package built on a write-ahead log, vector search, git-notes and cloud backup, shipped as one skill that wires the memory layers together
- [GPT Researcher - Autonomous Deep Research Agent Setup](/hermes/skills/catalog/gpt-researcher-setup) - assafelovic/gpt-researcher, 2,219 combined, 1 listings, 30,955 stars, Apache-2.0 licence, the Claude-facing skill for the open-source research agent that plans research questions, runs retrieval and summarisation agents, filters context and publishes a cited report
- [Codely Agent Harness - Spec and Commit Workflow Skills](/hermes/skills/catalog/codelytv-agent-harness-setup) - codelytv/agent-harness, 2,000 combined, 35 listings, 349 stars, no LICENSE file, Codely's harness skills and hooks: plan phases, spec creation from code, documentation generators, conventional commits and a deterministic rule builder
- [Lightpanda Agent Skill - Headless Browser for Agents](/hermes/skills/catalog/lightpanda-agent-skill-setup) - lightpanda-io/agent-skill, 1,768 combined, 2 listings, 121 stars, Apache-2.0 licence, Lightpanda's headless browser for agents as a skill: navigation, extraction and programmable page actions without a full Chromium footprint
- [BrowserOS - Agent-First Browser Setup](/hermes/skills/catalog/browseros-setup) - browseros-ai/browseros, 1,384 combined, 6 listings, 14,515 stars, AGPL-3.0 licence, an agent-first browser: the neo skill drives a real browser with per-agent tab groups and a hand-off to the human at login walls, plus smaller internal and docs skills
- [Alibaba Skill-Up - Skill Evaluation and Evolution](/hermes/skills/catalog/alibaba-skill-up-setup) - alibaba/skill-up, 1,374 combined, 3 listings, 1,526 stars, Apache-2.0 licence, Alibaba's skill evaluation and evolution toolkit: benchmark a skill against its environment, score the result and iterate on the skill with evidence

### New - November 27, 2026 Evening Sweep (11 publisher guides)

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup) - anthropics/skills, 4,017,603 combined, 21 listings, 201,604 stars, no LICENSE file, Anthropic's own Agent Skills repository: document skills for docx, pdf, pptx and xlsx plus frontend design, web app testing with Playwright, MCP server building, canvas art and a Claude API reference, installed as two Claude Code plugin sets
- [K-Dense Scientific Agent Skills - Setup Guide](/hermes/skills/catalog/k-dense-scientific-setup) - k-dense-ai/scientific-agent-skills, 221,587 combined, 96 listings, 58,714 stars, MIT licence, a science corpus for agents led by scientific writing, visualisation, literature review and sequencing pipelines, with 96 of the README's 177 validated skills indexed on skills.sh
- [NVIDIA Skills - Physical AI and Robotics Agent Suite](/hermes/skills/catalog/nvidia-skills-setup) - nvidia/skills, 192,633 combined, 95 listings, 4,181 stars, Apache-2.0 licence, NVIDIA's agent skills for physical AI, robotics, simulation, CUDA acceleration and RAG blueprints, with 501 skill directories in the tree and 95 indexed on skills.sh
- [Samber CC Skills - Marketing & Engineering Suite Setup](/hermes/skills/catalog/samber-cc-skills-setup) - samber/cc-skills, 115,208 combined, 21 listings, 332 stars, MIT licence, 21 standalone skills covering copywriting hooks and tone of voice, frontend design clean-up, deep research and PromQL, with every sampled verdict passing or warning without a failure
- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup) - onewave-ai/claude-skills, 52,020 combined, 96 listings, 449 stars, MIT licence, OneWave AI's production collection led by a landing-page copywriter and code review, spanning sales, marketing, design, engineering and agent architecture, with 96 of the README's 200+ skills indexed
- [Fireworks Tech Graph - Technical Diagram Generation Skill](/hermes/skills/catalog/fireworks-tech-graph-setup) - yizhiyanhua-ai/fireworks-tech-graph, 18,556 combined, 1 listings, 12,086 stars, MIT licence, geometry-safe SVG, PNG and SVG-to-GIF technical diagrams generated from a plain-language description, with 12 visual styles and 14 diagram types in English or Chinese
- [Build With Claude - Claude Skills and Plugins Discovery Hub](/hermes/skills/catalog/buildwithclaude-setup) - davepoon/buildwithclaude, 15,215 combined, 96 listings, 3,807 stars, MIT licence, a 96-listing discovery hub for Claude skills, agents, commands, hooks, plugins and marketplace collections, every listing between 124 and 884 installs
- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup) - leonxlnx/earshot, 7,003 combined, 2 listings, 5,952 stars, MIT licence, sound effects for coding agents rendered in code from a 922-design catalogue, CPU-only with no audio model, shipped as a CLI, a Python package, an MCP server and a Claude Code plugin
- [Reanimate Skills - Animation Reverse Engineering Suite](/hermes/skills/catalog/reanimate-skills-setup) - niazmorshed2007/reanimate, 4,117 combined, 2 listings, 2,700 stars, MIT licence, reverse-engineers an animation frame by frame, then proves the copy moves the same way, with a companion motion-clone listing
- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup) - agamm/claude-code-owasp, 2,911 combined, 1 listings, 463 stars, MIT licence, OWASP Top 10:2025 and ASVS 5.0 review rules for coding agents plus agentic AI security and 20+ language-specific quirks, with every sampled verdict passing
- [ScraperAPI Skills - Web Scraping and Proxy Suite](/hermes/skills/catalog/scraperapi-skills-setup) - scraperapi/scraperapi-skills, 2,463 combined, 23 listings, 10 stars, MIT licence, ScraperAPI's vendor skill set for its billed proxy and scraping service, covering onboarding, the MCP server, search and SEO audit workflows

### New - November 28, 2026 Morning Sweep (14 publisher guides)

- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup) - rohitg00/awesome-claude-code-toolkit, 8,026 combined, 39 listings, 2,878 stars, Apache-2.0 licence, a 39-skill slice of a larger Claude Code toolkit: language and framework playbooks (React, Next.js, Python, Go, Rust, TypeScript), database and Redis patterns, security hardening, CI/CD, observability, MCP development and prompt engineering
- [Civitai Skills - Open Source Platform Dev Workflows](/hermes/skills/catalog/civitai-skills-setup) - civitai/civitai, 5,104 combined, 56 listings, 7,332 stars, Apache-2.0 licence, the skills inside the Civitai platform repository: add-generation-support, prompt enhancement, ecosystem integration, trainer models, Postgres query work, moderation actions and Retool dashboards for the open-source model-sharing site
- [Linear CLI Skills - Linear.app Agent Skills Suite](/hermes/skills/catalog/linear-cli-skills-setup) - nesszer/linear-cli, 5,087 combined, 38 listings, 138 stars, MIT licence, agent skills for the nesszer Linear CLI written in Rust: create, list, search and triage issues and projects, manage teams and workflows, upload attachments and query documentation from a terminal
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup) - stablyai/agent-slack, 5,053 combined, 1 listing, 589 stars, MIT licence, a Slack automation CLI built for agents: read and post messages, manage channels, search history and drive Slack workflows without a browser session
- [SFCC B2C Developer Tooling - Setup Guide](/hermes/skills/catalog/sfcc-b2c-dev-tooling-setup) - salesforcecommercecloud/b2c-developer-tooling, 3,669 combined, 89 listings, 58 stars, Apache-2.0 licence, Salesforce's official B2C Commerce developer stack: the b2c CLI, VS Code extension, b2c-dx MCP server and agent skills covering SLAS auth patterns, WebDAV code deployment, eCDN, storefront Next.js and cartridge work
- [Vercel Emulate - API Emulators Setup Guide](/hermes/skills/catalog/vercel-emulate-setup) - vercel-labs/emulate, 3,558 combined, 17 listings, 2,113 stars, Apache-2.0 licence, Vercel Labs API emulators for local dev, CI and sandboxes: per-service skills and an on-demand emulator command for the fifteen services the tool ships
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup) - cosmix/loom, 2,526 combined, 90 listings, 66 stars, MIT licence, the skill set behind a Rust-based orchestrator that runs a swarm of Claude Code agents: planning, brainstorming, pressure-testing and review skills alongside infrastructure and data playbooks
- [Ecommerce Skill Catalog - Marketplace Scraper Skills](/hermes/skills/catalog/ecommerce-skill-catalog-setup) - sam6dvpte34/ecommerce-skill, 2,489 combined, 96 listings, 8 stars, no LICENSE file, an independent ecommerce skill catalog for browser-based agents: marketplace search and product scraping patterns, store operations and product research across the major platforms
- [Power BI Agentic Development - Skills and Agents Suite](/hermes/skills/catalog/power-bi-agentic-dev-setup) - data-goblin/power-bi-agentic-development, 2,395 combined, 38 listings, 1,115 stars, GPL-3.0 licence, Power BI skills and subagents for coding agents: PBIP and PBIR report authoring, TMDL and DAX validation hooks, Deneb visual review, semantic model auditing and Fabric capacity work
- [Terminal Skills - Open-Source Agent Skills Library](/hermes/skills/catalog/terminalskills-setup) - terminalskills/skills, 2,237 combined, 35 listings, 218 stars, Apache-2.0 licence, a broad SKILL.md library whose tree carries 1,146 skill directories against 35 indexed listings: 3D and render tooling, DaVinci Resolve, Instagram marketing, API testing, proxies and infrastructure
- [MayStudios Claude Skills - UE5, llama.cpp and OpenCode](/hermes/skills/catalog/maystudios-unreal-skills-setup) - maystudios/claude-skills, 1,996 combined, 22 listings, 32 stars, MIT licence, production Claude Code skills for Unreal Engine 5 work, llama.cpp model handling and OpenCode CLI integration, plus media and analysis helpers
- [Shopify Hydrogen Skills - Weaverse Storefront Agent Skills](/hermes/skills/catalog/shopify-hydrogen-skills-setup) - weaverse/shopify-hydrogen-skills, 1,754 combined, 14 listings, 98 stars, no LICENSE file, Weaverse's agent skills for Shopify Hydrogen storefronts: project setup, Hydrogen upgrades, theme updates, analytics tracking and cookbook recipes for headless commerce builds
- [GrowthBook Skills - Feature Flagging and Experimentation](/hermes/skills/catalog/growthbook-skills-setup) - growthbook/skills, 1,302 combined, 28 listings, 31 stars, MIT licence, GrowthBook's official agent skills: setup, feature flags, experiments, analytics, flag monitoring and flag cleanup for the open-source experimentation platform
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup) - chaiwithjai/davinci-resolve-claude-skills, 1,497 combined, 11 listings, 38 stars, MIT licence, Claude Code skills for DaVinci Resolve: scripting, Fusion and color pages, titles and lower thirds, social edits and an MCP bridge, built against the Resolve 20 documentation
### New - November 28, 2026 Evening Sweep (14 publisher guides)

- [SecSkills - Offensive and Defensive Security Skills](/hermes/skills/catalog/secskills-setup) - trilwu/secskills, 8,579 combined, 92 listings, 210 stars, MIT licence, SecSkills is a security skill suite for Claude Code that encodes the judgment working professionals bring to a job rather than wrapping another scanner.
- [Factorial Code Skills - Setup Guide](/hermes/skills/catalog/factorial-code-skills-setup) - factorialco/factorial-code-skills, 6,216 combined, 15 listings, 1 star, MIT licence, Factorial Code is Factorial's build-on platform for its HR product: developers create processes, modules, forms and integrations that run inside Factorial.
- [Keboola AI Kit - Setup Guide](/hermes/skills/catalog/keboola-ai-kit-setup) - keboola/ai-kit, 5,736 combined, 32 listings, 17 stars, MIT licence, Keboola AI Kit (repository keboola/ai-kit, published to the Claude Code plugin marketplace as keboola/claude-kit) is Keboola's central prompt and agent library for building on the Keboola Connection platform.
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup) - crawlora-org/crawlora-skills, 4,199 combined, 96 listings, 1 star, MIT licence, Crawlora Agent Skills is a repository of ready-to-install Agent Skills that teach any coding agent (Claude Code, Codex, Cursor, Copilot) how to fetch structured public web data through the Crawlora REST API, getting clean JSON instead of HTML to parse.
- [ABAP Skills - Agent Skills for SAP ABAP Developers](/hermes/skills/catalog/abap-skills-setup) - likweitan/abap-skills, 4,125 combined, 19 listings, 85 stars, MIT licence, ABAP Skills is an open-source collection of agent skills for SAP ABAP development, published as a single MIT-licensed repository and indexed on skills.sh.
- [DingTalk Workspace CLI - Setup Guide](/hermes/skills/catalog/dingtalk-workspace-cli-setup) - dingtalk-real-ai/dingtalk-workspace-cli, 3,840 combined, 32 listings, 4,200 stars, Apache-2.0 licence, DingTalk Workspace CLI (dws) is the officially open-sourced cross-platform command-line tool from DingTalk, published under the dingtalk-real-ai organization.
- [HCLS Agent Skills - Healthcare and Life Sciences Suite](/hermes/skills/catalog/awslabs-hcls-agent-skills-setup) - awslabs/hcls-agent-skills, 3,654 combined, 43 listings, 79 stars, MIT-0 licence, The HCLS Agent Skills suite is an AWS Labs collection of 43 healthcare and life sciences agent skills published under the Agent Skills open standard and indexed on skills.sh.
- [KIVA Agent Skills - KIVACORE Platform Skill Library](/hermes/skills/catalog/kivacore-agent-skills-setup) - kivacore/agent-skills, 3,080 combined, 55 listings, 13 stars, no LICENSE file, KIVA Agent Skills is a library of instructions and reference materials for AI agents and developers working with the KIVACORE platform, which the repository and the skills.sh index now describe as the Docyrus ecosystem.
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup) - ngrok/skills, 2,580 combined, 10 listings, 23 stars, MIT licence, ngrok publishes its official agent skills as a single repository that works as a standalone skill pack and as a plugin for Claude Code, Cursor, ChatGPT and Codex.
- [Secure Claude Skills - Defense-in-Depth Security Skills](/hermes/skills/catalog/secure-claude-skills-setup) - harperaa/secure-claude-skills, 2,395 combined, 12 listings, 19 stars, MIT licence, Secure Claude Skills is a collection of specialized security skills that implement enterprise-grade security controls for Next.js applications using Clerk authentication and Convex database.
- [Robotics Agent Skills - Production-Grade ROS1/ROS2 Skills](/hermes/skills/catalog/robotics-agent-skills-setup) - arpitg1304/robotics-agent-skills, 2,306 combined, 19 listings, 409 stars, Apache-2.0 licence, Robotics Agent Skills is a production robotics knowledge layer for AI coding agents: 17 SKILL.md files plus a closed-loop development harness, published as a single Apache-2.0 repository and indexed on skills.sh.
- [Open Medical Skills - Physician-Reviewed Medical AI Skills](/hermes/skills/catalog/open-medical-skills-setup) - open-medica/open-medical-skills, 1,970 combined, 49 listings, 37 stars, MIT licence, Open Medical Skills (OMS) is a curated marketplace of physician-reviewed medical AI skills and plugins, compiled and maintained by physicians for the healthcare industry.
- [Confluent Agent Skills - Kafka and Flink Skill Suite](/hermes/skills/catalog/confluent-agent-skills-setup) - confluentinc/agent-skills, 1,608 combined, 12 listings, 67 stars, Apache-2.0 licence, Confluent Agent Skills is Confluent's official skill library for building data streaming applications and pipelines on Apache Kafka, Flink, Confluent Cloud and WarpStream.
- [Life Sciences Marketplace - Claude Code Skills](/hermes/skills/catalog/anthropics-life-sciences-setup) - anthropics/life-sciences, 1,271 combined, 8 listings, 660 stars, no LICENSE file, The Life Sciences Marketplace is Anthropic's Claude Code marketplace for life sciences research, built for the Claude for Life Sciences launch and hosted in the anthropics/life-sciences repository.

### New - November 29, 2026 Morning Sweep (15 publisher guides)

- [dotnet-agent-kit - .NET 10 and C# 14 Agent Skills](/hermes/skills/catalog/dotnet-agent-kit-setup) - codewithmukesh/dotnet-agent-kit, 201,634 combined, 65 listings, 853 stars, MIT licence, dotnet-agent-kit is a .NET 10 and C# 14 skill suite for coding agents: skill directories covering clean architecture, domain-driven design, vertical slices, EF Core, minimal APIs, resilience, observability and CI/CD for ASP.NET Core backends.
- [UX Pilot Frontend Design Skill - Design UI Before Code](/hermes/skills/catalog/uxpilot-frontend-design-setup) - uxpilot-ai/frontend-design-skill, 96,621 combined, 1 listings, 194 stars, Apache-2.0 licence, The UX Pilot frontend design skill designs UI screens on a UX Pilot canvas before an agent builds them: it reads the project, writes a brief, sends it to UX Pilot, then implements the chosen screens with the project own components and tokens.
- [Seedance 2.0 API - AI Video Generation Skill Setup](/hermes/skills/catalog/seedance2-api-setup) - hexiaochun/seedance2-api, 11,992 combined, 3 listings, 3 stars, no LICENSE file, seedance2-api is a third-party skill that wraps the xskill.ai Seedance 2.0 video generation API, with a storyboard prompt pipeline, a Python client fallback when no MCP server is present, and a marketplace-publishing helper.
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup) - clhbid/agent-context, 8,372 combined, 10 listings, 0 stars, no LICENSE file, Agent Context is a ten-skill set for clhbid repositories: issue tracking from email, AFK loops, cycle reviews, pull request opening, review walkthroughs, house rules, Outlook email and lean writing.
- [Vercel Labs UI SDK - Agent UI Behavior Library](/hermes/skills/catalog/vercel-labs-ui-setup) - vercel-labs/ui, 8,106 combined, 1 listings, 7953 stars, Apache-2.0 licence, The Vercel Labs UI SDK ships one ui-sdk skill inside a large repository of framework behavior references, teaching agents to build and drive interfaces with the @ui-sdk package across React, Vue, Svelte and Solid.
- [Vercel Workflow SDK Skills - Durable Workflows Setup](/hermes/skills/catalog/vercel-workflow-setup) - vercel/workflow, 6,399 combined, 6 listings, 2546 stars, Apache-2.0 licence, Vercel Workflow SDK skills cover durable TypeScript workflows and AI agents: project scaffolding, migrations from earlier SDK versions and from the World SDK, and the project own web contributor guidelines.
- [Next.js Eval Skills - Pass Rate Suite Setup](/hermes/skills/catalog/wsimmonds-nextjs-skills-setup) - wsimmonds/claude-nextjs-skills, 4,817 combined, 9 listings, 116 stars, MIT licence, Next.js eval skills from wsimmonds: App Router skills covering server and client components, cookie patterns, search params with Suspense, dynamic routes and verified Next.js documentation lookups, built to lift pass rates on the Next.js evals.
- [difit - Local Diff Viewer and Review Skills](/hermes/skills/catalog/difit-diff-review-setup) - yoshiko-pg/difit, 4,428 combined, 2 listings, 3364 stars, MIT licence, difit is a local diff viewer that serves Git commit diffs in the browser with review comments, published with difit and difit-review skills plus Claude Code and Codex plugin mirrors.
- [Seedance 2.0 Prompt Skills - Video Generation Prompts](/hermes/skills/catalog/seedance2-skill-setup) - dexhunter/seedance2-skill, 3,734 combined, 2 listings, 4600 stars, MIT licence, The Seedance 2.0 prompt skill turns a shot idea into a structured video prompt for ByteDance Seedance 2.0, in English and Chinese, with an at-reference system for uploaded assets and a table of input limits.
- [UI Designer Skill - Ship-Ready Frontend Interfaces Setup](/hermes/skills/catalog/ui-designer-skill-setup) - daniel-dan-conrad/ui-designer-skill, 3,679 combined, 1 listings, 0 stars, no LICENSE file, UI Designer is a single skill that designs and builds ship-ready frontend interfaces, with bundled Python scripts that fetch reference imagery and format the output.
- [OpenZeppelin Skills - Secure Smart Contract Development](/hermes/skills/catalog/openzeppelin-skills-setup) - openzeppelin/openzeppelin-skills, 3,582 combined, 12 listings, 226 stars, AGPL-3.0 licence, OpenZeppelin Skills cover secure smart contract development across Solidity, Stellar, Stylus, Cairo and Sui: contract setup, development, upgrades and a Defender-to-CRE migration.
- [leanrea - Reverse Engineering with Plain CLI Tools](/hermes/skills/catalog/leanrea-setup) - aicodeking/leanrea, 3,569 combined, 1 listings, 4558 stars, MIT licence, leanrea is a compact reverse-engineering skill that uses plain CLI tools instead of an MCP server, shipped with an in-tree benchmark harness and results that the reader can re-run.
- [Vercel Agent Eval - Frontend Design and React Skills](/hermes/skills/catalog/vercel-agent-eval-setup) - vercel-labs/agent-eval, 3,261 combined, 3 listings, 284 stars, no LICENSE file, Vercel agent-eval is an evaluation harness for testing coding agents against a framework, and its three indexed skills carry frontend design, web design guideline and React best practice guidance.
- [unslop-ui - De-AI Interface Copy and Chart Cleaner](/hermes/skills/catalog/unslop-ui-setup) - felipebasurto/unslop-ui, 2,924 combined, 1 listings, 956 stars, MIT licence, unslop-ui strips AI tells from interface copy, charts and dashboards: eyebrows, numbering, botsplaining, decorative icons, badges and status dots, with opt-in surface rules.
- [Core Data Agent Skill - Expert Core Data Guidance Setup](/hermes/skills/catalog/core-data-agent-skill-setup) - avdlee/core-data-agent-skill, 2,596 combined, 1 listings, 323 stars, MIT licence, Core Data Agent Skill gives agents Apple Core Data expertise: data modelling, fetch requests, performance tuning and common persistence patterns for iOS and macOS apps.

### New - November 29, 2026 Evening Sweep (16 publisher guides)

- [Design with Intent - Experience Design Suite Setup](/hermes/skills/catalog/intent-skill-setup) - ghaida/intent, 63,984 combined, 23 listings, 282 stars, CC0-1.0 licence, eighteen UX and design strategy skills plus six specialist agents.
- [I Have ADHD Skill - Action-First Output Setup](/hermes/skills/catalog/i-have-adhd-setup) - ayghri/i-have-adhd, 37,077 combined, 1 listings, 63,048 stars, MIT licence, a single skill that reshapes agent output into action-first, ADHD-friendly form.
- [Sports Skills - Sports Data and Prediction Markets Setup](/hermes/skills/catalog/sports-skills-setup) - machina-sports/sports-skills, 22,500 combined, 31 listings, 275 stars, MIT licence, live scores, stats, news, and prediction-market data with zero API keys.
- [The News Skills - Agent Headline API Setup](/hermes/skills/catalog/the-news-skills-setup) - sfkislev/the-news, 17,312 combined, 1 listings, 17 stars, MIT licence, a newsstand skill that gives agents API access to current main headlines across 20 countries.
- [Claude Meta Skill - Skill Authoring Collection Setup](/hermes/skills/catalog/claude-meta-skill-setup) - yyh211/claude-meta-skill, 3,300 combined, 11 listings, 286 stars, MIT licence, a curated collection of eleven reusable Claude Code skills.
- [Shannon Skill - Autonomous AI Pentesting Setup](/hermes/skills/catalog/shannon-skills-setup) - unicodeveloper/shannon, 3,041 combined, 1 listings, 59 stars, no LICENSE file, an autonomous AI pentesting skill wrapping Keygraph Shannon.
- [NodeOps Skills - CreateOS Cloud Deployment Setup](/hermes/skills/catalog/nodeops-skills-setup) - nodeops-app/skills, 2,699 combined, 9 listings, 3 stars, no LICENSE file, a NodeOps skill suite for shipping agents, APIs, bots and MCP servers to production on CreateOS cloud, with platform migration and stablecoin payment skills.
- [Pinecone Skills - Vector Database Agent Library Setup](/hermes/skills/catalog/pinecone-skills-setup) - pinecone-io/skills, 2,480 combined, 15 listings, 17 stars, MIT licence, Pinecone's official Agent Skills library for agentic IDEs.
- [Design Plugin - Rapid UI Iteration Lab Setup](/hermes/skills/catalog/design-plugin-skills-setup) - 0xdesign/design-plugin, 2,211 combined, 1 listings, 788 stars, no LICENSE file, a Claude Code plugin for rapid UI iteration and feedback.
- [RunPod vLLM Claude Code Skill - GPU Model Serving Setup](/hermes/skills/catalog/runpod-vllm-claude-code-setup) - marks97/runpod-vllm-claude-code, 1,767 combined, 1 listings, 0 stars, MIT licence, a single skill for running HuggingFace models on RunPod via vLLM and bridging them to Claude Code.
- [Skills for Figma - Design Systems, Tokens and A11y Setup](/hermes/skills/catalog/skills-for-figma-setup) - southleft/skills-for-figma, 1,694 combined, 18 listings, 22 stars, MIT licence, agent skills for the native Figma MCP server covering tokens, components, accessibility, Slides, and FigJam.
- [ESP32 Firmware Engineer Skill - ESP-IDF Embedded Setup](/hermes/skills/catalog/esp32-firmware-skill-setup) - adamlipecz/esp32-firmware-engineer-skill, 1,566 combined, 1 listings, 14 stars, no LICENSE file, a single ESP-IDF firmware engineering skill for ESP32-class devices.
- [Last30days CN Skill - Chinese Research Setup](/hermes/skills/catalog/last30days-cn-skill-setup) - jesseovo/last30days-skill-cn, 1,423 combined, 1 listings, 2,282 stars, NOASSERTION licence, a Chinese-language research skill for the last 30 days of discussion across eight Chinese platforms.
- [CNKang Skills - Qdrant Memory and Dev Workflows Setup](/hermes/skills/catalog/cnkang-skills-setup) - cnkang/skills, 1,194 combined, 4 listings, 0 stars, MIT licence, Qdrant memory plus dev workflow skills (conventional commits, SonarCloud inspection, quality-gate fixes).
- [Bang Motion Skill - Agent Motion Graphics Setup](/hermes/skills/catalog/bang-motion-setup) - bangtutorial/bang-motion, 1,011 combined, 1 listings, 3,289 stars, MIT licence, a single skill that turns an AI coding agent into a motion designer for openers, promos and explainers.
- [Teable Agent Skills - AI Spreadsheet Operations Setup](/hermes/skills/catalog/teable-agent-skills-setup) - teableio/agent-skills, 716 combined, 2 listings, 18 stars, MIT licence, operate Teable bases and build Teable apps through the teable CLI and a hosted MCP server.
