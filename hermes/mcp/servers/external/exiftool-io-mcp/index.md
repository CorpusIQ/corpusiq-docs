---
title: "ExifTool.io MCP - Inspect, Strip and Verify Photo Metadata"
description: "Free keyless MCP that reads every metadata tag in a photo, video, PDF or Office file, strips GPS and privacy fields, and verifies C2PA."
category: "Developer Tools"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, free, 60 requests a minute)"
added: 2026-12-25
source: "mcpservers.org servers/19 refill slug exiftool-io-api, lastmod 2026-12-25T00:18:56Z; POST initialize, tools/list and nine tools/call requests on https://exiftool.io/mcp read 2026-12-25 between 10:02Z and 10:06Z; GET https://api.exiftool.io/v1/health answered 200 the same hour; the developer page https://exiftool.io/api and the detail page https://mcpservers.org/servers/exiftool-io-api read the same hour; the official registry returned no record for io.exiftool (two unrelated io.github.joshmsimpson/exiftool records exist)"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, exiftool, metadata, exif, gps, c2pa, provenance, privacy, pdf, keyless]
last_updated: "2026-12-25"
---

# ExifTool.io MCP

**Every photo a customer or an employee sends carries a second file inside it: GPS coordinates, a camera serial number, an embedded thumbnail, sometimes an AI provenance label. ExifTool 13.68 is the tool that reads those fields; this server puts it on an HTTP endpoint an assistant can call without an install, and adds a C2PA check.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://exiftool.io/mcp
serverInfo:    io.exiftool/mcp-docs 1.0.0, protocol 2025-03-26
Auth:          None (free, no key, 60 requests a minute per address)
Tools:         8 (4 file tools, 4 no-file tools)
API health:    https://api.exiftool.io/v1/health -> 200, exiftoolVersion 13.68, c2paVerification true, pdfSanitizer qpdf
Developer page: https://exiftool.io/api
Listed via:    mcpservers.org servers/19 refill (slug exiftool-io-api, lastmod 2026-12-25T00:18:56Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-03-26** as **io.exiftool/mcp-docs** **1.0.0**. A keyless `POST tools/list` answered **200** with **8** tools. The `instructions` string splits them: documentation search, format and tag references and a safe CLI command builder touch no file, while `exiftool_inspect`, `exiftool_strip`, `exiftool_edit` and `exiftool_check_c2pa` send the given file to `api.exiftool.io` (ExifTool 13.68, RAM only, deleted after the answer).

`GET https://api.exiftool.io/v1/health` answered **200**: `ok: true`, `exiftoolVersion: "13.68"`, `c2paVerification: true`, `pdfSanitizer: "qpdf"`, `poolSize: 3`.

## The eight tools

| Tool | Inputs | What it does |
|---|---|---|
| `exiftool_inspect` | `fileUrl` or `fileBase64`, `filename`, `numericValues` | Every tag ExifTool reads (EXIF, XMP, IPTC, MakerNotes, GPS, C2PA, video tracks) plus a summary: tag count, GPS, C2PA, camera |
| `exiftool_strip` | file, `mode` (`all`, `privacy`, `gps_only`) | Returns a cleaned copy, re-read and refused if a field survives; PDFs are linearized with qpdf so old revisions cannot be recovered |
| `exiftool_edit` | file, `title`, `description`, `artist`, `copyright`, `date`, `shift`, `location` | Returns an edited photo copy, verified after writing |
| `exiftool_check_c2pa` | file, `filename` | Verifies C2PA Content Credentials offline against the bundled Trust List and lists IPTC DigitalSourceType and generator evidence |
| `search_docs` | `query`, `limit` | Searches the format, tag and guide pages |
| `build_exiftool_command` | `task` (10 values), `path`, `shell` (`posix` or `windows`), `extra`, `recursive`, `keepIcc` | A safely quoted ExifTool CLI command |
| `get_format_guide` | `slug` (12 values) | Container layout, privacy tags, stripping caveats and CLI recipes for a format |
| `get_tag_reference` | `slug` (8 values) | Key tags, namespaces, forensic caveats and CLI inspection commands for a tag family |

`get_format_guide` covers `jpg`, `heic`, `png`, `webp`, `avif`, `pdf`, `mp4`, `mov`, `cr3`, `nef`, `arw`, `dng`. `get_tag_reference` covers `gps`, `c2pa`, `xmp`, `iptc`, `exif`, `makernotes`, `icc-profile`, `ai-metadata`. `build_exiftool_command` covers `read`, `gps`, `strip`, `strip-gps`, `shift`, `rename`, `copy`, `copyright`, `preview`, `c2pa`.

## What a call returns

Eight calls were driven keyless on 2026-12-25, each answered **HTTP 200**.

- **`exiftool_inspect` on a public 44,891-byte JPEG** returned in **283 ms**: **16** tags, `hasGps: false`, `hasC2pa: false`, `exiftoolVersion: "13.68"`, with width 550 and height 368. Every tag carries its group, name, label and readable value.
- **`exiftool_check_c2pa` on the same file** returned `hasContentCredentials: false`, `signatureStatus: "absent"`, `trustListChecked: true`, `ocspChecked: false`, with the note "Cryptographic signature and asset hash verified offline against the bundled C2PA Trust List (no OCSP lookup). No label does not mean a file is not AI-made."
- **`exiftool_strip` with `mode: "all"`** returned `1.cleaned.jpg`, **44,873** bytes, `removedTags: 4`.
- **`exiftool_edit` with `title` and `copyright`** returned `1.edited.jpg`, **48,008** bytes, `changedTags: 12`.
- **`search_docs` with `query: "strip gps"`** returned **8** matches, first the guide "How to Strip GPS Location from iPhone and Android Photos Before Sharing".
- **`build_exiftool_command` with `task: "strip-gps"`, `path: "photo.jpg"`** returned the quoted line `exiftool -GPS:all= -o 'photo-nogps.jpg' 'photo.jpg'` with notes on what each flag keeps.
- **`get_format_guide` with `slug: "jpg"`** returned an 8,764-character structured reference on JPEG marker segments (APP0 to APP15, SOI, EOI, SOS).
- **`get_tag_reference` with `slug: "ai-metadata"`** returned a 9,924-character reference naming the four provenance layers: C2PA JUMBF, IPTC DigitalSourceType, generator PNG text chunks, and generic Software or XMP edit history.

## Why this earns its place

The catalog has photo proofing and image generation, but nothing that reads **what a file secretly carries** before it is published or shared. Three things separate it:

- **One call answers the privacy question.** `exiftool_inspect` returns a `hasGps` flag and the coordinates from a public URL or base64 upload, and `exiftool_strip` returns a cleaned copy verified by a re-read, refusing to return one that failed (`CLEAN_NOT_CONFIRMED`).
- **Provenance checking is cryptographic and local to the server.** `exiftool_check_c2pa` returns `trusted`, `valid_untrusted`, `invalid` or `absent` from c2patool against the bundled Trust List, with the signer, actions and ingredients, and says plainly that a missing label is not proof of human authorship.
- **Free and keyless.** The vendor states no key and no sign-up, 60 requests a minute per address, 50 MB files on the REST API, and that the file is written to a RAM disk and deleted before the answer. The browser workbench on exiftool.io runs ExifTool in WebAssembly locally for files that must not leave the device.

For our own publishing pipeline the `ai-metadata` reference and the C2PA check are the two useful reads: the watermark policy forbids stripping C2PA provenance from our assets, so `exiftool_check_c2pa` is an audit tool here and only generator metadata on our own files is ever cleaned, with the policy's `.prestrip` backup.

## Recorded defects and caveats

- **A wrong parameter name returns an empty value in the message.** Calling `get_format_guide` with `{"format": "jpeg"}` returned `isError: true` with "Unknown format \"\". Available: jpg, heic, png, webp, avif, pdf, mp4, mov, cr3, nef, arw, dng": the message prints an empty string for the rejected value, and the enum uses `jpg` rather than `jpeg`. A model told "jpeg" will need one retry.
- **`api.exiftool.io/v1/health` refused a plain Python urllib request with HTTP 403** while a browser user agent and plain curl answered **200** with the same JSON. That is a user-agent split at the edge, not an outage; scripts using the default urllib agent may need a header.
- **No official registry record.** The registry search returned no entry for `io.exiftool`; two unrelated `io.github.joshmsimpson/exiftool` records (0.1.5, 0.1.6) exist for a local npm package by another author. The server's own card is at `https://exiftool.io/.well-known/mcp.json`.
- **MCP file size is smaller than the REST limit.** The MCP tools accept `fileUrl` up to 50 MB or `fileBase64` up to 10 MB, and return copies up to 10 MB; the REST API takes 50 MB.
- **Strip in `all` mode removes every metadata block except rotation and colour, C2PA included.** For our assets the watermark policy forbids removing C2PA/JUMBF provenance; use `gps_only` or `privacy` for location or personal fields, and leave provenance intact.
- **Independent of exiftool.org.** The vendor page states it is an independent service built on Phil Harvey's ExifTool, not affiliated with exiftool.org.
- **C2PA check is offline.** `ocspChecked: false`: the Trust List is bundled and no revocation lookup is made, as the response states.

## FAQ

### Is it free and does it need a key?

Yes, free with no key. The developer page states no sign-up, 60 requests a minute per address and 50 MB files, and all eight calls answered keyless on 2026-12-25.

### What happens to a file I send?

The vendor states the file is written to a RAM disk under a random name inside an isolated container with no route to the Internet, processed by ExifTool 13.68 (plus qpdf for PDFs and c2patool for C2PA), and deleted before the answer; the access log holds no file name. For files that must not be uploaded, the browser workbench on exiftool.io runs ExifTool in WebAssembly on the device.

### Does an absent C2PA label mean the file is human-made?

No. The tool's own note says "No label does not mean a file is not AI-made", both in the response and on the page.

### Can it edit metadata as well as read it?

Yes. `exiftool_edit` sets `title`, `description`, `artist`, `copyright`, an exact `date`, a signed time `shift` or `location` on JPEG, PNG, WebP, HEIC, AVIF and TIFF, and re-reads the copy to verify every field landed.

### Which formats can be stripped?

JPEG, PNG, WebP, HEIC, AVIF and TIFF photos, MP4, MOV and M4V videos (including GoPro and DJI GPS tracks), PDFs (linearized with qpdf), and DOCX, XLSX and PPTX Office files.

## Related guides

- [photoproof MCP - Client Proofing for Photographers](/hermes/mcp/servers/external/photoproof-mcp/)
- [PageProofer MCP](/hermes/mcp/servers/external/pageproofer-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
