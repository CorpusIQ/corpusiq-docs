---
title: "DiceBear - Deterministic Avatars for Agent UIs"
description: "Keyless MCP over 69 avatar styles: list each style and its licence, read its options, then build an image URL or inline the SVG for any seed."
category: "Design"
stars: "n/a (hosted vendor endpoint, no account and no key)"
added: 2026-12-06
source: "the chatmcp/mcpso submission #9035 filed 2026-12-06T17:33:27Z; POST initialize, tools/list and tools/call on https://api.dicebear.com/mcp read 2026-12-06 at 18:00Z; the style list and licence fields from list_styles on the same endpoint; the SVG fetched from api.dicebear.com; vendor MCP page at https://www.dicebear.com/integrations/mcp/"
relevance: "★★★"
tags: [mcp, discovery, sweep, supplement, avatars, images, svg, design, placeholder-images, deterministic, licensing, remote-mcp, media]
last_updated: "2026-12-06"
---

# DiceBear

**An avatar service where the seed is the whole state. Give it a style and any text - a user name, a customer id, an email - and you get the same image every time, as a link or as SVG markup. No account, no key, four read-only tools.**

The catalog carries design surfaces that edit layouts and brand kits ([CoDesign](/hermes/mcp/servers/external/codesign-mcp/)) and design-to-code bridges ([Design Context Bridge](/hermes/mcp/servers/external/design-context-bridge-mcp/)). Nothing here produced a single image asset from a deterministic input, which is the job this one does: stable placeholder and identity images that do not change between sessions or machines.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.dicebear.com/mcp
Auth:          none, no account
Tools:         4, all read-only
Formats:       svg, png, jpg, webp, avif
Styles:        69, each with its own creator and licence
```

## The handshake, measured

`POST https://api.dicebear.com/mcp` with a JSON-RPC `initialize` and no credential answered **200** over `text/event-stream` as `dicebear`, title **DiceBear**, version **11.x**, with `capabilities.tools.listChanged: true` and no session id. The instructions string states the contract in one sentence: "DiceBear draws deterministic avatars: the same style, seed and options always give the same image. Call list_styles to pick a style, get_style_options to see what it can change, then build_avatar_url for a link to embed or render_avatar for the SVG markup. Links point at the 11.x line of the DiceBear HTTP API."

`tools/list` answered **200** with **4** tools: `list_styles`, `get_style_options`, `build_avatar_url` and `render_avatar`.

## Sixty-nine styles, with the licence attached

`list_styles` returned **69** styles in a 13,988-character payload. Each record carries `name`, `creator`, `basedOn`, `license`, `attributionRequired`, `animated` and a `preview` link, so the licence question is answerable before a single image is generated. The mix:

| Licence | Styles | Credit required |
|---|---|---|
| CC0 1.0 | 50 | no |
| CC BY 4.0 | 14 | yes |
| vendor "free for personal and commercial use" | 4 | yes |
| MIT | 1 | no |

Nineteen styles carry `attributionRequired: true` and 22 are animated. The `query` filter narrows the list and the `credits` flag adds what a licence review needs: `list_styles` with `query: "pixel"` returned `miniavs` (creator Webpixels, CC BY 4.0), `pixel-art` and `pixel-art-neutral` (DiceBear, CC0), and with `credits: true` each record gained a `licenseUrl` and a ready-to-paste `credit` line naming the creator and the licence deed.

## What one style can change

`get_style_options` on `bottts` returned the formats `svg`, `png`, `jpg`, `webp`, `avif` and the full option set with bounds: `size` 1 to 4096, `flip` over none, horizontal, vertical and both, `scale` 0 to 10, `borderRadius` 0 to 50, `rotate` -360 to 360, `translateX` and `translateY` -1000 to 1000, `eyesVariant` across 14 values, `headVariant` across 6, `mouthVariant` across 9, plus a probability control per feature. `initials` returned a 1,505-character payload with its own `initialsVariant` and `lettersVariant`, which is the style to reach for when the seed is a person's name and the result must look like a monogram rather than a character.

## Two calls, one link

`build_avatar_url` for `bottts` with `seed: "CorpusIQ"` returned `https://api.dicebear.com/11.x/bottts/svg?seed=CorpusIQ` plus the licence notes for that style. Repeated with the same arguments, `initials` and `seed: "Acme Corp"` returned the identical URL on both calls, `https://api.dicebear.com/11.x/initials/svg?seed=Acme%20Corp`, which is the determinism claim reproduced rather than quoted.

The option object is where the parameters live. Passing `size` and `backgroundColor` at the top level of the arguments produced `https://api.dicebear.com/11.x/bottts/png?seed=Acme` with neither parameter in the URL; passing them inside `options` produced `https://api.dicebear.com/11.x/bottts/png?seed=Acme&size=64&backgroundColor=b6e3f4,c0aede`. The schema documents `options` correctly, so this is a client trap rather than a server fault: unknown top-level keys are dropped without a warning.

## The SVG it renders

`render_avatar` returns a text block whose payload is an object with an `svg` field, and the markup opens with a `viewBox="0 0 180 180"` root, the generator comment `<!-- Generated by DiceBear (https://www.dicebear.com) -->` and an RDF metadata block. Fetching the URL from `build_avatar_url` answered **200** with `content-type: image/svg+xml`, **5,430 bytes**, `cache-control: public, max-age=31919000`, `x-robots-tag: noindex` and `content-disposition: inline; filename="avatar.svg"`. So the asset is served as a plain image from a CDN, long-lived and not indexed, and the SVG form carries the generator mark inside the file.

## Licensing is the part that needs reading

The hosted API at `api.dicebear.com` is free for non-commercial use; commercial projects are pointed at a DiceBear library or at self-hosting the API (Docker image `dicebear/api`), both free. That is the vendor's own note returned inside every `build_avatar_url` response, not an inference. Two consequences worth stating before anyone wires it into a product: the credit requirement follows the style (19 of 69 ask for it, and the tool prints the exact line), and a rendered SVG carries the generator comment and metadata, which the watermark policy of this repository treats as a mark to be aware of rather than something to strip on a third-party asset.

## A defect, recorded

`get_style_options` with `style: "does-not-exist"` returned HTTP **200** with `isError: true` and the message `Unknown style "does-not-exist". Call list_styles for the style names, such as adventurer, adventurer-neutral, avataaars, avataaars-neutral, bears.` A clean refusal with the recovery step named, which is the behaviour worth copying: the failure mode that matters here is not the unknown style but the silently dropped top-level argument above.

### What can you actually ask it?

Give every customer or user a stable avatar without storing an image; build placeholder art for a demo or a test dataset where the same email must always render the same picture; produce a monogram for a name in a fixed palette; render a set of 20 seeded avatars as SVG and inline them into a page with no image hosting. What it will not do: take a photo, match a likeness, edit an existing image, or return a face that is anyone in particular. The seed picks a variation, not a person.

## Connect it

```json
{
  "mcpServers": {
    "dicebear": {
      "type": "http",
      "url": "https://api.dicebear.com/mcp"
    }
  }
}
```

Claude Code takes the same endpoint with `claude mcp add --transport http dicebear https://api.dicebear.com/mcp`. Start at `list_styles` with `credits: true` if the output will ever be published, then `get_style_options` for the one style you picked, then `build_avatar_url` with the options nested under `options`.
