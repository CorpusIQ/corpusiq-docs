---
title: "New Skills - December 6, 2026 Evening"
description: "Skills.sh sweep (Dec 6 evening): 10 guides, 42,116 combined installs across 267 listings, led by pstack, dropshipping, Compose and SuperClaude."
canonical: "https://www.corpusiq.io/docs/hermes/skills/marketplace/new-dec6-2026-evening-skills/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skills.sh", "sweep", "marketplace", "hermes agent"]
---

# New Skills - December 6, 2026 Evening Sweep

Sweep of [skills.sh](https://skills.sh) for Hermes-relevant agent skills, cross-referenced against the existing catalog.

The standing 20-query window returned 890 unique listings with 69 new rows, 184 partial rows and 0 failed queries. Its largest new row carried 10,410 installs (outclass-design, a design-tool host page with no repository behind it), and the rest of the uncovered side was personal repositories in the single digits, so the window again carried nothing convertible on its own.

A 199-lane probe covered regulated and field professions, trades and home services, hospitality, logistics, public sector, education, nonprofit, finance operations, HR, insurance, real estate, construction, manufacturing, retail, developer platforms and role playbooks. It returned 5,060 rows with 0 failed lanes at 2.7-second pacing. Merging those rows with the standing window produced 5,617 distinct listings across 2,592 sources, and a plain-substring cross-reference against the skills tree left 2,121 sources without a catalog page. Thirty-two candidates were sized by exact source, and the probe understated most of them: equinor/fusion-skills read 475 rows in the probe against 40,671 exact installs, 404kidwiz/claude-supercode-skills read 1,971 against 20,036, and mdsmithaustin/pstack read 318 against 15,597.

## Sweep Summary

| Metric | Value |
|---|---|
| Unique listings in the standing 20-query window | 890 |
| New rows in the standing window | 69 |
| Partial rows in the standing window | 184 |
| Failed standing-window queries | 0 |
| Fresh probe lanes this fire | 199 |
| Rows returned by the probe | 5,060 |
| Distinct listings after the merge | 5,617 |
| Sources after the merge | 2,592 |
| Sources without a catalog page after the merge | 2,121 |
| Candidates sized by exact source | 32 |
| Exact-source packs built | 13 |
| Publishers published | 10 |
| Indexed listings behind those guides | 267 |
| Combined installs behind those guides | 42,116 |

## Publishers This Sweep

pstack Community Port (mdsmithaustin/pstack, 15.6K combined, 68 listings), Branded Dropshipping Skills (branded-dropshipping/skills, 7.3K combined, 15 listings), Compose Performance Skills (skydoves/compose-performance-skills, 4.8K combined, 26 listings), SuperClaude Skills (tony363/superclaude, 4.5K combined, 43 listings), Solo Founder Skills (whawkinsiv/solo-founder-skills, 3.1K combined, 71 listings), dev-agent-skills (fvadicamo/dev-agent-skills, 1.7K combined, 7 listings), Credyt AI Tools (credyt/ai-tools, 1.6K combined, 8 listings), CircleCI Skills (circleci-public/skills, 1.5K combined, 16 listings), PixVerse Skills (pixverseai/skills, 1.2K combined, 2 listings), Bug Hunter (codexstar69/bug-hunter, 921 combined, 11 listings).

## The Guides

- [pstack Skills - CLI-Agnostic Community Port Setup](/hermes/skills/catalog/mdsmithaustin-pstack-setup) - mdsmithaustin/pstack, 15.6K combined, 68 listings, 9 stars, MIT
- [Branded Dropshipping Skills - Ecommerce Operator Setup](/hermes/skills/catalog/branded-dropshipping-skills-setup) - branded-dropshipping/skills, 7.3K combined, 15 listings, 75 stars, NOASSERTION
- [Compose Performance Skills - Jetpack Compose Perf Setup](/hermes/skills/catalog/skydoves-compose-performance-skills-setup) - skydoves/compose-performance-skills, 4.8K combined, 26 listings, 537 stars, Apache-2.0
- [SuperClaude Skills - Claude Code Persona Suite Setup](/hermes/skills/catalog/tony363-superclaude-setup) - tony363/superclaude, 4.5K combined, 43 listings, 21 stars, MIT
- [Solo Founder Skills - Bootstrapped SaaS Setup](/hermes/skills/catalog/whawkinsiv-solo-founder-skills-setup) - whawkinsiv/solo-founder-skills, 3.1K combined, 71 listings, 275 stars, MIT
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup) - fvadicamo/dev-agent-skills, 1.7K combined, 7 listings, 72 stars, MIT
- [Credyt AI Tools - Usage-Based Billing Setup](/hermes/skills/catalog/credyt-ai-tools-setup) - credyt/ai-tools, 1.6K combined, 8 listings, 52 stars, none declared
- [CircleCI Public Skills - CI/CD Plugin Setup](/hermes/skills/catalog/circleci-public-skills-setup) - circleci-public/skills, 1.5K combined, 16 listings, 9 stars, none declared
- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup) - pixverseai/skills, 1.2K combined, 2 listings, 68 stars, MIT
- [Bug Hunter - Adversarial Code-Audit Setup](/hermes/skills/catalog/codexstar69-bug-hunter-setup) - codexstar69/bug-hunter, 921 combined, 11 listings, 619 stars, MIT

## Quality Tiers

One guide ships Green, two ship Yellow and seven ship Orange. Orange means at least one sampled skill carries a Fail cell on one of the three scanners, and each of those guides names the failing skills: the pstack port carries Snyk Fails on poteto-mode and interrogate, Branded Dropshipping carries seven Snyk Fails across its ad and research skills, SuperClaude carries a Trust Hub Fail on sc-mcp, Credyt carries a Snyk Fail on pricing-strategy, CircleCI carries a Snyk Fail on circleci-cli and a Trust Hub Fail on chunk-review, PixVerse carries a Snyk Fail on its generator skill, and Bug Hunter carries a Snyk Fail on its root skill. Two publishers declare no license at all (credyt/ai-tools and circleci-public/skills) and one reports NOASSERTION (branded-dropshipping/skills); all three record that gap in the guide.

## Method

Every guide carries the exact-source install rows, the full repository tree, the sampled skills.sh verdicts and the README quotes. Guide tables use the exact install integers from that snapshot, cross-checked by script against the source data, and every security verdict row is copied from the skills.sh sample rather than inferred. Frontmatter limits, section order, dash rules and the two-line footer are enforced by the same gates the catalog uses for every sweep.

## Notes for the Next Sweep

- The standing window is exhausted again: outside one design-tool host page its uncovered side is personal repositories under 20 installs.
- Three of the four largest sized sources have no public repository, so they cannot be packaged: equinor/fusion-skills (40,671 across 38 listings), 404kidwiz/claude-supercode-skills (20,036 across 96 listings) and shajith003/awesome-claude-skills (4,820 across 12 listings) all return 404 on the GitHub repository endpoint. The first two are the largest uncovered publishers this sweep has found and stay on the watch list in case an organisation renames or reopens the repository.
- Held with a reason each: nathan-gage/python-skills (994 across 3 listings, three skills total), odrobnik/tesla-fleet-api-skill (953, a single skill with no license and one Fail cell) and kiterlin/anti-defensive-writing (482, a single writing skill despite 2,582 stars).
- mdsmithaustin/pstack is a separate community port of poteto's workflows from the backnotprop/pstack suite already in the catalog; both pages now cross-link. Watch for the port's upstream sync workflow to change its skill count.
- The probe backlog carries 2,121 uncovered sources after this batch, which is the worklist for the next fire.
