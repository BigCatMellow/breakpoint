# Breakpoint technical knowledgebase

Research baseline: [project revision 7a33d55](https://github.com/BigCatMellow/breakpoint/tree/7a33d5516fa7dfbcd758292eed1c227ae94aee25), 2026-12-04. This is a reusable map of game systems, not a replacement for the development logs or an assertion that every named record has known semantics.

## Start here

| Area | Reference |
| --- | --- |
| Archive layers, DB framing, serialization and compatibility | [Engine and database](engine-and-database.md) |
| Encounter selection, squads, world cells and map coordinates | [World and patrols](world-and-patrols.md) |
| NPC composition, perception, combat and reinforcements | [Actors and AI](actors-and-ai.md) |
| Identification, HUD and lifecycle | [Markers and presentation](markers-and-presentation.md) |
| Research priorities and repeatable experiments | [Research agenda](research-agenda.md) |

## Evidence contract

- LOCAL STATIC: parsed local bytes, identities, sizes and graph edges recorded by earlier sessions; not a live runtime call graph.
- LOCAL OFFLINE: reproduced scratch serialization or standalone tests.
- PLAYER OBSERVED: reported in-game observation; not controlled repeatability unless stated.
- UPSTREAM STATIC / AUTHOR REPORTED: external source evidence, not automatically true of our build.
- HYPOTHESIS / UNKNOWN: proposed interpretation or missing evidence.

For additions record date, game build, source revision or artifact hash, record identity/type, exact coordinate system for offsets, evidence category, method, limitations, dependencies and a discriminating test. Use ClassID plus type rather than names alone. Do not publish proprietary payloads, binaries, private paths or third-party archives. Prefer links and original summaries; check licenses before copying code.

Current priority remains the [tacmap calibration](../tools/map_coordinates/README.md); patrol attribution and marker interfaces follow. Read [AGENTS.md](../AGENTS.md) before work. No additional module or live installation is authorized by this index.
