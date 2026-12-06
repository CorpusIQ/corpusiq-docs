---
title: "TandemClick - A Cursor, Keyboard and Clipboard for Every"
description: "Fourteen tools that drive Mac and Windows apps in background windows, each agent with its own cursor, keyboard and clipboard, over a remote bridge."
category: "Productivity"
stars: "n/a (closed-source app, trial then $12.99/month)"
added: 2026-12-05
source: "https://mcpservers.org/servers/tandemclick-com read 2026-12-05 at 21:10 MST (listing title, tool table, requirements, pricing and limits); https://github.com/tandemclick/tandemclick docs/tools.md (5,132 bytes) and README.md (11,201 bytes) read the same hour from raw.githubusercontent; probe of https://tandemclick.com/mcp with a JSON-RPC initialize answering 401 invalid_token and https://tandemclick.com/.well-known/mcp/server-card.json answering 404; the same read recorded /servers/shadowcursor-com leaving the mcpservers.org union while /servers/tandemclick-com entered it"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, desktop, computer-use, cursor, keyboard, clipboard, background-windows, macos, windows-beta, remote-mcp, web-bridge, productivity]
last_updated: "2026-12-05"
---

# TandemClick

**A business runs on applications that never got an API: the accounting package from 2011, the practice-management tool with no export, the PDF someone has to sign. TandemClick is the first surface in this catalog that gives an agent its own cursor, keyboard and clipboard so it can work those apps the way a person does, in a background window, while you keep the app you are using.**

Until this pass the catalog had no computer-use guide at all. [Screenpipe](/hermes/mcp/servers/external/screenpipe-mcp) records what happens on a screen so an agent can search it later, and the Waldo entry here is a marketing-intelligence product of the same name, not a desktop driver. Nothing in the catalog could click a button in a native app. TandemClick does that, and it does it in a way an operator can watch: each agent's pointer is drawn on screen in its own colour with a name tag, so four agents working at once are four visible cursors rather than one hijacked mouse.

The directory moved the entry in this same read: `/servers/shadowcursor-com` left the union while `/servers/tandemclick-com` entered it, and the listing's own documentation states the reason - *TandemClick, formerly ShadowCursor, the name until December 2026* - so the removal and the addition are one product renamed, the app bundle still shipping as `ShadowCursor.app` so that agents set up before the rename keep working.

```
Server type:   Local MCP server over stdio (the app itself), plus a
               remote Streamable HTTP bridge at https://tandemclick.com/mcp
Tools:         14, identical on macOS and Windows and through the bridge
Transport:     app to client over stdio; claude.ai and ChatGPT through the bridge
Auth:          local, none; bridge uses a 10-minute single-use connection code
Platforms:     macOS 15 Sequoia or later; Windows 10 1903+ / 11, x64 or ARM64 (beta)
Pricing:       7 days free, no card; then $12.99/month or $69.99/year (+EUR)
Coverage:      one subscription, up to 3 computers, any number of agents
Licence:       app proprietary; the repository's documentation and listing files
               may be used to install, configure, document or list the product
```

## The fourteen tools

Every tool takes `app` (a name, a bundle id or a process id from `list_apps`), and most take an optional `window_id`; without it they act on the newest known state of that app. Each action ends by returning the window's new state - screenshot plus accessibility elements with indexes - so the agent sees the result without a second call, and element indexes are never reused, which is what lets several actions be sent together against one state.

| Tool | Arguments | What it does |
|---|---|---|
| `list_apps` | none | running apps and their windows, marking the one the user is in |
| `get_app_state` | `app`, `window_id` | screenshot of one window with its open menus, plus accessibility elements and indexes |
| `launch_app` | `app`, `open` | starts an app, or opens a file or URL with it, in the background |
| `click` | `element_index` or `x`/`y`, `mouse_button`, `click_count`, `key`, `duration`, `menu_item` | clicks an element (preferred) or a pixel; `menu_item` picks from the menu the click opens in the same call |
| `hover` | `element_index` or `x`/`y` | moves the agent's cursor to reveal hover menus or tooltips |
| `drag` | `from_x`, `from_y`, `to_x`, `to_y`, `path`, `to_app`, `to_window_id`, `mouse_button`, `key`, `duration` | presses, moves and releases inside the window; with `path` it draws a smooth pen stroke through given points |
| `scroll` | `element_index` or `x`/`y`, `direction`, `pages` | scrolls at an element, a pixel or the window centre |
| `type_text` | `text` | types into the focused element; newlines press Return, tabs press Tab |
| `press_key` | `key`, `duration` | a key or chord, or several chords separated by spaces pressed in order |
| `set_value` | `element_index`, `value` | sets a field, slider, stepper, checkbox, radio button, switch, pop-up or combo box directly |
| `select_text` | `element_index`, `text`, `prefix`, `suffix`, `selection_type` | selects text, or puts the caret before or after it |
| `perform_secondary_action` | `element_index`, `action` | an accessibility action the element lists, such as ShowMenu, Increment or Confirm |
| `select_menu_item` | `path` | a menu-bar item by path, such as `File > Export…`, while the app stays in the background |
| `paste` | `text` | inserts plain text at the selection through accessibility, without touching the system clipboard |

The shape is deliberate: the element index is the first argument the model is offered, and the pixel is the fallback, so a client that reads the accessibility tree spends its actions on controls rather than on coordinates. That matters for anything with a real business record behind it - a table row, a checkbox on a tax form, a signature field - where a missed click is not a wasted token but a wrong entry.

## Where the agents and the operator do not collide

The per-agent ownership is the differentiator that made this worth a guide rather than a shelf entry. A cursor per agent, drawn and labelled; a keyboard whose keystrokes land only in that agent's window; a clipboard whose copy and paste never reach yours or another agent's. The app's own comparison table states the consequences against the built-in options, and it is unusually specific: Claude Code CLI *hides other apps while it works*, Codex computer use *takes over the pointer and foreground*, and the open-source Cua Driver keeps its own pointer per session but writes the system clipboard. TandemClick instead works in windows your windows cover, and the agent waits for your pauses when it is working in the app you are typing in.

Two market facts sit beside that. It is a paid product with no free tier - seven days with everything, then $12.99 a month or $69.99 a year, one subscription for up to three computers and any number of agents - and the honest comparison in its own repository says where the others win: built-in computer use needs nothing extra if your plan and client have it, and Cua Driver and Peekaboo are free, open source and scriptable.

## What was measured, and what the bridge refuses

The local server needs the app, which a sweep cannot install, so the measured surface is the part that answers over the network.

- **The web bridge refuses an anonymous caller.** `POST https://tandemclick.com/mcp` with a JSON-RPC `initialize` answered **401** with `{"error":"invalid_token"}`, no session header. That is the correct shape for a bridge that relays into a desktop app: the connection code, not a bearer token, is what authorises it.
- **No server card.** `https://tandemclick.com/.well-known/mcp/server-card.json` answered **404** with the site's own HTML error page, so this host publishes no machine-readable card; the listing and the repository are the documentation.
- **The documentation is public and specific.** `raw.githubusercontent.com/tandemclick/tandemclick/main/docs/tools.md` answered **200** at **5,132 bytes** and lists all fourteen tools with their parameters in one table; `README.md` answered **200** at **11,201 bytes** with installation, the connection paths and the limits below.

## Limits recorded

- **Minimized and hidden windows cannot be seen or operated.** Background is not the same as hidden.
- **System drag and drop of files, tabs or text follows the real mouse**, so TandemClick cancels those drags rather than dropping somewhere unexpected; sliders, canvases, selection rectangles and signatures work.
- **Hover without a pressed button only works where the app honours a synthetic pointer** - Safari and many native views, not Chrome or Electron apps.
- **An agent cannot use a background tab of your browser**; it opens a window of its own.
- **Code editors such as VS Code do not expose their text through accessibility**, so the agent reads them from the screenshot.
- **LibreOffice ignores posted clicks**; menus and keyboard work.
- **The Windows build is a beta**, unsigned, with its own limits file, and Windows has no permission switch to grant.
- **Consent, not containment.** The app needs Accessibility and Screen Recording on macOS, and the publisher says so plainly: an agent with TandemClick can do what you can do in your apps, and content on screen can try to steer it. That is the prompt-injection boundary an operator has to hold - give it tasks you would hand to an assistant, and watch sensitive apps.

## Connect it

`npx add-mcp 'https://tandemclick.com/mcp'` installs the bridge into Claude Code, Codex, Cursor and VS Code, and the app's setup window adds the local server to each client it finds in one click under the name `tandemclick`.

```json
{
  "mcpServers": {
    "tandemclick": {
      "type": "http",
      "url": "https://tandemclick.com/mcp"
    }
  }
}
```

The block above reaches the app only after a connection code has been issued in TandemClick (**Claude or ChatGPT online → web connections**), the code entered on the tandemclick.com page the client opens, and the app left running on a computer that is on. Local installs are the app itself: DMG, or `brew tap tandemclick/tap && brew trust tandemclick/tap && brew install --cask tandemclick`.

**See also:** [Screenpipe MCP](/hermes/mcp/servers/external/screenpipe-mcp/), [Waldo MCP](/hermes/mcp/servers/external/waldo-mcp/), [5dive MCP](/hermes/mcp/servers/external/5dive-mcp/)
