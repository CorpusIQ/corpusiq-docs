---
title: "Backrow - Live Presentations With Polls, Quizzes and Results"
description: "Hosted MCP that writes 1920x1080 slides in your house style, then runs the talk: phone polls, quizzes, word clouds and results."
category: "Productivity"
stars: "n/a (hosted vendor endpoint; OAuth 2.1, subscription or credits)"
added: 2026-12-06
source: "the mcp.so /feed card created 2026-12-06T07:28:28Z and its detail page read at 03:10 MST; https://joinbackrow.com/backrow-for-ai.md read at 03:12 MST (the connector's own agent-facing document: connect steps, all 126 tools with parameters, price and limits); POST initialize on https://joinbackrow.com/api/mcp answering 401 with a resource_metadata pointer"
relevance: "★★"
tags: [mcp, discovery, sweep, night, presentations, slides, events, polls, quizzes, word-cloud, audience-response, oauth, remote-mcp, productivity]
last_updated: "2026-12-06"
---

# Backrow

**A presentation tool that an agent builds and then runs. The slides are HTML on a 1920x1080 canvas in the organization's own house style, the audience joins by QR code with no app and no account, polls and quizzes are drawn into the slide's own design rather than pasted on top, and when the talk ends the results are readable as data - per session, across sessions, and as an export.**

The catalog already carries slide generators - [MagicSlides](/hermes/mcp/servers/external/magicslides-mcp/) turns a topic into a deck with templates and export. Backrow is a different shape: the deck is only the first half. The second half is the room, and the reason an operator would connect it is that the questions asked in a town hall, a training session or a workshop come back as fields and numbers the assistant can summarise, instead of as a screenshot of a bar chart.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://joinbackrow.com/api/mcp
Auth:          OAuth 2.1 with PKCE; sign-in with Google (Microsoft for Enterprise)
Tools:         126, each with a parameter schema in the publisher's agent document
Languages:     slides in English, Dutch and French at once
Hosting:       EU, stated on the vendor's agent page
```

## The handshake, measured

`POST https://joinbackrow.com/api/mcp` with a JSON-RPC `initialize` and no credential answered **401** with a `WWW-Authenticate: Bearer` challenge naming `resource_metadata="https://joinbackrow.com/.well-known/oauth-protected-resource"` and `error="invalid_token"`, and the body says plainly `{"error":"invalid_token","error_description":"Sign in to Backrow first"}`. So the endpoint is live, it is OAuth-gated at the transport, and the discovery document is named in the refusal rather than hidden behind a login page.

The tool surface does not need a session to be read. Backrow publishes the connector's own agent-facing document at `https://joinbackrow.com/backrow-for-ai.md` (**200**, 231,100 bytes), generated from the connector itself, and it carries every tool with its parameters, its required fields, its defaults and a `changes data` marker where a call writes. That is a more complete tool reference than most listings publish after an account is made.

## What the 126 tools do

| Group | Tools | Notes from the publisher's document |
|---|---|---|
| Read the format first | `get_design_guide`, `get_house_style`, `get_examples`, `get_example` | the slide format, the organization's style, and finished examples before anything is written |
| Presentations | `create_presentation`, `import_pdf`, `request_upload`, `check_upload`, `confirm_upload`, `list_presentations`, `get_presentation`, `use_presentation`, `delete_presentation` | `import_pdf` turns every PDF page into a slide; an existing PowerPoint, Keynote or Google Slides deck enters as a PDF |
| Slides | `put_slides`, `put_slide`, `get_slide`, `edit_slide`, `move_slide`, `delete_slide` | `put_slides` writes all slides in one call and returns a check report to act on; `fonts` takes up to four Google Fonts families |
| Live moments | `create_poll`, `update_poll`, `create_word_cloud`, `update_word_cloud`, `create_quiz`, `update_quiz`, `delete_poll` | polls, word clouds and quizzes are objects on a slide, not slides of their own |
| Images | `search_images`, `upload_image`, `list_images`, `delete_image` | |
| Look before the room does | `preview_slide`, `preview_presentation` | renders the slide with sample results |
| Run the talk | `prepare_session`, `get_live_session`, `show_on_phones`, `close_poll`, `quiz_step`, `set_beamer_screen`, `beamer_control`, `moderate_question`, `hide_word`, `set_room_settings`, `rename_session`, `end_session`, `reopen_session` | `prepare_session` returns the join link, the QR code and the presenter, beamer and remote links |
| After the talk | `list_sessions`, `get_session_results`, `get_results`, `compare_sessions`, `export_results`, `get_session_pdf`, `share_slides_with_room` | results per session, one poll across sessions, a comparison, an export and a session PDF |
| Sharing and people | `share_presentation`, `create_guest_link`, `list_guest_links`, `revoke_guest_link`, `list_people`, `add_person`, `set_role`, `remove_person` | |
| Privacy and data | `get_privacy`, `set_retention`, `delete_signups`, `delete_session_data` | retention is a setting an assistant can read and the account owner sets |
| Billing | `get_credits`, `buy_credits`, `get_plan`, `subscribe`, `buy_event_package` | money tools answer first with what they would do and act only on `confirm: true` |
| Events | `create_event`, `update_event`, `list_events`, `get_event`, `set_running_order`, `get_event_screen`, `edit_event_screen`, `put_event_screen`, `preview_event_screen`, `delete_event`, `archive_event`, `mark_talk_ready`, `check_confirmation`, `start_event`, `invite_speaker`, `manage_speaker` | a day with several talks on one screen: the programme, the running order, and a confirmation step before a talk goes live |
| Room games | `create_wheel`, `update_wheel`, `spin_wheel`, `create_draw`, `update_draw`, `draw_winner`, `create_open_question`, `update_open_question`, `moderate_answer`, `create_signup_form`, `update_signup_form`, `list_signup_questions`, `delete_signup_question` | a spinning wheel, a random winner draw, an open question wall and a sign-up form |
| Languages and versions | `set_presentation_languages`, `get_translations`, `translate_question`, `make_version` | the same questions in three languages rather than three decks |
| Phones and beamer | `list_phone_styles`, `create_phone_style`, `update_phone_style`, `delete_phone_style`, `set_presentation_phone_style`, `put_beamer_screen`, `get_beamer_screen`, `edit_beamer_screen`, `remove_beamer_screen`, `preview_beamer_screen` | the look of the audience's phone, and the screen on the wall between talks |

Two design choices are worth more than the count. The results tools are first-class rather than an afterthought: `get_results` reads one poll across every session it ran in, `compare_sessions` puts two of them side by side, and `export_results` returns the data, which is what makes a talk produce a record instead of a memory. And the destructive and money tools are gated in the protocol: they answer first with what they would do and act only on `confirm: true`, while anything that would hurt people or data (ending a session, deleting sign-ups) has to be confirmed in Backrow itself.

## Price and limits

The publisher's numbers, in euros excluding VAT (21% for Belgian customers, reverse charge for EU businesses with a VAT number):

- **To start:** 3 free credits once per organization, 3 sessions up to 200 phones each. There is no permanent free plan.
- **Credits:** one credit is one live session with every question in it included - polls, word clouds, quizzes, open questions, Q&A, feedback, sign-ups, wheels and draws as many as you like. A session costs **1 credit up to 200 phones**, **3 credits up to 1,000**, **20 credits up to 5,000**, booked on the room's first answer, and a test session of up to four phones is free.
- **Packs:** 1 credit **€7**, 10 credits **€60**, 50 credits **€250**. Credits belong to the organization, never expire, and unused credits are refunded in full within 14 days.
- **Subscription, per user:** **€20 a month billed yearly (€240)** or **€35 month to month**, 1 to 4 users, up to 1,000 phones, unlimited sessions, one live session at a time. From 5 users, yearly only at **€18 per user a month**, up to 2,000 phones. Enterprise from 10 users on quote, about **€35 per user a month**, 5,000+ phones, guest speakers and unlimited events.
- **Other currencies:** the document lists USD, GBP, AUD, CAD, CHF and JPY prices per user a month, billed yearly or monthly, converted by Stripe at checkout.

## Limits recorded

- **Nothing was authenticated and nothing was driven.** The account, the Google sign-in and the credits are outside a sweep's authority, so the 126 tools, their parameters and every price above are the publisher's document, labelled as declared rather than measured.
- **The measured facts are the endpoint and the refusal:** `initialize` **401** with an OAuth `resource_metadata` challenge, and the agent document at **200** carrying all 126 tool schemas.
- **Sign-in is Google** (Microsoft for Enterprise accounts). The document states plainly that **SAML single sign-on is not available yet**, and that Backrow **sends no email** of its own.
- **A real session costs a credit** whether three phones answer or two hundred, so the cost model rewards big rooms and punishes a quick rehearsal on a real session - use the free test session for that.
- **This is an event tool, not a business-system connector.** Nothing here reads a CRM, an accounting system or a data warehouse; the value is the room and the results, and an operator who needs the numbers in a warehouse should export them with `export_results`.

## Connect it

```
claude mcp add --transport http backrow https://joinbackrow.com/api/mcp
```

```json
{
  "mcpServers": {
    "backrow": {
      "type": "http",
      "url": "https://joinbackrow.com/api/mcp"
    }
  }
}
```

In Claude (web, desktop, mobile): Settings, Connectors, Add custom connector, paste the address, Connect, then sign in with Google. In ChatGPT the connector needs a Plus plan or above with developer mode on, and OAuth chosen as the sign-in.

**See also:** [MagicSlides MCP](/hermes/mcp/servers/external/magicslides-mcp/), [Screenpipe MCP](/hermes/mcp/servers/external/screenpipe-mcp/)
