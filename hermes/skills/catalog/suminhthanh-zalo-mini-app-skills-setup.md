---
title: "Zalo Mini App Skills - Zalo Super-App Web Apps Setup"
description: "suminhthanh/zalo-mini-app-skills: 0.1K combined installs across 1 listing; a skill for Zalo Mini Apps with ZaUI components, JS APIs and Checkout SDK."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/suminhthanh-zalo-mini-app-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "zalo", "mini apps", "web apps"]
---

# Zalo Mini App Skills - Setup Guide

**Source:** [suminhthanh/zalo-mini-app-skills](https://www.skills.sh/suminhthanh/zalo-mini-app-skills) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 90 stars, no LICENSE file, `main` branch, last pushed 2026-01-20, one skill at `skills/zalo-mini-app/SKILL.md` with a 15-file `references/` directory, 19 files.
**Category:** Zalo Mini App development (super-app web apps, ZaUI components, Zalo JS APIs, Checkout SDK payments).
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

suminhthanh/zalo-mini-app-skills is a single-skill repo for building Zalo Mini Apps, lightweight web apps that run inside Zalo, the Vietnamese super-app platform. The skill bundles the ZaUI component library (50+ components including Button, Input, Modal, Tabs and Avatar), the Zalo JavaScript APIs (authorize, getUserInfo, getPhoneNumber, getLocation, Storage and Camera), the Checkout SDK for payments, and the Zalo design guidelines.

The repo also documents the development toolchain: the zmp-cli scaffolding tool, the VSCode extension and debugging. The README ships three install paths (the add-skill CLI, a manual clone and a direct download) plus a quick-start that scaffolds a project with zmp-cli.

## Installation

Install with the add-skill CLI, globally or per agent:

```bash
# install to the current project (recommended)
npx add-skill suminhthanh/zalo-mini-app-skills

# install globally
npx add-skill suminhthanh/zalo-mini-app-skills -g

# install for a specific agent
npx add-skill suminhthanh/zalo-mini-app-skills -a claude-code
```

For a manual install, clone and copy the skill folder:

```bash
git clone https://github.com/suminhthanh/zalo-mini-app-skills.git
cp -r zalo-mini-app-skills/skills/zalo-mini-app ~/.claude/skills/
```

The skills.sh listing command is `npx skills add suminhthanh/zalo-mini-app-skills`; the GitHub README's own install path uses the add-skill CLI above and carries no `npx skills add` line. Scaffold a project with zmp-cli:

```bash
npm install -g zmp-cli
zmp create my-app && cd my-app && zmp start
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| zalo-mini-app | 139 | Build Zalo Mini Apps with ZaUI components, the Zalo JS APIs, Checkout SDK payments and Zalo design guidelines. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Zalo is a large super-app market where Mini Apps are the extension point, and the platform's APIs and component rules are easy to get wrong without a reference. This skill gives a Hermes agent the ZaUI component catalog, the Zalo JavaScript API surface and the design standards in one place, so it can scaffold and build rather than reverse-engineer the platform docs. The Checkout SDK matters for builders who want in-app payments in the Vietnamese market. Because the skill ships as progressive references covering API categories, UI components, design guidelines and React performance, an agent can load only the reference file a task needs. The React best-practices reference also covers waterfalls, bundle size and re-renders, which helps keep a Mini App fast inside the Zalo webview.

## Usage

| You say | What happens |
|---|---|
| "Create a Zalo Mini App with bottom navigation" | Scaffolds with zmp-cli and builds the navigation from the ZaUI layout components. |
| "Add user authentication" | Applies the Zalo authorize and getUserInfo APIs from the api-user reference. |
| "Implement a product list with ZaUI" | Builds the list with the ZaUI display and layout components. |
| "Integrate Checkout for payment" | Wires the Checkout SDK for in-app payments. |
| "Convert my web app to a Mini App" | Applies the conversion and design guidance from the references. |
| "Make it follow Zalo's look" | Applies the design-guidelines and web-design-guidelines references. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/suminhthanh/zalo-mini-app-skills/main/skills/zalo-mini-app/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| zalo-mini-app | Pass | Pass | Pass |

The single indexed listing reads Pass on all three scanners (Gen Agent Trust Hub, Socket and Snyk). Only 1 of 1 listing is sampled, so treat the verdict as a single data point and re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-31: 139 combined installs across 1 indexed listing; 90 GitHub stars; no LICENSE file; last pushed 2026-01-20. Counts drift over time.
- The repo carries no LICENSE file (GitHub reports no license) even though the README's license section states MIT; treat licensing as unverified.
- The repo was last pushed 2026-01-20, so it has seen no commits for most of 2026.
- The skill targets the Vietnamese market: the Checkout SDK and some design guidance are Zalo-specific and may not apply elsewhere.
- A single listing means a single sampled verdict; the sample is too small to generalize.

## Related

- [telegram-mini-app - Telegram Mini App Builder](/hermes/skills/catalog/telegram-mini-app-setup)
- [PanelUI - React Native and Web Component Skills Setup](/hermes/skills/catalog/panel-ui-panelui-setup)
- [TechWithEmma Skills - Expo and Node.js Suite Setup](/hermes/skills/catalog/techwithemmayt-techwithemma-skills-setup)
- [Mobile MCP Skill - iOS and Android Device Control Setup](/hermes/skills/catalog/mobile-next-mobile-mcp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the `-g` flag only when you want the skill available to every project.
- Scaffold first with zmp-cli so the skill's references match the project layout.
- Load reference files on demand (api-user, zaui-form, design-guidelines) rather than the whole skill at once.
- Follow the React best-practices reference to keep the app fast inside the Zalo webview.
- Confirm the skill is in `.claude/skills/` after a manual install before trusting the auto-trigger.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
