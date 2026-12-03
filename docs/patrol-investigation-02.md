# Patrol investigation 02 — offline feasibility and packaging

2026-12-03. Research and original discovery-tool improvements only. No local game,
third-party package, active patrol record or in-game count was available.

## Decisions

1. Continue with data inspection; no evidence justifies runtime spawning yet.
2. Add world archive index discovery alongside the DB search.
3. Treat independent installation and preservation of other mods as separate problems.
4. Do not substitute enemy replacements, density changes or reinforcement waves for
   a verified three-to-five ambient foot-group change.

Evidence labels: **SOURCE VERIFIED** means we read the upstream document or source,
not its game inputs. **AUTHOR REPORTED** means a primary mod-page description;
**COMMUNITY REPORTED** means a user comment. **HYPOTHESIS** is our proposed test.
All target-installation behavior remains UNKNOWN.

## Findings that change the investigation

| Finding | Evidence and source | Consequence |
| --- | --- | --- |
| DB container overrides are whole-entry replacements | SOURCE VERIFIED: [KB load model, consequences §6](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/docs/06-game-load-and-reassembly.md) explicitly distinguishes forge entry selection from records inside a container | A standalone higher patch carrying the DB must preserve the entire current container; it cannot ship just one replacement patrol record and assume the engine merges it. |
| Higher-number patch files have a documented static loading route | SOURCE VERIFIED: same source traces numbered patch discovery and priority in one executable build. Resources-only runtime precedent is community-reported; non-Resources higher patches were untested there | Keep `DataPC_patch_02.forge` as a later packaging experiment, not a validated delivery format. Metadata/version checks and prefetch records still require investigation. Keep backups outside the game root: the documented scan can also mount suffixed copies such as `_patch_01_backup.forge`. Arbitrary new forge names are unsupported by this route. |
| World data may matter | SOURCE VERIFIED: [installed edit classes](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/reference/install-edit-classes.md) reports one modified `RegionLayout`, `RoadEvents_MainIsland`, in a Bootstrap patch. Author attribution is unknown | Search Bootstrap and regional archive indexes for road/systemic/encounter owners. This does not establish that RegionLayout controls infantry counts. |
| Animal replacement is another mechanism | AUTHOR REPORTED: [Sniper Enemies in the wild, Nexus 1186](https://www.nexusmods.com/ghostreconbreakpoint/mods/1186) says several wildlife archetypes are replaced | Useful only as a descriptor-substitution precedent; reject as our ambient patrol expansion implementation. Do not remove wildlife. |
| Road-crew changes can be separated from some other Fear the Radio changes | COMMUNITY REPORTED: [Fear the Radio posts, 13 June 2026](https://www.nexusmods.com/ghostreconbreakpoint/mods/1102?tab=posts), names four Traffic Improvements files and describes fuller vehicle crews | Prioritize local before/after analysis of those files. It is not an author-confirmed dependency graph, nor proof of infantry group sizes. |
| World activation has distinct counters | SOURCE VERIFIED: [upstream grw_entities.py](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/tools/grw_entities.py) models `GridCellDataBlock.Objects` and `NumberOfObjectsToActivate` | A world object count is not an NPC group count. Do not alter global activation/streaming controls merely because they contain a three. Cross-game schema names are not independent proof of patrol semantics. |

## Best controlled comparison order

| Candidate family | Compare on legally obtained local inputs | What would justify the next step |
| --- | --- | --- |
| `DBWildPatrolConfigSettings`, its incoming owners and outgoing matches | Same record in current game, verified clean baseline and relevant mod package | A reachable owner of a repeatable active foot group, then evidence distinguishing selection/frequency from membership |
| `DBTrafficVehicleCrew_TGT_CrewNumber_2`, `_2_NoTurrets`, `_max` | Vanilla same-type variants and Fear the Radio's four-file subset | Actual list framing, count/role semantics and handle targets. Transfer only demonstrated serializer knowledge to foot groups; do not transfer vehicle-seat assumptions. |
| `DBTrafficVehicle_RoadEvents_Path-Ranger` | Descriptor references in clean/current/modded variants | Determine vehicle selection versus convoy multiplicity. Do not confuse passengers per vehicle, vehicles per convoy and foot soldiers per group. |
| `RoadPatrol_FatboyX4_MAIN`, `RoadPatrol_Patriot_MAIN` | Local resource identities, types, hashes and full reference changes | Explain the reported vehicle-mod interaction before adapting anything. Posts report Little Bird crashes; cause and reproduction are unknown. |
| `RegionLayout` / `RoadEvents_MainIsland` and systemic/world entries | Index-only location first, then selected scratch-container inspection | A reference chain into an active ambient foot encounter, separate from road-event timing, mission scripts and global density |
| Existing five-member infantry template | Faction, role and behavior references compared with known three-member patrol | Membership count established by evidence and compatible ambient ownership; preserve selection weights/frequency |

The original probe labels its base-plus-patch union `effective`. That is an
**analysis convenience**: retain base-only candidates during research. It does not
prove the engine loads records absent from an overriding patch container. The new
report interpretation states this explicitly and sets `runtime_selection_verified`
to false. Never build a playable DB by blindly serializing that union. Establish
actual container selection/root references and use a fresh selected container.

## Delivery routes to evaluate after count semantics are known

| Route | Potential benefit | Unresolved cost / evidence gate |
| --- | --- | --- |
| Scratch record edit and ATK repack | Existing format tooling; exact record comparison | Fresh unpack/sync needed; never repack stale folders; live application requires approval |
| Priler forge redirection | AUTHOR REPORTED: [GRB Tweaks description](https://www.nexusmods.com/ghostreconbreakpoint/mods/2032?tab=description) supports loose records without replacing installed forges | Beta behavior, current settings, record-ID handling, cache invalidation and exact installed version must be tested. No gameplay/spawn API is implied. |
| Separate numbered patch | Avoid overwriting the shipped archive | Whole DB conflicts persist; target non-Resources runtime route is unverified; preserve unrelated records and build provenance |
| Record-aware mod manager | Potentially merges against current installed state | Manager/version/package schema must support the exact operation. [KB package analysis](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/reference/grbmod-package-format.md) covers specific list operations for cosmetics, not arbitrary patrol edits. No manager chosen. |

Priler's description reports flat-layout mods taking priority over named mod
folders, and earlier natural folder order winning among named mods. Record those
rules as author-reported, version-dependent behavior; do not apply generic
"last mod wins" advice. Do not install or rearrange the user's loaders here.

## Collector changes from this research

- Optional `--index-all-forges` searches every top-level forge's **index** for
  candidate entry names, including `RoadEvents`, `RegionLayout` and `EntityGroup`.
- The report lists discovered higher-number patch archives as **not decoded**;
  their presence prevents assuming the two inspected archives describe runtime state.
- Runtime loader redirection remains UNKNOWN; disk hashes cannot identify the
  files a loader serves from its cache or loose-mod tree. Inventory those roots
  separately and inspect version/config/logs privately before selecting a baseline.
- Additional indexed forges are rehashed before report completion to detect changes.
- No extra world payloads are decompressed; no extraction, installation or patching.

## Sources and retrieval limits

The knowledgebase checkout was inspected directly at
`6ab413bfe34e697f59ffa8bd30f44a1469262539`. Its own inferences and source-machine
limitations remain relevant; none become target-build observations here.

Nexus direct opens failed. The mod-page findings above came from search-engine
retrieval of the primary pages, not downloaded packages. Older indexed versions
and newer descriptions can differ. In particular, Priler/Plugin Loader posts
include older directory workarounds; a later sticky says Priler 0.1.9 detects its
parent directory. Confirm the locally installed version rather than following
stale symlink instructions. No public patrol-spawn SDK or verified larger-foot-group
implementation was located by targeted source searches; that is not proof none exists.

## Verification and review

All 13 patrol tests and nine existing marker tests pass offline, including synthetic
records through the actual upstream walker. Independent review confirmed the pinned
KB claims and caught two gaps: suffixed numbered patch names were not flagged, and
the mod-comparison explanation still implied runtime selection. Both were corrected,
with regression coverage for `_patch_05_MyPatrol.forge` and explicit unverified
runtime-selection metadata in mod comparisons. Independent follow-up review passed after both fixes and reran the 13 patrol
tests and whitespace checks. No real archive/game test occurred.
