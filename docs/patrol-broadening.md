# Broader patrol counts

The next scratch test adds five-person Sentinel patrols to the existing
five-Wolf prototype. It changes the existing
`FC_PMC_CASC_[2RFLM]_[1RUSH]` formation into three regular riflemen and two
regular breachers. Its larger donor shares the named Cascade formation
family and uses the same regular descriptors. The first three descriptor
references remain in their original order. The five-slot donor supplies
spacing and other slot properties.

The selected formation is referenced by one patrol configuration.
Fourteen wild-patrol settings reachable from the root reference that
configuration, with one additional byte match from an off-root setting.
The change can affect every encounter that uses that formation across
the world.
It does not establish that all three-person patrols share the same
formation or that scripted encounters, road crews and base guards use it.
Expand additional families through the formation census and review the
owners, available donor layouts and comparison encounters for each.
Changing encounter spawn frequency or global actor limits is outside
this prototype.

## Private scratch package

The package was built from the live archive containing the installed Wolf
prototype. The [builder](../tools/patrol_probe/formation-study.md) also
reproduced the original two-Wolf package's compressed DB byte for byte
from its retained original forge. For the Sentinel study:

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Source and retained rollback | 845,696,198 | `4efa8308e04280c7054bfe24e81551a69f159f20f2d3d5adc952d0c108debee9` |
| Sentinel and Wolf candidate | 859,609,691 | `7d4f324198147ab795d434b9c49f5c5d097c6b9f31d0fcf3172346e40c8a496a` |
| Candidate compressed DB entry | 13,913,483 | `3c6738790357036eb7800b965e912847fe16af693ae500c576010e2d28631f2a` |

The candidate archive re-opened with 2,409 entries. Existing archive
bytes outside the DB index row compare
byte for byte against the source. The new DB container re-opened and its
record comparison found exactly one changed formation. The installed
Wolf formation records and all existing NPC descriptors were carried
through unchanged. Independent review reproduced the exact scope and
verified the rollback hash against the running installation. The
candidate passed offline review. After restarting Windows,
the installed forge still matched the retained rollback hash, and all three
scratch artifacts matched the hashes above. The saved formation census
comparison again isolated the Cascade change.

## Approved solo test

The player approved installing this exact candidate for a solo test. The
live archive and retained rollback both matched the source SHA-256, and
the candidate matched the reviewed SHA-256. The installation attempt
stopped when the managed Windows session was denied permission to create
a staging copy in the game directory. The live archive still matches the
source hash and the staging file is absent. A retry with approved write access succeeded.
The staged and installed archives both matched the reviewed candidate
SHA-256. The retained rollback matched the pre-test hash. Solo gameplay
verification and live rollback remain pending.

Install with the game and archive deployment tools idle. Stage a copy on
the same volume, verify its hash, then replace the live archive and verify
the installed hash. Verify that regular Sentinel Cascade
groups spawn five and move together through turns and combat. Include
the five-Wolf route, nearby smaller groups, road crews, encounter
frequency and restore checks. Rollback for this test means restoring
the reviewed source above, which already contains the Wolf prototype.

## First gameplay observation

The player encountered two squads of three after installation. The live
archive still matched the reviewed candidate SHA-256 when checked afterward.
The encounter locations and formation identities are unknown, so these
observations do not establish whether the edited formation spawned.

## Recording sightings

The in-game coordinate overlay is paused. Record each foot patrol in Auroa
Agent Toolkit on map `AUROA-HD-99cd5b07be5c`. Save the observed squad size,
Toolkit X/Y, direction of travel, and faction if identified. Keep the two
three-soldier observations separate until their positions can be identified.

### Cape North sightings

Player-reported encounter locations on Toolkit map
`AUROA-HD-99cd5b07be5c`.

| Observed group | X | Y |
| --- | ---: | ---: |
| 5 Patrol Wolves | 445.129 | 250.589 |
| 2 Wolves + Andras | 444.907 | 250.755 |
| 3 Riflemen + Commander | 444.022 | 249.412 |

The Toolkit places the five-Wolf and rifleman-plus-commander sightings
nearest to Skell Technology Location `LO_141` in Cape North. These are
observed positions. Spawn origins, game record identities, and whether
any group uses the modified Sentinel Cascade formation remain unverified.

### Shared solo test route

Use the reported points in table order. Start near the five-Wolf sighting,
then check the Wolves plus Andras and riflemen plus Commander sightings.
For an independent pass, leave the area and return after the world has
repopulated. Record each group's composition, direction of travel,
whether it moves together, and any point where it first comes into view.
Record a missing group as a separate result. Keep the Sentinel Cascade
result open until its formation can be identified.

At the five-Wolf encounter, establish the current marker baseline. Use the
drone to tag Wolf A at 0 seconds and Wolf B at 15 seconds. Observe the
ordinary marks at 30, 60, and 90 seconds, including after exiting the
drone. If either mark disappears, record the time and whether death,
despawn, distance, or a HUD change coincided. Avoid replacing one actor
with another when switching views.

Once a marker build is ready, repeat the staggered test with its configured
lifetime. Retag only Wolf A during its fade, then check that A returns to
full brightness while B follows its original schedule. Verify sync-shot
separately and record ordinary marker behavior on the HUD and tacmap.
The baseline observations and marker-build observations remain separate.

## Broader Sentinel scratch package

The icon work is paused. The broader patrol package expands all fourteen
remaining three-member non-Raid Sentinel formations with routes from the
wild-patrol settings root, from three to five. Each keeps its original
three descriptors in order and adds existing rifleman or breacher
descriptors. This keeps officers, loot carriers, and other specialists
at their original counts. When no matching Sentinel layout was available
for a column formation, the builder used the five-slot Bodark column
geometry with the original Sentinel descriptors. Other reused layouts
also supply full five-slot spacing.

The existing Wolf and Cascade changes are in the source and retained
in the candidate. Other formation records and global spawn settings
compare unchanged. The edit can affect any encounter that shares one
of these formation records. Mixed Wolf/drone patrols, Outcasts, Raid,
and other encounter types were outside this pass.

The builder reproduced the source DB compression, reopened the scratch
forge, and found that only its DB index row plus appended bytes differed.
A separate extraction compared all 61,462 records and verified exactly
fourteen payload changes with the planned roster extensions.

- Rollback/live source SHA-256 `7d4f324198147ab795d434b9c49f5c5d097c6b9f31d0fcf3172346e40c8a496a`
- Candidate SHA-256 `4580a45c658978da50e6efaed5ee593cd2c422da0aa2839d04f73ac77a4aab94`

The player approved this exact package. After Breakpoint and Vortex
exited, the candidate was installed. The staged candidate, prior live
archive, and retained rollback passed their SHA-256 checks before
replacement. The installed archive matches the candidate SHA-256.
Solo gameplay and rollback behavior are still unverified for this package.

## Mixed Wolf patrol expansion

A scratch candidate extends the three rooted Wolf formations that
combine foot soldiers and drones. Each adds two existing Wolf rifleman
descriptors while retaining the original descriptor order, original
position vectors, and drone counts.

| Formation | Original | Candidate |
| --- | --- | --- |
| `FC_HUNTER_[1OGRE]_[2RF]` | 2 Wolves + 1 Andras | 4 Wolves + 1 Andras |
| `FC_HUNTER_[1RFLM]_[2OGRE]` | 1 Wolf + 2 Andras | 3 Wolves + 2 Andras |
| `FC_HUNTER_[2RFLM]_[1DF]` | 2 Wolves + 1 Stolas | 4 Wolves + 1 Stolas |

The five-slot framing comes from an existing mixed Wolf formation and
the new position vectors come from existing Wolf rifleman slots.
A separate extraction compared all 61,462 gameplay records and found
exactly the three planned differences. Each formation resolves from five
rooted wild settings with no additional unrooted configuration matches
in the census. The archive retained the existing Wolf and Sentinel
expansions. The prior archive matches the live game and is the rollback.

- Rollback SHA-256 `4580a45c658978da50e6efaed5ee593cd2c422da0aa2839d04f73ac77a4aab94`
- Candidate SHA-256 `1c83e2d31be0db0151f18c727cb068e92f481d375bac5177f9c560502bb505bb`

The player approved the package and it was installed with the game and
Vortex closed. The staged and installed archive matched the candidate
hash, and the rollback and original UI archives matched their expected
hashes. Gameplay verification remains open. At the recorded Cape North
Wolves-plus-Andras sighting, look for four Wolves moving with one Andras.

## Two-person Sentinel patrols and base scope

Prepared a separate scratch candidate for the four rooted, non-Raid
two-human Sentinel formations. Three add a regular rifleman and one
adds a regular breacher already present in that formation. Each
original descriptor is retained in its original order. The donor
supplies the three-slot spacing. A second extraction compared all
61,462 records and found only the four planned 2-to-3 changes.
Existing five-person expansions and global spawn settings are retained.

- Rollback SHA-256 `1c83e2d31be0db0151f18c727cb068e92f481d375bac5177f9c560502bb505bb`
- Candidate SHA-256 `681e737d50066afc6c1034d263956f71072200d7db71f6fb79947df5f0341c6e`

The player approved the candidate and it was installed with Breakpoint
and Vortex closed. The staged and installed files matched the candidate
hash, and the rollback and original HUD matched their expected hashes.
Solo gameplay verification is pending. No base guard or garrison record
was changed. The base archive index identifies
`Location_W02_01_CAMP TIGER`, but it does not yet establish which records
control guards or patrols inside the base. A base expansion needs a
specific guard route and a verified roster so we can add one responder
or patroller without increasing every encounter at the site.

## Conquest Bodark expansion candidate

The next game-wide coverage pass adds one existing regular Bodark
soldier to each of eleven rooted human-only patrol formations:
six pairs become three, and five groups of four become five.
Every original descriptor stays in order. Camo roles keep their
existing camo variants and specialist counts are unchanged. The
three-slot donor uses a Sentinel column's spacing with Bodark
descriptors, and five-slot donors use existing Bodark column spacing.
One duplicated camo formation name was resolved by the rooted ClassID.

A second extraction compared all 61,462 records and confirmed
exactly those eleven changes. Current Wolf and Sentinel expansions
and global spawn settings are retained. Mixed Bodark drone groups,
garrisons, checkpoints and scripted groups need separate coverage.

- Rollback SHA-256 `681e737d50066afc6c1034d263956f71072200d7db71f6fb79947df5f0341c6e`
- Candidate SHA-256 `b8abeecc3e0544273c4378611a42e1eb3637a46781474c7a42ed47869bde16eb`

The initial plus-one candidate was superseded before installation. Camp Tiger
index entries identify location, knowledge, loot, image and indoor
volume records. The scan did not identify the guard roster.

### Revised Bodark counts

The player requested six pairs to become four and five groups of four
to become seven. This replaces the earlier uninstalled plus-one
candidate. The revised candidate starts from the currently installed
Sentinel pairs archive and preserves the eleven formations' original
descriptors, order, and position vectors. The additional slots use
existing rifleman or breacher descriptors from each original roster,
with added positions behind the existing formation.

The inspected gameplay census contains native formations up to six
slots. The seven-slot records extend the observed slot framing and
terminal sequence. This is experimental until the engine spawns seven
functional soldiers in solo Conquest. A separate extraction verified
all 61,462 gameplay records, with exactly six 2-to-4 and five 4-to-7
changes and unchanged original member positions. The candidate
reopened successfully; gameplay and rollback remain to be tested.

- Rollback SHA-256 `681e737d50066afc6c1034d263956f71072200d7db71f6fb79947df5f0341c6e`
- Revised candidate SHA-256 `52258e0b82fecc051f993de660e2a198663503feb2f4f8602d3f6f42a99554cc`

The player approved this exact revised package. It was installed with
Breakpoint and deployment tools closed. The staged and installed files
matched the candidate hash, and the rollback and original HUD matched
their expected hashes. Solo Conquest gameplay verification remains open.

## Simultaneous patrol groups

The first separate-spawn investigation uses the Conquest Bodark
road-control encounter. Its gameplay record references a dedicated
spawn descriptor at payload offset 15, and the descriptor contains
the matching exported world event-group ID at offset 114. That event
group has a complete 36-resource walk in the base forge.

The road-control event also references a roadside radius preset and
the generic Conquest spawn preset, which has four DB owners. The
normal Conquest spawn preset has 67 owners. A preset edit would
therefore have effects beyond the test encounter and is not planned.

The world group includes map props, merged shapes and other
resources. The scan did not isolate a verified second patrol
activation slot or prove that the group's copy would spawn a single
additional patrol. The next comparison is with an event group that
already has two independently placed units or groups, then trace the
route references and activation fields. No game files changed.

### Faction Fight placement comparison

The Conquest Faction Fight S, M and L event rows each resolve through
their own spawn descriptor to a distinct exported EntityGroup. In
those three groups the embedded entity counts are 5, 9 and 11.
After the first specialized entity, the common componentless
entities occupy 217-byte records plus a one-byte wrapper. The small
fight has two ground-level positions on opposite sides, the medium
fight has three per side, and the large fight has four per side.
Each also has an elevated componentless placement and special
entities. The checkpoint has the same componentless entity framing.

This verifies a way the world group stores separate positions for
multiple actors or markers. It does not establish a second independently
scheduled patrol. The decoder stops at a shared, unidentified
component before the placements, and the positional ClassIDs have
no matching direct back-references in their parent records. Determine
how the event assigns sides and starts groups before adding an
activation or copying a route. No game files changed.

### Independent route records

The scripted GL010 ambush wave setting contains two entries 123 bytes apart. Each references a distinct move request and patrol path entity. Among wave settings sized 288, 411, and 534 bytes, the field at payload offset 30 consistently contains 1, 2, and 3, respectively. This supplies a route-wiring and list-layout comparator. The Bodark checkpoint has no direct link to this scripted wave family, and simultaneous activation remains unverified. No game files changed.

### Event components and patch-layer comparison

The root EntityGroup header declares 18 components for Bodark Road
Control and three for each Faction Fight size. An unidentified
inline component is the first in each Faction Fight and also occurs
in Road Control. Its early ClassID-like values are inside the
serialized component. None resolved as separate entries in the
installed forge indexes. This narrows the activation investigation
to embedded data rather than a separately mounted component asset.

The Outcast Fighting Bodark medium encounter has a real numbered
patch override. It changes the root group from 10 to 12 components,
reduces embedded Entity type markers from 20 to 18, and removes one
standalone resource from the container. The activation candidate
component is present on both sides. This supplies a patched-world
comparator and shows why component count and placement count cannot
stand in for patrol count. Both inputs were read-only.

### World layout ownership

The current base and numbered Bootstrap archives each contain the
7,206-resource world map container. `TGT_WorldMap` directly owns
separate Road Events Main Island, Road Events Unlinked Islands,
Traffic, and Inside Camps region layouts in both layers. All four
layout payloads match base to patch byte-for-byte on this installation.
No layout contains a resolved gameplay DB reference, and none of
the decoded world-map records contains the literal Bodark road-control
event, its spawn descriptor, or the matching event-group ID. Keep the
world-wide region layouts intact while tracing the event-specific
selector. A filtered exact CRC32 name check in both executables also
found no label for the unidentified inline component types.

### Camp Tiger locality

The patched world map links `GQ150_Camp_Tiger_Respawn` to a concrete
transform entity at approximately game-space (1553.54, 3876.53, 74.87).
A full Darkwood cell scan found a Camp Tiger decal entity in
`Cell48027_DataBlock`. The cell and eight candidate neighbors had
no named patrol, guard, or route resources. A literal scan of 2,979
base and 45 patch cell/grid containers found no match for the Camp
Tiger location ID or the specific Bodark road-control event,
descriptor, and group IDs. The respawn transform and decal are
geographic evidence only. No guard roster, ambient route, or second
spawn activation was found in those containers.

### Camp Tiger mission and camp templates

The `GQ150_Episode05` mission resource at Camp Tiger links an on-foot
backup setting and an air backup setting at separate offsets. The
on-foot setting contains both a ground hunt and an air backup entry.
The air setting contains only the air entry. This establishes a
site-specific scripted reinforcement mechanism. It does not establish
an ambient patrol or a separate route outside that mission.

The Warfare camp template IDs resolve from `Kill_LE01_Warfare*`
gameplay records. The camp budget and template IDs did not occur in
the surveyed patched world map, Bodark Road Control group, Faction
Fight groups, or Camp Tiger quest container. No site-specific guard
roster or ambient second-patrol activation was found in this pass.
No game files changed.

### Bootstrap spawn manager

Both Game Bootstrap Settings containers decode 55,020 resources.
The patched Universe object directly references `GR_mSpawnerManager`
and `SpawningDebug`. The manager has a 13-byte identity-only
payload and the debug record has a 17-byte payload. Neither exposes
a serialized patrol route or a local spawn entry. The similarly
named `TST_Spawner_Debug` is referenced by the test registry.
No literal reference to the wild-patrol root, camp budget or
event performance preset occurs in the surveyed bootstrap
resources. The manager registration identifies a runtime boundary,
but the data does not expose a callable spawn-and-route interface.
No game files were changed.

### Wild patrol options versus activation

All 50 patrol settings with tagged formation-option handles have an
array count 18 bytes before the first handle. The count exactly
matches the number of handles found; consecutive entries use a
30-byte stride in the checked Sentinel, Wolf, and Bodark settings.
The lists have between one and 13 options. This validates the option
list framing but does not establish a concurrent group count.

The settings separately refer to provinces and zone-event records.
Sinking Country is referenced from nine settings, including several
Bodark and Outcast variants; onboarding is referenced from 38.
No Camp Tiger or checkpoint-specific zone-event record was identified
among the 13 named zone-event records. Changing these shared lists
would not establish a second patrol on its own route at one site.
No package or game file was changed.

### Checkpoint component scope

Decoded 637 base event roots and 72 patch event roots. The leading
unidentified component found in the Bodark checkpoint and Faction
Fight records occurs exactly once in 631 of the base roots and all
72 patch roots, including scavenging and civilian events. Its
presence and count therefore cannot discriminate patrol activation.
A CRC32 comparison against named ASCII identifiers in the locally
installed Anvil Toolkit assemblies gave no names for the examined
types. The event-specific fields within the common component remain
undecoded. No game files changed.

### Road vehicle mod precedent

The [Fear the Radio discussion](https://www.nexusmods.com/ghostreconbreakpoint/mods/1102?tab=posts) names two mainland road-patrol schedules alongside vehicle crew edits. In the installed gameplay DB, both `RoadPatrol_FatboyX4_MAIN` and `RoadPatrol_Patriot_MAIN` are 114-byte settings with exactly one indexed settings owner each, `DBScheduledVehicleGroup_RoadPatrols_MAIN`. Their handles appear in that owner at offsets 320 and 256, respectively. Both settings refer to the same mainland road exclusion and `DBVehicleMoveRequest_Wandering`, with a distinct on-demand vehicle for each. The Zoo Fatboy variant has a separate schedule owner. These vanilla links establish where those vehicle definitions are registered. The shared wandering request gives no site-specific route handle to duplicate, and the discussion alone cannot establish whether two vehicles activate as independent groups.

[Authentic Warfare Overhaul's mod list](https://www.nexusmods.com/ghostreconbreakpoint/mods/13) describes Increased Enemy Presence as replacing civilians in compounds. That does not demonstrate additive patrol placement. No package or installed archive changed.

### Fixed-path scheduler comparison

In both gameplay DB layers, the mainland road-patrol group is referenced
by the shared scheduled vehicle manager at offset 234. The group contains
ten schedule handles with a 32-byte stride, including repeated handles for
three vehicle settings. The manager also references the shared road-patrol
dynamic donut. The handle repetitions alone provide no evidence of simultaneous
dispatch or proximity to a specific checkpoint.

A fixed-route chain does exist in the patched gameplay DB. The two Zoo
static convoy settings reference the same fixed-path movement request at
offset 57. That request refers to `STATIC_PATROL` at offset 39. The
245-byte wrapper points at offset 101 to the 308-byte
`PatrolPath_STATIC_PATROL`, which references `PCS_Generic_S`.
The two convoy settings are the only direct gameplay DB owners of that
request found in the patched copy. This provides an example of how a schedule
points to a fixed route. Both settings share that route, so this chain provides
no evidence that two independent routes can activate together at a checkpoint.
No game files changed.

### Fixed-path record ownership

The two fixed-route Zoo settings are registered in consecutive entries
in the 17-entry Zoo scheduler group, at offsets 352 and 384. They
reference different on-demand vehicle definitions. The Zoo group has
one direct gameplay DB owner, the Zoo-specific manager. This confirms
separate registration of a ground and a helicopter convoy using one
fixed route. Simultaneous activation and applicability to a mainland
checkpoint remain unverified.

The patched gameplay DB has 35 records of the same path type as
`PatrolPath_STATIC_PATROL`. Each of the three records with generic
names `PatrolPath_PATROL_001` or `PatrolPath_PATROL_002` has one
direct owner in the index, under the GL010 or GL041 Ambush families.
The generic names therefore do not identify reusable ambient routes.
No package or installed archive changed.

### Fixed-path waypoint layout

All 35 patched gameplay DB records of path type `0x0929fb05`
match a waypoint count at byte offset 95 (little-endian U32), an
XYZ float triple starting at byte 112, and a 26-byte waypoint
stride. Record length is 126 bytes plus 26 times that count.
The decoded coordinates are finite throughout the corpus. The two
GL010 ambush paths contain five and seven waypoints and have
different start and end positions. The Zoo static path has seven
waypoints and ends within 0.1 m of its start. This establishes a
way to compare fixed paths by location and distinguish two paths
offline. The coordinate reference frame should be verified against
world placement data before authoring a route. It does not establish
a mainland checkpoint spawn trigger. No game files changed.

### Camp Tiger waypoint comparison

Measured the minimum horizontal distance from the Camp Tiger respawn
transform to each decoded path segment in the 35 patched gameplay DB
paths. Assuming a common coordinate frame, the nearest path is the
GQ160 mission convoy, about 2.1 km away. Neither the base nor patched
world-map bootstrap contains a direct record of this path type among
its 7,206 records. This rules out a nearby donor in the surveyed path
records under that coordinate assumption. A local route encoded in
another record type or nested resource remains possible.
No package or installed archive changed.

### Darkwood terrain path records

Scanned 2,976 base and 45 patched Darkwood cell or grid containers for
path type `0x0929fb05`. Each archive contains the same two indexed paths
in cells 51847 and 51592. Each path has a single direct reference in its
cell from a placed object with a PVP Delivery name, at offset 101.
The 203-byte cell path payloads use different framing from the 35
gameplay database examples. This confirms that terrain cells can own
path records, and that the surveyed paths are associated with a different
game mode. No solo checkpoint route of this type was found in the scan.
No game files changed.

### Event group waypoint reference survey

Searched the decompressed contents of 637 base and 72 patch
`EVTGRP_` containers, including the Bodark Road Control and Faction
Fight groups. None contains the little-endian tag for fixed path type
`0x0929fb05`. None contains any of the 35 patched gameplay DB path IDs
or the 35 wrapper IDs whose offset-101 handles resolve to those paths.
This leaves other path representations and indirect references open,
while ruling out direct use of the catalogued fixed-path format in
the surveyed event containers. No game files changed.

### Region layout section counts

In all 22 patched world-map records of type `0x17fb5aa8`, the
little-endian U32 at byte 17 matches the number of section signatures
`f8000000001fd9ce19`. The counts include 31 for WorldProvinces,
12 for Traffic, and one each for InsideCamps and the two RoadEvents
layouts. The same framing is present for weather, reverb, and biomes.
These are counts of region layout sections. A count of one in the
mainland road-event layout gives no evidence of one patrol or one
checkpoint. The contents of that region section remain undecoded.
No game files changed.

### Checkpoint descriptor and placement scope

Of 764 gameplay DB records with the Bodark Road Control event type
`0x53f5f7cd`, 744 resolve to exactly one spawn descriptor of the
checkpoint's descriptor type `0xc391c66c`, and 20 resolve to none.
No examined event has two direct references of this kind. The
checkpoint's descriptor has one direct DB owner and appears at offset
15 in that event. Adding a second descriptor to that same event
has no structural precedent in this family.

The four decodable checkpoint placement matrices with homogeneous
coordinate one are clustered near the origin: X −1.00 to 0.98,
Y −2.46 to 1.38, Z 0.11 to 0.53. The corresponding Faction
Fight matrices also cluster within meters of the origin. These bounds
are consistent with a template-local reference frame rather than
standalone world coordinates, and cannot identify a checkpoint on
the map. No game files changed.

### Fixed routes near candidate sites

Compared all 35 gameplay DB paths against 42 named placed world-map
anchors for camps, outposts, checkpoints, airfields, and similar sites.
The GL015 outpost, CampFound, and Wolf Outpost anchors have convoy
waypoints within 55 m, 59 m, and 118 m, respectively, assuming a
common coordinate frame. GL041 is a stronger test-site candidate
because it has two distinct authored paths near the same camp
entrance. The two-waypoint path reaches within 69.4 m of that
anchor, and the six-waypoint path reaches within 65.8 m.

Each GL041 path has a separate wrapper and movement request. The
ground-ambush wave has one direct reference at byte 107 to the
first wrapper. The two movement requests also share a reference
to a record named `MQ090_Convoy_Start_Debug` at byte 19, so
copying those requests as-is would carry an unverified dependency.
The paths provide local route candidates. We still need a way
to activate a patrol independently of the GL041 mission wave.
No game files changed.

### GL041 direct activation references

Both gameplay DB layers show two owners for the first GL041 route
wrapper: the ground-ambush wave and its vehicle movement request.
The second wrapper has one owner, its separate movement request.
The wave has no direct owner in either gameplay DB index. No literal
reference to the wave or either wrapper was found in the two world-map
bootstrap containers, the 79-record Jesus Morrison mission container,
or the GL041 map and descriptor resources. The wave references a
shared ground hunt definition with 57 direct owners, including
other backup and ambush waves. Editing that shared hunt would have
a wider scope than the GL041 test. The route donors are identified,
but an independent local activation point remains unverified.
No game files changed.

### W161 Drone Station placed guard patrol

The streamed world scan found the two GL041 route wrapper IDs
in Maunga Nui cells 23387 and 23643. Both are object-list
references in the cell root. The five searched wave, wrapper,
and movement request IDs produced no other matches in the
surveyed cell and grid containers.

Cell 23387 also contains the W161 Drone Station camp entity
and a separately listed `PATROL_W16-11_PMC_Guard_001` entity.
The cell root references these at offsets 19 and 29,
respectively. The camp transform places it northwest of the
nearby GL041 route candidates in raw XYZ coordinates. The
guard entity is 245 bytes and inspection reaches unsupported
type `0x688fc2f9`. This is a concrete placed guard record
at a military site with a direct cell registration. Next
verify that subtype, the camp relationship, and the active
object-list boundary before attempting a private clone.
No game files changed.

### Active cell registration and a paired patrol precedent

Decoded the W161 cell root as 59 ordered object references with
`NumberOfObjectsToActivate` equal to 44. Both the camp and its
guard patrol are in the prefix, at indexes zero and one. The guard
entity has component type `0x688fc2f9` at offset 91 and a distinct
handle at offset 101. That handle did not resolve in the immediate
25-cell neighborhood or the top-level forge indexes.

The component also appears in named drone and searchlight paths in
neighboring cells. A promising infantry comparison is Maunga Nui
cell 22623, which contains both `PATROL_W13-20_PMC_001` and
`PATROL_W13-20_PMC_002` at the Ruined Farm. Both have the same
245-byte entity layout and different offset-101 handles. This is a
placed-pair precedent; the handle targets and live concurrent
infantry spawning have yet to be verified. No game files changed.

### Active route wrappers at Ruined Farm

The two Ruined Farm PMC placements are at indexes 59 and 121
within the cell's 145-object active prefix. Their transforms are
about 55 m apart. The component at offset 91 and tagged reference
at offset 101 match the layout of both GL041 route wrappers and the
Zoo static-route wrapper, where the offset-101 reference explicitly
resolves to a waypoint record. This supports interpreting the
Ruined Farm and W161 entities as route registrations. The active
cell prefix can hold two such registrations. It does not by itself
prove that either assembles or spawns a squad.

The three W161 and Ruined Farm route handles did not resolve as
direct records in the base or patched gameplay DB. A search across
the streamed world cell and grid containers found each handle only
in its original wrapper's cell. The separately named local spawn
binding and the waypoint payloads for these particular patrols
remain to be identified. No game files changed.

### Camp and zone binding comparison

The W161 and Ruined Farm camp entities and their surveyed nearby
`AZONE_` records decode with empty component lists, null hierarchy
pointers, and no resolved gameplay DB references. Within their cells
the IDs appear directly in the active object lists, with no other
literal inbound references. In both bootstrap layers the Ruined Farm
camp ID occurs in the MM30 attack and defend evidence records, owned
by the Y1L2MM30 investigation. Those evidence records reference secure
and defend quest feedback actions. Neither references the two local
patrol IDs or their path handles. W161's camp and route IDs did not
match either world-map bootstrap. This identifies a quest use for the
farm camp marker, while its ambient population binding remains open.
No game files changed.

### W161 route registration round trip

Constructed an in-memory copy of the W161 cell files stream,
with a clone of the guard route wrapper and a clone of the nearby
six-waypoint GL041 path. The wrapper, its component, and waypoint
record use three distinct scratch identities. The wrapper's route
reference resolves inside the scratch stream. The original cell root
round-trips byte-for-byte before editing. Inserting one wrapper
reference at the end of the active prefix increases the active count
from 44 to 45 while preserving the order of every original reference.
The modified stream parses all 175 records, and each of the 172
original non-root payloads is unchanged.

This tests the files stream and cell registration only. It leaves
container metadata, compression, forge packaging, and the local
spawn binding unverified. The scratch stream was held in memory.
No game files changed.

### Ruined Farm infantry spawner records

Cell 22623 contains two 940-byte EntityGroups named for the
Y1L2MM30 Outcast and Sentinel NPC ambush spawners. They are at
indexes 138 and 139 of the same 145-entry active prefix that
contains the two PMC route registrations. Both have component
type `0x210ad56d` at offset 91. The stock reader reaches that
unsupported type. The Sentinel group contains three embedded
Entity records whose transforms are tightly clustered at
approximately (−4224, −5029, 114).

Neither group has a direct literal handle to either PMC route
wrapper, and neither resolves a direct handle into the surveyed
gameplay DB. The same-cell records are a concrete infantry spawn
structure to compare with the route wrappers. Their quest naming
and absent direct route links leave ambient activation and movement
unverified. No game files changed.

### Infantry spawner placement references

A signature scan of 186 base and 19 patched cells around W161 and
Ruined Farm found eight records with component `0x210ad56d`.
All eight are named mission ambush spawners in the Y1L2MM30 or
Y1E3MM06 families. In each, the U32 at offset 108 is three. The
three IDs at offsets 113, 122, and 131 identify the embedded
placement entities at offsets 279, 497, and 715. These handles
are therefore placement links and do not resolve to route records.
The W161 cell itself has no object with this component signature.
No game files changed.

### W161 population markers and patched cell census

The W161 cell has two parking entities that reference the shared
ground vehicle spawn descriptor list. Its four `ACT_W16-11_`
entities have empty component arrays and no resolved gameplay DB
handles. The camp's location entity resolves to the generic small
world location setting. None of these records exposes an infantry
route-to-activation binding.

A name-filtered survey of all 607 patched Maunga Nui cell containers
found two matching record families: 27 searchlight route entities
and 22 mission ambush spawner groups with the component identified
at Ruined Farm. This result only covers the names in the filter.
The broader comparison against the base terrain archive is still
running. No game files changed.

### W161 active object ownership

All 44 IDs in the active object prefix resolve to records in the
W161 cell or the loaded gameplay DB. The prefix contains the
guard route, the GL041 mission route, camp and activity markers,
two parking entries, and prop, light, sound, and ambient-object
records. No active ID remains unresolved as a candidate extra
infantry spawn object. This narrows attribution within the active
object list. It leaves the opaque group and generated navigation
data and indirect runtime selection open. The base terrain
name scan was queried and was still running. No game files changed.

### Base terrain named spawner census

Two scans of all 23,990 base Maunga Nui cell containers gave the
same three matching families under the name and type filters:
63 mission ambush spawner groups, 56 searchlight route entities,
and three MQ110 NPC escort spawn markers. The three outliers all
decode as 217-byte entities with empty component lists and no
resolved gameplay DB handles. No named ambient infantry spawner
was found among these filtered results. Unnamed and compiled
cell resources remain outside the scope of this census.
No game files changed.

### W161 compressed cell experiment

Reproduced the original W161 cell metadata and files container
byte-for-byte with the existing compression helper. Repacked the
route-registration experiment with 175 matching metadata rows,
validated their record identities and sizes, and decompressed the
result back to the expected metadata and files. The original and
route-only scratch containers are retained privately with SHA-256
hashes `71c22247e79d27b78efa0799c40e019297832b71544f9f8372f7ca01c5f53b72`
and `df6507cacb07276e10850616b309f5eb2e14aefe16c1f60be40933a9de46f0a1`.
This verifies cell container packaging. It contains no demonstrated
infantry spawn binding and has not been inserted into a forge.
No installed game files changed.

### W161 route donor spatial check

The six-waypoint donor in the scratch container starts about 261 m
from the original guard marker and ends about 118 m away. The
two-waypoint GL041 donor starts about 160 m away and ends about
89 m away. Under the tentative 128 m cell grid convention, both
points of the shorter route lie in cell 23387. The six-waypoint
route crosses estimated cells 23644 and 23643 into 23387.

The estimated grid matches 24 of 27 decoded entity transforms in
cell 23387, but does not match every entity's archive ownership.
The six-point route's original wrapper is registered in cell
23643 rather than 23387. This makes the existing scratch blob
a container-format test only. A local runtime candidate needs
placement and streaming validation, as well as a verified squad
activation binding. No game files changed.

### Separately indexed site resources

The installed forge indexes contain no direct entry for the
three unresolved W161 and Ruined Farm waypoint IDs, or any
top-level resource of the decoded fixed-path type. They do
contain separately indexed location and knowledge resources for
both sites. The W13-20 Ruined Farm camp corresponds to the
location named Glenfield Farm. The two location type records
resolve to map feedback settings. Both knowledge records are
referenced by the TacMap Locations knowledge category in the
base and patched DB. No site location or knowledge ID matches
in the surveyed world-map bootstrap records. These resources
help identify the sites in game, but expose no ambient group
activation or route binding. No game files changed.

### Terrain and gameplay DB route wrapper flags

All 54 matching 245-byte route wrappers in the surveyed terrain
neighborhood have byte 113 equal to zero, including W161 and both
Glenfield Farm routes. By comparison, all 35 matching gameplay DB
wrappers have byte 113 equal to one and resolve directly to gameplay
DB waypoint records. The two known Darkwood cell wrappers are
270 bytes, also have byte 113 equal to zero, and resolve within
their own cells to the shorter 203-byte waypoint framing. This
is a reproducible distinction between the surveyed route formats.
The field's runtime meaning remains unknown.

The W161 scratch experiment links a zero-flag terrain wrapper
to a copied gameplay DB waypoint payload. Its round trip establishes
archive framing only. A runtime candidate needs a matching terrain
waypoint format or evidence that the mixed pairing is supported.
No game files changed.

### Terrain waypoint framing correction

The two 203-byte Darkwood terrain paths use the same waypoint count
offset (95), XYZ offset (112), and 26-byte stride as the gameplay
DB paths. Each has two finite waypoints and resolves to
`PCS_Generic_S`. The 203-byte length is 25 bytes longer than a
two-waypoint gameplay DB path. Both Darkwood base and patch
containers produce identical decoded positions.

The extra section includes type tag `0xe31593e1` and the same layer
handle found in each path wrapper and four named PvP spawn-point
objects in cell 51847. This supports a mode-specific layer
suffix rather than a different terrain waypoint encoding. The
W161 scratch experiment should not copy that PvP suffix. The
wrapper byte-113 difference still correlates with storage and
its runtime meaning remains unverified. No game files changed.

### Patrol path component name

The CRC32 of `PatrolPathComponent` is exactly `0x688fc2f9`.
That name agrees with both observed forms: the W161 and Glenfield
Farm placed wrappers and the explicit references from the GL041,
Zoo, and Darkwood wrappers to decoded waypoint records. The
name and its observed references support treating it as a path
component. It does not identify a troop spawner by itself.
The ambush placement component `0x210ad56d` still has no
verified class name. No game files changed.

### Waypoint size settings

The four `PCS_Generic_*` records are of type `DBPatrolConfigSize`
(CRC32 `0xecb45167`). Each contains four floats at offset 13.
The last values are 15, 30, 45, and 60 degrees in radians,
and the two preceding nonzero values increase with the named
size. Across the patched DB, the four settings have 34 direct
owners among the 35 fixed paths and are referenced by the
shared `DBPatrolConfigSettings` root. Only one formation directly
references any of the sizes, a mission Killer Whale formation.
These references do not identify a local infantry roster or
demonstrate spawn activation. The settings should stay distinct
from the separate `DBPatrolConfig` formation selection records.
No game files changed.

### Solo baseline map pins

The Auroa Agent Toolkit reference, viewer data, and source marker
index agree on Drone Station W161 in Restricted Area 01 at
X 345.213, Y 649.586, and Glenfield Farm in New Stirling at
X 364.433, Y 660.263. These are projected Toolkit map coordinates.
Use Glenfield Farm for the first baseline because its cell has
two placed Sentinel route wrappers. Record whether two distinct
foot groups are moving at the same time before an alarm in solo
Story mode without a local mission active. A positive observation
can establish that the site hosts concurrent patrols in play,
while the data-side activation still requires verification.
No game files changed.
