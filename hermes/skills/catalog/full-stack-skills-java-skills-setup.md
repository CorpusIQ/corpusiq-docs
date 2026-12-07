---
title: "Java Skills - MyBatis, Jackson and JUnit Patterns"
description: "full-stack-skills/java-skills: 4.0K combined installs across 45 listings; Java patterns for MyBatis, Jackson, Redis, Lombok and JUnit testing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/full-stack-skills-java-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "java", "mybatis", "jackson", "junit"]
---

# Java Skills - Setup Guide

**Source:** [full-stack-skills/java-skills](https://www.skills.sh/full-stack-skills/java-skills) via skills.sh - 4.0K combined installs across 45 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [full-stack-skills/java-skills](https://github.com/full-stack-skills/java-skills), 11 stars, Apache-2.0 license, branch main, last pushed 2026-10-11, not archived. Each skill is a self-contained SKILL.md under skills/<name>/ with examples/ and references/ folders; the OpenSpec workflow skills also ship under .agents/skills/.

**Category:** Java development patterns - MyBatis and MyBatis-Plus ORM, Jackson JSON, Redis and Redisson caching, Lombok, JUnit 5 and Mockito testing, plus EasyExcel read/write/fill.

**Quality Tier:** 🟡 Yellow - the sampled skills carry Warn verdicts but no Fail.

java-skills is a curated collection of agent skills from the Full Stack Skills ecosystem maintained by PartMe.AI. The suite distills best-practice patterns from official documentation into on-demand SKILL.md files: MyBatis and MyBatis-Plus ORM patterns, Jackson JSON serialization, Redis and Redisson caching with distributed locks, Lombok annotation rules, JUnit 5 plus Mockito testing, and EasyExcel for Excel read/write/fill work.

Each pattern skill shares one shape: a SKILL.md, an examples/<lib>-realworld.md, and a references/<lib>-resources.md, and each corrects the most common LLM mistakes for its topic, for example reaching for reflective BeanUtils instead of compile-time MapStruct, or mixing StringRedisTemplate with RedisTemplate. The README documents 35 registered skills while the index carries 45 listings, and several skills ship bilingual Chinese and English content.

## Installation

```bash
npx skills add full-stack-skills/java-skills
```

Or install individual skills:

```bash
npx skills add full-stack-skills/java-skills --skill <skill-name>
```

Manual Claude Code installation:

```bash
git clone https://github.com/full-stack-skills/java-skills.git
cp -r java-skills/skills/* .claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mybatis-plus-patterns | 155 | MyBatis-Plus enhanced ORM: LambdaQueryWrapper over QueryWrapper, pagination, optimistic locking, logical delete, auto-fill, and full-table-update protection. |
| mybatis-patterns | 133 | MyBatis core ORM: XML vs annotation SQL, ResultMap reuse, association and collection joins, pagination plugin, SQL injection protection, and dynamic SQL. |
| java-development-manual | 130 | Alibaba Java development handbook conventions across programming, exceptions and logging, unit testing, security, MySQL, project structure and design. |
| junit-mockito-patterns | 130 | JUnit 5 and Mockito testing: @ExtendWith, @Mock and @InjectMocks, FIRST isolation, sliced tests, BDDMockito, ArgumentCaptor, and parameterized tests. |
| redis-redisson-patterns | 123 | Redis and Redisson caching plus distributed locks: key naming, TTL, serialization choice, lock modes, and breakdown, penetration and avalanche protection. |
| mapstruct-patterns | 123 | MapStruct best practices: mapper definitions, Spring injection strategy, nested mapping, @Qualifier over @Named, and Lombok integration. |
| java-conventions | 122 | Unified Java coding and comment conventions: SLF4J and Lombok logging, Bean annotation choice, null checks, and utility class priority order. |
| java-code-comments | 122 | Add class-level, method-level and field-level Java comments and Javadoc following industry standards. |
| jackson-patterns | 120 | Jackson JSON serialization: date formats, null handling, @JsonView layering, ObjectMapper singleton, TypeReference deserialization, and Spring Boot integration. |
| guava-patterns | 115 | Google Guava patterns: immutable collections, Cache selection, Joiner and Splitter, CharMatcher, Preconditions, and CaseFormat. |
| hutool-patterns | 112 | Hutool Chinese Java utility library: a Guava and Apache Commons selection matrix, common string, date, file and HTTP methods, and BeanUtil vs MapStruct. |
| lombok-patterns | 111 | Lombok annotation rules: @Data, @Builder and @Slf4j combinations, equals and hashCode inheritance traps, Jackson and MyBatis interop, and @SuperBuilder. |
| xxl-job-patterns | 108 | XXL-JOB distributed scheduling: @XxlJobCron annotation, XxlJobTemplate programmatic task management, executor config, and Micrometer metrics. |
| commons-patterns | 107 | Apache Commons patterns: StringUtils null handling, Commons IO line iteration, FilenameUtils normalization, and Collections4 set operations. |
| caffeine-patterns | 103 | Caffeine local cache: local vs remote cache decisions, expiration strategies, CacheLoader, Spring Cache integration, and eviction policies. |
| easyexcel-write | 101 | EasyExcel programmatic Excel writing: minimal write APIs, multi-level headers, annotations, styles, merged cells, and image export. |
| easyexcel-read | 101 | EasyExcel Excel reading: listener pattern, synchronous reads, multi-sheet, converters, exception handling, and model-less reads. |
| easyexcel-fill | 100 | EasyExcel template filling: object, list and horizontal composite fills, Spring Boot integration, and report generation from .xlsx templates. |

The remaining 27 indexed listings range from 24 to 98 installs.

## Why This Matters for Hermes Agents

Java agents tend to produce code that compiles but ignores the patterns the ecosystem expects, and the mistakes are predictable. An agent that defaults to reflective BeanUtils instead of MapStruct, or that mixes StringRedisTemplate with RedisTemplate, or that skips equalsAndHashCode callSuper on an inherited Lombok entity, is writing bugs a senior reviewer would catch on sight. These skills give an agent that judgment as a set of discrete, citable rules, each with trigger vocabulary and a correction of the most common LLM failure for its topic. The pattern skills are distilled from primary sources, so an agent can cite the official guide rather than its own recollection. For a team building Spring Boot services, the value is a consistent, source-grounded baseline across ORM, serialization, caching and testing, which is exactly the layer where agents otherwise drift between projects.

## Usage

| You say | What happens |
|---|---|
| "Add comments to this Java service" | java-code-comments scans the codebase and adds class, method and field Javadoc in the right order. |
| "Review this Java code against the Alibaba handbook" | java-development-manual checks naming, exception handling, security and structure conventions. |
| "Mock these external dependencies in my unit test" | junit-mockito-patterns applies JUnit 5 and Mockito rules with FIRST isolation and BDDMockito. |
| "Set up Redis caching with a distributed lock" | redis-redisson-patterns picks key naming, TTL and a Redisson lock mode for the workload. |
| "Generate an Excel export from my data" | easyexcel-write builds the write path with annotations, styles and web download. |
| "Fill an .xlsx template for pay slips" | easyexcel-fill maps Java objects into a template with list and horizontal composite fills. |
| "Configure JSON dates and nulls the right way" | jackson-patterns fixes ObjectMapper date formats and null serialization rules. |

## Verification

```bash
# Read one skill contract before installing
curl -fsSL https://raw.githubusercontent.com/full-stack-skills/java-skills/main/skills/mybatis-plus-patterns/SKILL.md | head -n 12
# Confirm installed skills are present
ls .claude/skills/ | grep -E 'mybatis|jackson|junit'
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mybatis-plus-patterns | Pass | Pass | Pass |
| mybatis-patterns | Pass | Warn | Pass |
| java-development-manual | Pass | Pass | Pass |
| junit-mockito-patterns | Pass | Pass | Pass |
| redis-redisson-patterns | Pass | Pass | Pass |
| mapstruct-patterns | Pass | Pass | Pass |
| java-conventions | Pass | Pass | Pass |
| java-code-comments | Pass | Pass | Pass |

Of the 8 sampled skills, mybatis-patterns carries a single Socket Warn verdict; none fail.

## Limitations

- Snapshot data, verified December 7, 2026: 4,011 combined installs across 45 indexed listings; 11 GitHub stars; Apache-2.0 license; last pushed 2026-10-11. Counts drift over time.
- The README documents 35 registered skills, but the index carries 45 listings; the extra listings include OpenSpec workflow skills under .agents/skills/ rather than skills/.
- The easyexcel-patterns listing (24 installs) has no in-tree counterpart under skills/ in the current tree.
- Several skills are documented Chinese-first (README.zh-CN.md and bilingual SKILL.md descriptions).
- The skills.sh security scanners sampled 8 of the 45 listings; the other 37 carry no verdict.

## Related

- [Claude Code Java - Spring and JVM Review Suite](/hermes/skills/catalog/claude-code-java-setup)
- [Java Development Plugin - 12-Skill Java Engineering Setup](/hermes/skills/catalog/custom-plugin-java-setup)
- [Developer Kit - Java and TypeScript Skill Suite Setup](/hermes/skills/catalog/developer-kit-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat the -patterns skills as pairs: mybatis-patterns covers XML and ResultMap, mybatis-plus-patterns covers the enhanced mapper layer.
- Prefer MapStruct over reflective BeanUtils for object mapping; the skill states why compile-time wins.
- Keep the Redisson lock release in a finally block and remember the watch dog does not extend a leaseTime you set yourself.
- For JSON, configure one shared ObjectMapper singleton instead of building a new one per call.
- The README is bilingual; the zh-CN copy and several SKILL.md files carry the Chinese originals if you need them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
