---
title: "nb CLI - Jupyter Notebook CLI for Agents Setup"
description: "jupyter-ai-contrib/nb-cli: 0.3K combined installs across 1 listing; notebook CLI with AI-optimized Markdown for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jupyter-ai-contrib-nb-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "jupyter", "notebooks", "cli"]
---

# nb CLI - Setup Guide

**Source:** [jupyter-ai-contrib/nb-cli](https://www.skills.sh/jupyter-ai-contrib/nb-cli) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 17, 2026 (morning sweep)
**GitHub:** 107 stars, BSD-3-Clause license, `main` branch, last pushed 2026-11-04, skill at `skills/notebook-cli/SKILL.md` with eight reference documents.
**Category:** Jupyter notebooks / data analysis CLI for agents
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

nb-cli is a Rust command-line interface for working with Jupyter notebooks, built for both humans and AI agents. The `nb` binary reads, edits, creates, searches and executes `.ipynb` files without opening a browser, and its default output is an AI-optimized Markdown format with line-oriented sentinels (`@@notebook`, `@@cell`, `@@output`) plus JSON metadata. JSON output is available with `--json` for programmatic use.

The bundled notebook-cli skill tells agents to use `nb` for every notebook operation instead of reading or writing notebook JSON directly. It covers local mode (direct file edits with a native Rust ZeroMQ kernel client), connected mode (a running JupyterLab server with Y.js real-time sync) and gateway mode (a Jupyter Kernel Gateway over REST and WebSocket).

## Installation

Install the CLI from crates.io:

```bash
cargo install nb-cli
```

Or use the quick install script (review it first in sensitive environments; it installs to `~/.nb-cli/bin/nb`, then add that directory to your PATH):

```bash
curl -fsSL https://raw.githubusercontent.com/jupyter-ai-contrib/nb-cli/main/install.sh | bash
```

From source:

```bash
git clone https://github.com/jupyter-ai-contrib/nb-cli.git
cd nb-cli
cargo build --release
```

The binary lands at `target/release/nb`. Install the agent skill with the Vercel Skills Tool, the README's recommended option:

```bash
npx skills install jupyter-ai-contrib/nb-cli
```

Or copy `skills/notebook-cli/*` into your agent's skills directory (for example `~/.claude/skills/notebook-cli/`). The README then asks you to add this instruction to your project's agent config file (`CLAUDE.md`, `AGENTS.md`, `.cursorrules`): use the notebook-cli skill and the `nb` command-line tool for `.ipynb` files, not the built-in Read/Write tools. For Codex, `nb` must be allowed by command rules, for example `prefix_rule(pattern=["nb"], decision="allow")` in `~/.codex/rules/default.rules`, or the sandbox may block it in connect mode.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| notebook-cli | 294 | Read, create, edit, search and execute Jupyter notebooks through the `nb` CLI instead of raw notebook JSON. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Notebook JSON is hostile to an LLM: cell IDs, execution counts, output arrays and embedded images turn a small analysis file into thousands of tokens of structure. nb-cli solves that at the tool layer with a deterministic CLI and a line-oriented Markdown format that statements are easy to parse: sentinels name each notebook, cell and output, and large outputs are externalized to content-hashed files with absolute paths.

For Hermes agents the three execution modes cover the common setups. Local mode needs no server at all and runs kernels through native Rust ZeroMQ. Connected mode drives a running JupyterLab session with conflict-free Y.js updates, so an edit appears in an open tab. Gateway mode executes against a kernel gateway when only remote kernels are available.

The skill's own rules are agent-friendly: inspect before editing, prefer cell IDs for durable edits, use `--no-output` when summarizing structure, use stdin for multi-line source, and verify the `nb` binary with `command -v nb` and `nb --version` before first use.

## Usage

| You say | What happens |
|---|---|
| `nb read analysis.ipynb --no-output` | Prints the notebook structure as AI-optimized Markdown without outputs. |
| `nb cell add analysis.ipynb --source "df.describe()"` | Adds a code cell carrying the given source. |
| `nb cell update analysis.ipynb --cell-index 0 --source "x = 2 + 2"` | Updates an existing cell in place. |
| `nb execute analysis.ipynb --cell-index -1` | Executes the last cell against the active kernel. |
| `nb search analysis.ipynb --with-errors` | Finds cells whose outputs contain errors. |
| `nb connect` then `nb status` | Auto-detects a running Jupyter server, saves the connection in `.jupyter/cli.json`, and shows it. |
| `nb execute notebook.ipynb --gateway http://host:8888 --gateway-token "$KG_TOKEN"` | Runs the notebook on a Jupyter Kernel Gateway. |

## Verification

Confirm the skill file is reachable on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jupyter-ai-contrib/nb-cli/main/skills/notebook-cli/SKILL.md | head -12
```

After installing the CLI, the skill's trust-boundary check is:

```bash
command -v nb
nb --version
```

Then confirm the skill is visible to your agent with `npx skills list` (global installs use the `-g` flag).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| notebook-cli | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. notebook-cli carries a Pass on all three scanners. The CLI executes notebook code in a kernel, and the skill's own trust-boundary section asks the agent to verify that `nb` resolves to the documented binary before first use.

## Limitations

- Snapshot data, verified 2026-12-17: 294 combined installs across 1 indexed listing; 107 GitHub stars; BSD-3-Clause license; last pushed 2026-11-04. Counts drift over time.
- Local execution requires a Jupyter kernel installed in the environment (for example `pip install ipykernel`); the CLI talks to kernels over ZeroMQ.
- Connected mode saves the server URL and token in `.jupyter/cli.json` in the current directory; do not paste authentication tokens into prompts, logs or shared files.
- The skill instructs agents to use cell IDs for durable edits and to inspect before editing; naive positional edits can land on the wrong cell after reordering.
- Codex sandboxes may block the `nb` command unless it is allowed by a command rule; other agent runtimes may need their own permission entry.
- The README's Option 1 command reads `npx skills install jupyter-ai-contrib/nb-cli`, while the skills.sh listing page shows `npx skills add jupyter-ai-contrib/nb-cli`; both refer to the same package, so confirm the current CLI syntax with `npx skills --help`.

## Related

- [Marimo Pair - Notebook Agent Skill Setup](/hermes/skills/catalog/marimo-team-marimo-pair-setup)
- [Marimo Skills - Notebook Agents Setup](/hermes/skills/catalog/marimo-skills-setup)
- [Jupyter Live Kernel - Interactive Python REPL Setup Guide](/hermes/skills/catalog/jupyter-live-kernel-setup)
- [Scientific Agent Skills - Research Workflow Setup](/hermes/skills/catalog/scientific-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `--no-output` when you only need structure, and leave outputs on when diagnosing errors or checking results.
- Prefer `--cell` with a cell ID over `--cell-index` for durable edits; negative indexes are handy for the last cell.
- Pass multi-line source through stdin (`--source -`) to avoid shell escaping mistakes.
- Large outputs are externalized above a limit (4,000 characters by default); tune it with `--limit` and `--output-dir`.
- In connected mode, run `nb connect` once and let subsequent commands reuse the saved connection; `nb disconnect` clears it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
