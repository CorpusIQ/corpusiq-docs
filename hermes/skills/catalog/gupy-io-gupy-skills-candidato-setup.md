---
title: "Gupy Skills Candidato - Job Search Skills Setup"
description: "gupy-io/gupy-skills-candidato: 0.5K combined installs across 6 listings; skills to support candidates on the Gupy job portal, in Portuguese."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gupy-io-gupy-skills-candidato-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "jobs", "careers", "recruiting", "gupy"]
---

# Gupy Skills Candidato - Setup Guide

**Source:** [gupy-io/gupy-skills-candidato](https://www.skills.sh/gupy-io/gupy-skills-candidato) via skills.sh - 0.5K combined installs across 6 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 38 stars, no LICENSE file, `main` branch, last pushed 2026-07-14, skills at `skills/<name>/SKILL.md` with evals, references and scripts (20 files).
**Category:** Job search / candidate career skills
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 16 Pass, 2 Warn, 0 Fail.

Gupy Skills para Candidatos is a public collection of Agent Skills from Gupy, the Brazilian recruitment platform, to support candidates through the job journey: improving their Gupy profile, understanding how Gupy's AI screening works, and comparing open roles. The skills are written in Portuguese and follow the open SKILL.md standard.

Three skills are documented in the repo (analise-de-curriculo, guia-de-triagem and radar-de-vagas); the README also lists the display names "Melhorar meu curriculo", "Guia de triagem" and "Mapa de atratividade de vagas". The other three indexed listings have no SKILL.md counterpart in the current tree.

## Installation

The repo README recommends the Skills CLI (Node.js 18+):

```bash
npx skills add gupy-io/gupy-skills-candidato --list
npx skills add gupy-io/gupy-skills-candidato
```

Install one skill globally for Cursor:

```bash
npx skills add gupy-io/gupy-skills-candidato --skill analise-de-curriculo -g -a cursor -y
```

Manual install copies each `skills/<name>/` folder to the agent's skills directory. An optional Gupy MCP (public job data only) can enrich analise-de-curriculo; the skills work without it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| analise-de-curriculo | 178 | Profile and curriculum review: Gupy profile checklist, experience diagnosis and per-area keywords. |
| guia-de-triagem | 149 | Explain how Gupy's AI screens, what it does not judge, and who decides advancement. |
| radar-de-vagas | 147 | Compare jobs and companies across six dimensions with an optional radar export. |
| melhorar-meu-curriculo | 9 | Profile improvement listing ("Melhorar meu curriculo") with no SKILL.md in the current tree; covered by analise-de-curriculo. |
| mapa-atratividade-vagas | 7 | Job attractiveness map listing ("Mapa de atratividade de vagas") with no SKILL.md in the current tree; covered by radar-de-vagas. |
| como-a-ia-avalia | 7 | How Gupy's AI evaluates candidates listing with no SKILL.md in the current tree; covered by guia-de-triagem. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Job-search support is a high-anxiety, high-volume use case where a bad answer ("the AI rejected you automatically") does real harm. Gupy's guia-de-triagem is explicit about what the AI does and does not judge (age, race, gender, name and location are not used) and who actually decides, which is the honest framing candidates need.

The skills also model trigger discipline: each SKILL.md lists when to trigger and, just as important, when not to (for example, do not use analise-de-curriculo for interview prep or general spelling fixes). That kind of negative instruction keeps an agent from over-applying a skill.

For builders serving Portuguese-speaking users, this is a compact, working example of a localized skill collection with evals, a scoring rubric and a per-tool install matrix.

## Usage

| You say | What happens |
|---|---|
| "Quero melhorar meu curriculo na Gupy" | Runs analise-de-curriculo to audit the profile and suggest per-area keywords. |
| "A IA da Gupy esta me recusando automaticamente?" | Runs guia-de-triagem to explain how the AI orders profiles and who decides. |
| "Estou indeciso entre aplicar no Itau ou no Nubank" | Runs radar-de-vagas to compare the two roles across six dimensions. |
| "O que esta faltando no meu cadastro?" | Runs analise-de-curriculo against the profile checklist. |
| "Quem decide se eu passo de fase?" | Runs guia-de-triagem to explain the human decision point. |
| "Compara vagas de analista de dados senior remoto" | Runs radar-de-vagas to build the comparison table and radar. |

## Verification

Confirm a sample skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gupy-io/gupy-skills-candidato/main/skills/analise-de-curriculo/SKILL.md | head -12
```

After install, list the installed skills and confirm the trigger names:

```bash
npx skills list
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| analise-de-curriculo | Pass | Pass | Pass |
| guia-de-triagem | Pass | Pass | Pass |
| radar-de-vagas | Pass | Pass | Warn |
| melhorar-meu-curriculo | Pass | Pass | Pass |
| mapa-atratividade-vagas | Pass | Pass | Warn |
| como-a-ia-avalia | Pass | Pass | Pass |

The sample covers all 6 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; radar-de-vagas and mapa-atratividade-vagas carry a Snyk Warn, and there are no Fails. The optional MCP reads only public job data and never touches your logged-in profile, but re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 497 combined installs across 6 indexed listings; 38 GitHub stars; no LICENSE file; last pushed 2026-07-14. Counts drift over time.
- Three indexed listings (melhorar-meu-curriculo, mapa-atratividade-vagas, como-a-ia-avalia) have no SKILL.md counterpart in the current tree; the README's three display names map to the three documented skills.
- There is no LICENSE file in the repo; treat the code as all-rights-reserved until Gupy clarifies terms.
- The skills are Portuguese-first and Gupy-specific; they do not generalize to LinkedIn or other ATS platforms.
- The README notes the repository will grow with new skills; the published skill set may expand.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask in natural language and let the agent pick the skill; if it does not trigger, invoke by name ("Use a skill analise-de-curriculo...").
- The optional Gupy MCP only enriches analise-de-curriculo; guia-de-triagem works with no MCP and no account.
- Read the do-not-trigger lines in each SKILL.md to keep the agent from over-applying a skill.
- Update with `npx skills update analise-de-curriculo -y` for one skill or `npx skills update -y` for all.
- The skills orient, they do not guarantee approval; the README says so explicitly, so set candidate expectations accordingly.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
