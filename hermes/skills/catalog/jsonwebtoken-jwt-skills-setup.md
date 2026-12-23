---
title: "JWT Skills - Token Decode Encode Validate Setup"
description: "jsonwebtoken/jwt-skills: 2.3K combined installs across 3 indexed listings; agent skills to decode, encode and validate JSON Web Tokens."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jsonwebtoken-jwt-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "jwt", "authentication", "security"]
---

# JWT Skills - Setup Guide

**Source:** [jsonwebtoken/jwt-skills](https://www.skills.sh/jsonwebtoken/jwt-skills) via skills.sh - 2.3K combined installs across 3 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 27 stars, GitHub license NOASSERTION (the repo LICENSE and README state Apache-2.0), `main` branch, last pushed 2026-04-07, skills at the repo root as `jwt-<name>/SKILL.md`, 7 files.
**Category:** Security / authentication (JWT decode, encode, validate)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

jsonwebtoken/jwt-skills is a three-skill suite from the jsonwebtoken (jwt.io) project that teaches an agent to decode, encode and validate JSON Web Tokens. Each skill handles one JWT operation with explicit safety rules around secrets, signatures and algorithm confusion, and the suite covers HMAC, RSA and ECDSA with shared secrets, PEM keys or JWKS endpoints.

The suite is published by Okta, the copyright holder behind jwt.io, under the Apache-2.0 license. It is prompt-and-script only, with no installable dependencies.

## Installation

```bash
npx skills add jsonwebtoken/jwt-skills
```

Install a single skill instead:

```bash
npx skills add jsonwebtoken/jwt-skills -s jwt-decode
```

Once installed, the skills activate automatically on relevant prompts; you can also invoke them directly with slash commands like `/jwt-decode <token>`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jwt-decode | 849 | Decode and inspect a JWT without verification: header, payload, claims, and flags for alg none or missing expiration. |
| jwt-validate | 755 | Verify a JWT signature and validate expiration, claims and structure against secrets, PEM keys or a JWKS endpoint. |
| jwt-encode | 733 | Create and sign a JWT for testing and development, with HMAC, RSA and ECDSA algorithms. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

JWTs show up constantly in agent work: debugging an auth failure, generating a test token, or checking whether a token is expired. These three skills give an agent the correct procedure for each case instead of leaving it to improvise with a base64 decoder. The safety rules are the real value: secrets are passed via environment variables rather than command-line arguments, alg none tokens are always flagged, and signature verification never trusts the token's alg header. That last rule blocks algorithm-confusion attacks, a class of mistake an unaided model can make. The skills also flag that JWTs are encoded, not encrypted, so an agent does not treat a payload as private.

## Usage

| You say | What happens |
|---|---|
| "Decode this JWT" | jwt-decode shows the header, payload and claims without verifying, flagging alg none or missing expiration. |
| "Verify this token" | jwt-validate checks the signature, expiration and claims and reports whether the token is valid. |
| "Create a test JWT" | jwt-encode signs a token with HMAC, RSA or ECDSA for testing. |
| "Validate this token against my JWKS" | jwt-validate fetches keys from the JWKS endpoint and verifies the signature. |
| "Is this token expired?" | jwt-validate reports expiration and structural issues. |
| "Sign this payload with RSA" | jwt-encode creates an RSA-signed token from the payload. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/jsonwebtoken/jwt-skills/main/jwt-decode/SKILL.md | head -20
```

After installing, confirm the three skill directories exist at the repo root and read the frontmatter descriptions to confirm the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jwt-decode | Pass | Pass | Pass |
| jwt-validate | Pass | Pass | Pass |
| jwt-encode | Pass | Pass | Pass |

All three sampled skills pass every scanner. The suite handles sensitive material by design: secrets are passed via inline environment variables rather than literal command-line arguments, alg none tokens are always flagged, and signature verification never trusts the token's alg header, which blocks algorithm-confusion attacks.

## Limitations

- Snapshot data, verified 2026-12-23: 2,337 combined installs across 3 indexed listings; 27 GitHub stars; GitHub license NOASSERTION (Apache-2.0 per LICENSE); last pushed 2026-04-07. Counts drift over time.
- GitHub reports the license as NOASSERTION while the repo LICENSE and README state Apache-2.0; treat the README as authoritative.
- These skills decode, encode and validate tokens, not build a full authentication server.
- The README warns the skills are powered by AI agents and can make mistakes; double-check output before using tokens or validation results in production.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [AAHL Skills - Smart Home & TTS Setup](/hermes/skills/catalog/aahl-skills-setup)
- [Agentic Gamedev Skills - Mini-Game and Godot Workflows](/hermes/skills/catalog/abagames-agentic-gamedev-skills-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use jwt-decode for inspection only; it does not verify, so never trust its output for authorization.
- Reach for jwt-validate with a JWKS endpoint when you need signature verification against rotating keys.
- Prefer jwt-encode only for testing and development tokens, never for production issuance.
- Install a single skill with `-s` when you only need one operation, to keep the skills directory small.
- Remember JWTs are encoded, not encrypted; the skills flag sensitive data in payloads for that reason.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
