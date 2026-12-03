# Patrol expansion — investigation 01

Date: 2026-12-03 | Status: research / not implemented | Target: solo PvE

## Objective and scope

Make roaming infantry encounters less trivial without making individual enemies tougher or changing their accuracy, health, damage, detection, or AI. First prove a specific existing three-person ambient foot patrol can spawn five functioning soldiers. Later investigate variable groups of 5–8, with some 2–3-person patrols retained. Larger groups should create more interesting choices, not constant combat. Sizes and distributions beyond the initial prototype are provisional.

Non-goals: increase global encounter density, replace civilians, overhaul reinforcements, change mission/scripted spawns, modify competitive gameplay, or circumvent anti-cheat. Keep marker research independent. No game files, proprietary extracted payloads, third-party mod archives, or personal paths in this repo.

## Evidence and precedents

Evidence levels: UPSTREAM OBSERVED = community investigator reports direct byte analysis; AUTHOR REPORTED = mod author describes behavior; COMMUNITY REPORTED = third-party report; HYPOTHESIS = not verified. None of these establish behavior on our installation.

| Source | Evidence | Relevance and caveat |
|---|---|---|
| [Fear the Radio](https://www.nexusmods.com/ghostreconbreakpoint/mods/1102) | AUTHOR REPORTED (indexed description; full page unavailable) | Road patrols reportedly change from one vehicle to two loaded vehicles. Reinforcement variety is also modified. Closest precedent for population changes, not proof of foot-squad expansion. |
| [Fear the Radio discussion](https://www.nexusmods.com/ghostreconbreakpoint/mods/1102?tab=posts) | COMMUNITY REPORTED | Named road/crew files listed below; reported vehicle-mod conflicts. Validate against actual package and build. |
| [Increased Enemy Presence in Bases](https://www.nexusmods.com/ghostreconbreakpoint/mods/1188?tab=description) | AUTHOR REPORTED | Substitutes soldiers for civilian NPCs; changes composition, not necessarily total NPC counts. Not our intended solution. |
| [Authentic Warfare Overhaul](https://www.nexusmods.com/ghostreconbreakpoint/mods/13?tab=description) | AUTHOR REPORTED | Related gameplay overhaul and compatibility lead, not proof of infantry group-size edits. |
| [Community report](https://www.reddit.com/r/GhostRecon/comments/1iqlpax) | COMMUNITY REPORTED | Reports more roaming foot and vehicle patrols in a combined mod setup; cannot isolate group size, frequency or cause. |
| [AI and NPC behavior](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/docs/14-ai-and-npc-behaviour.md) | UPSTREAM OBSERVED | Gameplay container structure, mod diffs, reference resolution and limitations. |
| [AI DB catalog](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/reference/ai-db-records.md) | UPSTREAM OBSERVED | Names, schema identifiers, counts and sizes; names do not establish field semantics. |

Upstream repository snapshot: 6ab413bfe34e697f59ffa8bd30f44a1469262539. Snapshot reference is provenance, not proof of compatibility. See also [upstream README](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/README.md).

## Technical map and prioritized candidate records

Upstream places the gameplay database in entry 0x104634F921 in DataPC.forge and DataPC_patch_01.forge. The patch layer overrides whole forge entries/containers; individual DB-record overlay is a research comparison, not a proven runtime merge. See [investigation 02](patrol-investigation-02.md). Their catalog reports 61,426 base records, 61,462 in a post-October 8, 2026 vanilla patch. These counts are upstream, not our measurements. ATK can unpack and repack but does not provide gameplay DB classes as editable XML. Use record-level comparison and identity-preserving edits rather than assuming an exposed configuration menu.

The following sizes are payload bytes, not necessarily the length of ATK's extracted file; a typical extracted record has a leading FileHeader byte. Do not confuse type ID, record ClassID, archive entry ID or embedded object ID.

| Priority | Record or family | Catalog evidence | Question to resolve |
|---|---|---|---|
| 1 | DBWildPatrolConfigSettings | 1 × 466 B; 0xe2807e4e | Is ambient foot-patrol composition or a pointer to the generator here? |
| 1 | DBPatrolConfig | 3 × 111 B; 0xff90e7e7; names Test_DroneHumains, Test, Test_Goliath | Test variants may reveal structure but may be unused in production. |
| 1 | DBPatrolConfigSettings | 1 × 73 B; 0x8423a7bd | Shared behavior or spawn controls? |
| 1 | DBSpawnDescList / DBSpawnDescriptorList | 39 records 42–1142 B / one 92 B; shared type 0xcde1265d | Lists of eligible descriptors versus explicit group members; not automatically count. |
| 1 | Other named group, encounter, systemic, squad, ingredient, spawn, patrol and population descriptors | Search all record names, not only DB prefixes | Find owners and references of active foot-patrol templates. Check non-DB and world-level entries. |
| 2 | GR_SpawnNpcDescriptor / TGT_* | Upstream documents descriptors pointing to soldier configs | Selects individual archetype, not known to determine group size. |
| 2 | DBSpawnPerfParams | 45 × 98 B; 0x2ab28c78 | Possible entity budgets or spawn restrictions; do not alter globally without evidence. |
| 2 | DBWildPatrolsExclusionZones | 1 × 150 B; 0x6fecb3a0 | Determine exclusions; preserve them. |
| 2 | DBAITeamsConfig | Named group coordination family | Possible squad size or coordination constraints, not confirmed. |
| 3 | DBTrafficPatrolPath, DBTrafficVehicle*, DBGroundScheduledVehicleSettings | Road-related leads | Useful controlled comparisons, not the foot-patrol target. |
| 3 | DBHunt, WaveSetting_Hunt_*, DBAIRadioCallConfig | 66 hunts, 198 named hunt waves; radio mod precedent | Reinforcement mechanics; exclude from initial ambient changes. |

Road-related candidate names reported in Fear the Radio posts (strip ATK filename prefixes; confirm exact spelling locally):
- DBTrafficVehicle_RoadEvents_Path-Ranger
- DBTrafficVehicleCrew_TGT_CrewNumber_2
- DBTrafficVehicleCrew_TGT_CrewNumber_2_NoTurrets
- DBTrafficVehicleCrew_TGT_CrewNumber_max
- RoadPatrol_FatboyX4_MAIN.DBGroundScheduledVehicleSettings
- RoadPatrol_Patriot_MAIN.DBGroundScheduledVehicleSettings

Upstream's Fear the Radio analysis distinguishes replacement of NPC archetypes and replacement of reinforcement definitions. This establishes that spawn choices can be changed, not that copying a reinforcement count will affect roaming infantry. Treat the road module separately.

## Implementation routes in order

1. **Existing larger template:** find a real ambient foot group with a known larger size and resolve the reference chain from a normal three-person group. If same subsystem and compatible faction/roles, test substituting only the template reference while preserving target identity and encounter selection. Prefer this over growing binary structures.
2. **Verified count or range field:** compare active variants with known in-game headcounts; identify actual count, min/max, or weighted size selection. Test one change from 3 to 5. A value of 3 in a hex dump alone is not evidence. Never change a global budget as a shortcut.
3. **Explicit member list:** if groups store individual descriptors, establish array framing, element identity, list length, embedded IDs and serializer invariants before adding members. Compare vanilla examples with different lengths. Use existing compatible NPC descriptors. Do not append bytes blindly.
4. **World/encounter data:** if DB records only control behavior and not group creation, follow incoming references and inspect world-level systemic spawn/encounter definitions. Avoid altering scripted mission encounters.
5. **Runtime extension:** only if a documented compatible interface demonstrates safe access to solo PvE group creation, navigation and cleanup. [GRB Tweaks](https://www.nexusmods.com/ghostreconbreakpoint/mods/2032) is an investigation lead, not a confirmed spawn API. No injection, bypass or runtime patch is authorized by this research task.

## Read-only discovery workflow

Tools: [Anvil Toolkit](https://www.nexusmods.com/ghostreconbreakpoint/mods/16), upstream [db_inspect.py](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/tools/db_inspect.py), [db_patch.py](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/tools/db_patch.py), [tool documentation](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/tools/README.md), [mod anatomy](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/reference/mod-anatomy.md). Check licenses and tool requirements before use; link rather than redistribute. Optional compatibility lead: [S0A Mod Manager](https://www.nexusmods.com/ghostreconbreakpoint/mods/2227), whose author reports record-aware handling of existing mods; not tested or required.

- Record platform, game build/executable version, game mode, world parameters, installed mods, toolkit version and hashes of live relevant archives. Use fresh copies outside the install; ATK's automatic backup may be stale.
- Establish a clean baseline and a separate current-modded baseline, without overwriting either. If a clean baseline is unavailable, label the comparison accordingly.
- Extract both base and effective patch gameplay containers with ATK. Inspect with upstream tools on copies. Run the tool help first to confirm supported arguments. The documented --grep filter can find candidate names; example from the upstream tools directory, with a locally supplied copy path:

```powershell
python db_inspect.py $db --grep 'Patrol|Spawn|Squad|Traffic|Encounter|Population'
```

- Inventory type ID, record name, size, unique ClassID, archive provenance and references; resolve outgoing and incoming handles against the effective base-plus-patch index. Flag unresolved or duplicate IDs rather than guessing. Look beyond names containing Patrol, as records may be unnamed.
- Compare same-type records, ignoring only confirmed identity fields; distinguish scalar, handle, arrays and embedded object IDs. Verify payload vs extracted-file offsets. Match candidate records to observed patrols before editing.
- If legally obtained and compatible, inspect Fear the Radio's record/file manifest and compare a clean local copy against its local mod package. Isolate road changes from radio and NPC substitutions. Record filenames, hashes, changed offsets and resolved references only, not proprietary bytes or third-party package contents. Obtain permission before adapting another author's assets.
- Document candidate record and hypothesis, competing explanations, expected diff and rollback plan. Stop if no candidate can be linked to an active ambient foot group.

## First experiment (requires local evidence and user-approved installation/test)

Baseline: choose a repeatable roaming three-soldier Sentinel foot group outside a base and scripted encounter. Record location/mode, time, approach and group count over at least 10 independent respawns; include a separate untouched comparison patrol. Distinguish one group of five from two nearby independent groups.

After validating an exact candidate, make one reversible scratch edit. Confirm a fresh extraction matches live state before applying; do not sync/repack stale folders that can erase other mods. Use record compare before and after repacking to confirm only the approved record(s) changed. Keep backups with hashes outside install; preserve current mods and game update.

Acceptance:
- Five distinct functioning NPCs in the target group across 10 independently spawned target encounters (if baseline proves deterministic). If the generator is stochastic, define the expected distribution and sampling plan first.
- Extra members navigate, follow the group, react and despawn normally; no overlap, stationary extras, repeated duplicates or abnormal respawns.
- No change to comparison patrol, scripted missions, civilians, unrelated factions, baseline individual damage/health/accuracy, or sync-shot/marker behavior.
- Compare baseline vs modified performance at comparable settings and locations; report frame-time and stability rather than claiming no cost. Reject persistent crashes, broken AI or serious regression.
- Confirm other installed mods are preserved; restore fresh backups and verify hashes, launch, and baseline behavior.
- Review evidence and diff independently before promoting from prototype to working mod; do not self-certify independent review.

Later: test 5–8 variation, faction/region-specific compositions, separation of density and group size, global actor limits, streaming, and compatibility with marker and AI mods. Add eight-person groups only after five works. Avoid increasing encounter frequency at the same time. Record actual distribution rather than promising a specific mix before implementation.

## Evidence log template

Game build / mode / mod state / tool versions; archive & record identity; source URL or snapshot; baseline count and independent trials; hypothesis and alternatives; expected and actual record diffs; test observations; performance; rollback hashes; reviewer and disposition.

## Current blocker

No direct local game extracts, installed-mod manifest, active foot-patrol template or validated count offset have been inspected in this session. No patch, runtime hook, local install or in-game test has been performed. The research package is complete for initial discovery; the functional mod remains unproven. Next eligible development action: read-only inventory of current local game containers and comparison against Fear the Radio's locally obtained package.
