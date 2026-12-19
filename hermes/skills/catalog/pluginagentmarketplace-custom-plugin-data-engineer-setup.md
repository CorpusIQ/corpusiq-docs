---
title: "Data Engineer Plugin - ETL and Data Skills Setup"
description: "pluginagentmarketplace/custom-plugin-data-engineer: 2.3K combined installs across 21 listings; a data engineering plugin with 6 agents and 21 skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pluginagentmarketplace-custom-plugin-data-engineer-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "data engineering", "etl", "data pipeline"]
---

# Data Engineer Plugin - Setup Guide

**Source:** [pluginagentmarketplace/custom-plugin-data-engineer](https://www.skills.sh/pluginagentmarketplace/custom-plugin-data-engineer) via skills.sh - 2.3K combined installs across 21 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 7 stars, Custom License (GitHub reports NOASSERTION), `main` branch, last pushed 2026-01-05, 21 skills at `skills/<name>/SKILL.md` plus `agents/`, `commands/`, `hooks/` and `.claude-plugin/` (148 files).
**Category:** Data engineering skills, agents and learning commands
**Quality Tier:** 🟡 Yellow. 20 of 21 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

Data Engineer Assistant is a Claude Code plugin by Dr. Umit Kacar and Muhsin Elcicek that packages a data engineering curriculum as 6 specialized agents, 21 skills and 7 slash commands. The skills span the full data stack: Python and SQL foundations, ETL and orchestration tools, data warehousing, big data, machine learning and deep learning, MLOps, containerization, infrastructure as code and CI/CD.

Each skill follows a Golden Format bundle: a SKILL.md plus assets/config.yaml, a JSON schema and a validate.py script, plus GUIDE.md and PATTERNS.md references. The README positions it for Claude Code CLI v2.0.27+ and adds seven learning commands (choose-role, assessment, interview-prep, roadmap-status and others) on top of the engineering skills.

## Installation

The README installs through Claude Code plugin commands and carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add pluginagentmarketplace/custom-plugin-data-engineer
```

From the marketplace (the README's recommended path):

```text
/plugin marketplace add pluginagentmarketplace/custom-plugin-data-engineer
/plugin install data-engineer-development-assistant@pluginagentmarketplace-data-engineer
```

Then restart Claude Code. For local installation, clone the repo and load it in place:

```bash
git clone https://github.com/pluginagentmarketplace/custom-plugin-data-engineer.git
cd custom-plugin-data-engineer
/plugin load .
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deep-learning | 1,252 | PyTorch, TensorFlow, neural networks, CNNs, transformers and deep learning for production. |
| statistics-math | 444 | Statistics, probability, linear algebra and math foundations for data science. |
| big-data | 55 | Apache Spark, Hadoop, distributed computing and petabyte-scale data processing. |
| python-programming | 43 | Python fundamentals, OOP, data structures, async and production-grade scripting. |
| data-engineering | 38 | Data pipeline architecture, ETL/ELT patterns, data modeling and platform design. |
| git-version-control | 37 | Git workflows, branching strategies, collaboration and code management. |
| etl-tools | 36 | Airflow, dbt, Prefect, Dagster and data orchestration for production pipelines. |
| sql-databases | 35 | SQL optimization, schema design, indexing and relational database mastery. |
| data-warehousing | 31 | Snowflake, BigQuery, Redshift, dimensional modeling and warehouse architecture. |
| machine-learning | 31 | Supervised and unsupervised learning, scikit-learn, XGBoost and feature engineering. |
| nosql-databases | 30 | MongoDB, Redis, Cassandra, DynamoDB and distributed database patterns. |
| career-growth | 30 | Portfolio building, technical interviews, job search and continuous learning. |
| llms-generative-ai | 30 | LLMs, prompt engineering, RAG systems, LangChain and AI application development. |
| containerization | 28 | Docker, Kubernetes, container orchestration and cloud-native deployment. |
| api-development | 27 | FastAPI, REST APIs, GraphQL, data service design and API best practices. |
| mlops | 26 | MLflow, model versioning, experiment tracking, model registry and production ML. |
| iac-automation | 26 | Terraform, Pulumi, CloudFormation and infrastructure as code for data platforms. |
| cicd-pipelines | 26 | GitHub Actions, GitLab CI, Jenkins and automated deployment pipelines. |
| testing-quality | 26 | pytest, data validation, Great Expectations and quality assurance for data systems. |

The remaining 2 indexed listings range from 23 to 24 installs.

## Why This Matters for Hermes Agents

Data engineering is a sprawling discipline where the hard part is knowing the right pattern for the job, not typing the code. This plugin encodes that knowledge as discrete, reference-backed skills: a builder agent can load the data-warehousing skill to get dimensional modeling guidance, then the etl-tools skill for the orchestration layer, and not have to hold the whole map in context at once.

The Golden Format is the part worth studying. Every skill ships a JSON schema plus a validate.py, which means a skill's contract is machine-checkable rather than prose. That is a model an agent-building team can copy for its own skill library.

The mix of engineering skills with career-growth and interview-prep commands makes this a learning-first plugin as much as a production toolkit; useful for onboarding new data engineers, less so as a drop-in pipeline framework.

## Usage

| You say | What happens |
|---|---|
| "/choose-role" | Picks one of the 6 specialties (data engineer, backend, devops, data scientist, cloud, ML/AI) as the working context. |
| "Design a data pipeline for our events" | data-engineering and etl-tools cover architecture, ETL/ELT patterns and orchestration tools. |
| "Model our warehouse schema in BigQuery" | data-warehousing covers BigQuery, dimensional modeling and warehouse architecture. |
| "Set up CI/CD for our dbt project" | cicd-pipelines covers GitHub Actions, GitLab CI and Jenkins for automated deployment. |
| "Containerize this data service" | containerization covers Docker, Kubernetes and cloud-native deployment. |
| "Review my Terraform for the data platform" | iac-automation covers Terraform, Pulumi and CloudFormation. |

## Verification

Confirm the highest-install skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pluginagentmarketplace/custom-plugin-data-engineer/main/skills/deep-learning/SKILL.md | head -12
```

After the marketplace install and a restart, the README says you should see the six agents listed (data-engineer-development-assistant:01-data-engineer, :02-backend-developer, :03-devops-engineer, :04-data-scientist, :05-cloud-engineer and :06-ml-ai-engineer).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deep-learning | Pass | Pass | Pass |
| statistics-math | Pass | Pass | Pass |
| big-data | Pass | Pass | Pass |
| python-programming | Pass | Pass | Pass |
| data-engineering | Pass | Pass | Pass |
| git-version-control | Pass | Pass | Pass |
| etl-tools | Pass | Pass | Pass |
| sql-databases | Pass | Pass | Pass |
| data-warehousing | Pass | Pass | Pass |
| machine-learning | Pass | Pass | Pass |
| nosql-databases | Pass | Pass | Pass |
| career-growth | Pass | Pass | Pass |
| llms-generative-ai | Pass | Pass | Pass |
| containerization | Pass | Pass | Pass |
| api-development | Pass | Pass | Pass |
| mlops | Pass | Pass | Pass |
| iac-automation | Pass | Pass | Pass |
| cicd-pipelines | Pass | Pass | Pass |
| testing-quality | Pass | Pass | Pass |
| cloud-platforms | Pass | Pass | Pass |

The sample covers 20 of 21 indexed listings; monitoring-observability is the one listing not sampled. All 60 sampled verdicts are Pass across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-19: 2,298 combined installs across 21 indexed listings; 7 GitHub stars; Custom License (GitHub reports NOASSERTION); last pushed 2026-01-05. Counts drift over time.
- The license is a custom license held by the two authors, not a standard OSI license; the README badge says Custom License while GitHub metadata reports NOASSERTION.
- The README has no npx skills add line; installation is Claude Code plugin commands, so other SKILL.md-capable hosts go through the skills.sh listing command.
- The skills use the Claude Code Golden Format with invoke syntax Skill("data-engineer-development-assistant:<name>"); non-Claude hosts read the SKILL.md layer directly.
- One indexed listing (monitoring-observability) was not security-sampled, and the README's own Security note still asks users to review third-party code before production.

## Related

- [Agentic QE Skills - Test Automation and Quality Engineering](/hermes/skills/catalog/agentic-qe-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Rust Skills - Rust Engineering Skills Setup Guide](/hermes/skills/catalog/full-stack-skills-rust-skills-setup)
- [ModelStudio Skills - Alibaba Video and Data Tools](/hermes/skills/catalog/modelstudio-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use /choose-role first so the 21 skills are filtered through one specialty rather than loaded all at once.
- Treat each skill's validate.py as the contract check: run it before trusting a skill's config in a real pipeline.
- The README's verify step (see the six agent names after restart) is the fastest way to confirm a marketplace install.
- Clone and `/plugin load .` when you want to modify skills locally instead of pulling the marketplace copy.
- The career-growth, interview-prep and roadmap-status commands make this a solid onboarding kit for new data engineers.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
