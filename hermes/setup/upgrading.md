---
title: "Upgrading Hermes Agent - Breaking Changes and Migration"
description: "Track Hermes Agent breaking changes by release: removed tools, renamed commands and the exact replacement for each migration step."
category: setup
tags: [hermes-agent, upgrade, migration, breaking-changes, release-notes, browser-tools]
last_updated: 2026-12-31
canonical: "https://www.corpusiq.io/docs/hermes/setup/upgrading/"
robots: "index,follow"

---

# Upgrading Hermes Agent - Breaking Changes and Migration

Most Hermes Agent upgrades ask nothing of you. A small number change something you already depend on - a tool name, a command, a config key - and those fail quietly: your prompt calls a tool that no longer exists, or a client launches a command that was renamed. The agent then reports it has no such tool, which reads like a bug rather than a migration.

This page is the checklist. It lists the breaking changes by release, the exact replacement for each, and the read-only commands that tell you what an upgrade will do before you run it.

## How do I check which version I run?

```bash
hermes --version
```

That prints the version string, the install directory and the install method (git, docker or nix). Two more commands are read-only and safe on a live machine:

| Command | What it answers |
|---|---|
| `hermes update --check` | Is a newer release available? Nothing is installed. |
| `hermes update --plan` | Which services exist, which are running, and which will be restarted. |

## How do I upgrade?

```bash
hermes update
```

The command pulls the new code (or updates the package), reinstalls dependencies and restarts the services that were running. Pre-update backups run by default: `--no-backup` skips both the quick state snapshot and the full archive, and `--backup` forces a full one. Take your own snapshot first if the machine holds work you cannot rebuild - see [Backup and Restore](/hermes/setup/backup-and-restore).

## Breaking changes in v1.1.0 (December 23, 2026)

v1.1.0 is the Marquee release - directed video, the Python plugin SDK beta, computer use that plans several steps at a time, faster Voice Chat, background compaction and agents across machines - and it rolls up every v1.0.1 to v1.0.8 patch tag. Most of it is additive, so the table below is only what changes for an install you already run.

| Change | What stops working | Fix |
|---|---|---|
| skills.sh and ClawHub as skill sources | Search, install, preview, snapshot import and updates refuse both registries | Install from GitHub instead: `hermes skills install owner/repo/path-to-skill`; skills already installed from them stay but get no updates, and scripts using `skills-sh/...` or `clawhub/...` need the GitHub path |
| Revoked skills | A skill on the new revoked list stops loading, and `--force` does not override it | Files stay until you run `hermes skills uninstall NAME`; if the notice says the computer may be compromised, change passwords and replace API keys from a clean device |
| Terminal secrets | Terminal commands no longer see Hermes, plugin or MCP-header secrets | Allow a plugin's variable with `terminal.env_passthrough` |
| `hermes proxy` | Clients must send the token the proxy prints at start | Add the printed token to the client |
| `hermes dashboard` | Opens through a one-use link | Behind a proxy that rewrites the host, set `dashboard.public_url` |
| Docker workspace | Docker no longer mounts your home folder or a Hermes home as the workspace | Mount the project directory explicitly |
| `hermes cloud transfer` | It now adds agents beside the ones already on the cloud machine instead of replacing them | Scripts that want the old replace behaviour need `--replace` |
| Language servers | Off by default, and a saved `lsp.enabled: true` is reset once | `hermes config set lsp.enabled true` |
| Voice notes | No longer pick a paid transcriber just because a key exists | Set `stt.provider` to keep a paid transcriber |
| Remote relay addresses | Must use `wss://` | Update the relay address |
| NeMo Relay | Now 1.x; older Relay plugins and Guardrails or response-cache settings need migrating | `hermes doctor` reports the problems |
| Photon | Needs Node 24 or newer | Upgrade Node before updating |
| Retired xAI main models | Those model names no longer resolve | `hermes migrate xai --apply` |
| FAL video model names | An unknown video model name is now an error, and `video_gen.model` wins over `FAL_VIDEO_MODEL` | Correct or remove the unknown name |
| Removed options | `--address` and `--keep-webapp-address` from `hermes gateway migrate`, and `display.file_mutation_verifier` | Drop them from scripts and config |
| Plugin authoring | `register(ctx)` is deprecated for new Python plugins | New plugins use the `hermes_sdk` package; existing plugins keep working, with no removal date set |

Also changed by default: Hermes suggests scheduled jobs (`cron.proactive: false` stops it), suggested next prompts are on and cost one model request each (`display.prompt_suggestions: false`), goals run up to 250 turns (`goals.max_turns`), plugins update themselves, and Google Workspace is an optional skill on new installs (`hermes skills install official/productivity/google-workspace`).

### Why did hermes skills install stop finding a skill from skills.sh?

v1.1.0 removed skills.sh and ClawHub as skill sources. Search, install, preview, snapshot import and updates refuse both registries, so a command that worked before now reports the source is gone. Skills you already installed from them keep working but stop receiving updates, and any script that names them by prefix (`skills-sh/...`, `clawhub/...`) needs the GitHub path instead: `hermes skills install owner/repo/path-to-skill`.

### Why did my plugin lose access to a secret in a terminal command?

Terminal commands no longer see Hermes, plugin or MCP-header secrets. A plugin that reads its variable through the terminal now gets an empty value. Add the variable name to `terminal.env_passthrough` to allow it, and keep everything else out of the command environment - that is the point of the change.

## Patch windows after v1.1.0

The v1.1 patch releases change nothing in a config file and rename no command. A machine on v1.1.0 can go straight to the newest v1.1.x patch.

| Release | What it changes for an install you already run | What to do |
|---|---|---|
| v1.1.1 | Patch rollup of 45 pull requests since v1.1.0, and fixes sign-in for the Hermes Mobile apps against a v1.1.0 gateway: Android failed at sign-in and iOS got stuck once its first access token expired | Update the gateway to v1.1.1; installed mobile apps then work again without an app update |
| v1.1.2 | Patch rollup of 343 pull requests since v1.1.1 for the desktop apps, Microsoft Store app, CLI, Docker and Hermes Cloud; adds a trial offer to repeat a finished task on a schedule, shown to new installs that share usage metrics | Nothing beyond the normal update; the trial offer is not shown to existing installs |

## Breaking changes in v0.23.0 (November 5, 2026)

v0.23.0 rolls up the v0.22.1 to v0.22.7 patch window and is the release most likely to touch an existing setup.

| Change | What stops working | Fix |
|---|---|---|
| Built-in browser tools removed | The ten `browser_*` tools, including `browser_navigate` and `browser_click`, no longer exist | Use `browser_exec` - mapping below |
| `hermes mcp serve` renamed | Any MCP client that launches Hermes as a server fails with an unknown command | Change the client arguments to `hermes mcp-serve`, which now lives in the official mcp-serve plugin |
| Desktop minimum OS raised | Desktop does not start on macOS 11, macOS 12 or 32-bit Windows | macOS 13 or newer, 64-bit Windows |
| Office skills merged | The separate Word, PowerPoint and Excel skills are replaced by one `microsoft-office` skill | Point prompts and skill lists at `microsoft-office`; old copies stay on disk until you remove them |
| Webapp off by default | Nothing is served to a browser tab, even on a machine that used it before | Turn on `webapp.enabled` or Web Access in Settings |

### Why did browser_navigate stop working?

Browser automation now runs through a single tool, `browser_exec`, which takes Python instead of one tool per action. The helper functions are pre-imported, and one call can navigate, read, type, click and capture in sequence.

| Removed tool | What it did | Use inside `browser_exec` |
|---|---|---|
| `browser_navigate` | Open a URL | `new_tab(url)` for the first page, `goto_url(url)` to move an existing tab |
| `browser_snapshot`, `browser_get_state` | Describe the page as text | `page_info()` |
| `browser_evaluate` | Run JavaScript in the page | `js("expression")` |
| `browser_type` | Type into a field | `fill_input(selector, text)` |
| `browser_click` | Click an element | `js("document.querySelector('selector').click()")`, or `click_at_xy(x, y)` for coordinates |
| `browser_screenshot` | Capture an image | `capture_screenshot()` |

A single call that opens a page, reads the title and saves a screenshot looks like this:

```python
# One browser_exec call: open the page, read it, capture it
new_tab("https://example.com/pricing")
wait_for_load()
print(js("document.title"))
print(page_info())
print(capture_screenshot())
```

Anything the old tools exposed through a protocol command is still available through raw CDP: `cdp("Accessibility.getFullAXTree")` returns every element's role and name, and `cdp("DOM.getBoxModel", backendNodeId=n)` returns the coordinates to click.

One caveat on the name: the removal applies to Hermes' own built-in tools. A third-party MCP server can still publish its own tools called `browser_navigate` or `browser_click` under its server namespace, so check where a tool comes from before you assume it survived or disappeared.

## Breaking changes in v1.0.0 (December 8, 2026)

v1.0.0 is the Olympus release and it rolls up every v0.23.1 to v0.23.6 patch tag. Most of the release is additive - the Desktop app and Webapp were redesigned, prompt caching now manages its own lifecycle, and MCP servers are steered from one screen - so the table below is only what changes for an install you already run.

| Change | What stops working | Fix |
|---|---|---|
| Webhook signature header | A body-only `X-Webhook-Signature` is rejected with a 401, even from loopback | Send `X-Webhook-Signature-V2` plus `X-Webhook-Timestamp`; GitHub and Linear signature headers are unchanged |
| Six messaging platforms left core | Feishu/Lark, Weixin, QQ Bot, DingTalk, WeCom and Yuanbao are plugins now | Nothing on a home that already used them, since the plugin installs with the same settings; a new install runs `hermes plugins install feishu`, `dingtalk` or `wecom` |
| ByteRover and RetainDB memory | Both moved to Hermes Labs plugins | Existing users are switched over with a one-time notice; a new install runs `hermes plugins install byterover` or `retaindb` |
| Slash commands consolidated | `/reload-mcp`, `/reload-skills` and `/heartbeat` are retired names | `/reload mcp`, `/reload skills` and `/loop`; a retired name replies with the new spelling rather than failing |
| Dashboard and `hermes serve` chats | They run inside the profile's gateway when `dashboard.sessions` is unset | Set `dashboard.sessions: legacy` to keep the old behaviour |
| Subagent step cap | Subagents no longer stop at a fixed step count | `delegation.max_iterations` brings a cap back |
| Chromium bundling | Desktop no longer ships Chromium, so Desktop downloads are about 200 MiB smaller | The first browser task downloads it, which takes a few minutes on a slow link |
| Scheduled-job delivery | Jobs you create from a Desktop or Web chat deliver to the new Inbox instead of posting into that chat | Nothing to change; reply from the Inbox to continue the thread |
| Plugin authoring | `SessionDB` and the `hermes_state` modules are gone | A stand-in warns once and is removed in v0.27.0, so move the plugin to the current API |
| Startup behaviour | New installs start Hermes at login, so bots, routines and the phone connection survive a reboot | Opt out in setup or under Settings, System, Startup; CI, Docker and Nix installs are unchanged |

### Why did my webhook start returning 401?

The older signature scheme covered the request body only, so a captured body could be replayed. v1.0.0 requires `X-Webhook-Signature-V2` and `X-Webhook-Timestamp` together and rejects the body-only header with a 401, loopback included. Generic webhook senders need the two new headers; GitHub and Linear keep their own signature headers and need nothing.

### Which slash command replaced /reload-mcp?

`/reload mcp`. The same consolidation turned `/reload-skills` into `/reload skills` and folded `/heartbeat` into `/loop`, and `/reload` on its own reloads both MCP servers and skills. A retired spelling still works: it replies with the new form rather than raising an error, which is why a stale script can look healthy while teaching a command that no longer appears in help.

## Patch windows after v1.0.0

The patch releases in the v1.0 line change nothing in a config file and rename no command. Three of them carry a one-time step - two for a Windows desktop install and one for Hermes Cloud mobile setup - and the rest are ordinary rollups. A machine on v1.0.0 can go straight to the newest v1.0.x patch. To move past the v1.0 line, read the v1.1.0 section above first.

| Release | What it changes for an install you already run | What to do |
|---|---|---|
| v1.0.1 | Patch rollup of roughly 311 pull requests since v1.0.0 for the CLI and installers, the Microsoft Store app, Docker and Hermes Cloud | Nothing beyond the normal update; the desktop builds shipped in v1.0.2 |
| v1.0.2 | Ships the desktop builds v1.0.1 left out - the macOS app, the Windows installers and the Linux AppImages - plus the fixes merged since | On the desktop app, jump straight to v1.0.2 |
| v1.0.3 | Patch rollup of roughly 372 pull requests since v1.0.2; in-app updates now drain the gateway themselves | On a Windows Store-style install at v1.0.0-v1.0.2, the in-app update fails while the gateway runs with error 0x80073D02: leave the update window open, end the Hermes gateway (`python.exe`) in Task Manager, then click Update |
| v1.0.4 | Patch rollup of roughly 146 pull requests since v1.0.3 | A Windows desktop app updating from v1.0.3 has to open Hermes again from Start after the update finishes - the v1.0.3 updater installs v1.0.4 but cannot reopen it |
| v1.0.5 | Patch rollup of 358 pull requests since v1.0.4, plus named SSH machines as agent devices and the `hermes machines` command | Nothing beyond the normal update |
| v1.0.6 | Keeps Hermes Cloud mobile push notifications connected after pairing, and announces when Hermes has recovered from a crash | On Hermes Cloud, retry mobile setup once the gateway is on v1.0.6 |
| v1.0.7 | Patch rollup of 148 pull requests since v1.0.6 | Nothing beyond the normal update |
| v1.0.8 | Patch rollup of 416 pull requests since v1.0.7 for the CLI, desktop apps, Microsoft Store, Docker and Hermes Cloud | Nothing beyond the normal update |

### Why did the Windows desktop update fail on v1.0.0 to v1.0.2?

The Microsoft Store-style Windows app on v1.0.0 through v1.0.2 cannot install an in-app update while the background gateway is running: the update stops with error 0x80073D02. Click **Update now**, and when it fails leave the "Update Hermes Agent?" window open, end the Hermes gateway (`python.exe`) in Task Manager, then click **Update** again. From v1.0.3 the updater drains the gateway itself, so this is a one-time step for a Windows install still on the v1.0.0-v1.0.2 line.

## Patch windows after v0.23.0

Not every useful change is a breaking one. The patch releases in the v0.23 line are listed below with what each changes for an existing install and any action attached. All of them are included in v1.0.0, so a machine moving from v0.22 or v0.23 to 1.0 takes this table and the v1.0.0 section together.

| Release | What it changes for an install you already run | What to do |
|---|---|---|
| v0.23.1 | `hermes plugins install` used the catalog bundled with the release instead of the live one, because the published catalog had grown past the 2 MiB client limit; the cap is now 16 MiB | Update to v0.23.1 or newer before adding any plugin |
| v0.23.4 | `hermes gateway migrate --backends` moves a host still running the separate serve or dashboard backend onto the gateway, and `hermes plugins config` edits plugin settings from the terminal | Run the migrate once on any host that predates the fold; `hermes update --plan` shows which services exist |
| v0.23.5 | Patch rollup of roughly 338 pull requests across the CLI, Microsoft Store app, Docker and Hermes Cloud | Nothing beyond the normal update |
| v0.23.6 | Patch rollup of roughly 586 pull requests across the CLI, Microsoft Store app, Docker and Hermes Cloud | Nothing beyond the normal update |

### Why does hermes plugins install say a plugin does not exist?

On v0.23.0 and older the installer reads a catalog snapshot that shipped with your release, and that snapshot quietly stopped matching the published one after November 9. The install then reports a plugin as unknown while its name is correct. Confirm with `hermes --version` and update: from v0.23.1 the live catalog is used again, so a name that resolves on the catalog site also resolves on the machine. If the name is still unknown after the update, check the package name itself against the catalog listing rather than the repository name.

## Breaking changes in v0.22.0

| Change | What it means for an existing home | What to do |
|---|---|---|
| Python 3.14 is the runtime for managed installs | The installer manages the interpreter for you | Nothing, unless you pinned KittenTTS, which is unavailable on 3.14 |
| Windows desktop is MSIX-only | The NSIS and MSI installers are gone, and Windows 11 22H2 or newer is required | Reinstall through the Microsoft Store package |
| macOS builds are Apple Silicon by default | Intel Macs need a non-default build | Check before upgrading a Mac that runs every day |
| One gateway per machine is the default | Per-profile gateways are folded into the multiplexed default when nothing conflicts | Nothing; `hermes update` performs the fold |
| Idle and daily session resets retired | A chat no longer resets itself on a timer, and configs that still set `session_reset` idle or daily modes log a warning | Start a fresh chat with `/new` or `/reset` |
| Automatic session pruning is on | Ended sessions inactive for 90 days are deleted at startup; pinned and open sessions are never touched | Set `sessions.auto_prune: false` to keep everything |
| Memory providers moved to catalog plugins | Honcho, Supermemory, Hindsight, Mem0, OpenViking, Holographic, Home Assistant, Spotify and Langfuse now install as plugins | Nothing; existing homes are migrated on update or first start with data intact |
| Tool rename | `todo`, `cronjob` and `process` became `todo_list`, `cronjob_manage` and `process_manage` | Update prompts and skill files; the old names still resolve as aliases |
| Removal of the plugin compatibility layer | Plugins written against the old import path stop loading | Update the plugin to its current release |
| `hermes sync` removed | The old skill-sync command is gone | Manage skills with the curator commands instead |

### Why did my sessions disappear?

`session_reset` idle and daily resets were retired in v0.22.0, and pruning became the default in the same window. Ended sessions that have been inactive for 90 days are deleted when the agent starts; pinned sessions and sessions with an open chat are never pruned. If you need to keep everything, set `sessions.auto_prune: false` in the config. If you need the state database smaller instead, the path is [Session Cleanup](/hermes/setup/session-cleanup).

### Which command replaced hermes mcp serve?

`hermes mcp-serve`. The subcommand moved out of core into the official mcp-serve plugin, which also gained a `--tools` mode. The command itself does not rewrite anything for you: every MCP client that launches Hermes as a server carries its own argument list, so update each one after the upgrade. `hermes mcp-serve --help` prints the current options.

## How do I upgrade a machine that runs all day?

1. Read the plan: `hermes update --plan` lists every service across every profile and how each will be restarted.
2. Snapshot the state: `hermes backup` for a full archive, or let the update take its default quick snapshot.
3. Update: `hermes update`.
4. Confirm what you are running: `hermes --version`.
5. Run one chat turn, one scheduled job and one browser task before you walk away. Those three cover the surfaces that upgrades actually break.

## What if an upgrade breaks something?

Work from the symptom, because each symptom has one or two known causes:

| Symptom | First check |
|---|---|
| The agent says a tool does not exist | The browser removal and the renames above |
| A plugin install reports an unknown plugin | Your version - v0.23.0 and older read a stale bundled catalog |
| An MCP client cannot start Hermes | Its arguments still say `mcp serve` |
| A scheduled job did not fire | Whether the service came back - `hermes update --plan` shows what should be running |
| A chat looks emptier than expected | Pruning defaults, then whether the session was pinned |

Configuration lives outside the install directory, so a reinstall does not erase it, and the pre-update backup is the restore path. If you report a problem, include the output of `hermes --version` and the exact error text: the version line carries the install method, which decides most triage questions.

## FAQ

### Do I have to upgrade?

No. A working machine can stay on its release. Upgrade when you want a fix or a feature, and read the section for each release between your version and the target before you do.

### Where are the full release notes?

Every documented release is in the [Hermes changelog](/hermes/changelog), with the highlights, upgrade notes and the pull requests behind each change. This page is the migration summary; the changelog is the record.

### Does an upgrade rewrite my config?

The config format gains keys with each release and old keys are usually accepted with a warning rather than removed. When a key is retired outright, the release notes say so - the `session_reset` retirement above is an example.

### Can I run two versions on one machine?

Not as one agent. A machine runs one gateway that owns its sessions, so two installs would fight over the same state. Use separate machines or separate profiles and pick one version per host.

## Related Pages

- [Hermes Agent Setup Overview](/hermes/setup) - All platform options
- [Backup and Restore](/hermes/setup/backup-and-restore) - Snapshot before you upgrade
- [Session Cleanup](/hermes/setup/session-cleanup) - Keeping the state database small
- [Hermes Changelog](/hermes/changelog) - Full notes for every release
- [Session Handoff](/hermes/knowledge/session-handoff) - Moving context between sessions
- [Troubleshooting](/hermes/troubleshooting) - Connection and gateway failures

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
