---
title: "TextKit MCP: Counting What a Language Model Only Guesses"
description: "26 keyless read-only text tools where every count is returned by code, not estimated by the model: exact tokens, platform limits, hidden characters, em dashes, AI-heavy words and spam triggers."
category: "Developer Tools"
stars: "n/a (hosted; keyless, read-only)"
added: 2026-12-11
source: "mcp.so feed card of 2026-12-11 (submitted 09:09 PM) and the vendor README at github.com/santiagovitagliano-arch/textkit-mcp; POST initialize, tools/list and seven tools/call requests on https://textkit.tech/mcp read 2026-12-11 between 23:40Z and 23:58Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, text, tokenizer, content-ops, readability, keyless, read-only, remote-mcp]
last_updated: "2026-12-11"
---

# TextKit MCP

**A language model sees tokens, not letters, so every count it gives you about its own text is a guess.** Ask one how many characters fit in a LinkedIn post and it will answer with confidence and be wrong by a few dozen. The fix is not a better prompt. It is a tool that counts with code and returns JSON. TextKit is that tool: 26 read-only functions, no account, no key, one endpoint.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://textkit.tech/mcp
Auth:          none (no account, no key)
Tools:         26, all read-only
Protocol:      2025-06-18
Server:        tech.textkit/textkit
Registry:      official MCP Registry as tech.textkit/textkit
```

## The handshake, measured

`initialize` answered **200** with no credential as **tech.textkit/textkit** on protocol **2025-06-18**. `tools/list` returned **26** tools, every one declaring `readOnlyHint: true` and `destructiveHint: false`. Seven were called and all seven answered with structured JSON in under **1.5 s** wall.

## What it returned, driven

**A count, by code.** `count_tokens` on `How many tokens is this sentence?` returned exactly **7** tokens in `o200k_base`, **33** characters and **4.71** characters per token. That is the number a model cannot produce about its own input.

**A platform limit, per network.** `count_text` on our own tagline, "Consistent business answers you can trust. Same number in ChatGPT, Claude, Perplexity. Every time.", returned **98** characters, **85** without spaces, **14** words, **3** sentences, then the same text measured against six networks at once: X **98 of 280** with **182** left, Instagram **98 of 2200**, LinkedIn **98 of 3000**, SMS **98 of 160** with **62** left, Facebook and TikTok clear. X counts emoji and CJK at double weight, and the notes say so.

**A context window, per model.** `token_budget` on a 58-character sentence returned **15** o200k tokens and **11** model rows, each with its own window and answer allowance: GPT-6.2 Astra at a **1,050,000**-token window and **128,000** max output, Claude 5.5 at **1,000,000**, Gemini 4 at **1,048,576**, with `usable_input` after the reserve and a `fits` boolean per row. The estimates are labelled `estimate_o200k` with a high bound, and the exact count is a separate tool. That distinction is the honest part.

**An em dash, removed.** `remove_em_dashes` on the sentence "The build shipped (U+2014) and it worked (U+2014) on the first run." returned "The build shipped, and it worked, on the first run." with `stats: {"em": 2, "en": 0, "kept": 0, "changed": 2}`. Paired dashes become commas; single ones can become a comma, a period, a colon, a hyphen or a space.

**Invisible characters, found.** `find_invisible_characters` on a string seeded with four hidden code points returned `total: 4` and the list: **U+200B** zero-width space, **U+00A0** no-break space, **U+202F** narrow no-break space and **U+200D** zero-width joiner, each with a category and a count, plus the cleaned text.

**AI-heavy words, counted.** `check_ai_words` on a sentence built from them returned **5 flagged words in 16**, **312.5 per 1,000 words**, against a **315**-word list drawn from Kobak et al. 2025, with each word's overuse ratio: "underscores" **13.8x**, "delve" **7.9x**, "pivotal" **3.1x**, "seamless" **2.1x**, "comprehensive" **1.8x**. The tool prints its own boundary in the response: counts only, never a probability that a text was written by AI.

**A spam check, before sending.** `check_spam` on a deliberately bad email returned **2 things to look at** and **7 exclamation marks** (3 in the subject, 4 in the body, longest run 3), **25%** capital letters, no links, subject **15** characters and body **8** words, with every trigger phrase listed.

## The rest of the surface

The other tools are the same shape: `split_text` splits by characters, words, sentences, paragraphs or exact o200k tokens with overlap and `[1/N]` labels; `pack_context` fits several documents into one budget and reports which were included, truncated or dropped; `clean_ai_text` strips Markdown, straightens quotes and removes hidden Unicode; `keyword_density`, `readability` (Flesch, Flesch-Kincaid, Gunning Fog, SMOG), `compare_texts`, `hash_text`, `encode_decode`, `convert_table`, `extract_emails`, `line_tools`, `subtitles_to_text`, `format_linkedin`, `make_thread`, `cite_apa`, `roman_numerals`, `validate_json` and `repair_json`.

## Where this earns its place

Three of these tools are gates we already run in-house. Em dash removal is a hard rule on every CorpusIQ post, invisible-character detection is the class of defect that makes a "correct" string fail a literal comparison, and the token count is what the 60% saving claim is actually made of, since the whole argument is that formatting and skills move work out of the chat window. Having those three answers come from a keyless endpoint with JSON output instead of from a model's estimate is a measurable improvement, not a convenience.

The LinkedIn formatter and thread maker are the weaker pair: they convert Markdown to Unicode bold letters, which renders in some clients and not others, and a thread split by character count still needs a human to decide where the argument breaks.

## Limits

Text is English and Spanish for the language-specific tools (stop words, readability, citation conventions, spam triggers). Token counts are exact only for the two OpenAI encodings; every other model is an estimate with a stated method. Subtitle parsing covers SRT, WebVTT and SBV, including YouTube auto-captions. Nothing is stored and nothing is written, so there is no account to manage and nothing to revoke.
